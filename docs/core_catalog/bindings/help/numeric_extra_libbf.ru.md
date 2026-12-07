# numeric_extra:libbf — справка по методам

Закреплённая версия исходников: `2025-06-03`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_d2d973366e726240"></a>
## `bf_acos`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bf_t *` | Параметр исходного C-объявления. |
| `a` | `const bf_t *` | Параметр исходного C-объявления. |
| `prec` | `limb_t` | Параметр исходного C-объявления. |
| `flags` | `bf_flags_t` | Параметр исходного C-объявления. |

```c
int bf_acos ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\acos(r := input_r; a := input_a; prec := input_prec; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L414)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_40fbf3b4bdad0bea"></a>
## `bf_add`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bf_t *` | Параметр исходного C-объявления. |
| `a` | `const bf_t *` | Параметр исходного C-объявления. |
| `b` | `const bf_t *` | Параметр исходного C-объявления. |
| `prec` | `limb_t` | Параметр исходного C-объявления. |
| `flags` | `bf_flags_t` | Параметр исходного C-объявления. |

```c
int bf_add ( bf_t * r , const bf_t * a , const bf_t * b , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\add(r := input_r; a := input_a; b := input_b; prec := input_prec; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L282)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_11151dd089183532"></a>
## `bf_add_si`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bf_t *` | Параметр исходного C-объявления. |
| `a` | `const bf_t *` | Параметр исходного C-объявления. |
| `b1` | `int64_t` | Параметр исходного C-объявления. |
| `prec` | `limb_t` | Параметр исходного C-объявления. |
| `flags` | `bf_flags_t` | Параметр исходного C-объявления. |

```c
int bf_add_si ( bf_t * r , const bf_t * a , int64_t b1 , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\add_si(r := input_r; a := input_a; b1 := input_b1; prec := input_prec; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L284)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4f5d4530d6164277"></a>
## `bf_asin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bf_t *` | Параметр исходного C-объявления. |
| `a` | `const bf_t *` | Параметр исходного C-объявления. |
| `prec` | `limb_t` | Параметр исходного C-объявления. |
| `flags` | `bf_flags_t` | Параметр исходного C-объявления. |

```c
int bf_asin ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\asin(r := input_r; a := input_a; prec := input_prec; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L413)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_222a546fd2c86a66"></a>
## `bf_atan`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bf_t *` | Параметр исходного C-объявления. |
| `a` | `const bf_t *` | Параметр исходного C-объявления. |
| `prec` | `limb_t` | Параметр исходного C-объявления. |
| `flags` | `bf_flags_t` | Параметр исходного C-объявления. |

```c
int bf_atan ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\atan(r := input_r; a := input_a; prec := input_prec; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L410)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c922f0bed533db98"></a>
## `bf_atan2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bf_t *` | Параметр исходного C-объявления. |
| `y` | `const bf_t *` | Параметр исходного C-объявления. |
| `x` | `const bf_t *` | Параметр исходного C-объявления. |
| `prec` | `limb_t` | Параметр исходного C-объявления. |
| `flags` | `bf_flags_t` | Параметр исходного C-объявления. |

```c
int bf_atan2 ( bf_t * r , const bf_t * y , const bf_t * x , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\atan2(r := input_r; y := input_y; x := input_x; prec := input_prec; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L411)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9f888009c89e55f5"></a>
## `bf_atof`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `bf_t *` | Параметр исходного C-объявления. |
| `str` | `const char *` | Параметр исходного C-объявления. |
| `pnext` | `const char * *` | Параметр исходного C-объявления. |
| `radix` | `int` | Параметр исходного C-объявления. |
| `prec` | `limb_t` | Параметр исходного C-объявления. |
| `flags` | `bf_flags_t` | Параметр исходного C-объявления. |

```c
int bf_atof ( bf_t * a , const char * str , const char * * pnext , int radix , limb_t prec , bf_flags_t flags )
```

вернуть показатель степени отдельно

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\atof(a := input_a; str := input_str; pnext := input_pnext; radix := input_radix; prec := input_prec; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L315) · [libbf.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L318)


<a id="method-capi_9b76c8a8c91e5e13"></a>
## `bf_atof2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bf_t *` | Параметр исходного C-объявления. |
| `pexponent` | `slimb_t *` | Параметр исходного C-объявления. |
| `str` | `const char *` | Параметр исходного C-объявления. |
| `pnext` | `const char * *` | Параметр исходного C-объявления. |
| `radix` | `int` | Параметр исходного C-объявления. |
| `prec` | `limb_t` | Параметр исходного C-объявления. |
| `flags` | `bf_flags_t` | Параметр исходного C-объявления. |

```c
int bf_atof2 ( bf_t * r , slimb_t * pexponent , const char * str , const char * * pnext , int radix , limb_t prec , bf_flags_t flags )
```

эта версия принимает prec = BF_PREC_INF и возвращает показатель системы счисления

Возврат (статус, n, опыт). 'status' — статус с плавающей запятой. 'n' — это проанализированный номер.

Если (flags & BF_ATOF_EXPONENT) и если основание системы счисления не является степенью двойки, анализируемое число равно r * (*pexComponent)^radix. В противном случае *pexComponent = 0.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\atof2(r := input_r; pexponent := input_pexponent; str := input_str; pnext := input_pnext; radix := input_radix; prec := input_prec; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.c:3148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L3148) · [libbf.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L320) · [libbf.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L322)


<a id="method-capi_1f94194f44ff425d"></a>
## `bf_can_round`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const bf_t *` | Параметр исходного C-объявления. |
| `prec` | `slimb_t` | Параметр исходного C-объявления. |
| `rnd_mode` | `bf_rnd_t` | Параметр исходного C-объявления. |
| `k` | `slimb_t` | Параметр исходного C-объявления. |

```c
int bf_can_round ( const bf_t * a , slimb_t prec , bf_rnd_t rnd_mode , slimb_t k )
```

XXX: проверьте случай, когда показатель степени будет увеличиваться за счет округления.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\can_round(a := input_a; prec := input_prec; rnd_mode := input_rnd_mode; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.c:647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L647) · [libbf.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L387)


<a id="method-capi_47bbd9dc90a56774"></a>
## `bf_clear_cache`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `bf_context_t *` | Параметр исходного C-объявления. |

```c
void bf_clear_cache ( bf_context_t * s )
```

свободная memory, выделенная для данных cache bf

**Native result:** `void`.

**Форма вызова:**

```lm2
number\real\libbf\clear_cache(s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L197) · [libbf.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L198)


<a id="method-capi_da0b7b16007e4fd2"></a>
## `bf_cmp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const bf_t *` | Параметр исходного C-объявления. |
| `b` | `const bf_t *` | Параметр исходного C-объявления. |

```c
int bf_cmp ( const bf_t * a , const bf_t * b )
```

Стандартное сравнение с плавающей запятой: возвращает 2, если один из операндов имеет значение NaN (неупорядоченный) или -1, 0, 1 , в зависимости от порядка, предполагающего -0 == +0.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\cmp(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.c:803](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L803) · [libbf.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L266)


<a id="method-capi_72d483ccc0f6925a"></a>
## `bf_cmp_eq`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const bf_t *` | Параметр исходного C-объявления. |
| `b` | `const bf_t *` | Параметр исходного C-объявления. |

```c
static inline int bf_cmp_eq ( const bf_t * a , const bf_t * b )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\cmp_eq(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L267)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6e56743d98b2dc2f"></a>
## `bf_cmp_full`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const bf_t *` | Параметр исходного C-объявления. |
| `b` | `const bf_t *` | Параметр исходного C-объявления. |

```c
int bf_cmp_full ( const bf_t * a , const bf_t * b )
```

Полный порядок: -0 < 0, NaN == NaN и NaN больше всех остальных чисел.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\cmp_full(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.c:781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L781) · [libbf.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L265)


<a id="method-capi_e0ed8d93d89cac66"></a>
## `bf_cmp_le`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const bf_t *` | Параметр исходного C-объявления. |
| `b` | `const bf_t *` | Параметр исходного C-объявления. |

```c
static inline int bf_cmp_le ( const bf_t * a , const bf_t * b )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\cmp_le(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L272)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_18388a5dd92e3c90"></a>
## `bf_cmp_lt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const bf_t *` | Параметр исходного C-объявления. |
| `b` | `const bf_t *` | Параметр исходного C-объявления. |

```c
static inline int bf_cmp_lt ( const bf_t * a , const bf_t * b )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\cmp_lt(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L277)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d932f4d8cc7c673e"></a>
## `bf_cmpu`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const bf_t *` | Параметр исходного C-объявления. |
| `b` | `const bf_t *` | Параметр исходного C-объявления. |

```c
int bf_cmpu ( const bf_t * a , const bf_t * b )
```

сравните абсолютное значение 'a' и 'b'. Верните < 0, если a < b, 0, если a = b, и > 0 в противном случае.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\cmpu(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.c:754](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L754) · [libbf.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L264)


<a id="method-capi_276b1f570ec2f057"></a>
## `bf_const_log2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `T` | `bf_t *` | Параметр исходного C-объявления. |
| `prec` | `limb_t` | Параметр исходного C-объявления. |
| `flags` | `bf_flags_t` | Параметр исходного C-объявления. |

```c
int bf_const_log2 ( bf_t * T , limb_t prec , bf_flags_t flags )
```

трансцендентные function

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\const_log2(T := input_T; prec := input_prec; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L400) · [libbf.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L401)


<a id="method-capi_2b78612ef40998b3"></a>
## `bf_const_pi`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `T` | `bf_t *` | Параметр исходного C-объявления. |
| `prec` | `limb_t` | Параметр исходного C-объявления. |
| `flags` | `bf_flags_t` | Параметр исходного C-объявления. |

```c
int bf_const_pi ( bf_t * T , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\const_pi(T := input_T; prec := input_prec; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L402)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4ed51b1f7bfdc6a8"></a>
## `bf_context_end`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `bf_context_t *` | Параметр исходного C-объявления. |

```c
void bf_context_end ( bf_context_t * s )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\real\libbf\context_end(s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L196)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6ff60e60e0353b1c"></a>
## `bf_context_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `bf_context_t *` | Параметр исходного C-объявления. |
| `realloc_func` | `bf_realloc_func_t *` | Параметр исходного C-объявления. |
| `realloc_opaque` | `void *` | Параметр исходного C-объявления. |

```c
void bf_context_init ( bf_context_t * s , bf_realloc_func_t * realloc_func , void * realloc_opaque )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\real\libbf\context_init(s := input_s; realloc_func := input_realloc_func; realloc_opaque := input_realloc_opaque)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L194)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2c50a2d45866896e"></a>
## `bf_cos`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bf_t *` | Параметр исходного C-объявления. |
| `a` | `const bf_t *` | Параметр исходного C-объявления. |
| `prec` | `limb_t` | Параметр исходного C-объявления. |
| `flags` | `bf_flags_t` | Параметр исходного C-объявления. |

```c
int bf_cos ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\cos(r := input_r; a := input_a; prec := input_prec; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L407)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_487d280ed8a51e14"></a>
## `bf_delete`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bf_t *` | Параметр исходного C-объявления. |

```c
static inline void bf_delete ( bf_t * r )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\real\libbf\delete(r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L220)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b8f10be2d77b158a"></a>
## `bf_div`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bf_t *` | Параметр исходного C-объявления. |
| `a` | `const bf_t *` | Параметр исходного C-объявления. |
| `b` | `const bf_t *` | Параметр исходного C-объявления. |
| `prec` | `limb_t` | Параметр исходного C-объявления. |
| `flags` | `bf_flags_t` | Параметр исходного C-объявления. |

```c
int bf_div ( bf_t * r , const bf_t * a , const bf_t * b , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\div(r := input_r; a := input_a; b := input_b; prec := input_prec; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L290)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1035c68376448cbb"></a>
## `bf_divrem`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `q` | `bf_t *` | Параметр исходного C-объявления. |
| `r` | `bf_t *` | Параметр исходного C-объявления. |
| `a` | `const bf_t *` | Параметр исходного C-объявления. |
| `b` | `const bf_t *` | Параметр исходного C-объявления. |
| `prec` | `limb_t` | Параметр исходного C-объявления. |
| `flags` | `bf_flags_t` | Параметр исходного C-объявления. |
| `rnd_mode` | `int` | Параметр исходного C-объявления. |

```c
int bf_divrem ( bf_t * q , bf_t * r , const bf_t * a , const bf_t * b , limb_t prec , bf_flags_t flags , int rnd_mode )
```

деление и остаток.

rnd_mode — режим округления частного. Поддерживается дополнительный режим округления BF_RND_EUCLIDIAN.

'q' — integer. 'r' округляется с помощью prec и flag (prec может быть BF_PREC_INF).

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\divrem(q := input_q; r := input_r; a := input_a; b := input_b; prec := input_prec; flags := input_flags; rnd_mode := input_rnd_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.c:1743](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L1743) · [libbf.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L292)


<a id="method-capi_9bf952830b155e9c"></a>
## `bf_exp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bf_t *` | Параметр исходного C-объявления. |
| `a` | `const bf_t *` | Параметр исходного C-объявления. |
| `prec` | `limb_t` | Параметр исходного C-объявления. |
| `flags` | `bf_flags_t` | Параметр исходного C-объявления. |

```c
int bf_exp ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\exp(r := input_r; a := input_a; prec := input_prec; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L403)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a915f313b72729a0"></a>
## `bf_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `bf_context_t *` | Параметр исходного C-объявления. |
| `ptr` | `void *` | Параметр исходного C-объявления. |

```c
static inline void bf_free ( bf_context_t * s , void * ptr )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\real\libbf\free(s := input_s; ptr := input_ptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L211)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0572138ef2b679cb"></a>
## `bf_ftoa`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `plen` | `size_t *` | Параметр исходного C-объявления. |
| `a` | `const bf_t *` | Параметр исходного C-объявления. |
| `radix` | `int` | Параметр исходного C-объявления. |
| `prec` | `limb_t` | Параметр исходного C-объявления. |
| `flags` | `bf_flags_t` | Параметр исходного C-объявления. |

```c
char * bf_ftoa ( size_t * plen , const bf_t * a , int radix , limb_t prec , bf_flags_t flags )
```

верните "Infinity" вместо "Inf" и добавьте "+" для положительных показателей

**Native result:** `char *`.

**Форма вызова:**

```lm2
number\real\libbf\ftoa(plen := input_plen; a := input_a; radix := input_radix; prec := input_prec; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L368) · [libbf.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L372)


<a id="method-capi_c6f7119684b5d039"></a>
## `bf_get_exp_bits`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `flags` | `bf_flags_t` | Параметр исходного C-объявления. |

```c
static inline int bf_get_exp_bits ( bf_flags_t flags )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\get_exp_bits(flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L152)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_db382467ffe60684"></a>
## `bf_get_exp_min`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const bf_t *` | Параметр исходного C-объявления. |

```c
slimb_t bf_get_exp_min ( const bf_t * a )
```

Возвращает e, например a=m*2^e с m нечетным integer. верните 0, если a равно нулю, бесконечно или Nan.

**Native result:** `slimb_t`.

**Форма вызова:**

```lm2
number\real\libbf\get_exp_min(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.c:1637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L1637) · [libbf.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L303)


<a id="method-capi_191ddf7f12270312"></a>
## `bf_get_fft_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pdpl` | `int *` | Параметр исходного C-объявления. |
| `pnb_mods` | `int *` | Параметр исходного C-объявления. |
| `len` | `limb_t` | Параметр исходного C-объявления. |

```c
int bf_get_fft_size ( int * pdpl , int * pnb_mods , limb_t len )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\get_fft_size(pdpl := input_pdpl; pnb_mods := input_pnb_mods; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L385)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_89460ca5a3853585"></a>
## `bf_get_float64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const bf_t *` | Параметр исходного C-объявления. |
| `pres` | `double *` | Параметр исходного C-объявления. |
| `rnd_mode` | `bf_rnd_t` | Параметр исходного C-объявления. |

```c
int bf_get_float64 ( const bf_t * a , double * pres , bf_rnd_t rnd_mode )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\get_float64(a := input_a; pres := input_pres; rnd_mode := input_rnd_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L261)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b9755024318ed55b"></a>
## `bf_get_int32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pres` | `int *` | Параметр исходного C-объявления. |
| `a` | `const bf_t *` | Параметр исходного C-объявления. |
| `flags` | `int` | Параметр исходного C-объявления. |

```c
int bf_get_int32 ( int * pres , const bf_t * a , int flags )
```

по модулю 2^n вместо насыщения. NaN и возврат бесконечности 0

Режим округления всегда BF_RNDZ. Верните BF_ST_INVALID_OP, если произошло переполнение, и 0 в противном случае.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\get_int32(pres := input_pres; a := input_a; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.c:2550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L2550) · [libbf.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L375) · [libbf.h:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L377)


<a id="method-capi_26de958ce1107171"></a>
## `bf_get_int64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pres` | `int64_t *` | Параметр исходного C-объявления. |
| `a` | `const bf_t *` | Параметр исходного C-объявления. |
| `flags` | `int` | Параметр исходного C-объявления. |

```c
int bf_get_int64 ( int64_t * pres , const bf_t * a , int flags )
```

Режим округления всегда BF_RNDZ. Верните BF_ST_OVERFLOW, если произошло переполнение, и 0 в противном случае.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\get_int64(pres := input_pres; a := input_a; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.c:2594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L2594) · [libbf.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L378)


<a id="method-capi_b8dfab4e78b286c6"></a>
## `bf_get_uint64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pres` | `uint64_t *` | Параметр исходного C-объявления. |
| `a` | `const bf_t *` | Параметр исходного C-объявления. |

```c
int bf_get_uint64 ( uint64_t * pres , const bf_t * a )
```

Режим округления всегда BF_RNDZ. Верните BF_ST_INVALID_OP, если произошло переполнение, и 0 в противном случае.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\get_uint64(pres := input_pres; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.c:2655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L2655) · [libbf.h:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L379)


<a id="method-capi_7f930b09ea096b4e"></a>
## `bf_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `bf_context_t *` | Параметр исходного C-объявления. |
| `r` | `bf_t *` | Параметр исходного C-объявления. |

```c
void bf_init ( bf_context_t * s , bf_t * r )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\real\libbf\init(s := input_s; r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L218)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_858e9215d96658f9"></a>
## `bf_is_finite`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const bf_t *` | Параметр исходного C-объявления. |

```c
static inline int bf_is_finite ( const bf_t * a )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\is_finite(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L234)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b7b6b7def5381422"></a>
## `bf_is_nan`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const bf_t *` | Параметр исходного C-объявления. |

```c
static inline int bf_is_nan ( const bf_t * a )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\is_nan(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L239)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_68347bd44ec60f0b"></a>
## `bf_is_zero`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const bf_t *` | Параметр исходного C-объявления. |

```c
static inline int bf_is_zero ( const bf_t * a )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\is_zero(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L244)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_345ed07460974413"></a>
## `bf_isqrt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `limb_t` | Параметр исходного C-объявления. |

```c
limb_t bf_isqrt ( limb_t a )
```

возвратный этаж(кв.(а))

**Native result:** `limb_t`.

**Форма вызова:**

```lm2
number\real\libbf\isqrt(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.c:1949](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L1949) · [libbf.h:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L398)


<a id="method-capi_4d061f477eb79022"></a>
## `bf_log`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bf_t *` | Параметр исходного C-объявления. |
| `a` | `const bf_t *` | Параметр исходного C-объявления. |
| `prec` | `limb_t` | Параметр исходного C-объявления. |
| `flags` | `bf_flags_t` | Параметр исходного C-объявления. |

```c
int bf_log ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\log(r := input_r; a := input_a; prec := input_prec; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L404)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6cba8d131c3a6d77"></a>
## `bf_logic_and`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bf_t *` | Параметр исходного C-объявления. |
| `a` | `const bf_t *` | Параметр исходного C-объявления. |
| `b` | `const bf_t *` | Параметр исходного C-объявления. |

```c
int bf_logic_and ( bf_t * r , const bf_t * a , const bf_t * b )
```

'a' и 'b' должны быть integer. Верните 0 или BF_ST_MEM_ERROR.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\logic_and(r := input_r; a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.c:2439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L2439) · [libbf.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L306)


<a id="method-capi_bb593c1ff96d9cfd"></a>
## `bf_logic_or`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bf_t *` | Параметр исходного C-объявления. |
| `a` | `const bf_t *` | Параметр исходного C-объявления. |
| `b` | `const bf_t *` | Параметр исходного C-объявления. |

```c
int bf_logic_or ( bf_t * r , const bf_t * a , const bf_t * b )
```

'a' и 'b' должны быть integer. Верните 0 или BF_ST_MEM_ERROR.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\logic_or(r := input_r; a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.c:2427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L2427) · [libbf.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L304)


<a id="method-capi_a4d27fb2ccb12955"></a>
## `bf_logic_xor`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bf_t *` | Параметр исходного C-объявления. |
| `a` | `const bf_t *` | Параметр исходного C-объявления. |
| `b` | `const bf_t *` | Параметр исходного C-объявления. |

```c
int bf_logic_xor ( bf_t * r , const bf_t * a , const bf_t * b )
```

'a' и 'b' должны быть integer. Верните 0 или BF_ST_MEM_ERROR.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\logic_xor(r := input_r; a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.c:2433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L2433) · [libbf.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L305)


<a id="method-capi_a9cb5a4804cd5372"></a>
## `bf_malloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `bf_context_t *` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |

```c
static inline void * bf_malloc ( bf_context_t * s , size_t size )
```

'size' должно быть != 0

**Native result:** `void *`.

**Форма вызова:**

```lm2
number\real\libbf\malloc(s := input_s; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L205) · [libbf.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L206)


<a id="method-capi_5f942455c6375ec8"></a>
## `bf_max`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `slimb_t` | Параметр исходного C-объявления. |
| `b` | `slimb_t` | Параметр исходного C-объявления. |

```c
static inline slimb_t bf_max ( slimb_t a , slimb_t b )
```

**Native result:** `slimb_t`.

**Форма вызова:**

```lm2
number\real\libbf\max(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L178)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_016aac46c700d1ac"></a>
## `bf_memcpy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bf_t *` | Параметр исходного C-объявления. |
| `a` | `const bf_t *` | Параметр исходного C-объявления. |

```c
static inline void bf_memcpy ( bf_t * r , const bf_t * a )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\real\libbf\memcpy(r := input_r; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L249)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ceea2093a7c26836"></a>
## `bf_min`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `slimb_t` | Параметр исходного C-объявления. |
| `b` | `slimb_t` | Параметр исходного C-объявления. |

```c
static inline slimb_t bf_min ( slimb_t a , slimb_t b )
```

**Native result:** `slimb_t`.

**Форма вызова:**

```lm2
number\real\libbf\min(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L186)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_adc5f17dcd68908d"></a>
## `bf_move`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bf_t *` | Параметр исходного C-объявления. |
| `a` | `bf_t *` | Параметр исходного C-объявления. |

```c
void bf_move ( bf_t * r , bf_t * a )
```

эквивалент bf_set(r, a); bf_delete(а)

**Native result:** `void`.

**Форма вызова:**

```lm2
number\real\libbf\move(r := input_r; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.c:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L317) · [libbf.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L260)


<a id="method-capi_b8b79c72bfa05c6e"></a>
## `bf_mul`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bf_t *` | Параметр исходного C-объявления. |
| `a` | `const bf_t *` | Параметр исходного C-объявления. |
| `b` | `const bf_t *` | Параметр исходного C-объявления. |
| `prec` | `limb_t` | Параметр исходного C-объявления. |
| `flags` | `bf_flags_t` | Параметр исходного C-объявления. |

```c
int bf_mul ( bf_t * r , const bf_t * a , const bf_t * b , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\mul(r := input_r; a := input_a; b := input_b; prec := input_prec; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L285)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_30083e3c852a611f"></a>
## `bf_mul_2exp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bf_t *` | Параметр исходного C-объявления. |
| `e` | `slimb_t` | Параметр исходного C-объявления. |
| `prec` | `limb_t` | Параметр исходного C-объявления. |
| `flags` | `bf_flags_t` | Параметр исходного C-объявления. |

```c
int bf_mul_2exp ( bf_t * r , slimb_t e , limb_t prec , bf_flags_t flags )
```

умножьте 'r' на 2^e

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\mul_2exp(r := input_r; e := input_e; prec := input_prec; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.c:1624](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L1624) · [libbf.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L289)


<a id="method-capi_20ae7197e6d55e04"></a>
## `bf_mul_log2_radix`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a1` | `slimb_t` | Параметр исходного C-объявления. |
| `radix` | `unsigned int` | Параметр исходного C-объявления. |
| `is_inv` | `int` | Параметр исходного C-объявления. |
| `is_ceil1` | `int` | Параметр исходного C-объявления. |

```c
slimb_t bf_mul_log2_radix ( slimb_t a1 , unsigned int radix , int is_inv , int is_ceil1 )
```

вычислить пол(a*b) или потолок(a*b) с b = log2(основание) или b=1/log2(основание). Для is_inv = 0, строгая точность не гарантируется, если основание системы счисления не является степенью двойки.

**Native result:** `slimb_t`.

**Форма вызова:**

```lm2
number\real\libbf\mul_log2_radix(a1 := input_a1; radix := input_radix; is_inv := input_is_inv; is_ceil1 := input_is_ceil1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.c:3331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L3331) · [libbf.h:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L388)


<a id="method-capi_f8d9dbe3a5deb830"></a>
## `bf_mul_pow_radix`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bf_t *` | Параметр исходного C-объявления. |
| `T` | `const bf_t *` | Параметр исходного C-объявления. |
| `radix` | `limb_t` | Параметр исходного C-объявления. |
| `expn` | `slimb_t` | Параметр исходного C-объявления. |
| `prec` | `limb_t` | Параметр исходного C-объявления. |
| `flags` | `bf_flags_t` | Параметр исходного C-объявления. |

```c
int bf_mul_pow_radix ( bf_t * r , const bf_t * T , limb_t radix , slimb_t expn , limb_t prec , bf_flags_t flags )
```

вычислить и округлить T * radix^expn.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\mul_pow_radix(r := input_r; T := input_T; radix := input_radix; expn := input_expn; prec := input_prec; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.c:2774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L2774) · [libbf.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L325)


<a id="method-capi_1c0a505e70244aa1"></a>
## `bf_mul_si`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bf_t *` | Параметр исходного C-объявления. |
| `a` | `const bf_t *` | Параметр исходного C-объявления. |
| `b1` | `int64_t` | Параметр исходного C-объявления. |
| `prec` | `limb_t` | Параметр исходного C-объявления. |
| `flags` | `bf_flags_t` | Параметр исходного C-объявления. |

```c
int bf_mul_si ( bf_t * r , const bf_t * a , int64_t b1 , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\mul_si(r := input_r; a := input_a; b1 := input_b1; prec := input_prec; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L287)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_692e7d836ebc10c9"></a>
## `bf_mul_ui`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bf_t *` | Параметр исходного C-объявления. |
| `a` | `const bf_t *` | Параметр исходного C-объявления. |
| `b1` | `uint64_t` | Параметр исходного C-объявления. |
| `prec` | `limb_t` | Параметр исходного C-объявления. |
| `flags` | `bf_flags_t` | Параметр исходного C-объявления. |

```c
int bf_mul_ui ( bf_t * r , const bf_t * a , uint64_t b1 , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\mul_ui(r := input_r; a := input_a; b1 := input_b1; prec := input_prec; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L286)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3757aac35f030522"></a>
## `bf_neg`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bf_t *` | Параметр исходного C-объявления. |

```c
static inline void bf_neg ( bf_t * r )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\real\libbf\neg(r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L229)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_af2ec6c129d47d06"></a>
## `bf_normalize_and_round`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bf_t *` | Параметр исходного C-объявления. |
| `prec1` | `limb_t` | Параметр исходного C-объявления. |
| `flags` | `bf_flags_t` | Параметр исходного C-объявления. |

```c
int bf_normalize_and_round ( bf_t * r , limb_t prec1 , bf_flags_t flags )
```

'r' должно быть конечным числом.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\normalize_and_round(r := input_r; prec1 := input_prec1; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.c:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L609) · [libbf.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L386)


<a id="method-capi_0182f6ab12e9f336"></a>
## `bf_pow`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bf_t *` | Параметр исходного C-объявления. |
| `x` | `const bf_t *` | Параметр исходного C-объявления. |
| `y` | `const bf_t *` | Параметр исходного C-объявления. |
| `prec` | `limb_t` | Параметр исходного C-объявления. |
| `flags` | `bf_flags_t` | Параметр исходного C-объявления. |

```c
int bf_pow ( bf_t * r , const bf_t * x , const bf_t * y , limb_t prec , bf_flags_t flags )
```

prec = BF_PREC_INF принимается для целых чисел x и y и y >= 0

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\pow(r := input_r; x := input_x; y := input_y; prec := input_prec; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.c:4652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L4652) · [libbf.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L406)


<a id="method-capi_e0f2b0069ed0f28b"></a>
## `bf_print_str`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `const char *` | Параметр исходного C-объявления. |
| `a` | `const bf_t *` | Параметр исходного C-объявления. |

```c
void bf_print_str ( const char * str , const bf_t * a )
```

для отладки

**Native result:** `void`.

**Форма вызова:**

```lm2
number\real\libbf\print_str(str := input_str; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.c:729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L729) · [libbf.h:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L383)


<a id="method-capi_de97c4bb9a40f8dc"></a>
## `bf_realloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `bf_context_t *` | Параметр исходного C-объявления. |
| `ptr` | `void *` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |

```c
static inline void * bf_realloc ( bf_context_t * s , void * ptr , size_t size )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
number\real\libbf\realloc(s := input_s; ptr := input_ptr; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L200)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2f8afe2a7c6198aa"></a>
## `bf_rem`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bf_t *` | Параметр исходного C-объявления. |
| `a` | `const bf_t *` | Параметр исходного C-объявления. |
| `b` | `const bf_t *` | Параметр исходного C-объявления. |
| `prec` | `limb_t` | Параметр исходного C-объявления. |
| `flags` | `bf_flags_t` | Параметр исходного C-объявления. |
| `rnd_mode` | `int` | Параметр исходного C-объявления. |

```c
int bf_rem ( bf_t * r , const bf_t * a , const bf_t * b , limb_t prec , bf_flags_t flags , int rnd_mode )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\rem(r := input_r; a := input_a; b := input_b; prec := input_prec; flags := input_flags; rnd_mode := input_rnd_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L294)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8a660ec350654cc7"></a>
## `bf_remquo`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pq` | `slimb_t *` | Параметр исходного C-объявления. |
| `r` | `bf_t *` | Параметр исходного C-объявления. |
| `a` | `const bf_t *` | Параметр исходного C-объявления. |
| `b` | `const bf_t *` | Параметр исходного C-объявления. |
| `prec` | `limb_t` | Параметр исходного C-объявления. |
| `flags` | `bf_flags_t` | Параметр исходного C-объявления. |
| `rnd_mode` | `int` | Параметр исходного C-объявления. |

```c
int bf_remquo ( slimb_t * pq , bf_t * r , const bf_t * a , const bf_t * b , limb_t prec , bf_flags_t flags , int rnd_mode )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\remquo(pq := input_pq; r := input_r; a := input_a; b := input_b; prec := input_prec; flags := input_flags; rnd_mode := input_rnd_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L296)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0817dbcfc406c738"></a>
## `bf_resize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bf_t *` | Параметр исходного C-объявления. |
| `len` | `limb_t` | Параметр исходного C-объявления. |

```c
int bf_resize ( bf_t * r , limb_t len )
```

верните 0, если OK, -1 если ошибка распределения

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\resize(r := input_r; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.c:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L211) · [libbf.h:384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L384)


<a id="method-capi_75fbac45f1fa7937"></a>
## `bf_rint`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bf_t *` | Параметр исходного C-объявления. |
| `rnd_mode` | `int` | Параметр исходного C-объявления. |

```c
int bf_rint ( bf_t * r , int rnd_mode )
```

округление до integer с бесконечной точностью

преобразовать в integer (бесконечная точность)

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\rint(r := input_r; rnd_mode := input_rnd_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.c:2317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L2317) · [libbf.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L298) · [libbf.h:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L299)


<a id="method-capi_91408160fff3fef6"></a>
## `bf_round`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bf_t *` | Параметр исходного C-объявления. |
| `prec` | `limb_t` | Параметр исходного C-объявления. |
| `flags` | `bf_flags_t` | Параметр исходного C-объявления. |

```c
int bf_round ( bf_t * r , limb_t prec , bf_flags_t flags )
```

Невозможно выполнить ошибку с BF_ST_MEM_ERROR.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\round(r := input_r; prec := input_prec; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.c:684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L684) · [libbf.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L300)


<a id="method-capi_543d821aaf9341eb"></a>
## `bf_set`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bf_t *` | Параметр исходного C-объявления. |
| `a` | `const bf_t *` | Параметр исходного C-объявления. |

```c
int bf_set ( bf_t * r , const bf_t * a )
```

вернуть 0 или BF_ST_MEM_ERROR

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\set(r := input_r; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.c:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L302) · [libbf.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L259)


<a id="method-capi_0ea20f78ba9de14b"></a>
## `bf_set_exp_bits`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `int` | Параметр исходного C-объявления. |

```c
static inline bf_flags_t bf_set_exp_bits ( int n )
```

**Native result:** `bf_flags_t`.

**Форма вызова:**

```lm2
number\real\libbf\set_exp_bits(n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L162)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0542aec3f2a72265"></a>
## `bf_set_float64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `bf_t *` | Параметр исходного C-объявления. |
| `d` | `double` | Параметр исходного C-объявления. |

```c
int bf_set_float64 ( bf_t * a , double d )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\set_float64(a := input_a; d := input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L262)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_81af920de0f98e69"></a>
## `bf_set_inf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bf_t *` | Параметр исходного C-объявления. |
| `is_neg` | `int` | Параметр исходного C-объявления. |

```c
void bf_set_inf ( bf_t * r , int is_neg )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\real\libbf\set_inf(r := input_r; is_neg := input_is_neg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L258)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5dc00a71ef0d0230"></a>
## `bf_set_nan`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bf_t *` | Параметр исходного C-объявления. |

```c
void bf_set_nan ( bf_t * r )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\real\libbf\set_nan(r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L256)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ebccf2b4e5b03801"></a>
## `bf_set_si`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bf_t *` | Параметр исходного C-объявления. |
| `a` | `int64_t` | Параметр исходного C-объявления. |

```c
int bf_set_si ( bf_t * r , int64_t a )
```

вернуть 0 или BF_ST_MEM_ERROR

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\set_si(r := input_r; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.c:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L267) · [libbf.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L255)


<a id="method-capi_e05ec20c7410f2ac"></a>
## `bf_set_ui`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bf_t *` | Параметр исходного C-объявления. |
| `a` | `uint64_t` | Параметр исходного C-объявления. |

```c
int bf_set_ui ( bf_t * r , uint64_t a )
```

вернуть 0 или BF_ST_MEM_ERROR

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\set_ui(r := input_r; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.c:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L226) · [libbf.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L254)


<a id="method-capi_efc90be011d59ffa"></a>
## `bf_set_zero`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bf_t *` | Параметр исходного C-объявления. |
| `is_neg` | `int` | Параметр исходного C-объявления. |

```c
void bf_set_zero ( bf_t * r , int is_neg )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\real\libbf\set_zero(r := input_r; is_neg := input_is_neg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L257)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9bb0678881715dc8"></a>
## `bf_sin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bf_t *` | Параметр исходного C-объявления. |
| `a` | `const bf_t *` | Параметр исходного C-объявления. |
| `prec` | `limb_t` | Параметр исходного C-объявления. |
| `flags` | `bf_flags_t` | Параметр исходного C-объявления. |

```c
int bf_sin ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\sin(r := input_r; a := input_a; prec := input_prec; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L408)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_44c211ab62339d27"></a>
## `bf_sqrt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bf_t *` | Параметр исходного C-объявления. |
| `a` | `const bf_t *` | Параметр исходного C-объявления. |
| `prec` | `limb_t` | Параметр исходного C-объявления. |
| `flags` | `bf_flags_t` | Параметр исходного C-объявления. |

```c
int bf_sqrt ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\sqrt(r := input_r; a := input_a; prec := input_prec; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L302)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_959def0550091688"></a>
## `bf_sqrtrem`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bf_t *` | Параметр исходного C-объявления. |
| `rem1` | `bf_t *` | Параметр исходного C-объявления. |
| `a` | `const bf_t *` | Параметр исходного C-объявления. |

```c
int bf_sqrtrem ( bf_t * r , bf_t * rem1 , const bf_t * a )
```

Целый квадратный корень с остатком. 'a' должно быть integer. r = Floor(sqrt(a)) и rem = a - r^2. BF_ST_INEXACT  устанавливается, если результат неточный. 'rem' может быть NULL, если остаток не нужен.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\sqrtrem(r := input_r; rem1 := input_rem1; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.c:2089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L2089) · [libbf.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L301)


<a id="method-capi_a57b85c5788a183e"></a>
## `bf_sub`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bf_t *` | Параметр исходного C-объявления. |
| `a` | `const bf_t *` | Параметр исходного C-объявления. |
| `b` | `const bf_t *` | Параметр исходного C-объявления. |
| `prec` | `limb_t` | Параметр исходного C-объявления. |
| `flags` | `bf_flags_t` | Параметр исходного C-объявления. |

```c
int bf_sub ( bf_t * r , const bf_t * a , const bf_t * b , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\sub(r := input_r; a := input_a; b := input_b; prec := input_prec; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L283)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_09b1affb58faf55d"></a>
## `bf_tan`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bf_t *` | Параметр исходного C-объявления. |
| `a` | `const bf_t *` | Параметр исходного C-объявления. |
| `prec` | `limb_t` | Параметр исходного C-объявления. |
| `flags` | `bf_flags_t` | Параметр исходного C-объявления. |

```c
int bf_tan ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\tan(r := input_r; a := input_a; prec := input_prec; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L409)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b935cc3e8bb22c57"></a>
## `bfdec_add`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bfdec_t *` | Параметр исходного C-объявления. |
| `a` | `const bfdec_t *` | Параметр исходного C-объявления. |
| `b` | `const bfdec_t *` | Параметр исходного C-объявления. |
| `prec` | `limb_t` | Параметр исходного C-объявления. |
| `flags` | `bf_flags_t` | Параметр исходного C-объявления. |

```c
int bfdec_add ( bfdec_t * r , const bfdec_t * a , const bfdec_t * b , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\bfdec_add(r := input_r; a := input_a; b := input_b; prec := input_prec; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L500)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4f2f6e001edf7d6d"></a>
## `bfdec_add_si`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bfdec_t *` | Параметр исходного C-объявления. |
| `a` | `const bfdec_t *` | Параметр исходного C-объявления. |
| `b1` | `int64_t` | Параметр исходного C-объявления. |
| `prec` | `limb_t` | Параметр исходного C-объявления. |
| `flags` | `bf_flags_t` | Параметр исходного C-объявления. |

```c
int bfdec_add_si ( bfdec_t * r , const bfdec_t * a , int64_t b1 , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\bfdec_add_si(r := input_r; a := input_a; b1 := input_b1; prec := input_prec; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L504)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0a9fc8a04ca610a5"></a>
## `bfdec_atof`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bfdec_t *` | Параметр исходного C-объявления. |
| `str` | `const char *` | Параметр исходного C-объявления. |
| `pnext` | `const char * *` | Параметр исходного C-объявления. |
| `prec` | `limb_t` | Параметр исходного C-объявления. |
| `flags` | `bf_flags_t` | Параметр исходного C-объявления. |

```c
int bfdec_atof ( bfdec_t * r , const char * str , const char * * pnext , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\bfdec_atof(r := input_r; str := input_str; pnext := input_pnext; prec := input_prec; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L523)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_68748a2e4fed1df8"></a>
## `bfdec_cmp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const bfdec_t *` | Параметр исходного C-объявления. |
| `b` | `const bfdec_t *` | Параметр исходного C-объявления. |

```c
static inline int bfdec_cmp ( const bfdec_t * a , const bfdec_t * b )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\bfdec_cmp(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L483)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_daef5b9c45617055"></a>
## `bfdec_cmp_eq`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const bfdec_t *` | Параметр исходного C-объявления. |
| `b` | `const bfdec_t *` | Параметр исходного C-объявления. |

```c
static inline int bfdec_cmp_eq ( const bfdec_t * a , const bfdec_t * b )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\bfdec_cmp_eq(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L487)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c96fa220e2ed13c5"></a>
## `bfdec_cmp_full`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const bfdec_t *` | Параметр исходного C-объявления. |
| `b` | `const bfdec_t *` | Параметр исходного C-объявления. |

```c
static inline int bfdec_cmp_full ( const bfdec_t * a , const bfdec_t * b )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\bfdec_cmp_full(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L479)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9ff606d07da55da3"></a>
## `bfdec_cmp_le`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const bfdec_t *` | Параметр исходного C-объявления. |
| `b` | `const bfdec_t *` | Параметр исходного C-объявления. |

```c
static inline int bfdec_cmp_le ( const bfdec_t * a , const bfdec_t * b )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\bfdec_cmp_le(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L491)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7c021c27ea610efb"></a>
## `bfdec_cmp_lt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const bfdec_t *` | Параметр исходного C-объявления. |
| `b` | `const bfdec_t *` | Параметр исходного C-объявления. |

```c
static inline int bfdec_cmp_lt ( const bfdec_t * a , const bfdec_t * b )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\bfdec_cmp_lt(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L495)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0eee2c75869d4b56"></a>
## `bfdec_cmpu`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const bfdec_t *` | Параметр исходного C-объявления. |
| `b` | `const bfdec_t *` | Параметр исходного C-объявления. |

```c
static inline int bfdec_cmpu ( const bfdec_t * a , const bfdec_t * b )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\bfdec_cmpu(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L475)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cf1e4849947b38bf"></a>
## `bfdec_delete`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bfdec_t *` | Параметр исходного C-объявления. |

```c
static inline void bfdec_delete ( bfdec_t * r )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\real\libbf\bfdec_delete(r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L422)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6dd19e96cf628012"></a>
## `bfdec_div`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bfdec_t *` | Параметр исходного C-объявления. |
| `a` | `const bfdec_t *` | Параметр исходного C-объявления. |
| `b` | `const bfdec_t *` | Параметр исходного C-объявления. |
| `prec` | `limb_t` | Параметр исходного C-объявления. |
| `flags` | `bf_flags_t` | Параметр исходного C-объявления. |

```c
int bfdec_div ( bfdec_t * r , const bfdec_t * a , const bfdec_t * b , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\bfdec_div(r := input_r; a := input_a; b := input_b; prec := input_prec; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L510)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_edd2de0aa5e8c2c8"></a>
## `bfdec_divrem`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `q` | `bfdec_t *` | Параметр исходного C-объявления. |
| `r` | `bfdec_t *` | Параметр исходного C-объявления. |
| `a` | `const bfdec_t *` | Параметр исходного C-объявления. |
| `b` | `const bfdec_t *` | Параметр исходного C-объявления. |
| `prec` | `limb_t` | Параметр исходного C-объявления. |
| `flags` | `bf_flags_t` | Параметр исходного C-объявления. |
| `rnd_mode` | `int` | Параметр исходного C-объявления. |

```c
int bfdec_divrem ( bfdec_t * q , bfdec_t * r , const bfdec_t * a , const bfdec_t * b , limb_t prec , bf_flags_t flags , int rnd_mode )
```

деление и остаток.

rnd_mode — режим округления частного. Поддерживается дополнительный режим округления BF_RND_EUCLIDIAN.

'q' — integer. 'r' округляется с помощью prec и flag (prec может быть BF_PREC_INF).

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\bfdec_divrem(q := input_q; r := input_r; a := input_a; b := input_b; prec := input_prec; flags := input_flags; rnd_mode := input_rnd_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.c:6923](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L6923) · [libbf.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L512)


<a id="method-capi_8cde6e90baae9fd4"></a>
## `bfdec_from_f`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bfdec_t *` | Параметр исходного C-объявления. |
| `a` | `const bf_t *` | Параметр исходного C-объявления. |
| `prec` | `limb_t` | Параметр исходного C-объявления. |
| `flags` | `bf_flags_t` | Параметр исходного C-объявления. |

```c
int bfdec_from_f ( bfdec_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

преобразовать двоичное число float в десятичное float.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\bfdec_from_f(r := input_r; a := input_a; prec := input_prec; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.c:7242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L7242) · [libbf.h:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L526)


<a id="method-capi_5e8f3d6fcfbc7438"></a>
## `bfdec_ftoa`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `plen` | `size_t *` | Параметр исходного C-объявления. |
| `a` | `const bfdec_t *` | Параметр исходного C-объявления. |
| `prec` | `limb_t` | Параметр исходного C-объявления. |
| `flags` | `bf_flags_t` | Параметр исходного C-объявления. |

```c
char * bfdec_ftoa ( size_t * plen , const bfdec_t * a , limb_t prec , bf_flags_t flags )
```

**Native result:** `char *`.

**Форма вызова:**

```lm2
number\real\libbf\bfdec_ftoa(plen := input_plen; a := input_a; prec := input_prec; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L522)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bbefd6dc01cb1250"></a>
## `bfdec_get_int32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pres` | `int *` | Параметр исходного C-объявления. |
| `a` | `const bfdec_t *` | Параметр исходного C-объявления. |

```c
int bfdec_get_int32 ( int * pres , const bfdec_t * a )
```

Режим округления всегда BF_RNDZ. Верните BF_ST_OVERFLOW, если произошло переполнение, и 0 в противном случае. Ошибка memory невозможна.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\bfdec_get_int32(pres := input_pres; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.c:7136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L7136) · [libbf.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L519)


<a id="method-capi_260405adae2be8c3"></a>
## `bfdec_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `bf_context_t *` | Параметр исходного C-объявления. |
| `r` | `bfdec_t *` | Параметр исходного C-объявления. |

```c
static inline void bfdec_init ( bf_context_t * s , bfdec_t * r )
```

десятичная с плавающей запятой

**Native result:** `void`.

**Форма вызова:**

```lm2
number\real\libbf\bfdec_init(s := input_s; r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L416) · [libbf.h:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L418)


<a id="method-capi_1c24b4caa6fbd56d"></a>
## `bfdec_is_finite`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const bfdec_t *` | Параметр исходного C-объявления. |

```c
static inline int bfdec_is_finite ( const bfdec_t * a )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\bfdec_is_finite(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L432)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_99e98c85bda73cb1"></a>
## `bfdec_is_nan`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const bfdec_t *` | Параметр исходного C-объявления. |

```c
static inline int bfdec_is_nan ( const bfdec_t * a )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\bfdec_is_nan(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L437)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_63cae543134b0467"></a>
## `bfdec_is_zero`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const bfdec_t *` | Параметр исходного C-объявления. |

```c
static inline int bfdec_is_zero ( const bfdec_t * a )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\bfdec_is_zero(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L442)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cc9862ef86beeb78"></a>
## `bfdec_memcpy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bfdec_t *` | Параметр исходного C-объявления. |
| `a` | `const bfdec_t *` | Параметр исходного C-объявления. |

```c
static inline void bfdec_memcpy ( bfdec_t * r , const bfdec_t * a )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\real\libbf\bfdec_memcpy(r := input_r; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L447)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_479c50cc8742a857"></a>
## `bfdec_move`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bfdec_t *` | Параметр исходного C-объявления. |
| `a` | `bfdec_t *` | Параметр исходного C-объявления. |

```c
static inline void bfdec_move ( bfdec_t * r , bfdec_t * a )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\real\libbf\bfdec_move(r := input_r; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L471)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f0bdfa54c8acb96c"></a>
## `bfdec_mul`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bfdec_t *` | Параметр исходного C-объявления. |
| `a` | `const bfdec_t *` | Параметр исходного C-объявления. |
| `b` | `const bfdec_t *` | Параметр исходного C-объявления. |
| `prec` | `limb_t` | Параметр исходного C-объявления. |
| `flags` | `bf_flags_t` | Параметр исходного C-объявления. |

```c
int bfdec_mul ( bfdec_t * r , const bfdec_t * a , const bfdec_t * b , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\bfdec_mul(r := input_r; a := input_a; b := input_b; prec := input_prec; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L506)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8d9f06075530acf5"></a>
## `bfdec_mul_si`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bfdec_t *` | Параметр исходного C-объявления. |
| `a` | `const bfdec_t *` | Параметр исходного C-объявления. |
| `b1` | `int64_t` | Параметр исходного C-объявления. |
| `prec` | `limb_t` | Параметр исходного C-объявления. |
| `flags` | `bf_flags_t` | Параметр исходного C-объявления. |

```c
int bfdec_mul_si ( bfdec_t * r , const bfdec_t * a , int64_t b1 , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\bfdec_mul_si(r := input_r; a := input_a; b1 := input_b1; prec := input_prec; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L508)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ec0d3338f87c168e"></a>
## `bfdec_neg`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bfdec_t *` | Параметр исходного C-объявления. |

```c
static inline void bfdec_neg ( bfdec_t * r )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\real\libbf\bfdec_neg(r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L427)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2b573dc88d5868fd"></a>
## `bfdec_normalize_and_round`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bfdec_t *` | Параметр исходного C-объявления. |
| `prec1` | `limb_t` | Параметр исходного C-объявления. |
| `flags` | `bf_flags_t` | Параметр исходного C-объявления. |

```c
int bfdec_normalize_and_round ( bfdec_t * r , limb_t prec1 , bf_flags_t flags )
```

'r' должно быть конечным числом. Невозможно выполнить ошибку с BF_ST_MEM_ERROR.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\bfdec_normalize_and_round(r := input_r; prec1 := input_prec1; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.c:6508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L6508) · [libbf.h:535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L535)


<a id="method-capi_e451b242b811ff66"></a>
## `bfdec_pow_ui`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bfdec_t *` | Параметр исходного C-объявления. |
| `a` | `const bfdec_t *` | Параметр исходного C-объявления. |
| `b` | `limb_t` | Параметр исходного C-объявления. |

```c
int bfdec_pow_ui ( bfdec_t * r , const bfdec_t * a , limb_t b )
```

степень до integer с бесконечной точностью

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\bfdec_pow_ui(r := input_r; a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.c:7185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L7185) · [libbf.h:520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L520)


<a id="method-capi_d518c77c391450a3"></a>
## `bfdec_print_str`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `const char *` | Параметр исходного C-объявления. |
| `a` | `const bfdec_t *` | Параметр исходного C-объявления. |

```c
void bfdec_print_str ( const char * str , const bfdec_t * a )
```

для отладки

**Native result:** `void`.

**Форма вызова:**

```lm2
number\real\libbf\bfdec_print_str(str := input_str; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.c:6251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L6251) · [libbf.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L530)


<a id="method-capi_5db9bb540f23fe41"></a>
## `bfdec_rem`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bfdec_t *` | Параметр исходного C-объявления. |
| `a` | `const bfdec_t *` | Параметр исходного C-объявления. |
| `b` | `const bfdec_t *` | Параметр исходного C-объявления. |
| `prec` | `limb_t` | Параметр исходного C-объявления. |
| `flags` | `bf_flags_t` | Параметр исходного C-объявления. |
| `rnd_mode` | `int` | Параметр исходного C-объявления. |

```c
int bfdec_rem ( bfdec_t * r , const bfdec_t * a , const bfdec_t * b , limb_t prec , bf_flags_t flags , int rnd_mode )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\bfdec_rem(r := input_r; a := input_a; b := input_b; prec := input_prec; flags := input_flags; rnd_mode := input_rnd_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L514)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_420dd0ba183f77a4"></a>
## `bfdec_resize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bfdec_t *` | Параметр исходного C-объявления. |
| `len` | `limb_t` | Параметр исходного C-объявления. |

```c
static inline int bfdec_resize ( bfdec_t * r , limb_t len )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\bfdec_resize(r := input_r; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L531)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a50ce035e8b8625f"></a>
## `bfdec_rint`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bfdec_t *` | Параметр исходного C-объявления. |
| `rnd_mode` | `int` | Параметр исходного C-объявления. |

```c
int bfdec_rint ( bfdec_t * r , int rnd_mode )
```

преобразовать в integer (бесконечная точность)

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\bfdec_rint(r := input_r; rnd_mode := input_rnd_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.c:7048](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L7048) · [libbf.h:516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L516)


<a id="method-capi_4e67051435674471"></a>
## `bfdec_round`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bfdec_t *` | Параметр исходного C-объявления. |
| `prec` | `limb_t` | Параметр исходного C-объявления. |
| `flags` | `bf_flags_t` | Параметр исходного C-объявления. |

```c
int bfdec_round ( bfdec_t * r , limb_t prec , bf_flags_t flags )
```

Невозможно выполнить ошибку с BF_ST_MEM_ERROR.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\bfdec_round(r := input_r; prec := input_prec; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.c:6500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L6500) · [libbf.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L518)


<a id="method-capi_3e68d59ab265b450"></a>
## `bfdec_set`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bfdec_t *` | Параметр исходного C-объявления. |
| `a` | `const bfdec_t *` | Параметр исходного C-объявления. |

```c
static inline int bfdec_set ( bfdec_t * r , const bfdec_t * a )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\bfdec_set(r := input_r; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L467)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d223ca9914128778"></a>
## `bfdec_set_inf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bfdec_t *` | Параметр исходного C-объявления. |
| `is_neg` | `int` | Параметр исходного C-объявления. |

```c
static inline void bfdec_set_inf ( bfdec_t * r , int is_neg )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\real\libbf\bfdec_set_inf(r := input_r; is_neg := input_is_neg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L463)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9dac58158323e931"></a>
## `bfdec_set_nan`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bfdec_t *` | Параметр исходного C-объявления. |

```c
static inline void bfdec_set_nan ( bfdec_t * r )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\real\libbf\bfdec_set_nan(r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L455)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7991ddc3b763cefa"></a>
## `bfdec_set_si`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bfdec_t *` | Параметр исходного C-объявления. |
| `a` | `int64_t` | Параметр исходного C-объявления. |

```c
int bfdec_set_si ( bfdec_t * r , int64_t a )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\bfdec_set_si(r := input_r; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L453)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cf16cf534f9875f5"></a>
## `bfdec_set_ui`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bfdec_t *` | Параметр исходного C-объявления. |
| `a` | `uint64_t` | Параметр исходного C-объявления. |

```c
int bfdec_set_ui ( bfdec_t * r , uint64_t a )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\bfdec_set_ui(r := input_r; a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L452)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_84db3940ff82e735"></a>
## `bfdec_set_zero`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bfdec_t *` | Параметр исходного C-объявления. |
| `is_neg` | `int` | Параметр исходного C-объявления. |

```c
static inline void bfdec_set_zero ( bfdec_t * r , int is_neg )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\real\libbf\bfdec_set_zero(r := input_r; is_neg := input_is_neg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L459)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a9964ff9e4118428"></a>
## `bfdec_sqrt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bfdec_t *` | Параметр исходного C-объявления. |
| `a` | `const bfdec_t *` | Параметр исходного C-объявления. |
| `prec` | `limb_t` | Параметр исходного C-объявления. |
| `flags` | `bf_flags_t` | Параметр исходного C-объявления. |

```c
int bfdec_sqrt ( bfdec_t * r , const bfdec_t * a , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\bfdec_sqrt(r := input_r; a := input_a; prec := input_prec; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L517)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4d2a7af96201d181"></a>
## `bfdec_sub`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bfdec_t *` | Параметр исходного C-объявления. |
| `a` | `const bfdec_t *` | Параметр исходного C-объявления. |
| `b` | `const bfdec_t *` | Параметр исходного C-объявления. |
| `prec` | `limb_t` | Параметр исходного C-объявления. |
| `flags` | `bf_flags_t` | Параметр исходного C-объявления. |

```c
int bfdec_sub ( bfdec_t * r , const bfdec_t * a , const bfdec_t * b , limb_t prec , bf_flags_t flags )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\bfdec_sub(r := input_r; a := input_a; b := input_b; prec := input_prec; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L502)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4fba6d3872f296b5"></a>
## `bfdec_to_f`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `bf_t *` | Параметр исходного C-объявления. |
| `a` | `const bfdec_t *` | Параметр исходного C-объявления. |
| `prec` | `limb_t` | Параметр исходного C-объявления. |
| `flags` | `bf_flags_t` | Параметр исходного C-объявления. |

```c
int bfdec_to_f ( bf_t * r , const bfdec_t * a , limb_t prec , bf_flags_t flags )
```

преобразовать десятичное число float в двоичное float.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\bfdec_to_f(r := input_r; a := input_a; prec := input_prec; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.c:7216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L7216) · [libbf.h:525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L525)


<a id="method-capi_50ad8168b6ceb3ba"></a>
## `clamp_int`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `val` | `int` | Параметр исходного C-объявления. |
| `min_val` | `int` | Параметр исходного C-объявления. |
| `max_val` | `int` | Параметр исходного C-объявления. |

```c
static inline int clamp_int ( int val , int min_val , int max_val )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\clamp_int(val := input_val; min_val := input_min_val; max_val := input_max_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cutils.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L77)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a78e57fb2a55e230"></a>
## `clz32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `unsigned int` | Параметр исходного C-объявления. |

```c
static inline int clz32 ( unsigned int a )
```

предупреждение: не определено, если a = 0

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\clz32(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cutils.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L87) · [cutils.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L88)


<a id="method-capi_94c0b73bb37c7b47"></a>
## `clz64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `uint64_t` | Параметр исходного C-объявления. |

```c
static inline int clz64 ( uint64_t a )
```

предупреждение: не определено, если a = 0

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\clz64(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cutils.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L93) · [cutils.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L94)


<a id="method-capi_aa932435fa2a5e51"></a>
## `ctz32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `unsigned int` | Параметр исходного C-объявления. |

```c
static inline int ctz32 ( unsigned int a )
```

предупреждение: не определено, если a = 0

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\ctz32(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cutils.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L99) · [cutils.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L100)


<a id="method-capi_94c5bffbfa030b78"></a>
## `ctz64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `uint64_t` | Параметр исходного C-объявления. |

```c
static inline int ctz64 ( uint64_t a )
```

предупреждение: не определено, если a = 0

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\ctz64(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cutils.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L105) · [cutils.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L106)


<a id="method-capi_daeafcb0e886021c"></a>
## `dbuf_error`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `DynBuf *` | Параметр исходного C-объявления. |

```c
static inline BOOL dbuf_error ( DynBuf * s )
```

**Native result:** `BOOL`.

**Форма вызова:**

```lm2
number\real\libbf\dbuf_error(s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cutils.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L168)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_24734d37f4d63c22"></a>
## `dbuf_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `DynBuf *` | Параметр исходного C-объявления. |

```c
void dbuf_free ( DynBuf * s )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\real\libbf\dbuf_free(s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cutils.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L167)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b6e8d4bacefbee34"></a>
## `dbuf_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `DynBuf *` | Параметр исходного C-объявления. |

```c
void dbuf_init ( DynBuf * s )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\real\libbf\dbuf_init(s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cutils.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L150)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_37d4e8eb69b291fe"></a>
## `dbuf_init2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `DynBuf *` | Параметр исходного C-объявления. |
| `opaque` | `void *` | Параметр исходного C-объявления. |
| `realloc_func` | `DynBufReallocFunc *` | Параметр исходного C-объявления. |

```c
void dbuf_init2 ( DynBuf * s , void * opaque , DynBufReallocFunc * realloc_func )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\real\libbf\dbuf_init2(s := input_s; opaque := input_opaque; realloc_func := input_realloc_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cutils.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L151)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cc04122f1d3d5c9e"></a>
## `dbuf_printf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `DynBuf *` | Параметр исходного C-объявления. |
| `fmt` | `const char *` | Параметр исходного C-объявления. |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
int __attribute__ ( ( format ( printf , 2 , 3 ) ) ) dbuf_printf ( DynBuf * s , const char * fmt , ... )
```

**Native result:** `int )`.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.; Результат: несбалансированное объявление C

Источник: [cutils.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L165)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_db5f88b4de481195"></a>
## `dbuf_put`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `DynBuf *` | Параметр исходного C-объявления. |
| `data` | `const uint8_t *` | Параметр исходного C-объявления. |
| `len` | `size_t` | Параметр исходного C-объявления. |

```c
int dbuf_put ( DynBuf * s , const uint8_t * data , size_t len )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\dbuf_put(s := input_s; data := input_data; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cutils.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L154)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d587c69df2190991"></a>
## `dbuf_put_u16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `DynBuf *` | Параметр исходного C-объявления. |
| `val` | `uint16_t` | Параметр исходного C-объявления. |

```c
static inline int dbuf_put_u16 ( DynBuf * s , uint16_t val )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\dbuf_put_u16(s := input_s; val := input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cutils.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L161)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9d21cf271e0c05b3"></a>
## `dbuf_put_u32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `DynBuf *` | Параметр исходного C-объявления. |
| `val` | `uint32_t` | Параметр исходного C-объявления. |

```c
static inline int dbuf_put_u32 ( DynBuf * s , uint32_t val )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\dbuf_put_u32(s := input_s; val := input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cutils.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L157)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4db99230635cbedd"></a>
## `dbuf_putc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `DynBuf *` | Параметр исходного C-объявления. |
| `c` | `uint8_t` | Параметр исходного C-объявления. |

```c
int dbuf_putc ( DynBuf * s , uint8_t c )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\dbuf_putc(s := input_s; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cutils.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L155)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f5a681b15b72a573"></a>
## `dbuf_putstr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `DynBuf *` | Параметр исходного C-объявления. |
| `str` | `const char *` | Параметр исходного C-объявления. |

```c
int dbuf_putstr ( DynBuf * s , const char * str )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\dbuf_putstr(s := input_s; str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cutils.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L156)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ba894702a7d1b1cf"></a>
## `dbuf_realloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `DynBuf *` | Параметр исходного C-объявления. |
| `new_size` | `size_t` | Параметр исходного C-объявления. |

```c
int dbuf_realloc ( DynBuf * s , size_t new_size )
```

вернуть < 0, если ошибка

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\dbuf_realloc(s := input_s; new_size := input_new_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cutils.c:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.c#L160) · [cutils.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L152)


<a id="method-capi_089d2c3ccf35cb00"></a>
## `dbuf_write`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `DynBuf *` | Параметр исходного C-объявления. |
| `offset` | `size_t` | Параметр исходного C-объявления. |
| `data` | `const uint8_t *` | Параметр исходного C-объявления. |
| `len` | `size_t` | Параметр исходного C-объявления. |

```c
int dbuf_write ( DynBuf * s , size_t offset , const uint8_t * data , size_t len )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\dbuf_write(s := input_s; offset := input_offset; data := input_data; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cutils.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L153)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b2b9719a77e881b7"></a>
## `get_u16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tab` | `const uint8_t *` | Параметр исходного C-объявления. |

```c
static inline uint32_t get_u16 ( const uint8_t * tab )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\real\libbf\get_u16(tab := input_tab)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cutils.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L129)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a1bf1a3f0c71b441"></a>
## `get_u32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tab` | `const uint8_t *` | Параметр исходного C-объявления. |

```c
static inline uint32_t get_u32 ( const uint8_t * tab )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\real\libbf\get_u32(tab := input_tab)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cutils.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L119)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e2197016912d4fff"></a>
## `max_int`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `int` | Параметр исходного C-объявления. |
| `b` | `int` | Параметр исходного C-объявления. |

```c
static inline int max_int ( int a , int b )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\max_int(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cutils.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L61)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5b4d32ac5267f622"></a>
## `min_int`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `int` | Параметр исходного C-объявления. |
| `b` | `int` | Параметр исходного C-объявления. |

```c
static inline int min_int ( int a , int b )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\min_int(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cutils.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L69)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8312182933c41b88"></a>
## `mp_add`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `res` | `limb_t *` | Параметр исходного C-объявления. |
| `op1` | `const limb_t *` | Параметр исходного C-объявления. |
| `op2` | `const limb_t *` | Параметр исходного C-объявления. |
| `n` | `limb_t` | Параметр исходного C-объявления. |
| `carry` | `limb_t` | Параметр исходного C-объявления. |

```c
limb_t mp_add ( limb_t * res , const limb_t * op1 , const limb_t * op2 , limb_t n , limb_t carry )
```

**Native result:** `limb_t`.

**Форма вызова:**

```lm2
number\real\libbf\mp_add(res := input_res; op1 := input_op1; op2 := input_op2; n := input_n; carry := input_carry)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L393)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f6eec8629a9d1111"></a>
## `mp_add_ui`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tab` | `limb_t *` | Параметр исходного C-объявления. |
| `b` | `limb_t` | Параметр исходного C-объявления. |
| `n` | `size_t` | Параметр исходного C-объявления. |

```c
limb_t mp_add_ui ( limb_t * tab , limb_t b , size_t n )
```

**Native result:** `limb_t`.

**Форма вызова:**

```lm2
number\real\libbf\mp_add_ui(tab := input_tab; b := input_b; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L395)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cdfa10d0667a4a68"></a>
## `mp_mul`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `bf_context_t *` | Параметр исходного C-объявления. |
| `result` | `limb_t *` | Параметр исходного C-объявления. |
| `op1` | `const limb_t *` | Параметр исходного C-объявления. |
| `op1_size` | `limb_t` | Параметр исходного C-объявления. |
| `op2` | `const limb_t *` | Параметр исходного C-объявления. |
| `op2_size` | `limb_t` | Параметр исходного C-объявления. |

```c
int mp_mul ( bf_context_t * s , limb_t * result , const limb_t * op1 , limb_t op1_size , const limb_t * op2 , limb_t op2_size )
```

XXX: измените API, чтобы можно было распределить результат.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\mp_mul(s := input_s; result := input_result; op1 := input_op1; op1_size := input_op1_size; op2 := input_op2; op2_size := input_op2_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.c:1193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L1193) · [libbf.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L390)


<a id="method-capi_5bbfe1a319d1ffab"></a>
## `mp_print_str`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `const char *` | Параметр исходного C-объявления. |
| `tab` | `const limb_t *` | Параметр исходного C-объявления. |
| `n` | `limb_t` | Параметр исходного C-объявления. |

```c
void mp_print_str ( const char * str , const limb_t * tab , limb_t n )
```

следующие function экспортируются только для тестирования.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\real\libbf\mp_print_str(str := input_str; tab := input_tab; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L381) · [libbf.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L382)


<a id="method-capi_e648f88c0ca0576a"></a>
## `mp_recip`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `bf_context_t *` | Параметр исходного C-объявления. |
| `tabr` | `limb_t *` | Параметр исходного C-объявления. |
| `taba` | `const limb_t *` | Параметр исходного C-объявления. |
| `n` | `limb_t` | Параметр исходного C-объявления. |

```c
int mp_recip ( bf_context_t * s , limb_t * tabr , const limb_t * taba , limb_t n )
```

вычислите r=B^(2*n)/a, например a*r < B^(2*n) < a*r + 2 с n >= 1. 'a' has n конечностей с a[n-1] >= B/2 и 'r' имеет n+1 ветвей с r[n] = 1.

См. «Современная компьютерная арифметика» Ричарда П. Брента и Пола Циммермана, алгоритм 3.5.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\mp_recip(s := input_s; tabr := input_tabr; taba := input_taba; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.c:1362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L1362) · [libbf.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L397)


<a id="method-capi_f9f1ec93d6bc034e"></a>
## `mp_sqrtrem`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `bf_context_t *` | Параметр исходного C-объявления. |
| `tabs` | `limb_t *` | Параметр исходного C-объявления. |
| `taba` | `limb_t *` | Параметр исходного C-объявления. |
| `n` | `limb_t` | Параметр исходного C-объявления. |

```c
int mp_sqrtrem ( bf_context_t * s , limb_t * tabs , limb_t * taba , limb_t n )
```

Алгоритм из статьи "Karatsuba Square Root" Пола Циммермана, вдохновленный его реализацией GMP.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\mp_sqrtrem(s := input_s; tabs := input_tabs; taba := input_taba; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [libbf.c:2067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L2067) · [libbf.h:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L396)


<a id="method-capi_4700be90f5073a78"></a>
## `pstrcat`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `char *` | Параметр исходного C-объявления. |
| `buf_size` | `int` | Параметр исходного C-объявления. |
| `s` | `const char *` | Параметр исходного C-объявления. |

```c
char * pstrcat ( char * buf , int buf_size , const char * s )
```

strcat и обрезать.

**Native result:** `char *`.

**Форма вызова:**

```lm2
number\real\libbf\pstrcat(buf := input_buf; buf_size := input_buf_size; s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cutils.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.c#L47) · [cutils.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L58)


<a id="method-capi_4b70cc672378faa6"></a>
## `pstrcpy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `char *` | Параметр исходного C-объявления. |
| `buf_size` | `int` | Параметр исходного C-объявления. |
| `str` | `const char *` | Параметр исходного C-объявления. |

```c
void pstrcpy ( char * buf , int buf_size , const char * str )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\real\libbf\pstrcpy(buf := input_buf; buf_size := input_buf_size; str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cutils.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L57)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1de74354ee1a02fa"></a>
## `put_u16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tab` | `uint8_t *` | Параметр исходного C-объявления. |
| `val` | `uint16_t` | Параметр исходного C-объявления. |

```c
static inline void put_u16 ( uint8_t * tab , uint16_t val )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\real\libbf\put_u16(tab := input_tab; val := input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cutils.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L134)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f06e09c4c96a910f"></a>
## `put_u32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tab` | `uint8_t *` | Параметр исходного C-объявления. |
| `val` | `uint32_t` | Параметр исходного C-объявления. |

```c
static inline void put_u32 ( uint8_t * tab , uint32_t val )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\real\libbf\put_u32(tab := input_tab; val := input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cutils.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L124)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e4216f6ad082ba4b"></a>
## `strstart`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `const char *` | Параметр исходного C-объявления. |
| `val` | `const char *` | Параметр исходного C-объявления. |
| `ptr` | `const char * *` | Параметр исходного C-объявления. |

```c
int strstart ( const char * str , const char * val , const char * * ptr )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\strstart(str := input_str; val := input_val; ptr := input_ptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cutils.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L59)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d828f607eb066697"></a>
## `unicode_from_utf8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `const uint8_t *` | Параметр исходного C-объявления. |
| `max_len` | `int` | Параметр исходного C-объявления. |
| `pp` | `const uint8_t * *` | Параметр исходного C-объявления. |

```c
int unicode_from_utf8 ( const uint8_t * p , int max_len , const uint8_t * * pp )
```

верните -1 в случае ошибки. *pp в этом случае не обновляется. max_len должен быть >= 1.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\unicode_from_utf8(p := input_p; max_len := input_max_len; pp := input_pp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cutils.c:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.c#L102) · [cutils.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L176)


<a id="method-capi_d7e23a9e8940c7b4"></a>
## `unicode_to_utf8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `uint8_t *` | Параметр исходного C-объявления. |
| `c` | `unsigned int` | Параметр исходного C-объявления. |

```c
int unicode_to_utf8 ( uint8_t * buf , unsigned int c )
```

Примечание. Закодировано не более bit 21. Выводится не более UTF8_CHAR_LEN_MAX byte.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libbf\unicode_to_utf8(buf := input_buf; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [cutils.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.c#L73) · [cutils.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L175)
