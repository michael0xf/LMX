# base:mpdecimal — справка по методам

Закреплённая версия исходников: `4.0.1`. Лицензия: BSD-2-Clause.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_54c0703bc5f4dc8d"></a>
## `mpd_abs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_abs ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\abs(result := input_result; a := input_a; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L597)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d83777c31763d2b4"></a>
## `mpd_abs_uint`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
mpd_uint_t mpd_abs_uint ( const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `mpd_uint_t`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\abs_uint(a := input_a; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L574)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d87a24f4dd762bd7"></a>
## `mpd_add`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_add ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\add(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L601)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_68ad8e1a4e9c673c"></a>
## `mpd_add_i32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `int32_t` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_add_i32 ( mpd_t * result , const mpd_t * a , int32_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\add_i32(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L603)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ff35a1f3c059c417"></a>
## `mpd_add_i64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `int64_t` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_add_i64 ( mpd_t * result , const mpd_t * a , int64_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\add_i64(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L651)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5ab9787ad4aaa6f6"></a>
## `mpd_add_ssize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `mpd_ssize_t` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_add_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\add_ssize(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L602)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_934ac655faad512b"></a>
## `mpd_add_u32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `uint32_t` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_add_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\add_u32(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L605)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d6030886b3dd0a2d"></a>
## `mpd_add_u64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `uint64_t` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_add_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\add_u64(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L652)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_47dc88f2ac17b13d"></a>
## `mpd_add_uint`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `mpd_uint_t` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_add_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\add_uint(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L604)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_05f50e34b898f9de"></a>
## `mpd_addstatus_raise`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |
| `flags` | `uint32_t` | Параметр исходного C-объявления. |

```c
void mpd_addstatus_raise ( mpd_context_t * ctx , uint32_t flags )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\addstatus_raise(ctx := input_ctx; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L293)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5115331037ec5e03"></a>
## `mpd_adjexp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `const mpd_t *` | Параметр исходного C-объявления. |

```c
mpd_ssize_t mpd_adjexp ( const mpd_t * dec )
```

Скорректированный показатель

**Native result:** `mpd_ssize_t`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\adjexp(dec := input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L199) · [mpdecimal.h.in:678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L678)


<a id="method-capi_5b44749eaae8e04f"></a>
## `mpd_alloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `nmemb` | `mpd_size_t` | Параметр исходного C-объявления. |
| `size` | `mpd_size_t` | Параметр исходного C-объявления. |

```c
void * mpd_alloc ( mpd_size_t nmemb , mpd_size_t size )
```

malloc с проверкой переполнения

**Native result:** `void *`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\alloc(nmemb := input_nmemb; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpalloc.c:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L79) · [mpdecimal.h.in:780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L780)


<a id="method-capi_76fc50d7bdb2d43c"></a>
## `mpd_and`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_and ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\and(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L581)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2be2cd5f09d47060"></a>
## `mpd_arith_sign`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `const mpd_t *` | Параметр исходного C-объявления. |

```c
int mpd_arith_sign ( const mpd_t * dec )
```

1, если десятичное число положительное, -1, если десятичное число отрицательное.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\arith_sign(dec := input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L389) · [mpdecimal.h.in:717](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L717) · [mpdecimal.h.in:718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L718)


<a id="method-capi_a40066e5124980e8"></a>
## `mpd_as_uint128_triple`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |

```c
mpd_uint128_triple_t mpd_as_uint128_triple ( const mpd_t * a )
```

**Native result:** `mpd_uint128_triple_t`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\as_uint128_triple(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L346)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1fa56f95eb64471d"></a>
## `mpd_basiccontext`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_basiccontext ( mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\basiccontext(ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L273)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c6b7d5595383d43f"></a>
## `mpd_calloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `nmemb` | `mpd_size_t` | Параметр исходного C-объявления. |
| `size` | `mpd_size_t` | Параметр исходного C-объявления. |

```c
void * mpd_calloc ( mpd_size_t nmemb , mpd_size_t size )
```

calloc с проверкой переполнения

**Native result:** `void *`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\calloc(nmemb := input_nmemb; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpalloc.c:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L93) · [mpdecimal.h.in:781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L781)


<a id="method-capi_bedc06eac1fdc8ca"></a>
## `mpd_callocfunc_em`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `nmemb` | `size_t` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |

```c
void * mpd_callocfunc_em ( size_t nmemb , size_t size )
```

эмулировать calloc, если он недоступен

**Native result:** `void *`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\callocfunc_em(nmemb := input_nmemb; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpalloc.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L54) · [mpdecimal.h.in:778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L778)


<a id="method-capi_0f5a5ffbe62022d2"></a>
## `mpd_canonical`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_canonical ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\canonical(result := input_result; a := input_a; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L583)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1f59d9a8652c9d20"></a>
## `mpd_ceil`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_ceil ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\ceil(result := input_result; a := input_a; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L647)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fc7cb7e461644a1c"></a>
## `mpd_check_nan`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
int mpd_check_nan ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\check_nan(result := input_result; a := input_a; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L556)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_238596d59f321874"></a>
## `mpd_check_nans`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
int mpd_check_nans ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\check_nans(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L557)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_210e99190114787b"></a>
## `mpd_class`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |

```c
const char * mpd_class ( const mpd_t * a , const mpd_context_t * ctx )
```

class операнда. Возвращает pointer на имя константы.

**Native result:** `const char *`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\class(a := input_a; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:2768](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2768) · [mpdecimal.h.in:436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L436)


<a id="method-capi_3ab4989bee4c367e"></a>
## `mpd_clear_flags`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |

```c
void mpd_clear_flags ( mpd_t * result )
```

Очистить flag, сохранив атрибуты memory.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\clear_flags(result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:723](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L723) · [mpdecimal.h.in:749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L749)


<a id="method-capi_f8f815a30849e2a4"></a>
## `mpd_cmp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
int mpd_cmp ( const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\cmp(a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L598)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8889ab3be814e46d"></a>
## `mpd_cmp_total`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |

```c
int mpd_cmp_total ( const mpd_t * a , const mpd_t * b )
```

Сравните операнды, используя общий порядок.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\cmp_total(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:2379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2379) · [mpdecimal.h.in:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L463)


<a id="method-capi_cf962dd08bc51b90"></a>
## `mpd_cmp_total_mag`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |

```c
int mpd_cmp_total_mag ( const mpd_t * a , const mpd_t * b )
```

Сравните величину операндов, используя общий порядок.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\cmp_total_mag(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:2442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2442) · [mpdecimal.h.in:464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L464)


<a id="method-capi_513390e4d0eabf7c"></a>
## `mpd_compare`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
int mpd_compare ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\compare(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L599)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_940d8725ef7370e8"></a>
## `mpd_compare_signal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
int mpd_compare_signal ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\compare_signal(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L600)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_14e96d582e165003"></a>
## `mpd_compare_total`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |

```c
int mpd_compare_total ( mpd_t * result , const mpd_t * a , const mpd_t * b )
```

Сравните a и b в общем порядке, преобразуйте обычный integer результат в десятичный и сохраните его в 'result'. Для удобства возвращается integer результат сравнения.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\compare_total(result := input_result; a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:2427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2427) · [mpdecimal.h.in:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L465)


<a id="method-capi_e6a9e9adeb873489"></a>
## `mpd_compare_total_mag`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |

```c
int mpd_compare_total_mag ( mpd_t * result , const mpd_t * a , const mpd_t * b )
```

Сравните величину a и b в общем порядке, преобразуйте обычный integer результат в десятичный и сохраните его в 'result'. Для удобства возвращается integer результат сравнения.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\compare_total_mag(result := input_result; a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:2457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2457) · [mpdecimal.h.in:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L466)


<a id="method-capi_b98bc7f7cfa2925c"></a>
## `mpd_copy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_copy ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\copy(result := input_result; a := input_a; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L582)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c9321b91f625da4d"></a>
## `mpd_copy_abs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_copy_abs ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\copy_abs(result := input_result; a := input_a; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L584)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3e9e565af4d31c34"></a>
## `mpd_copy_flags`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |

```c
void mpd_copy_flags ( mpd_t * result , const mpd_t * a )
```

Копировать flag, сохраняя атрибуты результата в memory.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\copy_flags(result := input_result; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L738) · [mpdecimal.h.in:751](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L751)


<a id="method-capi_547d9548bddad85a"></a>
## `mpd_copy_negate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_copy_negate ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\copy_negate(result := input_result; a := input_a; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L585)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_143cf3cda58797c6"></a>
## `mpd_copy_sign`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_copy_sign ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\copy_sign(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L586)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_65243e90af971d6b"></a>
## `mpd_defaultcontext`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_defaultcontext ( mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\defaultcontext(ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L272)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_61aef8140fda7f80"></a>
## `mpd_del`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `mpd_t *` | Параметр исходного C-объявления. |

```c
void mpd_del ( mpd_t * dec )
```

Бесплатная десятичная дробь

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\del(dec := input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L461) · [mpdecimal.h.in:788](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L788)


<a id="method-capi_89dbb5502f148d02"></a>
## `mpd_dflt_traphandler`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_dflt_traphandler ( mpd_context_t * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\dflt_traphandler(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L266)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d2ebf9001f6855f8"></a>
## `mpd_digits_to_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `digits` | `mpd_ssize_t` | Параметр исходного C-объявления. |

```c
mpd_ssize_t mpd_digits_to_size ( mpd_ssize_t digits )
```

размер коэффициента, необходимый для хранения 'digits'

Размер коэффициента, необходимый для хранения 'digits'

**Native result:** `mpd_ssize_t`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\digits_to_size(digits := input_digits)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L245) · [mpdecimal.h.in:687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L687) · [mpdecimal.h.in:688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L688)


<a id="method-capi_60e1bbab199aaa2e"></a>
## `mpd_div`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `q` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_div ( mpd_t * q , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\div(q := input_q; a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L611)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4087326395df3b88"></a>
## `mpd_div_i32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `int32_t` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_div_i32 ( mpd_t * result , const mpd_t * a , int32_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\div_i32(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L613)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_450753ba58feee93"></a>
## `mpd_div_i64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `int64_t` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_div_i64 ( mpd_t * result , const mpd_t * a , int64_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\div_i64(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L655)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_34bd045475ff1594"></a>
## `mpd_div_ssize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `mpd_ssize_t` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_div_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\div_ssize(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L612)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b7f6baae61fd6c0d"></a>
## `mpd_div_u32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `uint32_t` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_div_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\div_u32(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L615)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b42ee3d1a7292eef"></a>
## `mpd_div_u64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `uint64_t` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_div_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\div_u64(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L656)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1ef91d7a09b0ec73"></a>
## `mpd_div_uint`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `mpd_uint_t` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_div_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\div_uint(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L614)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bb54c979b38dde56"></a>
## `mpd_divint`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `q` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_divint ( mpd_t * q , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\divint(q := input_q; a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L617)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d7be5b6faaabec8e"></a>
## `mpd_divmod`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `q` | `mpd_t *` | Параметр исходного C-объявления. |
| `r` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_divmod ( mpd_t * q , mpd_t * r , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\divmod(q := input_q; r := input_r; a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L616)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4d622cdac52ff6a9"></a>
## `mpd_etiny`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |

```c
mpd_ssize_t mpd_etiny ( const mpd_context_t * ctx )
```

Этини

**Native result:** `mpd_ssize_t`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\etiny(ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L206) · [mpdecimal.h.in:679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L679)


<a id="method-capi_9af891476ec58b63"></a>
## `mpd_etop`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |

```c
mpd_ssize_t mpd_etop ( const mpd_context_t * ctx )
```

Etop: используется для складывания с зажимом IEEE.

**Native result:** `mpd_ssize_t`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\etop(ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L213) · [mpdecimal.h.in:680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L680)


<a id="method-capi_911d210cfafc27e6"></a>
## `mpd_exp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_exp ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\exp(result := input_result; a := input_a; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L618)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fae44d789ee3a2fa"></a>
## `mpd_exp_digits`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `exp` | `mpd_ssize_t` | Параметр исходного C-объявления. |

```c
int mpd_exp_digits ( mpd_ssize_t exp )
```

количество цифр в показателе степени, неопределенное для MPD_SSIZE_MIN

Количество цифр в показателе степени. Не определено для MPD_SSIZE_MIN.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\exp_digits(exp := input_exp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L255) · [mpdecimal.h.in:689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L689) · [mpdecimal.h.in:690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L690)


<a id="method-capi_13ce664c69c3655c"></a>
## `mpd_export_u16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rdata` | `uint16_t * *` | Параметр исходного C-объявления. |
| `rlen` | `size_t` | Параметр исходного C-объявления. |
| `base` | `uint32_t` | Параметр исходного C-объявления. |
| `src` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
size_t mpd_export_u16 ( uint16_t * * rdata , size_t rlen , uint32_t base , const mpd_t * src , mpd_context_t * ctx )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\export_u16(rdata := input_rdata; rlen := input_rlen; base := input_base; src := input_src; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L553)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6a144a1d01f65d62"></a>
## `mpd_export_u32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rdata` | `uint32_t * *` | Параметр исходного C-объявления. |
| `rlen` | `size_t` | Параметр исходного C-объявления. |
| `base` | `uint32_t` | Параметр исходного C-объявления. |
| `src` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
size_t mpd_export_u32 ( uint32_t * * rdata , size_t rlen , uint32_t base , const mpd_t * src , mpd_context_t * ctx )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\export_u32(rdata := input_rdata; rlen := input_rlen; base := input_base; src := input_src; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L554)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_661fc13c131a8684"></a>
## `mpd_finalize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_finalize ( mpd_t * result , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\finalize(result := input_result; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L555)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ed38237e0b8e590b"></a>
## `mpd_floor`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_floor ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\floor(result := input_result; a := input_a; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L646)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_01bc734b808fcb23"></a>
## `mpd_fma`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `c` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_fma ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_t * c , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\fma(result := input_result; a := input_a; b := input_b; c := input_c; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L619)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7b783662234827b7"></a>
## `mpd_format`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `const mpd_t *` | Параметр исходного C-объявления. |
| `fmt` | `const char *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
char * mpd_format ( const mpd_t * dec , const char * fmt , mpd_context_t * ctx )
```

Сигнальные оболочки для тихих function в mpdecimal.c.

**Native result:** `char *`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\format(dec := input_dec; fmt := input_fmt; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpsignal.c:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L34) · [mpdecimal.h.in:550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L550)


<a id="method-capi_d38f4f547251826e"></a>
## `mpd_fprint`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `FILE *` | Параметр исходного C-объявления. |
| `dec` | `const mpd_t *` | Параметр исходного C-объявления. |

```c
void mpd_fprint ( FILE * file , const mpd_t * dec )
```

вывод в файл

Следующие две function в основном предназначены для отладки.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\fprint(file := input_file; dec := input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [io.c:1581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/io.c#L1581) · [mpdecimal.h.in:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L385) · [mpdecimal.h.in:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L386)


<a id="method-capi_1bbb20a34c40ade4"></a>
## `mpd_from_uint128_triple`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `triple` | `const mpd_uint128_triple_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
int mpd_from_uint128_triple ( mpd_t * result , const mpd_uint128_triple_t * triple , uint32_t * status )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\from_uint128_triple(result := input_result; triple := input_triple; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L345)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_435e1aecebe478d0"></a>
## `mpd_get_i32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
int32_t mpd_get_i32 ( const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `int32_t`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\get_i32(a := input_a; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L575)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0afad6e2901594f6"></a>
## `mpd_get_i64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
int64_t mpd_get_i64 ( const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `int64_t`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\get_i64(a := input_a; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L578)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5242fb07e1bc2329"></a>
## `mpd_get_ssize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
mpd_ssize_t mpd_get_ssize ( const mpd_t * a , mpd_context_t * ctx )
```

преобразовать mpd в integer со знаком

**Native result:** `mpd_ssize_t`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\get_ssize(a := input_a; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpsignal.c:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L241) · [mpdecimal.h.in:572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L572)


<a id="method-capi_5b6b75c11601fb0b"></a>
## `mpd_get_u32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
uint32_t mpd_get_u32 ( const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\get_u32(a := input_a; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L576)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_712d27a88a56aeaa"></a>
## `mpd_get_u64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
uint64_t mpd_get_u64 ( const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `uint64_t`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\get_u64(a := input_a; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L579)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_70c1fc322c4abf05"></a>
## `mpd_get_uint`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
mpd_uint_t mpd_get_uint ( const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `mpd_uint_t`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\get_uint(a := input_a; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L573)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_13172771ffe6e2ab"></a>
## `mpd_getclamp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |

```c
int mpd_getclamp ( const mpd_context_t * ctx )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\getclamp(ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L282)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_145070c7718f46fe"></a>
## `mpd_getcr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |

```c
int mpd_getcr ( const mpd_context_t * ctx )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\getcr(ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L283)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6fedd5139b965241"></a>
## `mpd_getemax`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |

```c
mpd_ssize_t mpd_getemax ( const mpd_context_t * ctx )
```

**Native result:** `mpd_ssize_t`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\getemax(ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L277)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4a1f18758f1a2cb7"></a>
## `mpd_getemin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |

```c
mpd_ssize_t mpd_getemin ( const mpd_context_t * ctx )
```

**Native result:** `mpd_ssize_t`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\getemin(ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L278)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_08b7c7e3c17d284b"></a>
## `mpd_getprec`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |

```c
mpd_ssize_t mpd_getprec ( const mpd_context_t * ctx )
```

**Native result:** `mpd_ssize_t`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\getprec(ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L276)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7c729c39c08813ba"></a>
## `mpd_getround`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |

```c
int mpd_getround ( const mpd_context_t * ctx )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\getround(ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L279)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ff82cbb5d5755068"></a>
## `mpd_getstatus`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |

```c
uint32_t mpd_getstatus ( const mpd_context_t * ctx )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\getstatus(ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L281)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_529227235a96e38d"></a>
## `mpd_gettraps`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |

```c
uint32_t mpd_gettraps ( const mpd_context_t * ctx )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\gettraps(ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L280)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c4ca99e5dfe1c8ed"></a>
## `mpd_ieee_context`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |
| `bits` | `int` | Параметр исходного C-объявления. |

```c
int mpd_ieee_context ( mpd_context_t * ctx , int bits )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\ieee_context(ctx := input_ctx; bits := input_bits)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L274)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_08e799d296751bd7"></a>
## `mpd_import_u16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `srcdata` | `const uint16_t *` | Параметр исходного C-объявления. |
| `srclen` | `size_t` | Параметр исходного C-объявления. |
| `srcsign` | `uint8_t` | Параметр исходного C-объявления. |
| `base` | `uint32_t` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_import_u16 ( mpd_t * result , const uint16_t * srcdata , size_t srclen , uint8_t srcsign , uint32_t base , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\import_u16(result := input_result; srcdata := input_srcdata; srclen := input_srclen; srcsign := input_srcsign; base := input_base; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L551)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_eccd2c01e9a87a8f"></a>
## `mpd_import_u32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `srcdata` | `const uint32_t *` | Параметр исходного C-объявления. |
| `srclen` | `size_t` | Параметр исходного C-объявления. |
| `srcsign` | `uint8_t` | Параметр исходного C-объявления. |
| `base` | `uint32_t` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_import_u32 ( mpd_t * result , const uint32_t * srcdata , size_t srclen , uint8_t srcsign , uint32_t base , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\import_u32(result := input_result; srcdata := input_srcdata; srclen := input_srclen; srcsign := input_srcsign; base := input_base; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:552](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L552)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a6f52e7342ecca20"></a>
## `mpd_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |
| `prec` | `mpd_ssize_t` | Параметр исходного C-объявления. |

```c
void mpd_init ( mpd_context_t * ctx , mpd_ssize_t prec )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\init(ctx := input_ctx; prec := input_prec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L269)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ac06d3393d94ae30"></a>
## `mpd_invert`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_invert ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\invert(result := input_result; a := input_a; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L587)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e22525231df81cfb"></a>
## `mpd_invroot`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_invroot ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\invroot(result := input_result; a := input_a; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L649)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a2f12331cb3937ba"></a>
## `mpd_iscanonical`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `const mpd_t *` | Параметр исходного C-объявления. |

```c
int mpd_iscanonical ( const mpd_t * dec )
```

Канонический

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\iscanonical(dec := input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L263) · [mpdecimal.h.in:691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L691)


<a id="method-capi_71ec1312554d65d6"></a>
## `mpd_isconst_data`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `const mpd_t *` | Параметр исходного C-объявления. |

```c
int mpd_isconst_data ( const mpd_t * dec )
```

Данные десятичной дроби являются константой

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\isconst_data(dec := input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L438) · [mpdecimal.h.in:725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L725)


<a id="method-capi_5e5c6e384e7409b8"></a>
## `mpd_isdynamic`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `const mpd_t *` | Параметр исходного C-объявления. |

```c
int mpd_isdynamic ( const mpd_t * dec )
```

Динамический десятичный

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\isdynamic(dec := input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L403) · [mpdecimal.h.in:720](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L720)


<a id="method-capi_d73a84583b8f4765"></a>
## `mpd_isdynamic_data`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `const mpd_t *` | Параметр исходного C-объявления. |

```c
int mpd_isdynamic_data ( const mpd_t * dec )
```

Данные десятичной дроби являются динамическими

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\isdynamic_data(dec := input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L417) · [mpdecimal.h.in:722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L722)


<a id="method-capi_f5dd710f31057ab6"></a>
## `mpd_iseven`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `const mpd_t *` | Параметр исходного C-объявления. |

```c
int mpd_iseven ( const mpd_t * dec )
```

даже десятичное, определено только для целых чисел

Четное: Не определено для нецелых чисел!

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\iseven(dec := input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:1040](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1040) · [mpdecimal.h.in:713](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L713) · [mpdecimal.h.in:714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L714)


<a id="method-capi_6a6b415d6a11242a"></a>
## `mpd_isfinite`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `const mpd_t *` | Параметр исходного C-объявления. |

```c
int mpd_isfinite ( const mpd_t * dec )
```

Конечный

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\isfinite(dec := input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L271) · [mpdecimal.h.in:692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L692)


<a id="method-capi_c7b483e2e0620cda"></a>
## `mpd_isinfinite`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `const mpd_t *` | Параметр исходного C-объявления. |

```c
int mpd_isinfinite ( const mpd_t * dec )
```

бесконечный

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\isinfinite(dec := input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L278) · [mpdecimal.h.in:693](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L693)


<a id="method-capi_fd44a07c1065ed64"></a>
## `mpd_isinteger`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `const mpd_t *` | Параметр исходного C-объявления. |

```c
int mpd_isinteger ( const mpd_t * dec )
```

integer

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\isinteger(dec := input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L961) · [mpdecimal.h.in:694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L694)


<a id="method-capi_f9b9bcda6a9ed3b3"></a>
## `mpd_isnan`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `const mpd_t *` | Параметр исходного C-объявления. |

```c
int mpd_isnan ( const mpd_t * dec )
```

NaN

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\isnan(dec := input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L285) · [mpdecimal.h.in:695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L695)


<a id="method-capi_592e38f9dfe2d49d"></a>
## `mpd_isnegative`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `const mpd_t *` | Параметр исходного C-объявления. |

```c
int mpd_isnegative ( const mpd_t * dec )
```

Отрицательный

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\isnegative(dec := input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L292) · [mpdecimal.h.in:696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L696)


<a id="method-capi_0475f1eeda7df703"></a>
## `mpd_isnormal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |

```c
int mpd_isnormal ( const mpd_t * dec , const mpd_context_t * ctx )
```

Нормальный

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\isnormal(dec := input_dec; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L348) · [mpdecimal.h.in:705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L705)


<a id="method-capi_e615780f3b646b67"></a>
## `mpd_isodd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `const mpd_t *` | Параметр исходного C-объявления. |

```c
int mpd_isodd ( const mpd_t * dec )
```

нечетное десятичное число, определено только для целых чисел

Нечетное десятичное число: не определено для нецелых чисел!

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\isodd(dec := input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:1025](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1025) · [mpdecimal.h.in:711](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L711) · [mpdecimal.h.in:712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L712)


<a id="method-capi_68c290204d363445"></a>
## `mpd_isoddcoeff`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `const mpd_t *` | Параметр исходного C-объявления. |

```c
int mpd_isoddcoeff ( const mpd_t * dec )
```

нечетный коэффициент

Нечетный коэффициент

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\isoddcoeff(dec := input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L375) · [mpdecimal.h.in:709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L709) · [mpdecimal.h.in:710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L710)


<a id="method-capi_c03cff54fa9a8e02"></a>
## `mpd_isoddword`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `word` | `mpd_uint_t` | Параметр исходного C-объявления. |

```c
int mpd_isoddword ( mpd_uint_t word )
```

странное слово

Странное слово

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\isoddword(word := input_word)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L368) · [mpdecimal.h.in:707](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L707) · [mpdecimal.h.in:708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L708)


<a id="method-capi_e041158fb91b2036"></a>
## `mpd_ispositive`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `const mpd_t *` | Параметр исходного C-объявления. |

```c
int mpd_ispositive ( const mpd_t * dec )
```

Позитивный

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\ispositive(dec := input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L299) · [mpdecimal.h.in:697](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L697)


<a id="method-capi_8f6cb5d4c8418cfc"></a>
## `mpd_isqnan`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `const mpd_t *` | Параметр исходного C-объявления. |

```c
int mpd_isqnan ( const mpd_t * dec )
```

qNaN

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\isqnan(dec := input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L306) · [mpdecimal.h.in:698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L698)


<a id="method-capi_1a75c510f43ce698"></a>
## `mpd_isshared_data`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `const mpd_t *` | Параметр исходного C-объявления. |

```c
int mpd_isshared_data ( const mpd_t * dec )
```

Данные десятичной дроби являются общими

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\isshared_data(dec := input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L431) · [mpdecimal.h.in:724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L724)


<a id="method-capi_358fd1cd648c302d"></a>
## `mpd_issigned`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `const mpd_t *` | Параметр исходного C-объявления. |

```c
int mpd_issigned ( const mpd_t * dec )
```

Подписано

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\issigned(dec := input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L313) · [mpdecimal.h.in:699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L699)


<a id="method-capi_20e50fd967f98896"></a>
## `mpd_issnan`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `const mpd_t *` | Параметр исходного C-объявления. |

```c
int mpd_issnan ( const mpd_t * dec )
```

sNaN

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\issnan(dec := input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L320) · [mpdecimal.h.in:700](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L700)


<a id="method-capi_5061a32c3bfa2262"></a>
## `mpd_isspecial`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `const mpd_t *` | Параметр исходного C-объявления. |

```c
int mpd_isspecial ( const mpd_t * dec )
```

Специальный

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\isspecial(dec := input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L327) · [mpdecimal.h.in:701](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L701)


<a id="method-capi_bcc6e5530a67a0fb"></a>
## `mpd_isstatic`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `const mpd_t *` | Параметр исходного C-объявления. |

```c
int mpd_isstatic ( const mpd_t * dec )
```

Статическая десятичная дробь

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\isstatic(dec := input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L410) · [mpdecimal.h.in:721](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L721)


<a id="method-capi_262d570a2a8963ff"></a>
## `mpd_isstatic_data`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `const mpd_t *` | Параметр исходного C-объявления. |

```c
int mpd_isstatic_data ( const mpd_t * dec )
```

Данные десятичной дроби являются статическими

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\isstatic_data(dec := input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L424) · [mpdecimal.h.in:723](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L723)


<a id="method-capi_e046a8b57bffed16"></a>
## `mpd_issubnormal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |

```c
int mpd_issubnormal ( const mpd_t * dec , const mpd_context_t * ctx )
```

Субнормальный

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\issubnormal(dec := input_dec; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L358) · [mpdecimal.h.in:706](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L706)


<a id="method-capi_e851652c9faba5b2"></a>
## `mpd_iszero`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `const mpd_t *` | Параметр исходного C-объявления. |

```c
int mpd_iszero ( const mpd_t * dec )
```

Ноль

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\iszero(dec := input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L334) · [mpdecimal.h.in:702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L702)


<a id="method-capi_a8f774903c308497"></a>
## `mpd_iszerocoeff`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `const mpd_t *` | Параметр исходного C-объявления. |

```c
int mpd_iszerocoeff ( const mpd_t * dec )
```

не определено для специальных номеров

Проверка на ноль, если специальные предложения уже исключены

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\iszerocoeff(dec := input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L341) · [mpdecimal.h.in:703](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L703) · [mpdecimal.h.in:704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L704)


<a id="method-capi_9852f93ef4ffacc6"></a>
## `mpd_ln`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_ln ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\ln(result := input_result; a := input_a; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L620)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0592de724d7cafab"></a>
## `mpd_log10`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_log10 ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\log10(result := input_result; a := input_a; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L621)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6056ebc35b53b4b3"></a>
## `mpd_logb`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_logb ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\logb(result := input_result; a := input_a; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L588)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_acb9bf6efca24a86"></a>
## `mpd_lsd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `word` | `mpd_uint_t` | Параметр исходного C-объявления. |

```c
mpd_uint_t mpd_lsd ( mpd_uint_t word )
```

младшая значащая цифра слова

Младшая значащая цифра слова

**Native result:** `mpd_uint_t`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\lsd(word := input_word)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L238) · [mpdecimal.h.in:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L685) · [mpdecimal.h.in:686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L686)


<a id="method-capi_e760e0d7a553359f"></a>
## `mpd_lsnprint_flags`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `char *` | Параметр исходного C-объявления. |
| `nmemb` | `int` | Параметр исходного C-объявления. |
| `flags` | `uint32_t` | Параметр исходного C-объявления. |
| `flag_string` | `const char * [ ]` | Параметр исходного C-объявления. |

```c
int mpd_lsnprint_flags ( char * dest , int nmemb , uint32_t flags , const char * flag_string [ ] )
```

условия печати в buffer в виде списка

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\lsnprint_flags(dest := input_dest; nmemb := input_nmemb; flags := input_flags; flag_string := input_flag_string)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [io.c:1501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/io.c#L1501) · [mpdecimal.h.in:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L382)


<a id="method-capi_36313788b7d65c73"></a>
## `mpd_lsnprint_signals`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `char *` | Параметр исходного C-объявления. |
| `nmemb` | `int` | Параметр исходного C-объявления. |
| `flags` | `uint32_t` | Параметр исходного C-объявления. |
| `signal_string` | `const char * [ ]` | Параметр исходного C-объявления. |

```c
int mpd_lsnprint_signals ( char * dest , int nmemb , uint32_t flags , const char * signal_string [ ] )
```

вывести сигналы в buffer в виде списка

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\lsnprint_signals(dest := input_dest; nmemb := input_nmemb; flags := input_flags; signal_string := input_signal_string)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [io.c:1537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/io.c#L1537) · [mpdecimal.h.in:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L383)


<a id="method-capi_93d79bb5ae1d6dfb"></a>
## `mpd_max`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_max ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\max(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L622)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a91ab4677f5752cc"></a>
## `mpd_max_mag`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_max_mag ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\max_mag(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L623)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1befae0ab82d0953"></a>
## `mpd_maxcoeff`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_maxcoeff ( mpd_t * result , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\maxcoeff(result := input_result; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L559)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2e1278f284eda99b"></a>
## `mpd_maxcontext`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_maxcontext ( mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\maxcontext(ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L271)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_02d329312e25acd8"></a>
## `mpd_min`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_min ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\min(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:624](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L624)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f4a3d6c350632d60"></a>
## `mpd_min_mag`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_min_mag ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\min_mag(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:625](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L625)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_992d33353bcc8903"></a>
## `mpd_minalloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |

```c
void mpd_minalloc ( mpd_t * result )
```

Уменьшите размер memory для коэффициента до MPD_MINALLOC. Теоретически, realloc может дать сбой даже при уменьшении размера memory. Но в этом случае старая область memory всегда достаточно велика, поэтому проверка MPD_Malloc_error не является обязательной.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\minalloc(result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L565) · [mpdecimal.h.in:793](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L793)


<a id="method-capi_ee73ef4823f9361a"></a>
## `mpd_minus`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_minus ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\minus(result := input_result; a := input_a; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L626)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_751febe7d1019078"></a>
## `mpd_msd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `word` | `mpd_uint_t` | Параметр исходного C-объявления. |

```c
mpd_uint_t mpd_msd ( mpd_uint_t word )
```

самая значащая цифра слова

Самая значащая цифра слова

**Native result:** `mpd_uint_t`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\msd(word := input_word)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L228) · [mpdecimal.h.in:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L683) · [mpdecimal.h.in:684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L684)


<a id="method-capi_e04b279200f89c9e"></a>
## `mpd_msword`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `const mpd_t *` | Параметр исходного C-объявления. |

```c
mpd_uint_t mpd_msword ( const mpd_t * dec )
```

Самое значимое слово

**Native result:** `mpd_uint_t`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\msword(dec := input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L220) · [mpdecimal.h.in:681](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L681)


<a id="method-capi_658171793694bd94"></a>
## `mpd_mul`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_mul ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\mul(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L627)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7d4fbb46411386b2"></a>
## `mpd_mul_i32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `int32_t` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_mul_i32 ( mpd_t * result , const mpd_t * a , int32_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\mul_i32(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L629)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6dfc76af2e264aa9"></a>
## `mpd_mul_i64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `int64_t` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_mul_i64 ( mpd_t * result , const mpd_t * a , int64_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\mul_i64(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L657)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7163c5353185566f"></a>
## `mpd_mul_ssize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `mpd_ssize_t` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_mul_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\mul_ssize(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L628)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1b7c6b1492f30dbf"></a>
## `mpd_mul_u32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `uint32_t` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_mul_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\mul_u32(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L631)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_93dce99ed77f0eba"></a>
## `mpd_mul_u64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `uint64_t` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_mul_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\mul_u64(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L658)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8fddc64a4c26fa30"></a>
## `mpd_mul_uint`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `mpd_uint_t` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_mul_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\mul_uint(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L630)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a5ecc508be7676bd"></a>
## `mpd_new`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
mpd_t * mpd_new ( mpd_context_t * ctx )
```

Выделите новую десятичную дробь. Вызывающий абонент может проверить NULL или MPD_Malloc_error. Вызывается при ошибке.

**Native result:** `mpd_t *`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\new(ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpalloc.c:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L186) · [mpdecimal.h.in:786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L786)


<a id="method-capi_6ac4f06f9d02a7f7"></a>
## `mpd_next_minus`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_next_minus ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\next_minus(result := input_result; a := input_a; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L632)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0d6b603ec2cf368e"></a>
## `mpd_next_plus`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_next_plus ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\next_plus(result := input_result; a := input_a; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L633)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d674b8be1dd7f132"></a>
## `mpd_next_toward`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_next_toward ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\next_toward(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L634)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1bc23dd33b6e319e"></a>
## `mpd_or`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_or ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\or(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L589)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a808ad21e2c84351"></a>
## `mpd_parse_fmt_str`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `spec` | `mpd_spec_t *` | Параметр исходного C-объявления. |
| `fmt` | `const char *` | Параметр исходного C-объявления. |
| `caps` | `int` | Параметр исходного C-объявления. |

```c
int mpd_parse_fmt_str ( mpd_spec_t * spec , const char * fmt , int caps )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\parse_fmt_str(spec := input_spec; fmt := input_fmt; caps := input_caps)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L373)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3cf0f91b99ff1b71"></a>
## `mpd_plus`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_plus ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\plus(result := input_result; a := input_a; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L635)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0ef0772c3b4bcb54"></a>
## `mpd_pow`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `base` | `const mpd_t *` | Параметр исходного C-объявления. |
| `exp` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_pow ( mpd_t * result , const mpd_t * base , const mpd_t * exp , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\pow(result := input_result; base := input_base; exp := input_exp; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L636)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cec3100ecd97d96f"></a>
## `mpd_powmod`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `base` | `const mpd_t *` | Параметр исходного C-объявления. |
| `exp` | `const mpd_t *` | Параметр исходного C-объявления. |
| `mod` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_powmod ( mpd_t * result , const mpd_t * base , const mpd_t * exp , const mpd_t * mod , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\powmod(result := input_result; base := input_base; exp := input_exp; mod := input_mod; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L637)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8aadd68b829eada2"></a>
## `mpd_print`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `const mpd_t *` | Параметр исходного C-объявления. |

```c
void mpd_print ( const mpd_t * dec )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\print(dec := input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L387)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b99290af41e6056e"></a>
## `mpd_qabs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qabs ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

Абсолютное значение А. Если a отрицательно, результат такой же, как и результат операции минус. В противном случае результат является результатом операции плюс.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qabs(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:3285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3285) · [mpdecimal.h.in:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L474)


<a id="method-capi_71229a12ce10b866"></a>
## `mpd_qabs_uint`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `const mpd_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
mpd_uint_t mpd_qabs_uint ( const mpd_t * dec , uint32_t * status )
```

То же, что и выше, но получает абсолютное значение, т. е. знак игнорируется.

**Native result:** `mpd_uint_t`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qabs_uint(dec := input_dec; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:1403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1403) · [mpdecimal.h.in:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L422)


<a id="method-capi_b79dfc9443157755"></a>
## `mpd_qadd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qadd ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Добавьте а и б.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qadd(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:3491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3491) · [mpdecimal.h.in:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L488)


<a id="method-capi_606e3e1110cf4caa"></a>
## `mpd_qadd_i32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `int32_t` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qadd_i32 ( mpd_t * result , const mpd_t * a , int32_t b , const mpd_context_t * ctx , uint32_t * status )
```

Добавьте десятичную дробь и int32_t.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qadd_i32(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:3609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3609) · [mpdecimal.h.in:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L490)


<a id="method-capi_883b11bcdea005c4"></a>
## `mpd_qadd_i64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `int64_t` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qadd_i64 ( mpd_t * result , const mpd_t * a , int64_t b , const mpd_context_t * ctx , uint32_t * status )
```

Добавьте десятичную дробь и int64_t.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qadd_i64(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:3626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3626) · [mpdecimal.h.in:522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L522)


<a id="method-capi_e0f96347066959b0"></a>
## `mpd_qadd_ssize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `mpd_ssize_t` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qadd_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , const mpd_context_t * ctx , uint32_t * status )
```

Добавьте десятичную дробь и mpd_ssize_t.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qadd_ssize(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:3553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3553) · [mpdecimal.h.in:489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L489)


<a id="method-capi_ddd8e28f7c76f34b"></a>
## `mpd_qadd_u32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `uint32_t` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qadd_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , const mpd_context_t * ctx , uint32_t * status )
```

Добавьте десятичную дробь и uint32_t.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qadd_u32(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:3617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3617) · [mpdecimal.h.in:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L492)


<a id="method-capi_3ca6baf373ac8d93"></a>
## `mpd_qadd_u64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `uint64_t` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qadd_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , const mpd_context_t * ctx , uint32_t * status )
```

Добавьте десятичную дробь и uint64_t.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qadd_u64(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:3634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3634) · [mpdecimal.h.in:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L523)


<a id="method-capi_b0dfb4fa5a0cb834"></a>
## `mpd_qadd_uint`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `mpd_uint_t` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qadd_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , const mpd_context_t * ctx , uint32_t * status )
```

Добавьте десятичную дробь и mpd_uint_t.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qadd_uint(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:3567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3567) · [mpdecimal.h.in:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L491)


<a id="method-capi_4f79ca6e450aac40"></a>
## `mpd_qand`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qand ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Логическое И

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qand(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:2677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2677) · [mpdecimal.h.in:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L445)


<a id="method-capi_e5c59dd6791dd0ee"></a>
## `mpd_qceil`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qceil ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qceil(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L472)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_670008978d38ee2a"></a>
## `mpd_qcheck_nan`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `nanresult` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
int mpd_qcheck_nan ( mpd_t * nanresult , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

тихие function

Проверьте, является ли операнд NaN, скопируйте его в результат и верните 1, если это так. Копирование может завершиться неудачей, поскольку NaN могут иметь payload, которая не помещается в MPD_MINALLOC.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qcheck_nan(nanresult := input_nanresult; a := input_a; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:1616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1616) · [mpdecimal.h.in:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L431) · [mpdecimal.h.in:432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L432)


<a id="method-capi_bcc60070c8ec89c0"></a>
## `mpd_qcheck_nans`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `nanresult` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
int mpd_qcheck_nans ( mpd_t * nanresult , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Проверьте, является ли какой-либо операнд NaN, скопируйте его в результат и верните 1, если это так. Копирование может завершиться неудачей, поскольку NaN могут иметь payload, которая не помещается в MPD_MINALLOC.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qcheck_nans(nanresult := input_nanresult; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:1635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1635) · [mpdecimal.h.in:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L433)


<a id="method-capi_020356dd5cf38d5f"></a>
## `mpd_qcmp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
int mpd_qcmp ( const mpd_t * a , const mpd_t * b , uint32_t * status )
```

Сравните два значения и верните integer результат.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qcmp(a := input_a; b := input_b; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:2324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2324) · [mpdecimal.h.in:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L460)


<a id="method-capi_7f9ce503b5d41254"></a>
## `mpd_qcompare`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
int mpd_qcompare ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Сравните a и b, преобразуйте обычный integer результат в десятичный и сохраните его в 'result'. Для удобства возвращается integer результат сравнения. Сравнения с участием NaN возвращают NaN/INT_MAX.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qcompare(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:2338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2338) · [mpdecimal.h.in:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L461)


<a id="method-capi_efb7fa4825a621ec"></a>
## `mpd_qcompare_signal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
int mpd_qcompare_signal ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

То же, что mpd_compare(), но сигнал для всех NaN, т. е. также для тихих NaN.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qcompare_signal(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:2360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2360) · [mpdecimal.h.in:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L462)


<a id="method-capi_9b320d3db0ab648d"></a>
## `mpd_qcopy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
int mpd_qcopy ( mpd_t * result , const mpd_t * a , uint32_t * status )
```

Скопируйте десятичную дробь. В случае ошибки статус устанавливается на MPD_Malloc_error.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qcopy(result := input_result; a := input_a; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:1997](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1997) · [mpdecimal.h.in:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L438)


<a id="method-capi_c5a62eca2e305b12"></a>
## `mpd_qcopy_abs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
int mpd_qcopy_abs ( mpd_t * result , const mpd_t * a , uint32_t * status )
```

Скопируйте десятичную дробь и установите положительный знак. В случае ошибки статус устанавливается на MPD_Malloc_error.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qcopy_abs(result := input_result; a := input_a; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:2075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2075) · [mpdecimal.h.in:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L441)


<a id="method-capi_8659fee3d7ef72f3"></a>
## `mpd_qcopy_cxx`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |

```c
int mpd_qcopy_cxx ( mpd_t * result , const mpd_t * a )
```

То же, что mpd_qcopy, но в случае ошибки не присваивайте результату значение NaN.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qcopy_cxx(result := input_result; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:2018](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2018) · [mpdecimal.h.in:439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L439)


<a id="method-capi_75203af1e97af0bd"></a>
## `mpd_qcopy_negate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
int mpd_qcopy_negate ( mpd_t * result , const mpd_t * a , uint32_t * status )
```

Скопируйте десятичную дробь и отмените знак. В случае ошибки статус устанавливается на MPD_Malloc_error.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qcopy_negate(result := input_result; a := input_a; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:2089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2089) · [mpdecimal.h.in:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L442)


<a id="method-capi_149f4d77a49a1627"></a>
## `mpd_qcopy_sign`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
int mpd_qcopy_sign ( mpd_t * result , const mpd_t * a , const mpd_t * b , uint32_t * status )
```

Скопируйте десятичную дробь, установив знак первого операнда на знак второго операнда. В случае ошибки статус устанавливается на MPD_Malloc_error.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qcopy_sign(result := input_result; a := input_a; b := input_b; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:2103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2103) · [mpdecimal.h.in:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L443)


<a id="method-capi_675e1a28f6926ab4"></a>
## `mpd_qdiv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `q` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qdiv ( mpd_t * q , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Разделить а на б.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qdiv(q := input_q; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:3875](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3875) · [mpdecimal.h.in:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L504)


<a id="method-capi_ff9f4e346eb8a039"></a>
## `mpd_qdiv_i32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `int32_t` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qdiv_i32 ( mpd_t * result , const mpd_t * a , int32_t b , const mpd_context_t * ctx , uint32_t * status )
```

Разделите десятичную дробь на int32_t.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qdiv_i32(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:4217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4217) · [mpdecimal.h.in:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L506)


<a id="method-capi_ca1392721b2366b2"></a>
## `mpd_qdiv_i64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `int64_t` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qdiv_i64 ( mpd_t * result , const mpd_t * a , int64_t b , const mpd_context_t * ctx , uint32_t * status )
```

Разделите десятичную дробь на int64_t.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qdiv_i64(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:4234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4234) · [mpdecimal.h.in:528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L528)


<a id="method-capi_016297d8bbf3779c"></a>
## `mpd_qdiv_ssize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `mpd_ssize_t` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qdiv_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , const mpd_context_t * ctx , uint32_t * status )
```

Разделите десятичную дробь на mpd_ssize_t.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qdiv_ssize(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:4189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4189) · [mpdecimal.h.in:505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L505)


<a id="method-capi_db968b725c18c373"></a>
## `mpd_qdiv_u32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `uint32_t` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qdiv_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , const mpd_context_t * ctx , uint32_t * status )
```

Разделите десятичную дробь на uint32_t.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qdiv_u32(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:4225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4225) · [mpdecimal.h.in:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L508)


<a id="method-capi_efb3d7b071d5a085"></a>
## `mpd_qdiv_u64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `uint64_t` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qdiv_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , const mpd_context_t * ctx , uint32_t * status )
```

Разделите десятичную дробь на uint64_t.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qdiv_u64(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:4242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4242) · [mpdecimal.h.in:529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L529)


<a id="method-capi_e3cb76cb8e47cd87"></a>
## `mpd_qdiv_uint`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `mpd_uint_t` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qdiv_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , const mpd_context_t * ctx , uint32_t * status )
```

Разделите десятичную дробь на mpd_uint_t.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qdiv_uint(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:4203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4203) · [mpdecimal.h.in:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L507)


<a id="method-capi_6bf299916a8ad17c"></a>
## `mpd_qdivint`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `q` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qdivint ( mpd_t * q , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qdivint(q := input_q; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L509)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_340202c4d1e70c89"></a>
## `mpd_qdivmod`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `q` | `mpd_t *` | Параметр исходного C-объявления. |
| `r` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qdivmod ( mpd_t * q , mpd_t * r , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

integer деление с остатком.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qdivmod(q := input_q; r := input_r; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:4092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4092) · [mpdecimal.h.in:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L512)


<a id="method-capi_aef3fb57ade467d9"></a>
## `mpd_qexp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qexp ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

опыт(а)

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qexp(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:4492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4492) · [mpdecimal.h.in:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L515)


<a id="method-capi_9647db99b3d1b28f"></a>
## `mpd_qexport_u16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rdata` | `uint16_t * *` | Параметр исходного C-объявления. |
| `rlen` | `size_t` | Параметр исходного C-объявления. |
| `base` | `uint32_t` | Параметр исходного C-объявления. |
| `src` | `const mpd_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
size_t mpd_qexport_u16 ( uint16_t * * rdata , size_t rlen , uint32_t base , const mpd_t * src , uint32_t * status )
```

Преобразуйте integer mpd_t в integer множественной точности с основанием <= 2**16. . Наименьшее значащее слово результата — (*rdata)[0].

Если rdata — NULL, пространство выделяется function, а rlen не имеет значения.
В случае ошибки любое выделенное storage освобождается, а rdata возвращается к NULL.

Если rdata не NULL, он должен быть выделен одной из function выделения libmpdec, и rlen должен быть правильным. При необходимости function изменит размер rdata. В случае ошибки вызывающая сторона должна освободить rdata.

**Результат:** В случае успеха — точная длина rdata, в противном случае SIZE_MAX.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qexport_u16(rdata := input_rdata; rlen := input_rlen; base := input_base; src := input_src; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:8506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L8506) · [mpdecimal.h.in:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L540)


<a id="method-capi_0805eaa8914e5267"></a>
## `mpd_qexport_u32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rdata` | `uint32_t * *` | Параметр исходного C-объявления. |
| `rlen` | `size_t` | Параметр исходного C-объявления. |
| `base` | `uint32_t` | Параметр исходного C-объявления. |
| `src` | `const mpd_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
size_t mpd_qexport_u32 ( uint32_t * * rdata , size_t rlen , uint32_t base , const mpd_t * src , uint32_t * status )
```

Преобразуйте integer mpd_t в integer множественной точности с основанием <= UINT32_MAX. Наименее значимое слово результата — (*rdata)[0].

Если rdata — NULL, пространство выделяется function, а rlen не имеет значения.
В случае ошибки любое выделенное storage освобождается, а rdata возвращается к NULL.

Если rdata не NULL, он должен быть выделен одной из function выделения libmpdec, и rlen должен быть правильным. При необходимости function изменит размер rdata. В случае ошибки вызывающая сторона должна освободить rdata.

**Результат:** В случае успеха — точная длина rdata, в противном случае SIZE_MAX.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qexport_u32(rdata := input_rdata; rlen := input_rlen; base := input_base; src := input_src; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:8585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L8585) · [mpdecimal.h.in:542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L542)


<a id="method-capi_b2f41b533db33542"></a>
## `mpd_qfinalize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qfinalize ( mpd_t * result , const mpd_context_t * ctx , uint32_t * status )
```

Завершите все операции.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qfinalize(result := input_result; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:1963](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1963) · [mpdecimal.h.in:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L434)


<a id="method-capi_093dd491fc821701"></a>
## `mpd_qfloor`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qfloor ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qfloor(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L471)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ec520e2df1f1eab2"></a>
## `mpd_qfma`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `c` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qfma ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_t * c , const mpd_context_t * ctx , uint32_t * status )
```

Слитное умножение-сложение: (a * b) + c, с одним окончательным округлением.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qfma(result := input_result; a := input_a; b := input_b; c := input_c; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:4633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4633) · [mpdecimal.h.in:503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L503)


<a id="method-capi_9debdd19922f91b2"></a>
## `mpd_qformat`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `const mpd_t *` | Параметр исходного C-объявления. |
| `fmt` | `const char *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
char * mpd_qformat ( const mpd_t * dec , const char * fmt , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `char *`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qformat(dec := input_dec; fmt := input_fmt; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L375)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_decd3c79bbfa1a25"></a>
## `mpd_qformat_spec`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `const mpd_t *` | Параметр исходного C-объявления. |
| `spec` | `const mpd_spec_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
char * mpd_qformat_spec ( const mpd_t * dec , const mpd_spec_t * spec , const mpd_context_t * ctx , uint32_t * status )
```

Возвращает строковое представление mpd_t, отформатированное в соответствии с 'spec'. Предполагается, что спецификация format действительна. Ошибки memory отображаются как обычно. Эта function работает тихо.

**Native result:** `char *`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qformat_spec(dec := input_dec; spec := input_spec; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [io.c:1250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/io.c#L1250) · [mpdecimal.h.in:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L374)


<a id="method-capi_9e35051f12bc7545"></a>
## `mpd_qget_i32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `const mpd_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
int32_t mpd_qget_i32 ( const mpd_t * dec , uint32_t * status )
```

спокойно получить int32_t из десятичной дроби

**Native result:** `int32_t`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qget_i32(dec := input_dec; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:1555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1555) · [mpdecimal.h.in:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L424)


<a id="method-capi_41254ebc3e87e90a"></a>
## `mpd_qget_i64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `const mpd_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
int64_t mpd_qget_i64 ( const mpd_t * dec , uint32_t * status )
```

спокойно получить int64_t из десятичной дроби

**Native result:** `int64_t`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qget_i64(dec := input_dec; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:1529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1529) · [mpdecimal.h.in:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L427)


<a id="method-capi_17241ea38e45538a"></a>
## `mpd_qget_ssize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `const mpd_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
mpd_ssize_t mpd_qget_ssize ( const mpd_t * dec , uint32_t * status )
```

спокойно получить integer type C из mpd_t

спокойно получить mpd_ssize_t из десятичной дроби

**Native result:** `mpd_ssize_t`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qget_ssize(dec := input_dec; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:1410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1410) · [mpdecimal.h.in:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L419) · [mpdecimal.h.in:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L420)


<a id="method-capi_dc79ed094fd93a9a"></a>
## `mpd_qget_u32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `const mpd_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
uint32_t mpd_qget_u32 ( const mpd_t * dec , uint32_t * status )
```

спокойно получить uint32_t из десятичной дроби

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qget_u32(dec := input_dec; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:1536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1536) · [mpdecimal.h.in:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L425)


<a id="method-capi_e1fc065c9085093b"></a>
## `mpd_qget_u64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `const mpd_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
uint64_t mpd_qget_u64 ( const mpd_t * dec , uint32_t * status )
```

спокойно получить uint64_t из десятичной дроби

**Native result:** `uint64_t`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qget_u64(dec := input_dec; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:1522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1522) · [mpdecimal.h.in:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L428)


<a id="method-capi_d90f35955c7ddbdf"></a>
## `mpd_qget_uint`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `const mpd_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
mpd_uint_t mpd_qget_uint ( const mpd_t * dec , uint32_t * status )
```

Устанавливает Invalid_operation для: - специальных чисел - отрицательных чисел (кроме отрицательного нуля) - нецелых чисел - переполнения

**Native result:** `mpd_uint_t`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qget_uint(dec := input_dec; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:1390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1390) · [mpdecimal.h.in:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L421)


<a id="method-capi_28e1cc46235459ac"></a>
## `mpd_qimport_u16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `srcdata` | `const uint16_t *` | Параметр исходного C-объявления. |
| `srclen` | `size_t` | Параметр исходного C-объявления. |
| `srcsign` | `uint8_t` | Параметр исходного C-объявления. |
| `srcbase` | `uint32_t` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qimport_u16 ( mpd_t * result , const uint16_t * srcdata , size_t srclen , uint8_t srcsign , uint32_t srcbase , const mpd_context_t * ctx , uint32_t * status )
```

Преобразует integer множественной точности с основанием <= UINT16_MAX+1  в mpd_t. Наименее значимое слово источника — srcdata[0].

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qimport_u16(result := input_result; srcdata := input_srcdata; srclen := input_srclen; srcsign := input_srcsign; srcbase := input_srcbase; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:8679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L8679) · [mpdecimal.h.in:534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L534)


<a id="method-capi_2d674b5c4eb091cc"></a>
## `mpd_qimport_u32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `srcdata` | `const uint32_t *` | Параметр исходного C-объявления. |
| `srclen` | `size_t` | Параметр исходного C-объявления. |
| `srcsign` | `uint8_t` | Параметр исходного C-объявления. |
| `srcbase` | `uint32_t` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qimport_u32 ( mpd_t * result , const uint32_t * srcdata , size_t srclen , uint8_t srcsign , uint32_t srcbase , const mpd_context_t * ctx , uint32_t * status )
```

Преобразует integer множественной точности с основанием <= UINT32_MAX в mpd_t. Наименее значимое слово источника — srcdata[0].

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qimport_u32(result := input_result; srcdata := input_srcdata; srclen := input_srclen; srcsign := input_srcsign; srcbase := input_srcbase; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:8733](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L8733) · [mpdecimal.h.in:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L537)


<a id="method-capi_e3ebf7c4fd9cc377"></a>
## `mpd_qinvert`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qinvert ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

Логическое исключающее ИЛИ

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qinvert(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:2800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2800) · [mpdecimal.h.in:446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L446)


<a id="method-capi_9bd682fa5402afbe"></a>
## `mpd_qinvroot`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qinvroot ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qinvroot(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L520)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fabd6609c690af90"></a>
## `mpd_qln`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qln ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

пер(а)

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qln(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:5057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L5057) · [mpdecimal.h.in:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L517)


<a id="method-capi_37a30720fef15926"></a>
## `mpd_qln10`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `prec` | `mpd_ssize_t` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qln10 ( mpd_t * result , mpd_ssize_t prec , uint32_t * status )
```

Установите 'result' в журнал (10). Ошибка Ulp: abs(result - log(10)) < ulp(log(10)) Относительная ошибка: abs(result - log(10)) < 5 * 10**-prec * log(10)

Примечание. Относительная ошибка не выводится из ошибки ulp, а рассчитывается отдельно с использованием того факта, что 23/10 < log(10) < 24/10.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qln10(result := input_result; prec := input_prec; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:4744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L4744) · [mpdecimal.h.in:516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L516)


<a id="method-capi_8a17312f63bd317b"></a>
## `mpd_qlog10`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qlog10 ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

log10(а)

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qlog10(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:5249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L5249) · [mpdecimal.h.in:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L518)


<a id="method-capi_a5f5f85a75b8edd7"></a>
## `mpd_qlogb`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qlogb ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

Экспонента величины старшей цифры операнда.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qlogb(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:2848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2848) · [mpdecimal.h.in:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L447)


<a id="method-capi_9e3d6c3a1bd9eabb"></a>
## `mpd_qmax`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qmax ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Максимум из двух операндов. Внимание: если один операнд является молчаливым NaN, а другой — числовым, возвращается числовой операнд. Возможно, это не то, чего можно ожидать.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qmax(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:5410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L5410) · [mpdecimal.h.in:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L475)


<a id="method-capi_0cb14819fcddb332"></a>
## `mpd_qmax_mag`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qmax_mag ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Максимальная величина: То же, что и mpd_max(), но операнды сравниваются без учета их знака.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qmax_mag(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:5447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L5447) · [mpdecimal.h.in:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L476)


<a id="method-capi_93920f6cab7b1740"></a>
## `mpd_qmaxcoeff`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qmaxcoeff ( mpd_t * result , const mpd_context_t * ctx , uint32_t * status )
```

Установите коэффициент на все девятки.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qmaxcoeff(result := input_result; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:784](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L784) · [mpdecimal.h.in:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L399)


<a id="method-capi_8a9ca3aa9ce56c3e"></a>
## `mpd_qmin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qmin ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Минимум из двух операндов. Внимание: если один операнд является молчаливым NaN, а другой — числовым, возвращается числовой операнд. Возможно, это не то, чего можно ожидать.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qmin(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:5483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L5483) · [mpdecimal.h.in:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L477)


<a id="method-capi_d2a60ea2ddc2db9a"></a>
## `mpd_qmin_mag`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qmin_mag ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Минимальная величина: То же, что и mpd_min(), но операнды сравниваются без учета их знака.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qmin_mag(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:5520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L5520) · [mpdecimal.h.in:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L478)


<a id="method-capi_ef03962884862062"></a>
## `mpd_qminus`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qminus ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

Как operator минус.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qminus(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:6242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6242) · [mpdecimal.h.in:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L479)


<a id="method-capi_d863b5fe7cab85b2"></a>
## `mpd_qmul`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qmul ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Умножьте а и б.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qmul(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:6133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6133) · [mpdecimal.h.in:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L498)


<a id="method-capi_19d79e50d213d26b"></a>
## `mpd_qmul_i32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `int32_t` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qmul_i32 ( mpd_t * result , const mpd_t * a , int32_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qmul_i32(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L500)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ac9baed4b96110e0"></a>
## `mpd_qmul_i64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `int64_t` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qmul_i64 ( mpd_t * result , const mpd_t * a , int64_t b , const mpd_context_t * ctx , uint32_t * status )
```

Умножьте десятичную дробь на int64_t.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qmul_i64(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:6213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6213) · [mpdecimal.h.in:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L526)


<a id="method-capi_5e29d02cfcb3c6b0"></a>
## `mpd_qmul_ssize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `mpd_ssize_t` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qmul_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , const mpd_context_t * ctx , uint32_t * status )
```

Умножьте десятичную дробь на mpd_ssize_t.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qmul_ssize(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:6156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6156) · [mpdecimal.h.in:499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L499)


<a id="method-capi_6f919e037927ea8c"></a>
## `mpd_qmul_u32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `uint32_t` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qmul_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qmul_u32(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L502)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_49006c534c2dcd4a"></a>
## `mpd_qmul_u64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `uint64_t` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qmul_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , const mpd_context_t * ctx , uint32_t * status )
```

Умножьте десятичную дробь на uint64_t.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qmul_u64(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:6227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6227) · [mpdecimal.h.in:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L527)


<a id="method-capi_75a1678993e9aeb6"></a>
## `mpd_qmul_uint`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `mpd_uint_t` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qmul_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , const mpd_context_t * ctx , uint32_t * status )
```

Умножьте десятичную дробь на mpd_uint_t.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qmul_uint(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:6170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6170) · [mpdecimal.h.in:501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L501)


<a id="method-capi_19c3ecc32242fd28"></a>
## `mpd_qncopy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |

```c
mpd_t * mpd_qncopy ( const mpd_t * a )
```

Верните вновь выделенную копию операнда. В случае ошибки статус устанавливается на MPD_Malloc_error, а return value — NULL.

**Native result:** `mpd_t *`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qncopy(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:2054](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2054) · [mpdecimal.h.in:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L440)


<a id="method-capi_b31e30c78061e850"></a>
## `mpd_qnew`

### Аргументы

Без аргументов.

```c
mpd_t * mpd_qnew ( void )
```

Выделите новую десятичную дробь с коэффициентом длины MPD_MINALLOC. В случае ошибки return value — NULL.

**Native result:** `mpd_t *`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qnew()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [mpalloc.c:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L178) · [mpdecimal.h.in:785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L785)


<a id="method-capi_745e861197f94930"></a>
## `mpd_qnew_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `nwords` | `mpd_ssize_t` | Параметр исходного C-объявления. |

```c
mpd_t * mpd_qnew_size ( mpd_ssize_t nwords )
```

Выделите новую десятичную дробь с коэффициентом длины 'nwords'. В случае ошибки return value — NULL.

**Native result:** `mpd_t *`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qnew_size(nwords := input_nwords)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpalloc.c:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L149) · [mpdecimal.h.in:787](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L787)


<a id="method-capi_5b9fecbb7b8cfaf0"></a>
## `mpd_qnext_minus`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qnext_minus ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

Наибольшее представимое число, меньшее операнда.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qnext_minus(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:6284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6284) · [mpdecimal.h.in:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L481)


<a id="method-capi_96d85cd8365ae635"></a>
## `mpd_qnext_plus`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qnext_plus ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

Наименьшее представимое число, большее операнда.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qnext_plus(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:6331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6331) · [mpdecimal.h.in:482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L482)


<a id="method-capi_e26da8851357f325"></a>
## `mpd_qnext_toward`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qnext_toward ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Число, ближайшее к первому операнду и направленное ко второму операнду.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qnext_toward(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:6378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6378) · [mpdecimal.h.in:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L483)


<a id="method-capi_488391b1388b7c4c"></a>
## `mpd_qor`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qor ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Логическое Или

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qor(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:2868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2868) · [mpdecimal.h.in:448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L448)


<a id="method-capi_6466e823e524dba1"></a>
## `mpd_qplus`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qplus ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

Как operator плюс.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qplus(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:6263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6263) · [mpdecimal.h.in:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L480)


<a id="method-capi_79193ceb05a901f3"></a>
## `mpd_qpow`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `base` | `const mpd_t *` | Параметр исходного C-объявления. |
| `exp` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qpow ( mpd_t * result , const mpd_t * base , const mpd_t * exp , const mpd_context_t * ctx , uint32_t * status )
```

Степенная function: base**exp

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qpow(result := input_result; base := input_base; exp := input_exp; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:6849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6849) · [mpdecimal.h.in:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L513)


<a id="method-capi_af078543fe38acf7"></a>
## `mpd_qpowmod`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `base` | `const mpd_t *` | Параметр исходного C-объявления. |
| `exp` | `const mpd_t *` | Параметр исходного C-объявления. |
| `mod` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qpowmod ( mpd_t * result , const mpd_t * base , const mpd_t * exp , const mpd_t * mod , const mpd_context_t * ctx , uint32_t * status )
```

function powmod: (base**exp) % mod

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qpowmod(result := input_result; base := input_base; exp := input_exp; mod := input_mod; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:6970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L6970) · [mpdecimal.h.in:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L514)


<a id="method-capi_67cacf9280bf8050"></a>
## `mpd_qquantize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qquantize ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qquantize(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L484)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e485cf6bd2ae63ed"></a>
## `mpd_qreduce`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qreduce ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qreduce(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L487)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1673691791886939"></a>
## `mpd_qrem`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qrem ( mpd_t * r , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qrem(r := input_r; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L510)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_df72f2e9d547c6ed"></a>
## `mpd_qrem_near`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qrem_near ( mpd_t * r , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qrem_near(r := input_r; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L511)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c04bca4415f09a4d"></a>
## `mpd_qrescale`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `exp` | `mpd_ssize_t` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qrescale ( mpd_t * result , const mpd_t * a , mpd_ssize_t exp , const mpd_context_t * ctx , uint32_t * status )
```

Измените масштаб числа так, чтобы оно имело показатель 'exp'. Не учитывает точность context, emax, emin, но использует режим округления. Специальные номера спокойно копируются. Ограничения:

MPD_MIN_ETINY <= exp <= MPD_MAX_EMAX+1
result->цифры <= MPD_MAX_PREC+1

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qrescale(result := input_result; a := input_a; exp := input_exp; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:7394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L7394) · [mpdecimal.h.in:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L485)


<a id="method-capi_c39d576f5003d26d"></a>
## `mpd_qrescale_fmt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `exp` | `mpd_ssize_t` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qrescale_fmt ( mpd_t * result , const mpd_t * a , mpd_ssize_t exp , const mpd_context_t * ctx , uint32_t * status )
```

То же, что mpd_qrescale, но с ослабленными ограничениями. Результат этой function следует использовать только для форматирования числа и никогда в качестве входных данных для других операций.

MPD_MIN_ETINY-MPD_MAX_PREC <= exp <= MPD_MAX_EMAX+1
result->цифры <= MPD_MAX_PREC+1

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qrescale_fmt(result := input_result; a := input_a; exp := input_exp; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:7414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L7414) · [mpdecimal.h.in:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L486)


<a id="method-capi_920e4c6e112d2fa5"></a>
## `mpd_qresize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `nwords` | `mpd_ssize_t` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
int mpd_qresize ( mpd_t * result , mpd_ssize_t nwords , uint32_t * status )
```

Измените размер коэффициента. Существующие данные до 'nwords' остаются нетронутыми. В случае успеха верните 1, в противном случае — 0.

Инвариант ввода: MPD_MINALLOC <= result->alloc.

Случай nwords == result->alloc:
'result' не изменен. Верните 1.

Регистровые слова > результат->выделить:
Успех перераспределения случая:
Значение 'result' не меняется. Верните 1.
Ошибка перераспределения регистра:
'result' имеет значение NaN, статус обновляется с помощью MPD_Malloc_error. Верните 0.

Регистр nwords < result->alloc:
Случай is_static_data или сбой перераспределения [1]:
'result'  не изменился. Верните 1.
Успех перераспределения случая:
Значение результата неопределенное (ожидаемое). Возврат 1.

[1] В этом случае старая (теперь увеличенная) область все еще действительна.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qresize(result := input_result; nwords := input_nwords; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L473) · [mpdecimal.h.in:791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L791)


<a id="method-capi_3a751992f1d4af59"></a>
## `mpd_qresize_zero`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `nwords` | `mpd_ssize_t` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
int mpd_qresize_zero ( mpd_t * result , mpd_ssize_t nwords , uint32_t * status )
```

То же, что mpd_qresize, но полный коэффициент (включая старую область memory!) инициализируется нулем.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qresize_zero(result := input_result; nwords := input_nwords; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L540) · [mpdecimal.h.in:792](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L792)


<a id="method-capi_c9a9330bfe182707"></a>
## `mpd_qrotate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qrotate ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Поверните коэффициент 'a' на цифры 'b'. 'b' должно быть integer с показателем 0.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qrotate(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:2961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2961) · [mpdecimal.h.in:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L453)


<a id="method-capi_6ac06cb7ec3cc9c9"></a>
## `mpd_qround_to_int`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qround_to_int ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qround_to_int(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L469)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8956a9c8b7048a50"></a>
## `mpd_qround_to_intx`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qround_to_intx ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qround_to_intx(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L468)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2db6aa67476e26f4"></a>
## `mpd_qscaleb`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qscaleb ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

b должно быть integer с показателем 0 и находиться в диапазоне +-2*(emax + prec). XXX: На мой взгляд +-(2*emax + prec) было бы более разумно. Результатом является a со значением b, добавленным к его показателю.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qscaleb(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:3036](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3036) · [mpdecimal.h.in:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L449)


<a id="method-capi_30a11435d6e09686"></a>
## `mpd_qset_i32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `int32_t` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qset_i32 ( mpd_t * result , int32_t a , const mpd_context_t * ctx , uint32_t * status )
```

спокойно установите десятичную дробь из int32_t

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qset_i32(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:1181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1181) · [mpdecimal.h.in:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L403)


<a id="method-capi_e90730f1fcd7cc7e"></a>
## `mpd_qset_i64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `int64_t` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qset_i64 ( mpd_t * result , int64_t a , const mpd_context_t * ctx , uint32_t * status )
```

спокойно установите десятичную дробь из int64_t

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qset_i64(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1260) · [mpdecimal.h.in:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L407)


<a id="method-capi_c79286b082b0cf21"></a>
## `mpd_qset_i64_exact`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `int64_t` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qset_i64_exact ( mpd_t * result , int64_t a , uint32_t * status )
```

спокойно установите десятичную дробь из int64_t, используйте maxcontext для преобразования

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qset_i64_exact(result := input_result; a := input_a; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:1272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1272) · [mpdecimal.h.in:409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L409)


<a id="method-capi_a477bc711ace37b5"></a>
## `mpd_qset_ssize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `mpd_ssize_t` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qset_ssize ( mpd_t * result , mpd_ssize_t a , const mpd_context_t * ctx , uint32_t * status )
```

спокойно присвойте integer type C mpd_t

спокойно установите десятичную дробь из mpd_ssize_t

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qset_ssize(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:1163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1163) · [mpdecimal.h.in:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L401) · [mpdecimal.h.in:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L402)


<a id="method-capi_b790c46b3c00b5e5"></a>
## `mpd_qset_string`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `mpd_t *` | Параметр исходного C-объявления. |
| `s` | `const char *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qset_string ( mpd_t * dec , const char * s , const mpd_context_t * ctx , uint32_t * status )
```

присвоение из string

преобразовать string символов в десятичную дробь

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qset_string(dec := input_dec; s := input_s; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [io.c:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/io.c#L196) · [mpdecimal.h.in:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L389) · [mpdecimal.h.in:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L390)


<a id="method-capi_9c6a984297435eba"></a>
## `mpd_qset_string_exact`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `mpd_t *` | Параметр исходного C-объявления. |
| `s` | `const char *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qset_string_exact ( mpd_t * dec , const char * s , uint32_t * status )
```

преобразовать string символов в десятичную дробь, использовать maxcontext для преобразования

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qset_string_exact(dec := input_dec; s := input_s; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [io.c:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/io.c#L328) · [mpdecimal.h.in:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L391)


<a id="method-capi_ac12e26543937568"></a>
## `mpd_qset_u32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `uint32_t` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qset_u32 ( mpd_t * result , uint32_t a , const mpd_context_t * ctx , uint32_t * status )
```

спокойно установите десятичную дробь из uint32_t

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qset_u32(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:1189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1189) · [mpdecimal.h.in:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L405)


<a id="method-capi_beabe232dc00a5ce"></a>
## `mpd_qset_u64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `uint64_t` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qset_u64 ( mpd_t * result , uint64_t a , const mpd_context_t * ctx , uint32_t * status )
```

спокойно установите десятичную дробь из uint64_t

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qset_u64(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:1293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1293) · [mpdecimal.h.in:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L408)


<a id="method-capi_b38e775e5300a3e0"></a>
## `mpd_qset_u64_exact`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `uint64_t` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qset_u64_exact ( mpd_t * result , uint64_t a , uint32_t * status )
```

спокойно установите десятичную дробь из uint64_t, используйте maxcontext для преобразования

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qset_u64_exact(result := input_result; a := input_a; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:1305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1305) · [mpdecimal.h.in:410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L410)


<a id="method-capi_9e47ba39072b00e2"></a>
## `mpd_qset_uint`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `mpd_uint_t` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qset_uint ( mpd_t * result , mpd_uint_t a , const mpd_context_t * ctx , uint32_t * status )
```

спокойно установите десятичную дробь из mpd_uint_t

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qset_uint(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:1172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1172) · [mpdecimal.h.in:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L404)


<a id="method-capi_7bc1d0ca456c40b5"></a>
## `mpd_qsetclamp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |
| `c` | `int` | Параметр исходного C-объявления. |

```c
int mpd_qsetclamp ( mpd_context_t * ctx , int c )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qsetclamp(ctx := input_ctx; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L291)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b3defecdc90d59ac"></a>
## `mpd_qsetcr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |
| `c` | `int` | Параметр исходного C-объявления. |

```c
int mpd_qsetcr ( mpd_context_t * ctx , int c )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qsetcr(ctx := input_ctx; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L292)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_badf01ca7f5be8f3"></a>
## `mpd_qsetemax`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |
| `emax` | `mpd_ssize_t` | Параметр исходного C-объявления. |

```c
int mpd_qsetemax ( mpd_context_t * ctx , mpd_ssize_t emax )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qsetemax(ctx := input_ctx; emax := input_emax)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L286)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0dfc82c6c596b814"></a>
## `mpd_qsetemin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |
| `emin` | `mpd_ssize_t` | Параметр исходного C-объявления. |

```c
int mpd_qsetemin ( mpd_context_t * ctx , mpd_ssize_t emin )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qsetemin(ctx := input_ctx; emin := input_emin)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L287)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5629f1f936262237"></a>
## `mpd_qsetprec`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |
| `prec` | `mpd_ssize_t` | Параметр исходного C-объявления. |

```c
int mpd_qsetprec ( mpd_context_t * ctx , mpd_ssize_t prec )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qsetprec(ctx := input_ctx; prec := input_prec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L285)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_efb307872f0d6af7"></a>
## `mpd_qsetround`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |
| `newround` | `int` | Параметр исходного C-объявления. |

```c
int mpd_qsetround ( mpd_context_t * ctx , int newround )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qsetround(ctx := input_ctx; newround := input_newround)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L288)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_00050a387be62d53"></a>
## `mpd_qsetstatus`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |
| `flags` | `uint32_t` | Параметр исходного C-объявления. |

```c
int mpd_qsetstatus ( mpd_context_t * ctx , uint32_t flags )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qsetstatus(ctx := input_ctx; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L290)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_33ac85a9f1945ec6"></a>
## `mpd_qsettraps`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |
| `flags` | `uint32_t` | Параметр исходного C-объявления. |

```c
int mpd_qsettraps ( mpd_context_t * ctx , uint32_t flags )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qsettraps(ctx := input_ctx; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L289)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c8c308eeae705e29"></a>
## `mpd_qshift`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qshift ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

То же, что и mpd_shiftn(), но сдвиг задается десятичной дробью b, которая должна быть integer с нулевым показателем степени. Бесконечность остается бесконечностью.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qshift(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:3139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3139) · [mpdecimal.h.in:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L457)


<a id="method-capi_658f87de6557b09a"></a>
## `mpd_qshiftl`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `n` | `mpd_ssize_t` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
int mpd_qshiftl ( mpd_t * result , const mpd_t * a , mpd_ssize_t n , uint32_t * status )
```

Сдвиг коэффициента операнда влево, без проверки специальных значений. Оба операнда могут быть одним и тем же pointer. Если длину результата необходимо увеличить, mpd_qresize() может завершиться неудачей с MPD_Malloc_error.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qshiftl(result := input_result; a := input_a; n := input_n; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:2497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2497) · [mpdecimal.h.in:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L454)


<a id="method-capi_8eeb727359cdd77d"></a>
## `mpd_qshiftn`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `n` | `mpd_ssize_t` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qshiftn ( mpd_t * result , const mpd_t * a , mpd_ssize_t n , const mpd_context_t * ctx , uint32_t * status )
```

Сдвиньте коэффициент на n цифр, положительное n — сдвиг влево. В случае сдвига влево результат обезглавливается, чтобы соответствовать точности context. Если вы этого не хотите, используйте mpd_shiftl().

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qshiftn(result := input_result; a := input_a; n := input_n; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:3106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3106) · [mpdecimal.h.in:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L458)


<a id="method-capi_4f304f75db6656d5"></a>
## `mpd_qshiftr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `n` | `mpd_ssize_t` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
mpd_uint_t mpd_qshiftr ( mpd_t * result , const mpd_t * a , mpd_ssize_t n , uint32_t * status )
```

Сдвиг коэффициента операнда вправо, без проверки специальных значений. Оба операнда могут быть одним и тем же pointer. Возвращает индикатор округления, который будет использоваться функцией mpd_rnd_incr(). Если длину результата необходимо увеличить, mpd_qcopy() или mpd_qresize() может завершиться неудачей с MPD_Malloc_error. В этих случаях возвращается MPD_UINT_MAX.

**Native result:** `mpd_uint_t`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qshiftr(result := input_result; a := input_a; n := input_n; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:2622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2622) · [mpdecimal.h.in:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L455)


<a id="method-capi_749f22bbac3b28ab"></a>
## `mpd_qshiftr_inplace`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `n` | `mpd_ssize_t` | Параметр исходного C-объявления. |

```c
mpd_uint_t mpd_qshiftr_inplace ( mpd_t * result , mpd_ssize_t n )
```

Заместительный сдвиг коэффициента вправо, без проверки на спец. Возвращает индикатор округления для mpd_rnd_incr(). function не может дать сбой.

**Native result:** `mpd_uint_t`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qshiftr_inplace(result := input_result; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:2587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L2587) · [mpdecimal.h.in:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L456)


<a id="method-capi_f86e399e7488426c"></a>
## `mpd_qsqrt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qsqrt ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qsqrt(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L519)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e163903178c6d215"></a>
## `mpd_qsset_i32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `int32_t` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qsset_i32 ( mpd_t * result , int32_t a , const mpd_context_t * ctx , uint32_t * status )
```

спокойно установите статическую десятичную дробь из int32_t

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qsset_i32(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:1129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1129) · [mpdecimal.h.in:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L415)


<a id="method-capi_13254895d9bdcdab"></a>
## `mpd_qsset_i64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `int64_t` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qsset_i64 ( mpd_t * result , int64_t a , const mpd_context_t * ctx , uint32_t * status )
```

спокойно установите статическую десятичную дробь из int64_t

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qsset_i64(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:1146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1146) · [mpdecimal.h.in:667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L667)


<a id="method-capi_0cebec6b55f2d282"></a>
## `mpd_qsset_ssize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `mpd_ssize_t` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qsset_ssize ( mpd_t * result , mpd_ssize_t a , const mpd_context_t * ctx , uint32_t * status )
```

спокойно присвойте integer type C mpd_t со статическим коэффициентом

спокойно установите статическую десятичную дробь из mpd_ssize_t

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qsset_ssize(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:1095](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1095) · [mpdecimal.h.in:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L413) · [mpdecimal.h.in:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L414)


<a id="method-capi_811b08b4f675a6e2"></a>
## `mpd_qsset_u32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `uint32_t` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qsset_u32 ( mpd_t * result , uint32_t a , const mpd_context_t * ctx , uint32_t * status )
```

спокойно установите статическую десятичную дробь из uint32_t

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qsset_u32(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:1137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1137) · [mpdecimal.h.in:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L417)


<a id="method-capi_e942bb9198ed978d"></a>
## `mpd_qsset_u64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `uint64_t` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qsset_u64 ( mpd_t * result , uint64_t a , const mpd_context_t * ctx , uint32_t * status )
```

спокойно установите статическую десятичную дробь из uint64_t

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qsset_u64(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:1154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1154) · [mpdecimal.h.in:668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L668)


<a id="method-capi_f37720e9e6a0f6bf"></a>
## `mpd_qsset_uint`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `mpd_uint_t` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qsset_uint ( mpd_t * result , mpd_uint_t a , const mpd_context_t * ctx , uint32_t * status )
```

спокойно установите статическую десятичную дробь из mpd_uint_t

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qsset_uint(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:1120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1120) · [mpdecimal.h.in:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L416)


<a id="method-capi_5fc2e21609a0d300"></a>
## `mpd_qsub`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qsub ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Вычтите б из а.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qsub(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:3522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3522) · [mpdecimal.h.in:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L493)


<a id="method-capi_424ad2423d51f09d"></a>
## `mpd_qsub_i32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `int32_t` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qsub_i32 ( mpd_t * result , const mpd_t * a , int32_t b , const mpd_context_t * ctx , uint32_t * status )
```

Вычтите int32_t из десятичной дроби.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qsub_i32(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:3671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3671) · [mpdecimal.h.in:495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L495)


<a id="method-capi_bf4435d33ecb474c"></a>
## `mpd_qsub_i64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `int64_t` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qsub_i64 ( mpd_t * result , const mpd_t * a , int64_t b , const mpd_context_t * ctx , uint32_t * status )
```

Вычтите int64_t из десятичной дроби.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qsub_i64(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:3688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3688) · [mpdecimal.h.in:524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L524)


<a id="method-capi_0c89616659ab257a"></a>
## `mpd_qsub_ssize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `mpd_ssize_t` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qsub_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , const mpd_context_t * ctx , uint32_t * status )
```

Вычтите mpd_ssize_t из десятичной дроби.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qsub_ssize(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:3581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3581) · [mpdecimal.h.in:494](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L494)


<a id="method-capi_373a884711400340"></a>
## `mpd_qsub_u32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `uint32_t` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qsub_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , const mpd_context_t * ctx , uint32_t * status )
```

Вычтите uint32_t из десятичной дроби.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qsub_u32(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:3679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3679) · [mpdecimal.h.in:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L497)


<a id="method-capi_4dc04436fb9438c7"></a>
## `mpd_qsub_u64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `uint64_t` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qsub_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , const mpd_context_t * ctx , uint32_t * status )
```

Вычтите uint64_t из десятичной дроби.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qsub_u64(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:3696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3696) · [mpdecimal.h.in:525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L525)


<a id="method-capi_1b5f3e8fdb2876bb"></a>
## `mpd_qsub_uint`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `mpd_uint_t` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qsub_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , const mpd_context_t * ctx , uint32_t * status )
```

Вычтите mpd_uint_t из десятичной дроби.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qsub_uint(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:3595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3595) · [mpdecimal.h.in:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L496)


<a id="method-capi_e49e59c223fd51e0"></a>
## `mpd_qtrunc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qtrunc ( mpd_t * result , const mpd_t * a , const mpd_context_t * ctx , uint32_t * status )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qtrunc(result := input_result; a := input_a; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L470)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_416c8d6d5b87b32e"></a>
## `mpd_quantize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_quantize ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\quantize(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L638)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cf938dd69d1ba55e"></a>
## `mpd_qxor`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `const mpd_context_t *` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_qxor ( mpd_t * result , const mpd_t * a , const mpd_t * b , const mpd_context_t * ctx , uint32_t * status )
```

Логическое исключающее ИЛИ

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\qxor(result := input_result; a := input_a; b := input_b; ctx := input_ctx; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:3187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L3187) · [mpdecimal.h.in:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L450)


<a id="method-capi_f065b1982630f0cd"></a>
## `mpd_radix`

### Аргументы

Без аргументов.

```c
long mpd_radix ( void )
```

Радикс

**Native result:** `long`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\radix()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [mpdecimal.c:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L396) · [mpdecimal.h.in:719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L719)


<a id="method-capi_7432ef6918014c08"></a>
## `mpd_realloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ptr` | `void *` | Параметр исходного C-объявления. |
| `nmemb` | `mpd_size_t` | Параметр исходного C-объявления. |
| `size` | `mpd_size_t` | Параметр исходного C-объявления. |
| `err` | `uint8_t *` | Параметр исходного C-объявления. |

```c
void * mpd_realloc ( void * ptr , mpd_size_t nmemb , mpd_size_t size , uint8_t * err )
```

realloc с проверкой переполнения

**Native result:** `void *`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\realloc(ptr := input_ptr; nmemb := input_nmemb; size := input_size; err := input_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpalloc.c:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L107) · [mpdecimal.h.in:782](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L782)


<a id="method-capi_9c6e3b286c77684b"></a>
## `mpd_reduce`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_reduce ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\reduce(result := input_result; a := input_a; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L640)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_930566aece8b5697"></a>
## `mpd_rem`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_rem ( mpd_t * r , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\rem(r := input_r; a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L641)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e3dfa222a01b0454"></a>
## `mpd_rem_near`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_rem_near ( mpd_t * r , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\rem_near(r := input_r; a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:642](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L642)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e46e832305fff667"></a>
## `mpd_rescale`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `exp` | `mpd_ssize_t` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_rescale ( mpd_t * result , const mpd_t * a , mpd_ssize_t exp , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\rescale(result := input_result; a := input_a; exp := input_exp; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:639](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L639)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_01ef105f22ef7c50"></a>
## `mpd_resize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `nwords` | `mpd_ssize_t` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
int mpd_resize ( mpd_t * result , mpd_ssize_t nwords , mpd_context_t * ctx )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\resize(result := input_result; nwords := input_nwords; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L795)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_887ddb8c87d29948"></a>
## `mpd_resize_zero`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `nwords` | `mpd_ssize_t` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
int mpd_resize_zero ( mpd_t * result , mpd_ssize_t nwords , mpd_context_t * ctx )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\resize_zero(result := input_result; nwords := input_nwords; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L796)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c5c5029b23f8741e"></a>
## `mpd_rotate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_rotate ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\rotate(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L590)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_86352a1681e974ab"></a>
## `mpd_round_to_int`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_round_to_int ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\round_to_int(result := input_result; a := input_a; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L644)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b9c598e307f2610e"></a>
## `mpd_round_to_intx`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_round_to_intx ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\round_to_intx(result := input_result; a := input_a; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L643)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_efadacc0e1ed6a0d"></a>
## `mpd_same_quantum`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |

```c
int mpd_same_quantum ( const mpd_t * a , const mpd_t * b )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\same_quantum(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L451)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5d7cba2ff2aa429f"></a>
## `mpd_scaleb`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_scaleb ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\scaleb(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L591)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7cdd6d59b4a78de9"></a>
## `mpd_set_const_data`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |

```c
void mpd_set_const_data ( mpd_t * result )
```

Установить данные в константу

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\set_const_data(result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L715) · [mpdecimal.h.in:748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L748)


<a id="method-capi_696c1de3b48d09ac"></a>
## `mpd_set_dynamic`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |

```c
void mpd_set_dynamic ( mpd_t * result )
```

Установить динамический

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\set_dynamic(result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L678) · [mpdecimal.h.in:743](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L743)


<a id="method-capi_7fa2e124afca33ec"></a>
## `mpd_set_dynamic_data`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |

```c
void mpd_set_dynamic_data ( mpd_t * result )
```

Установите динамические данные

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\set_dynamic_data(result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L692) · [mpdecimal.h.in:745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L745)


<a id="method-capi_4a879a9d551a11b3"></a>
## `mpd_set_flags`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `flags` | `uint8_t` | Параметр исходного C-объявления. |

```c
void mpd_set_flags ( mpd_t * result , uint8_t flags )
```

Установите flag, сохраняющие атрибуты memory.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\set_flags(result := input_result; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L730) · [mpdecimal.h.in:750](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L750)


<a id="method-capi_06e17d7748be1163"></a>
## `mpd_set_i32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `int32_t` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_set_i32 ( mpd_t * result , int32_t a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\set_i32(result := input_result; a := input_a; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L565)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_eb87744862b1323b"></a>
## `mpd_set_i64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `int64_t` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_set_i64 ( mpd_t * result , int64_t a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\set_i64(result := input_result; a := input_a; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L569)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9c9572159f27bf97"></a>
## `mpd_set_infinity`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |

```c
void mpd_set_infinity ( mpd_t * result )
```

Установить бесконечность

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\set_infinity(result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L640) · [mpdecimal.h.in:738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L738)


<a id="method-capi_fb680819e2214c44"></a>
## `mpd_set_negative`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |

```c
void mpd_set_negative ( mpd_t * result )
```

Установить на отрицательный

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\set_negative(result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L664) · [mpdecimal.h.in:741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L741)


<a id="method-capi_62db07bba1f38cc0"></a>
## `mpd_set_positive`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |

```c
void mpd_set_positive ( mpd_t * result )
```

Настройтесь на позитив

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\set_positive(result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L671) · [mpdecimal.h.in:742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L742)


<a id="method-capi_c2f97f04a02f75a1"></a>
## `mpd_set_qnan`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |

```c
void mpd_set_qnan ( mpd_t * result )
```

Установить qNaN

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\set_qnan(result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L648) · [mpdecimal.h.in:739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L739)


<a id="method-capi_845fb43957813535"></a>
## `mpd_set_shared_data`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |

```c
void mpd_set_shared_data ( mpd_t * result )
```

Сделать данные общими

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\set_shared_data(result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:707](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L707) · [mpdecimal.h.in:747](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L747)


<a id="method-capi_bcabcce5036cb73e"></a>
## `mpd_set_sign`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `sign` | `uint8_t` | Параметр исходного C-объявления. |

```c
void mpd_set_sign ( mpd_t * result , uint8_t sign )
```

Установить знак

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\set_sign(result := input_result; sign := input_sign)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L622) · [mpdecimal.h.in:735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L735)


<a id="method-capi_6f0371a9040fc06d"></a>
## `mpd_set_snan`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |

```c
void mpd_set_snan ( mpd_t * result )
```

Установить sNaN

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\set_snan(result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L656) · [mpdecimal.h.in:740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L740)


<a id="method-capi_a209d3fa84fe84a6"></a>
## `mpd_set_ssize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `mpd_ssize_t` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_set_ssize ( mpd_t * result , mpd_ssize_t a , mpd_context_t * ctx )
```

установить mpd из integer со знаком

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\set_ssize(result := input_result; a := input_a; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpsignal.c:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L187) · [mpdecimal.h.in:564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L564)


<a id="method-capi_fe43a77da9c31e6d"></a>
## `mpd_set_static`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |

```c
void mpd_set_static ( mpd_t * result )
```

Статический

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\set_static(result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L685) · [mpdecimal.h.in:744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L744)


<a id="method-capi_99cd67865d0c4ad2"></a>
## `mpd_set_static_data`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |

```c
void mpd_set_static_data ( mpd_t * result )
```

Установить статические данные

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\set_static_data(result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L699) · [mpdecimal.h.in:746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L746)


<a id="method-capi_eb39b3f1d3245c8c"></a>
## `mpd_set_string`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `s` | `const char *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_set_string ( mpd_t * result , const char * s , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\set_string(result := input_result; s := input_s; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L558)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fa9d843549a2d233"></a>
## `mpd_set_u32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `uint32_t` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_set_u32 ( mpd_t * result , uint32_t a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\set_u32(result := input_result; a := input_a; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L567)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ed1508852758315e"></a>
## `mpd_set_u64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `uint64_t` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_set_u64 ( mpd_t * result , uint64_t a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\set_u64(result := input_result; a := input_a; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L570)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c061783771108727"></a>
## `mpd_set_uint`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `mpd_uint_t` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_set_uint ( mpd_t * result , mpd_uint_t a , mpd_context_t * ctx )
```

установить mpd из unsigned integer

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\set_uint(result := input_result; a := input_a; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpsignal.c:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L214) · [mpdecimal.h.in:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L566)


<a id="method-capi_20c51e6173227caf"></a>
## `mpd_setdigits`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |

```c
void mpd_setdigits ( mpd_t * result )
```

установить количество десятичных цифр в коэффициенте

Установите цифры. Предположение: result->len инициализирован и > 0.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\setdigits(result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L614) · [mpdecimal.h.in:733](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L733) · [mpdecimal.h.in:734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L734)


<a id="method-capi_d984798d3580c9d6"></a>
## `mpd_seterror`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `flags` | `uint32_t` | Параметр исходного C-объявления. |
| `status` | `uint32_t *` | Параметр исходного C-объявления. |

```c
void mpd_seterror ( mpd_t * result , uint32_t flags , uint32_t * status )
```

установлен в NaN с flag ошибок

Установить результат NaN со статусом ошибки

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\seterror(result := input_result; flags := input_flags; status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:1084](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1084) · [mpdecimal.h.in:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L393) · [mpdecimal.h.in:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L394)


<a id="method-capi_449b5b3db138e472"></a>
## `mpd_setminalloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `mpd_ssize_t` | Параметр исходного C-объявления. |

```c
void mpd_setminalloc ( mpd_ssize_t n )
```

Установите гарантированное минимальное количество слов-коэффициентов. function можно использовать один раз при запуске программы. Установка MPD_MINALLOC значений, выходящих за пределы допустимого диапазона, является катастрофической ошибкой, поэтому в этом случае function завершается, а не полагается на то, что пользователь проверит return value.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\setminalloc(n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [context.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/context.c#L45) · [mpdecimal.h.in:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L268)


<a id="method-capi_73e9658e26b13252"></a>
## `mpd_setspecial`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `sign` | `uint8_t` | Параметр исходного C-объявления. |
| `type` | `uint8_t` | Параметр исходного C-объявления. |

```c
void mpd_setspecial ( mpd_t * result , uint8_t sign , uint8_t type )
```

установить специальное значение со знаком и type

Установить специальный номер из тройки

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\setspecial(result := input_result; sign := input_sign; type := input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:1074](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L1074) · [mpdecimal.h.in:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L395) · [mpdecimal.h.in:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L396)


<a id="method-capi_ff500135bebfbb6d"></a>
## `mpd_sh_alloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `struct_size` | `mpd_size_t` | Параметр исходного C-объявления. |
| `nmemb` | `mpd_size_t` | Параметр исходного C-объявления. |
| `size` | `mpd_size_t` | Параметр исходного C-объявления. |

```c
void * mpd_sh_alloc ( mpd_size_t struct_size , mpd_size_t nmemb , mpd_size_t size )
```

struct hack malloc с проверкой переполнения

**Native result:** `void *`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\sh_alloc(struct_size := input_struct_size; nmemb := input_nmemb; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpalloc.c:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpalloc.c#L129) · [mpdecimal.h.in:783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L783)


<a id="method-capi_ebbd3b7c86b18cb7"></a>
## `mpd_shift`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_shift ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\shift(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L595)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_73d0eed52429178c"></a>
## `mpd_shiftl`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `n` | `mpd_ssize_t` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_shiftl ( mpd_t * result , const mpd_t * a , mpd_ssize_t n , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\shiftl(result := input_result; a := input_a; n := input_n; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L592)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_955eea628b7a2a13"></a>
## `mpd_shiftn`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `n` | `mpd_ssize_t` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_shiftn ( mpd_t * result , const mpd_t * a , mpd_ssize_t n , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\shiftn(result := input_result; a := input_a; n := input_n; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L594)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8af0624450a22123"></a>
## `mpd_shiftr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `n` | `mpd_ssize_t` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
mpd_uint_t mpd_shiftr ( mpd_t * result , const mpd_t * a , mpd_ssize_t n , mpd_context_t * ctx )
```

**Native result:** `mpd_uint_t`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\shiftr(result := input_result; a := input_a; n := input_n; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L593)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d34a5e3ddeed4266"></a>
## `mpd_sign`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `const mpd_t *` | Параметр исходного C-объявления. |

```c
uint8_t mpd_sign ( const mpd_t * dec )
```

0, если десятичное число положительное, 1, если десятичное число отрицательное.

**Native result:** `uint8_t`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\sign(dec := input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L382) · [mpdecimal.h.in:715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L715) · [mpdecimal.h.in:716](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L716)


<a id="method-capi_6b30829bfd70e2c6"></a>
## `mpd_signcpy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |

```c
void mpd_signcpy ( mpd_t * result , const mpd_t * a )
```

скопировать знак из другой десятичной дроби

Скопировать знак из другой десятичной дроби

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\signcpy(result := input_result; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L630) · [mpdecimal.h.in:736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L736) · [mpdecimal.h.in:737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L737)


<a id="method-capi_ec944a3a3d0217e0"></a>
## `mpd_sizeinbase`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `base` | `uint32_t` | Параметр исходного C-объявления. |

```c
size_t mpd_sizeinbase ( const mpd_t * a , uint32_t base )
```

Пространство, необходимое для представления integer mpd_t в базе 'base'.

**Native result:** `size_t`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\sizeinbase(a := input_a; base := input_base)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:8223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L8223) · [mpdecimal.h.in:533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L533)


<a id="method-capi_2f8fb6fa09f49f91"></a>
## `mpd_snprint_flags`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `char *` | Параметр исходного C-объявления. |
| `nmemb` | `int` | Параметр исходного C-объявления. |
| `flags` | `uint32_t` | Параметр исходного C-объявления. |

```c
int mpd_snprint_flags ( char * dest , int nmemb , uint32_t flags )
```

условия печати в buffer, разделенные пробелами

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\snprint_flags(dest := input_dest; nmemb := input_nmemb; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [io.c:1476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/io.c#L1476) · [mpdecimal.h.in:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L381)


<a id="method-capi_d37617e3865b5ae4"></a>
## `mpd_sqrt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_sqrt ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\sqrt(result := input_result; a := input_a; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L648)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_99e68c4ab8f4d054"></a>
## `mpd_sset_i32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `int32_t` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_sset_i32 ( mpd_t * result , int32_t a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\sset_i32(result := input_result; a := input_a; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L561)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_43d6f20a463f848f"></a>
## `mpd_sset_i64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `int64_t` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_sset_i64 ( mpd_t * result , int64_t a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\sset_i64(result := input_result; a := input_a; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L669)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3d124cfe6ed39ab2"></a>
## `mpd_sset_ssize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `mpd_ssize_t` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_sset_ssize ( mpd_t * result , mpd_ssize_t a , mpd_context_t * ctx )
```

установить статический mpd из integer со знаком

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\sset_ssize(result := input_result; a := input_a; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpsignal.c:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L133) · [mpdecimal.h.in:560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L560)


<a id="method-capi_db361987e08c9cc8"></a>
## `mpd_sset_u32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `uint32_t` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_sset_u32 ( mpd_t * result , uint32_t a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\sset_u32(result := input_result; a := input_a; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L563)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_03cd21ef3f5b8a7f"></a>
## `mpd_sset_u64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `uint64_t` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_sset_u64 ( mpd_t * result , uint64_t a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\sset_u64(result := input_result; a := input_a; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L670)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c380eb506f2570ac"></a>
## `mpd_sset_uint`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `mpd_uint_t` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_sset_uint ( mpd_t * result , mpd_uint_t a , mpd_context_t * ctx )
```

установить статический mpd из unsigned integer

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\sset_uint(result := input_result; a := input_a; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpsignal.c:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpsignal.c#L160) · [mpdecimal.h.in:562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L562)


<a id="method-capi_17e994e2adea7842"></a>
## `mpd_sub`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_sub ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\sub(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L606)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6c7b4439dea41840"></a>
## `mpd_sub_i32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `int32_t` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_sub_i32 ( mpd_t * result , const mpd_t * a , int32_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\sub_i32(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L608)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cf648ea1e37d78bf"></a>
## `mpd_sub_i64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `int64_t` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_sub_i64 ( mpd_t * result , const mpd_t * a , int64_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\sub_i64(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L653)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_48eeae7501a0b7f7"></a>
## `mpd_sub_ssize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `mpd_ssize_t` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_sub_ssize ( mpd_t * result , const mpd_t * a , mpd_ssize_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\sub_ssize(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L607)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f208c54809865e57"></a>
## `mpd_sub_u32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `uint32_t` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_sub_u32 ( mpd_t * result , const mpd_t * a , uint32_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\sub_u32(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L610)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_11a7b35a18b2263b"></a>
## `mpd_sub_u64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `uint64_t` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_sub_u64 ( mpd_t * result , const mpd_t * a , uint64_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\sub_u64(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L654)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7aedc756f877e822"></a>
## `mpd_sub_uint`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `mpd_uint_t` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_sub_uint ( mpd_t * result , const mpd_t * a , mpd_uint_t b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\sub_uint(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L609)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_be3b64fd80f351ac"></a>
## `mpd_to_eng`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `const mpd_t *` | Параметр исходного C-объявления. |
| `fmt` | `int` | Параметр исходного C-объявления. |

```c
char * mpd_to_eng ( const mpd_t * dec , int fmt )
```

**Native result:** `char *`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\to_eng(dec := input_dec; fmt := input_fmt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L369)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_27bc65fbb08e2ac4"></a>
## `mpd_to_eng_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `res` | `char * *` | Параметр исходного C-объявления. |
| `dec` | `const mpd_t *` | Параметр исходного C-объявления. |
| `fmt` | `int` | Параметр исходного C-объявления. |

```c
mpd_ssize_t mpd_to_eng_size ( char * * res , const mpd_t * dec , int fmt )
```

**Native result:** `mpd_ssize_t`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\to_eng_size(res := input_res; dec := input_dec; fmt := input_fmt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L371)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c66a0b2cee26d33b"></a>
## `mpd_to_sci`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `const mpd_t *` | Параметр исходного C-объявления. |
| `fmt` | `int` | Параметр исходного C-объявления. |

```c
char * mpd_to_sci ( const mpd_t * dec , int fmt )
```

вывод в string

**Native result:** `char *`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\to_sci(dec := input_dec; fmt := input_fmt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L367) · [mpdecimal.h.in:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L368)


<a id="method-capi_bb338f5ca9b58195"></a>
## `mpd_to_sci_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `res` | `char * *` | Параметр исходного C-объявления. |
| `dec` | `const mpd_t *` | Параметр исходного C-объявления. |
| `fmt` | `int` | Параметр исходного C-объявления. |

```c
mpd_ssize_t mpd_to_sci_size ( char * * res , const mpd_t * dec , int fmt )
```

**Native result:** `mpd_ssize_t`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\to_sci_size(res := input_res; dec := input_dec; fmt := input_fmt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L370)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d473c0bb2cc674ce"></a>
## `mpd_trail_zeros`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dec` | `const mpd_t *` | Параметр исходного C-объявления. |

```c
mpd_ssize_t mpd_trail_zeros ( const mpd_t * dec )
```

Возвращает количество конечных нулей. Никакие ошибки невозможны.

**Native result:** `mpd_ssize_t`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\trail_zeros(dec := input_dec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:925](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L925) · [mpdecimal.h.in:726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L726)


<a id="method-capi_3dd4a717653dfa48"></a>
## `mpd_trunc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_trunc ( mpd_t * result , const mpd_t * a , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\trunc(result := input_result; a := input_a; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:645](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L645)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d88161a96035c632"></a>
## `mpd_uint_zero`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `mpd_uint_t *` | Параметр исходного C-объявления. |
| `len` | `mpd_size_t` | Параметр исходного C-объявления. |

```c
void mpd_uint_zero ( mpd_uint_t * dest , mpd_size_t len )
```

Заполните пункт назначения нулями

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\uint_zero(dest := input_dest; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L450) · [mpdecimal.h.in:790](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L790)


<a id="method-capi_3f01da1f9709f10c"></a>
## `mpd_validate_lconv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `spec` | `mpd_spec_t *` | Параметр исходного C-объявления. |

```c
int mpd_validate_lconv ( mpd_spec_t * spec )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\validate_lconv(spec := input_spec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L372)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e8ef50354fd09630"></a>
## `mpd_version`

### Аргументы

Без аргументов.

```c
const char * mpd_version ( void )
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\version()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [mpdecimal.h.in:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L76)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d105d3542d797f06"></a>
## `mpd_word_digits`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `word` | `mpd_uint_t` | Параметр исходного C-объявления. |

```c
int mpd_word_digits ( mpd_uint_t word )
```

Цифры в слове, в первую очередь, полезны для самого значимого слова.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\word_digits(word := input_word)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L140) · [mpdecimal.h.in:682](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L682)


<a id="method-capi_89c6527768ba62f2"></a>
## `mpd_xor`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |
| `a` | `const mpd_t *` | Параметр исходного C-объявления. |
| `b` | `const mpd_t *` | Параметр исходного C-объявления. |
| `ctx` | `mpd_context_t *` | Параметр исходного C-объявления. |

```c
void mpd_xor ( mpd_t * result , const mpd_t * a , const mpd_t * b , mpd_context_t * ctx )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\xor(result := input_result; a := input_a; b := input_b; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.h.in:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L596)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_535f4954735a01ca"></a>
## `mpd_zerocoeff`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `mpd_t *` | Параметр исходного C-объявления. |

```c
void mpd_zerocoeff ( mpd_t * result )
```

установить коэффициент равным нулю или всем девяткам

Установить коэффициент равным нулю

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\mpdecimal\zerocoeff(result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpdecimal.c:774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.c#L774) · [mpdecimal.h.in:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L397) · [mpdecimal.h.in:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mpdecimal/libmpdec/mpdecimal.h.in#L398)
