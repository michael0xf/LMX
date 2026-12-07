# numeric_extra:imath — справка по методам

Закреплённая версия исходников: `snapshot b7271d046214`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_ceb94e7caef29233"></a>
## `MP_ALLOC`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `Z` | `mp_int` | Параметр исходного C-объявления. |

```c
static inline mp_size MP_ALLOC ( mp_int Z )
```

**Native result:** `mp_size`.

**Форма вызова:**

```lm2
number\bigint\imath\MP_ALLOC(Z := input_Z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:67](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L67)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6c029f92d5d97c0f"></a>
## `MP_DENOM_P`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `Q` | `mp_rat` | Параметр исходного C-объявления. |

```c
static inline mp_int MP_DENOM_P ( mp_rat Q )
```

Вернуть pointer на знаменатель.

**Native result:** `mp_int`.

**Форма вызова:**

```lm2
number\bigint\imath\MP_DENOM_P(Q := input_Q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imrat.h:46](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L46) · [imrat.h:47](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L47)


<a id="method-capi_cf43fab1583f7689"></a>
## `MP_DIGITS`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `Z` | `mp_int` | Параметр исходного C-объявления. |

```c
static inline mp_digit * MP_DIGITS ( mp_int Z )
```

**Native result:** `mp_digit *`.

**Форма вызова:**

```lm2
number\bigint\imath\MP_DIGITS(Z := input_Z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:66](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2066ad8a01c5a038"></a>
## `MP_NUMER_P`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `Q` | `mp_rat` | Параметр исходного C-объявления. |

```c
static inline mp_int MP_NUMER_P ( mp_rat Q )
```

Вернуть pointer на числитель.

**Native result:** `mp_int`.

**Форма вызова:**

```lm2
number\bigint\imath\MP_NUMER_P(Q := input_Q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imrat.h:43](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L43) · [imrat.h:44](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L44)


<a id="method-capi_0241d12befccdc4d"></a>
## `MP_SIGN`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `Z` | `mp_int` | Параметр исходного C-объявления. |

```c
static inline mp_sign MP_SIGN ( mp_int Z )
```

**Native result:** `mp_sign`.

**Форма вызова:**

```lm2
number\bigint\imath\MP_SIGN(Z := input_Z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:69](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L69)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8259ec6d432ff155"></a>
## `MP_USED`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `Z` | `mp_int` | Параметр исходного C-объявления. |

```c
static inline mp_size MP_USED ( mp_int Z )
```

**Native result:** `mp_size`.

**Форма вызова:**

```lm2
number\bigint\imath\MP_USED(Z := input_Z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:68](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L68)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_61613ec43d1f13c1"></a>
## `mp_error_string`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `res` | `mp_result` | Параметр исходного C-объявления. |

```c
const char * mp_error_string ( mp_result res )
```

Возвращает pointer на короткую, удобочитаемую string с нулевым завершением, описывающую `res`. Возвращаемая string статически выделяется и не может быть освобождена вызывающей стороной.

**Native result:** `const char *`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_error_string(res := input_res)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:414](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L414) · [imath.h:417](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L417)


<a id="method-capi_31a805f6f25f2a2e"></a>
## `mp_int_abs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int` | Параметр исходного C-объявления. |
| `c` | `mp_int` | Параметр исходного C-объявления. |

```c
mp_result mp_int_abs ( mp_int a , mp_int c )
```

Устанавливает `c` в абсолютное значение `a`.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_abs(a := input_a; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:159](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L159) · [imath.h:160](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L160)


<a id="method-capi_8c73713c543b2e41"></a>
## `mp_int_add`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int` | Параметр исходного C-объявления. |
| `b` | `mp_int` | Параметр исходного C-объявления. |
| `c` | `mp_int` | Параметр исходного C-объявления. |

```c
mp_result mp_int_add ( mp_int a , mp_int b , mp_int c )
```

Устанавливает `c` в сумму `a` и `b`.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_add(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:165](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L165) · [imath.h:166](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L166)


<a id="method-capi_6c32e66a4cd2e18c"></a>
## `mp_int_add_value`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int` | Параметр исходного C-объявления. |
| `value` | `mp_small` | Параметр исходного C-объявления. |
| `c` | `mp_int` | Параметр исходного C-объявления. |

```c
mp_result mp_int_add_value ( mp_int a , mp_small value , mp_int c )
```

Устанавливает `c` в сумму `a` и `value`.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_add_value(a := input_a; value := input_value; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:168](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L168) · [imath.h:169](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L169)


<a id="method-capi_5d2ffadd6783e2b3"></a>
## `mp_int_alloc`

### Аргументы

Без аргументов.

```c
mp_int mp_int_alloc ( void )
```

Выделяет в heap новый `mpz_t` с нулевым значением, возвращая NULL в случае ошибки. Единственная возможная ошибка — нехватка memory.

**Native result:** `mp_int`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_alloc()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [imath.h:117](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L117) · [imath.h:119](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L119)


<a id="method-capi_4d775b35e5bd191f"></a>
## `mp_int_binary_len`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `mp_int` | Параметр исходного C-объявления. |

```c
mp_size mp_int_binary_len ( mp_int z )
```

Возвращает количество byte, представляющих `z` в дополнительном двоичном файле 2.

**Native result:** `mp_size`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_binary_len(z := input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:391](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L391) · [imath.h:392](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L392)


<a id="method-capi_f6555e5f00705415"></a>
## `mp_int_clear`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `mp_int` | Параметр исходного C-объявления. |

```c
void mp_int_clear ( mp_int z )
```

Освобождает storage, используемое `z`.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_clear(z := input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:142](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L142) · [imath.h:143](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L143)


<a id="method-capi_28ef9e3874b200d0"></a>
## `mp_int_compare`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int` | Параметр исходного C-объявления. |
| `b` | `mp_int` | Параметр исходного C-объявления. |

```c
int mp_int_compare ( mp_int a , mp_int b )
```

Возвращает компаратор `a` и `b`.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_compare(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:232](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L232) · [imath.h:233](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L233)


<a id="method-capi_58741ae668a8c73a"></a>
## `mp_int_compare_unsigned`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int` | Параметр исходного C-объявления. |
| `b` | `mp_int` | Параметр исходного C-объявления. |

```c
int mp_int_compare_unsigned ( mp_int a , mp_int b )
```

Возвращает компаратор величин `a` и `b`, независимо от их знаков. Ни `a`, ни `b` не изменяются при сравнении.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_compare_unsigned(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:235](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L235) · [imath.h:237](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L237)


<a id="method-capi_ed591dcb02fc1dd1"></a>
## `mp_int_compare_uvalue`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `mp_int` | Параметр исходного C-объявления. |
| `uv` | `mp_usmall` | Параметр исходного C-объявления. |

```c
int mp_int_compare_uvalue ( mp_int z , mp_usmall uv )
```

Возвращает компаратор `z` и unsigned значения `uv`.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_compare_uvalue(z := input_z; uv := input_uv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:245](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L245) · [imath.h:246](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L246)


<a id="method-capi_49f432690079a7f5"></a>
## `mp_int_compare_value`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `mp_int` | Параметр исходного C-объявления. |
| `v` | `mp_small` | Параметр исходного C-объявления. |

```c
int mp_int_compare_value ( mp_int z , mp_small v )
```

Возвращает компаратор `z` и значения со знаком `v`.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_compare_value(z := input_z; v := input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:242](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L242) · [imath.h:243](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L243)


<a id="method-capi_c005a5e48cc4df6e"></a>
## `mp_int_compare_zero`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `mp_int` | Параметр исходного C-объявления. |

```c
int mp_int_compare_zero ( mp_int z )
```

Возвращает компаратор `z` и нуля.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_compare_zero(z := input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:239](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L239) · [imath.h:240](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L240)


<a id="method-capi_d243b2a5a275e3e0"></a>
## `mp_int_copy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int` | Параметр исходного C-объявления. |
| `c` | `mp_int` | Параметр исходного C-объявления. |

```c
mp_result mp_int_copy ( mp_int a , mp_int c )
```

Заменяет значение `c` копией значения `a`. Новая memory не выделяется, если `a` не имеет более значащих цифр, чем выделено `c`.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_copy(a := input_a; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:149](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L149) · [imath.h:151](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L151)


<a id="method-capi_4035b2b0b90684c3"></a>
## `mp_int_count_bits`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `mp_int` | Параметр исходного C-объявления. |

```c
mp_size mp_int_count_bits ( mp_int z )
```

Возвращает количество значащих bit в `z`.

**Native result:** `mp_size`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_count_bits(z := input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:368](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L368) · [imath.h:369](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L369)


<a id="method-capi_c4a5d88c5d657b33"></a>
## `mp_int_default_precision`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ndigits` | `mp_size` | Параметр исходного C-объявления. |

```c
void mp_int_default_precision ( mp_size ndigits )
```

Устанавливает количество цифр по умолчанию, выделенное для `mp_int`, созданного `mp_int_init_size()` с помощью `prec == 0`. Распределения округляются до кратных этому значению. `MP_DEFAULT_PREC` — значение по умолчанию. Требуется `ndigits > 0`.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_default_precision(ndigits := input_ndigits)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:90](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L90) · [imath.h:94](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L94)


<a id="method-capi_31417285b56fcab7"></a>
## `mp_int_div`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int` | Параметр исходного C-объявления. |
| `b` | `mp_int` | Параметр исходного C-объявления. |
| `q` | `mp_int` | Параметр исходного C-объявления. |
| `r` | `mp_int` | Параметр исходного C-объявления. |

```c
mp_result mp_int_div ( mp_int a , mp_int b , mp_int q , mp_int r )
```

Устанавливает `q` и `r` в частное и остаток от `a / b`, так что уравнение `a == b*q + r` удовлетворяется и `0 <= |r| < |b|`. Деление по степеням 2 обнаруживается и эффективно обрабатывается.

Любой из `q` или `r` может быть NULL, но не оба, и `q` и `r` не могут указывать на одно и то же значение.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_div(a := input_a; b := input_b; q := input_q; r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:189](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L189) · [imath.h:195](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L195)


<a id="method-capi_3f3907bcb31b2ee0"></a>
## `mp_int_div_pow2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int` | Параметр исходного C-объявления. |
| `p2` | `mp_small` | Параметр исходного C-объявления. |
| `q` | `mp_int` | Параметр исходного C-объявления. |
| `r` | `mp_int` | Параметр исходного C-объявления. |

```c
mp_result mp_int_div_pow2 ( mp_int a , mp_small p2 , mp_int q , mp_int r )
```

Устанавливает `q` и `r` в частное и остаток от `a / 2^p2`. Это особый случай деления на степени двойки, который более эффективен, чем обычное деление. Обратите внимание, что `mp_int_div()` автоматически обрабатывает этот случай. Эта function предназначена для случаев, когда у вас есть только показатель степени.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_div_pow2(a := input_a; p2 := input_p2; q := input_q; r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:202](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L202) · [imath.h:206](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L206)


<a id="method-capi_226aaceb3fbbdfe0"></a>
## `mp_int_div_value`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int` | Параметр исходного C-объявления. |
| `value` | `mp_small` | Параметр исходного C-объявления. |
| `q` | `mp_int` | Параметр исходного C-объявления. |
| `r` | `mp_small *` | Параметр исходного C-объявления. |

```c
mp_result mp_int_div_value ( mp_int a , mp_small value , mp_int q , mp_small * r )
```

Устанавливает `q` и `*r` в частное и остаток от `a / value`. Деление по степеням 2 обнаруживается и эффективно обрабатывается. Остаток закреплен за `0 <= *r < b`. Любой из `q` или `r` может быть NULL.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_div_value(a := input_a; value := input_value; q := input_q; r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:197](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L197) · [imath.h:200](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L200)


<a id="method-capi_931e35ff38e82c55"></a>
## `mp_int_divisible_value`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int` | Параметр исходного C-объявления. |
| `v` | `mp_small` | Параметр исходного C-объявления. |

```c
bool mp_int_divisible_value ( mp_int a , mp_small v )
```

Сообщает, делится ли `a` на `v`.

**Native result:** `bool`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_divisible_value(a := input_a; v := input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:248](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L248) · [imath.h:249](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L249)


<a id="method-capi_0cd46d6c9fb571c6"></a>
## `mp_int_egcd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int` | Параметр исходного C-объявления. |
| `b` | `mp_int` | Параметр исходного C-объявления. |
| `c` | `mp_int` | Параметр исходного C-объявления. |
| `x` | `mp_int` | Параметр исходного C-объявления. |
| `y` | `mp_int` | Параметр исходного C-объявления. |

```c
mp_result mp_int_egcd ( mp_int a , mp_int b , mp_int c , mp_int x , mp_int y )
```

Устанавливает для `c` наибольший общий делитель `a` и `b`, а для `x` и `y` — значения, удовлетворяющие тождеству Безу `gcd(a, b) = ax + by`.

Он возвращает `MP_UNDEF`, если GCD не определен, например, если `a` и `b` оба равны нулю.

Это снова двоичный алгоритм GCD, но на этот раз мы отслеживаем элементарные матричные операции по ходу дела, поэтому мы можем получить значения x и y, удовлетворяющие c = ax + by.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_egcd(a := input_a; b := input_b; c := input_c; x := input_x; y := input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.c:1171](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.c#L1171) · [imath.h:291](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L291) · [imath.h:296](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L296)


<a id="method-capi_f662a9524940e68c"></a>
## `mp_int_expt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int` | Параметр исходного C-объявления. |
| `b` | `mp_small` | Параметр исходного C-объявления. |
| `c` | `mp_int` | Параметр исходного C-объявления. |

```c
mp_result mp_int_expt ( mp_int a , mp_small b , mp_int c )
```

Устанавливает для `c` значение `a`, возведенное в степень `b`. Он возвращает `MP_RANGE`, если `b < 0`.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_expt(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:213](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L213) · [imath.h:215](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L215)


<a id="method-capi_c1beb035c3b8a404"></a>
## `mp_int_expt_full`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int` | Параметр исходного C-объявления. |
| `b` | `mp_int` | Параметр исходного C-объявления. |
| `c` | `mp_int` | Параметр исходного C-объявления. |

```c
mp_result mp_int_expt_full ( mp_int a , mp_int b , mp_int c )
```

Устанавливает для `c` значение `a`, возведенное в степень `b`. Он возвращает `MP_RANGE`), если `b < 0`.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_expt_full(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:221](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L221) · [imath.h:223](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L223)


<a id="method-capi_3797a1aa9e1d36b9"></a>
## `mp_int_expt_value`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_small` | Параметр исходного C-объявления. |
| `b` | `mp_small` | Параметр исходного C-объявления. |
| `c` | `mp_int` | Параметр исходного C-объявления. |

```c
mp_result mp_int_expt_value ( mp_small a , mp_small b , mp_int c )
```

Устанавливает для `c` значение `a`, возведенное в степень `b`. Он возвращает `MP_RANGE`, если `b < 0`.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_expt_value(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:217](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L217) · [imath.h:219](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L219)


<a id="method-capi_e364ac30c62b8c42"></a>
## `mp_int_exptmod`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int` | Параметр исходного C-объявления. |
| `b` | `mp_int` | Параметр исходного C-объявления. |
| `m` | `mp_int` | Параметр исходного C-объявления. |
| `c` | `mp_int` | Параметр исходного C-объявления. |

```c
mp_result mp_int_exptmod ( mp_int a , mp_int b , mp_int m , mp_int c )
```

Устанавливает для `c` значение `a`, возведенное в степень `b`, уменьшенное по модулю `m`. Он возвращает `MP_RANGE`, если `b < 0`, или `MP_UNDEF`, если `m == 0`.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_exptmod(a := input_a; b := input_b; m := input_m; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:255](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L255) · [imath.h:257](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L257)


<a id="method-capi_b2ba632e27016e7a"></a>
## `mp_int_exptmod_bvalue`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `value` | `mp_small` | Параметр исходного C-объявления. |
| `b` | `mp_int` | Параметр исходного C-объявления. |
| `m` | `mp_int` | Параметр исходного C-объявления. |
| `c` | `mp_int` | Параметр исходного C-объявления. |

```c
mp_result mp_int_exptmod_bvalue ( mp_small value , mp_int b , mp_int m , mp_int c )
```

Устанавливает для `c` значение `value`, возведенное в степень `b` по модулю `m`. Он возвращает `MP_RANGE`, если `b < 0`, или `MP_UNDEF`, если `m == 0`.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_exptmod_bvalue(value := input_value; b := input_b; m := input_m; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:263](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L263) · [imath.h:265](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L265)


<a id="method-capi_1310bc4b8815a33e"></a>
## `mp_int_exptmod_evalue`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int` | Параметр исходного C-объявления. |
| `value` | `mp_small` | Параметр исходного C-объявления. |
| `m` | `mp_int` | Параметр исходного C-объявления. |
| `c` | `mp_int` | Параметр исходного C-объявления. |

```c
mp_result mp_int_exptmod_evalue ( mp_int a , mp_small value , mp_int m , mp_int c )
```

Устанавливает для `c` значение `a`, возведенное в степень `value` по модулю `m`. Он возвращает `MP_RANGE`, если `value < 0`, или `MP_UNDEF`, если `m == 0`.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_exptmod_evalue(a := input_a; value := input_value; m := input_m; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:259](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L259) · [imath.h:261](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L261)


<a id="method-capi_fea09f096e2b1d49"></a>
## `mp_int_exptmod_known`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int` | Параметр исходного C-объявления. |
| `b` | `mp_int` | Параметр исходного C-объявления. |
| `m` | `mp_int` | Параметр исходного C-объявления. |
| `mu` | `mp_int` | Параметр исходного C-объявления. |
| `c` | `mp_int` | Параметр исходного C-объявления. |

```c
mp_result mp_int_exptmod_known ( mp_int a , mp_int b , mp_int m , mp_int mu , mp_int c )
```

Устанавливает `c` в значение `a`, возведенное в степень `b`, уменьшенное по модулю `m`, с учетом заранее вычисленной константы приведения `mu`, определенной для алгоритма модульного приведения Барретта.

Он возвращает `MP_RANGE`, если `b < 0`, или `MP_UNDEF`, если `m == 0`.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_exptmod_known(a := input_a; b := input_b; m := input_m; mu := input_mu; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:267](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L267) · [imath.h:272](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L272)


<a id="method-capi_1c6d156e5ad62687"></a>
## `mp_int_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `mp_int` | Параметр исходного C-объявления. |

```c
void mp_int_free ( mp_int z )
```

Освобождает storage, используемое `z`, а также сам `z`. Это следует использовать только для `z`, выделенного `mp_int_alloc()`.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_free(z := input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:145](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L145) · [imath.h:147](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L147)


<a id="method-capi_f23ac49ce2bca728"></a>
## `mp_int_gcd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int` | Параметр исходного C-объявления. |
| `b` | `mp_int` | Параметр исходного C-объявления. |
| `c` | `mp_int` | Параметр исходного C-объявления. |

```c
mp_result mp_int_gcd ( mp_int a , mp_int b , mp_int c )
```

Устанавливает `c` как наибольший общий делитель `a` и `b`.

Он возвращает `MP_UNDEF`, если GCD не определен, например, если `a` и `b` оба равны нулю.

Бинарный алгоритм GCD Йозефа Штейна, 1961

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_gcd(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.c:1113](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.c#L1113) · [imath.h:285](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L285) · [imath.h:289](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L289)


<a id="method-capi_9cd02ab70e1ad721"></a>
## `mp_int_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `mp_int` | Параметр исходного C-объявления. |

```c
mp_result mp_int_init ( mp_int z )
```

Инициализирует `z` с точностью в один разряд и устанавливает его значение в ноль. function не может завершиться ошибкой, кроме случая `z == NULL`.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_init(z := input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:113](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L113) · [imath.h:115](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L115)


<a id="method-capi_70ec603aec211b81"></a>
## `mp_int_init_copy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `mp_int` | Параметр исходного C-объявления. |
| `old` | `mp_int` | Параметр исходного C-объявления. |

```c
mp_result mp_int_init_copy ( mp_int z , mp_int old )
```

Инициализирует `z` как копию уже инициализированного значения в `old`. Новая копия не использует общее storage с оригиналом.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_init_copy(z := input_z; old := input_old)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:126](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L126) · [imath.h:128](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L128)


<a id="method-capi_59bd4bcdd34f3bda"></a>
## `mp_int_init_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `mp_int` | Параметр исходного C-объявления. |
| `prec` | `mp_size` | Параметр исходного C-объявления. |

```c
mp_result mp_int_init_size ( mp_int z , mp_size prec )
```

Инициализирует `z`, используя не менее `prec` цифр памяти, и устанавливает его в ноль. Если `prec` равен нулю, используется точность по умолчанию. В любом случае размер округляется до ближайшего кратного размера слова.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_init_size(z := input_z; prec := input_prec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:121](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L121) · [imath.h:124](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L124)


<a id="method-capi_5508fc498619a890"></a>
## `mp_int_init_uvalue`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `mp_int` | Параметр исходного C-объявления. |
| `uvalue` | `mp_usmall` | Параметр исходного C-объявления. |

```c
mp_result mp_int_init_uvalue ( mp_int z , mp_usmall uvalue )
```

Инициализирует `z` указанным unsigned `value` с точностью по умолчанию.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_init_uvalue(z := input_z; uvalue := input_uvalue)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:133](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L133) · [imath.h:134](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L134)


<a id="method-capi_b56e9ea04452b660"></a>
## `mp_int_init_value`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `mp_int` | Параметр исходного C-объявления. |
| `value` | `mp_small` | Параметр исходного C-объявления. |

```c
mp_result mp_int_init_value ( mp_int z , mp_small value )
```

Инициализирует `z` указанным знаком `value` с точностью по умолчанию.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_init_value(z := input_z; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:130](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L130) · [imath.h:131](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L131)


<a id="method-capi_bfef9b59978f030f"></a>
## `mp_int_invmod`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int` | Параметр исходного C-объявления. |
| `m` | `mp_int` | Параметр исходного C-объявления. |
| `c` | `mp_int` | Параметр исходного C-объявления. |

```c
mp_result mp_int_invmod ( mp_int a , mp_int m , mp_int c )
```

Устанавливает `c` в мультипликативное значение, обратное `a` по модулю `m`, если он существует. Вычисляется наименьший неотрицательный представитель class конгруэнтности.

Он возвращает `MP_UNDEF`, если инверсия не существует, или `MP_RANGE`, если `a == 0` or `m <= 0`.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_invmod(a := input_a; m := input_m; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:278](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L278) · [imath.h:283](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L283)


<a id="method-capi_c2a6fddac5e7cdd7"></a>
## `mp_int_is_even`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `mp_int` | Параметр исходного C-объявления. |

```c
static inline bool mp_int_is_even ( mp_int z )
```

Сообщает, является ли `z` четным, имея остаток 0 при делении на 2.

**Native result:** `bool`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_is_even(z := input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:110](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L110) · [imath.h:111](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L111)


<a id="method-capi_dfac7ebaa3ab30bf"></a>
## `mp_int_is_odd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `mp_int` | Параметр исходного C-объявления. |

```c
static inline bool mp_int_is_odd ( mp_int z )
```

Сообщает, является ли `z` нечетным, имея остаток 1 при делении на 2.

**Native result:** `bool`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_is_odd(z := input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:107](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L107) · [imath.h:108](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L108)


<a id="method-capi_c6478bccac6c5fc4"></a>
## `mp_int_is_pow2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `mp_int` | Параметр исходного C-объявления. |

```c
int mp_int_is_pow2 ( mp_int z )
```

Возвращает `k >= 0` так, что `z` — это `2^k`, если такой `k` существует. Если такого `k` не существует, function возвращает -1.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_is_pow2(z := input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:251](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L251) · [imath.h:253](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L253)


<a id="method-capi_24fc9dc031de6058"></a>
## `mp_int_lcm`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int` | Параметр исходного C-объявления. |
| `b` | `mp_int` | Параметр исходного C-объявления. |
| `c` | `mp_int` | Параметр исходного C-объявления. |

```c
mp_result mp_int_lcm ( mp_int a , mp_int b , mp_int c )
```

Устанавливает `c` как наименьшее общее кратное `a` и `b`.

Он возвращает `MP_UNDEF`, если LCM не определен, например, если `a` и `b` оба равны нулю.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_lcm(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:298](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L298) · [imath.h:302](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L302)


<a id="method-capi_f872e5d5283e216b"></a>
## `mp_int_mod`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int` | Параметр исходного C-объявления. |
| `m` | `mp_int` | Параметр исходного C-объявления. |
| `c` | `mp_int` | Параметр исходного C-объявления. |

```c
mp_result mp_int_mod ( mp_int a , mp_int m , mp_int c )
```

Устанавливает `c` в остаток `a / m`. Он возвращает `MP_UNDEF`, если `m == 0`, или `MP_RANGE`, если `m < 0`. В противном случае остаток закрепляется за `0 <= c < m`.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_mod(a := input_a; m := input_m; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:208](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L208) · [imath.h:211](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L211)


<a id="method-capi_17ed5bf29462926b"></a>
## `mp_int_mod_value`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int` | Параметр исходного C-объявления. |
| `value` | `mp_small` | Параметр исходного C-объявления. |
| `r` | `mp_small *` | Параметр исходного C-объявления. |

```c
static inline mp_result mp_int_mod_value ( mp_int a , mp_small value , mp_small * r )
```

Устанавливает `*r` в остаток `a / value`. Остаток закреплен за `0 <= r < value`.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_mod_value(a := input_a; value := input_value; r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:225](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L225) · [imath.h:228](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L228)


<a id="method-capi_d66396d4601772dd"></a>
## `mp_int_mul`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int` | Параметр исходного C-объявления. |
| `b` | `mp_int` | Параметр исходного C-объявления. |
| `c` | `mp_int` | Параметр исходного C-объявления. |

```c
mp_result mp_int_mul ( mp_int a , mp_int b , mp_int c )
```

Устанавливает `c` в продукт `a` и `b`.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_mul(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:177](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L177) · [imath.h:178](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L178)


<a id="method-capi_e60f0ab22992d195"></a>
## `mp_int_mul_pow2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int` | Параметр исходного C-объявления. |
| `p2` | `mp_small` | Параметр исходного C-объявления. |
| `c` | `mp_int` | Параметр исходного C-объявления. |

```c
mp_result mp_int_mul_pow2 ( mp_int a , mp_small p2 , mp_int c )
```

Устанавливает `c` в продукт `a` и `2^p2`. Требуется `p2 >= 0`.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_mul_pow2(a := input_a; p2 := input_p2; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:183](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L183) · [imath.h:184](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L184)


<a id="method-capi_8d09e862e98daecd"></a>
## `mp_int_mul_value`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int` | Параметр исходного C-объявления. |
| `value` | `mp_small` | Параметр исходного C-объявления. |
| `c` | `mp_int` | Параметр исходного C-объявления. |

```c
mp_result mp_int_mul_value ( mp_int a , mp_small value , mp_int c )
```

Устанавливает `c` в продукт `a` и `value`.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_mul_value(a := input_a; value := input_value; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:180](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L180) · [imath.h:181](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L181)


<a id="method-capi_b52ac918d1653fb7"></a>
## `mp_int_multiply_threshold`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ndigits` | `mp_size` | Параметр исходного C-объявления. |

```c
void mp_int_multiply_threshold ( mp_size ndigits )
```

Устанавливает количество цифр, ниже которого при умножении будет использоваться стандартный алгоритм квадратичного умножения "schoolbook", а не алгоритм Карацубы-Офмана. Требуется `ndigits >= sizeof(mp_word)`.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_multiply_threshold(ndigits := input_ndigits)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:96](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L96) · [imath.h:99](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L99)


<a id="method-capi_ba2bc2199161c812"></a>
## `mp_int_neg`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int` | Параметр исходного C-объявления. |
| `c` | `mp_int` | Параметр исходного C-объявления. |

```c
mp_result mp_int_neg ( mp_int a , mp_int c )
```

Устанавливает `c` в аддитивную инверсию (отрицание) `a`.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_neg(a := input_a; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:162](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L162) · [imath.h:163](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L163)


<a id="method-capi_d847595ac8c9ac00"></a>
## `mp_int_read_binary`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `mp_int` | Параметр исходного C-объявления. |
| `buf` | `unsigned char *` | Параметр исходного C-объявления. |
| `len` | `int` | Параметр исходного C-объявления. |

```c
mp_result mp_int_read_binary ( mp_int z , unsigned char * buf , int len )
```

Считывает двоичное значение, дополняющее 2, из `buf` в `z`, где `len` — длина buffer. Содержимое `buf` может быть перезаписано во время обработки, однако оно будет восстановлено при возврате function.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_read_binary(z := input_z; buf := input_buf; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:386](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L386) · [imath.h:389](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L389)


<a id="method-capi_d6d75c8af1de6e1a"></a>
## `mp_int_read_cstring`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `mp_int` | Параметр исходного C-объявления. |
| `radix` | `mp_size` | Параметр исходного C-объявления. |
| `str` | `const char *` | Параметр исходного C-объявления. |
| `end` | `char * *` | Параметр исходного C-объявления. |

```c
mp_result mp_int_read_cstring ( mp_int z , mp_size radix , const char * str , char * * end )
```

Считывает string цифр ASCII в указанном `radix` из `str` с нулевым завершением, предоставленного в `z`. Для значений `radix > 10` принимаются буквы `A`..`Z`  или `a`..`z` a. Буквы интерпретируются без учета регистра.

Ведущие пробелы игнорируются, а ведущие `+` или `-` интерпретируются как знаковый flag. Обработка останавливается, когда встречается NUL или любой другой символ, выходящий за пределы диапазона для цифры в данном основании.

Если вся string была использована, возвращается `MP_OK`; в противном случае `MP_TRUNC`. возвращается. Если `end` не равен NULL, `*end` , он указывает на первый неиспользуемый byte входной string (byte NUL, если была использована вся string). Это эмулирует поведение стандартной function C `strtol()`.

Требуется `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_read_cstring(z := input_z; radix := input_radix; str := input_str; end := input_end)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:350](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L350) · [imath.h:366](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L366)


<a id="method-capi_84623b25606c0555"></a>
## `mp_int_read_string`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `mp_int` | Параметр исходного C-объявления. |
| `radix` | `mp_size` | Параметр исходного C-объявления. |
| `str` | `const char *` | Параметр исходного C-объявления. |

```c
mp_result mp_int_read_string ( mp_int z , mp_size radix , const char * str )
```

Считывает string цифр ASCII в указанном `radix` из `str` с нулевым завершением, предоставленного в `z`. Для значений `radix > 10` принимаются буквы `A`..`Z`  или `a`..`z` a. Буквы интерпретируются без учета регистра.

Ведущие пробелы игнорируются, а ведущие `+` или `-` интерпретируются как знаковый flag. Обработка останавливается, когда встречается NUL или любой другой символ, выходящий за пределы диапазона для цифры в данном основании.

Если вся string была использована, возвращается `MP_OK`; в противном случае `MP_TRUNC`. возвращается.

Требуется `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

Считать string с нулевым завершением в z

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_read_string(z := input_z; radix := input_radix; str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.c:1466](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.c#L1466) · [imath.h:335](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L335) · [imath.h:348](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L348)


<a id="method-capi_0ed53a411b8f7a17"></a>
## `mp_int_read_unsigned`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `mp_int` | Параметр исходного C-объявления. |
| `buf` | `unsigned char *` | Параметр исходного C-объявления. |
| `len` | `int` | Параметр исходного C-объявления. |

```c
mp_result mp_int_read_unsigned ( mp_int z , unsigned char * buf , int len )
```

Считывает unsigned двоичное значение из `buf` в `z`, где `len` — длина buffer. Содержимое `buf` не изменяется во время обработки.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_read_unsigned(z := input_z; buf := input_buf; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:405](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L405) · [imath.h:408](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L408)


<a id="method-capi_9bfc475f99818b9b"></a>
## `mp_int_redux_const`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `mp_int` | Параметр исходного C-объявления. |
| `c` | `mp_int` | Параметр исходного C-объявления. |

```c
mp_result mp_int_redux_const ( mp_int m , mp_int c )
```

Устанавливает `c` в константу уменьшения Барретта по модулю `m`. Требуется, чтобы `c` и `m` указывали на разные местоположения.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_redux_const(m := input_m; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:274](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L274) · [imath.h:276](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L276)


<a id="method-capi_d4756115fe9df6f5"></a>
## `mp_int_root`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int` | Параметр исходного C-объявления. |
| `b` | `mp_small` | Параметр исходного C-объявления. |
| `c` | `mp_int` | Параметр исходного C-объявления. |

```c
mp_result mp_int_root ( mp_int a , mp_small b , mp_int c )
```

Устанавливает для `c` наибольшее integer, не меньшее `b`-го корня из `a`, используя алгоритм поиска корня Ньютона. Он возвращает `MP_UNDEF`, если `a < 0` и `b` четные.

Реализация method поиска корня Ньютона, основанная на патче, предоставленном Хэлом Финкелем <half@halssoftware.com>, модифицированном М. Дж. Фромбергером.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_root(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.c:1306](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.c#L1306) · [imath.h:304](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L304) · [imath.h:307](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L307)


<a id="method-capi_f9108b91d68b06c1"></a>
## `mp_int_set_uvalue`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `mp_int` | Параметр исходного C-объявления. |
| `uvalue` | `mp_usmall` | Параметр исходного C-объявления. |

```c
mp_result mp_int_set_uvalue ( mp_int z , mp_usmall uvalue )
```

Устанавливает `z` в значение указанного unsigned `value`.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_set_uvalue(z := input_z; uvalue := input_uvalue)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:139](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L139) · [imath.h:140](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L140)


<a id="method-capi_2717fa8493ff6241"></a>
## `mp_int_set_value`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `mp_int` | Параметр исходного C-объявления. |
| `value` | `mp_small` | Параметр исходного C-объявления. |

```c
mp_result mp_int_set_value ( mp_int z , mp_small value )
```

Устанавливает `z` в значение указанного `value` со знаком.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_set_value(z := input_z; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:136](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L136) · [imath.h:137](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L137)


<a id="method-capi_b82de3fe9268837b"></a>
## `mp_int_sqr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int` | Параметр исходного C-объявления. |
| `c` | `mp_int` | Параметр исходного C-объявления. |

```c
mp_result mp_int_sqr ( mp_int a , mp_int c )
```

Устанавливает `c` в квадрат `a`.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_sqr(a := input_a; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:186](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L186) · [imath.h:187](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L187)


<a id="method-capi_329d8178587c8d73"></a>
## `mp_int_sqrt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int` | Параметр исходного C-объявления. |
| `c` | `mp_int` | Параметр исходного C-объявления. |

```c
static inline mp_result mp_int_sqrt ( mp_int a , mp_int c )
```

Устанавливает для `c` наибольшее integer, не меньшее квадратного корня из `a`. Это частный случай `mp_int_root()`.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_sqrt(a := input_a; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:309](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L309) · [imath.h:312](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L312)


<a id="method-capi_b80bee1c7d2efbfd"></a>
## `mp_int_string_len`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `mp_int` | Параметр исходного C-объявления. |
| `radix` | `mp_size` | Параметр исходного C-объявления. |

```c
mp_size mp_int_string_len ( mp_int z , mp_size radix )
```

Сообщает минимальное количество символов, необходимое для представления `z` как string с нулевым завершением в заданном `radix`. Требуется `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

**Native result:** `mp_size`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_string_len(z := input_z; radix := input_radix)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:330](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L330) · [imath.h:333](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L333)


<a id="method-capi_e6f519e77770ae96"></a>
## `mp_int_sub`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int` | Параметр исходного C-объявления. |
| `b` | `mp_int` | Параметр исходного C-объявления. |
| `c` | `mp_int` | Параметр исходного C-объявления. |

```c
mp_result mp_int_sub ( mp_int a , mp_int b , mp_int c )
```

Устанавливает `c` на разницу `a` минус `b`.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_sub(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:171](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L171) · [imath.h:172](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L172)


<a id="method-capi_d3be7e16a782a2e5"></a>
## `mp_int_sub_value`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int` | Параметр исходного C-объявления. |
| `value` | `mp_small` | Параметр исходного C-объявления. |
| `c` | `mp_int` | Параметр исходного C-объявления. |

```c
mp_result mp_int_sub_value ( mp_int a , mp_small value , mp_int c )
```

Устанавливает `c` на разницу `a` минус `value`.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_sub_value(a := input_a; value := input_value; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:174](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L174) · [imath.h:175](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L175)


<a id="method-capi_eb88df08dc4c6244"></a>
## `mp_int_swap`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int` | Параметр исходного C-объявления. |
| `c` | `mp_int` | Параметр исходного C-объявления. |

```c
void mp_int_swap ( mp_int a , mp_int c )
```

Меняет местами значения и storage между `a` и `c`.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_swap(a := input_a; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:153](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L153) · [imath.h:154](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L154)


<a id="method-capi_286a280fb38ca646"></a>
## `mp_int_to_binary`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `mp_int` | Параметр исходного C-объявления. |
| `buf` | `unsigned char *` | Параметр исходного C-объявления. |
| `limit` | `int` | Параметр исходного C-объявления. |

```c
mp_result mp_int_to_binary ( mp_int z , unsigned char * buf , int limit )
```

Преобразует `z` в дополнительный двоичный файл 2, записывая не более byte `limit` в заданный `buf`. Возвращает `MP_TRUNC`, если предел buffer слишком мал, чтобы вместить все значение. Если это произойдет, содержимое buf будет фактически мусором, поскольку function использует buffer как scratch space.

Двоичное представление `z` находится в базе 256, где цифры упорядочены от наиболее значимого к наименее значимому (сетевой порядок byte).  Старший bit первого byte устанавливается для отрицательных значений и очищается для неотрицательных значений.

В результате неотрицательные значения будут дополнены начальным нулевым byte, если установлен старший byte базовой величины 256.  Этот дополнительный byte учитывается function `mp_int_binary_len()`.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_to_binary(z := input_z; buf := input_buf; limit := input_limit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:371](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L371) · [imath.h:384](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L384)


<a id="method-capi_473f2adc8e8f2f24"></a>
## `mp_int_to_int`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `mp_int` | Параметр исходного C-объявления. |
| `out` | `mp_small *` | Параметр исходного C-объявления. |

```c
mp_result mp_int_to_int ( mp_int z , mp_small * out )
```

Возвращает `MP_OK`, если `z` можно представить как `mp_small`, иначе `MP_RANGE`. Если `out` не равен NULL, `*out` , то для `MP_OK` устанавливается значение `z`.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_to_int(z := input_z; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:314](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L314) · [imath.h:316](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L316)


<a id="method-capi_68fcae8ec425509c"></a>
## `mp_int_to_string`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `mp_int` | Параметр исходного C-объявления. |
| `radix` | `mp_size` | Параметр исходного C-объявления. |
| `str` | `char *` | Параметр исходного C-объявления. |
| `limit` | `int` | Параметр исходного C-объявления. |

```c
mp_result mp_int_to_string ( mp_int z , mp_size radix , char * str , int limit )
```

Преобразует `z` в string символов с нулевым завершением в указанном `radix`, записывая не более символов `limit` в `str`, включая завершающее значение NUL. Ведущий `-` используется для обозначения отрицательного значения.

Возвращает `MP_TRUNC`, если `limit` слишком мал для записи всего `z`.
Требуется `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_to_string(z := input_z; radix := input_radix; str := input_str; limit := input_limit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:322](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L322) · [imath.h:328](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L328)


<a id="method-capi_369b5a6d6e82f4f4"></a>
## `mp_int_to_uint`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `mp_int` | Параметр исходного C-объявления. |
| `out` | `mp_usmall *` | Параметр исходного C-объявления. |

```c
mp_result mp_int_to_uint ( mp_int z , mp_usmall * out )
```

Возвращает `MP_OK`, если `z` можно представить как `mp_usmall` или `MP_RANGE`. Если `out` не равен NULL, `*out` , то для `MP_OK` устанавливается значение `z`.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_to_uint(z := input_z; out := input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:318](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L318) · [imath.h:320](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L320)


<a id="method-capi_46528c690621ca17"></a>
## `mp_int_to_unsigned`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `mp_int` | Параметр исходного C-объявления. |
| `buf` | `unsigned char *` | Параметр исходного C-объявления. |
| `limit` | `int` | Параметр исходного C-объявления. |

```c
mp_result mp_int_to_unsigned ( mp_int z , unsigned char * buf , int limit )
```

Преобразует величину `z` в unsigned двоичный формат, записывая не более byte `limit` в заданный `buf`. Знак `z` игнорируется, но `z` не изменяется. Возвращает `MP_TRUNC`, если предел buffer слишком мал, чтобы вместить все значение. Если это произойдет, содержимое `buf` будет фактически мусором, поскольку function использует buffer в качестве scratch space во время преобразования.

Двоичное представление `z` находится в базе 256, где цифры упорядочены от наиболее значимого к наименее значимому (сетевой порядок byte).

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_to_unsigned(z := input_z; buf := input_buf; limit := input_limit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:394](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L394) · [imath.h:403](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L403)


<a id="method-capi_c824387efddb610e"></a>
## `mp_int_unsigned_len`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `mp_int` | Параметр исходного C-объявления. |

```c
mp_size mp_int_unsigned_len ( mp_int z )
```

Возвращает количество byte, необходимое для представления `z` как unsigned двоичного значения в базе 256.

**Native result:** `mp_size`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_unsigned_len(z := input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:410](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L410) · [imath.h:412](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L412)


<a id="method-capi_b795f89fa70a50ac"></a>
## `mp_int_zero`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `z` | `mp_int` | Параметр исходного C-объявления. |

```c
void mp_int_zero ( mp_int z )
```

Устанавливает `z` в ноль. Выделенное storage `z` не изменяется.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_int_zero(z := input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imath.h:156](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L156) · [imath.h:157](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L157)


<a id="method-capi_f07f86521bc86108"></a>
## `mp_rat_abs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_rat` | Параметр исходного C-объявления. |
| `c` | `mp_rat` | Параметр исходного C-объявления. |

```c
mp_result mp_rat_abs ( mp_rat a , mp_rat c )
```

Устанавливает `c` в абсолютное значение `a`.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_rat_abs(a := input_a; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imrat.h:128](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L128) · [imrat.h:129](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L129)


<a id="method-capi_c4eb05351ba24690"></a>
## `mp_rat_add`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_rat` | Параметр исходного C-объявления. |
| `b` | `mp_rat` | Параметр исходного C-объявления. |
| `c` | `mp_rat` | Параметр исходного C-объявления. |

```c
mp_result mp_rat_add ( mp_rat a , mp_rat b , mp_rat c )
```

Устанавливает `c` в сумму `a` и `b`.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_rat_add(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imrat.h:138](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L138) · [imrat.h:139](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L139)


<a id="method-capi_b23fb5c0f7f1da01"></a>
## `mp_rat_add_int`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_rat` | Параметр исходного C-объявления. |
| `b` | `mp_int` | Параметр исходного C-объявления. |
| `c` | `mp_rat` | Параметр исходного C-объявления. |

```c
mp_result mp_rat_add_int ( mp_rat a , mp_int b , mp_rat c )
```

Устанавливает `c` в сумму `a` и integer `b`.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_rat_add_int(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imrat.h:151](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L151) · [imrat.h:152](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L152)


<a id="method-capi_6f86228b28f84d07"></a>
## `mp_rat_alloc`

### Аргументы

Без аргументов.

```c
mp_rat mp_rat_alloc ( void )
```

Выделяет в heap новый `mpq_t` с нулевым значением, возвращая NULL в случае ошибки. Единственная возможная ошибка — нехватка memory.

**Native result:** `mp_rat`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_rat_alloc()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [imrat.h:61](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L61) · [imrat.h:63](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L63)


<a id="method-capi_30bff19178cfebf1"></a>
## `mp_rat_clear`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `mp_rat` | Параметр исходного C-объявления. |

```c
void mp_rat_clear ( mp_rat r )
```

Освобождает storage, используемое `r`.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_rat_clear(r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imrat.h:98](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L98) · [imrat.h:99](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L99)


<a id="method-capi_6f1c6f444a15142b"></a>
## `mp_rat_compare`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_rat` | Параметр исходного C-объявления. |
| `b` | `mp_rat` | Параметр исходного C-объявления. |

```c
int mp_rat_compare ( mp_rat a , mp_rat b )
```

Возвращает компаратор `a` и `b`.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_rat_compare(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imrat.h:177](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L177) · [imrat.h:178](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L178)


<a id="method-capi_24fed9fa4d24941e"></a>
## `mp_rat_compare_unsigned`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_rat` | Параметр исходного C-объявления. |
| `b` | `mp_rat` | Параметр исходного C-объявления. |

```c
int mp_rat_compare_unsigned ( mp_rat a , mp_rat b )
```

Возвращает компаратор величин `a` и `b`, независимо от их знаков. Ни `a`, ни `b` не изменяются при сравнении.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_rat_compare_unsigned(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imrat.h:180](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L180) · [imrat.h:182](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L182)


<a id="method-capi_a1086fd046ebdd7c"></a>
## `mp_rat_compare_value`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `mp_rat` | Параметр исходного C-объявления. |
| `n` | `mp_small` | Параметр исходного C-объявления. |
| `d` | `mp_small` | Параметр исходного C-объявления. |

```c
int mp_rat_compare_value ( mp_rat r , mp_small n , mp_small d )
```

Возвращает компаратор `r` и signed отношения `n / d`. Он возвращает `MP_UNDEF`, если `d` равен нулю.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_rat_compare_value(r := input_r; n := input_n; d := input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imrat.h:187](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L187) · [imrat.h:189](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L189)


<a id="method-capi_2cd1b46b20b44186"></a>
## `mp_rat_compare_zero`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `mp_rat` | Параметр исходного C-объявления. |

```c
int mp_rat_compare_zero ( mp_rat r )
```

Возвращает компаратор `r` и нуля.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_rat_compare_zero(r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imrat.h:184](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L184) · [imrat.h:185](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L185)


<a id="method-capi_7a4fc3b0b31d2e1c"></a>
## `mp_rat_copy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_rat` | Параметр исходного C-объявления. |
| `c` | `mp_rat` | Параметр исходного C-объявления. |

```c
mp_result mp_rat_copy ( mp_rat a , mp_rat c )
```

Устанавливает `c` в копию значения `a`. Новая memory не выделяется, если только терм `a` не имеет более значащих цифр, чем выделенный соответствующий терм `c`.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_rat_copy(a := input_a; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imrat.h:120](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L120) · [imrat.h:123](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L123)


<a id="method-capi_936f8596980e70a6"></a>
## `mp_rat_decimal_len`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `mp_rat` | Параметр исходного C-объявления. |
| `radix` | `mp_size` | Параметр исходного C-объявления. |
| `prec` | `mp_size` | Параметр исходного C-объявления. |

```c
mp_size mp_rat_decimal_len ( mp_rat r , mp_size radix , mp_size prec )
```

Сообщает длину в byte buffer, необходимого для преобразования `r` с помощью function `mp_rat_to_decimal()` с указанными `radix` и `prec`. Оценка размера buffer может немного превышать фактическую требуемую емкость.

**Native result:** `mp_size`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_rat_decimal_len(r := input_r; radix := input_radix; prec := input_prec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imrat.h:240](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L240) · [imrat.h:243](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L243)


<a id="method-capi_895d13f9d2c85fec"></a>
## `mp_rat_decompose`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `mp_rat` | Параметр исходного C-объявления. |
| `ipart` | `mp_int` | Параметр исходного C-объявления. |
| `fpart` | `mp_rat` | Параметр исходного C-объявления. |

```c
mp_result mp_rat_decompose ( mp_rat r , mp_int ipart , mp_rat fpart )
```

Устанавливает `ipart` в целую часть `r`, а `fpart` в разность `r - ipart`. Если `r < 0`, то знаки `ipart` и `fpart` также будут отрицательными, если только они не равны нулю.

По крайней мере один из `ipart` и `fpart` не должен быть NULL.
Если `ipart` равен NULL, целая часть отбрасывается.
Если `fpart` равен NULL, дробная часть отбрасывается.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_rat_decompose(r := input_r; ipart := input_ipart; fpart := input_fpart)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imrat.h:168](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L168) · [imrat.h:175](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L175)


<a id="method-capi_b8554b551bafdefc"></a>
## `mp_rat_denom`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `mp_rat` | Параметр исходного C-объявления. |
| `z` | `mp_int` | Параметр исходного C-объявления. |

```c
mp_result mp_rat_denom ( mp_rat r , mp_int z )
```

Устанавливает `z` в копию знаменателя `r`.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_rat_denom(r := input_r; z := input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imrat.h:111](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L111) · [imrat.h:112](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L112)


<a id="method-capi_da4c46ca09d72adc"></a>
## `mp_rat_denom_ref`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `mp_rat` | Параметр исходного C-объявления. |

```c
mp_int mp_rat_denom_ref ( mp_rat r )
```

Возвращает pointer на знаменатель `r`.

**Native result:** `mp_int`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_rat_denom_ref(r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imrat.h:114](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L114) · [imrat.h:115](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L115)


<a id="method-capi_2b90c0fcb939a8b5"></a>
## `mp_rat_div`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_rat` | Параметр исходного C-объявления. |
| `b` | `mp_rat` | Параметр исходного C-объявления. |
| `c` | `mp_rat` | Параметр исходного C-объявления. |

```c
mp_result mp_rat_div ( mp_rat a , mp_rat b , mp_rat c )
```

Устанавливает для `c` соотношение `a / b`, если это соотношение определено. Он возвращает `MP_UNDEF`, если `b` равен нулю.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_rat_div(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imrat.h:147](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L147) · [imrat.h:149](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L149)


<a id="method-capi_7756f6525637e8ac"></a>
## `mp_rat_div_int`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_rat` | Параметр исходного C-объявления. |
| `b` | `mp_int` | Параметр исходного C-объявления. |
| `c` | `mp_rat` | Параметр исходного C-объявления. |

```c
mp_result mp_rat_div_int ( mp_rat a , mp_int b , mp_rat c )
```

Устанавливает для `c` соотношение `a / b`, если это соотношение определено. Он возвращает `MP_UNDEF`, если `b` равен нулю.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_rat_div_int(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imrat.h:160](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L160) · [imrat.h:162](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L162)


<a id="method-capi_6f728d6bf0d2ed23"></a>
## `mp_rat_expt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_rat` | Параметр исходного C-объявления. |
| `b` | `mp_small` | Параметр исходного C-объявления. |
| `c` | `mp_rat` | Параметр исходного C-объявления. |

```c
mp_result mp_rat_expt ( mp_rat a , mp_small b , mp_rat c )
```

Устанавливает для `c` значение `a`, возведенное в степень `b`. Он возвращает `MP_RANGE`, если `b < 0`.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_rat_expt(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imrat.h:164](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L164) · [imrat.h:166](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L166)


<a id="method-capi_3b6f7a46509d55ae"></a>
## `mp_rat_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `mp_rat` | Параметр исходного C-объявления. |

```c
void mp_rat_free ( mp_rat r )
```

Освобождает storage, используемое `r`, а также сам `r`. Это следует использовать только для `r`, выделенного `mp_rat_alloc()`.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_rat_free(r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imrat.h:101](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L101) · [imrat.h:103](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L103)


<a id="method-capi_207f48dc405c5b5b"></a>
## `mp_rat_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `mp_rat` | Параметр исходного C-объявления. |

```c
mp_result mp_rat_init ( mp_rat r )
```

Инициализирует `r` с точностью до цифры 1 и устанавливает ее в ноль. Эта function не может завершиться ошибкой, если `r` не равен NULL.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_rat_init(r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imrat.h:57](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L57) · [imrat.h:59](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L59)


<a id="method-capi_b8a62edcae53a666"></a>
## `mp_rat_init_copy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `mp_rat` | Параметр исходного C-объявления. |
| `old` | `mp_rat` | Параметр исходного C-объявления. |

```c
mp_result mp_rat_init_copy ( mp_rat r , mp_rat old )
```

Инициализирует `r` как копию уже инициализированного значения в `old`. Новая копия не использует общее storage с оригиналом.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_rat_init_copy(r := input_r; old := input_old)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imrat.h:78](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L78) · [imrat.h:80](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L80)


<a id="method-capi_99022c396b0b89b3"></a>
## `mp_rat_init_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `mp_rat` | Параметр исходного C-объявления. |
| `n_prec` | `mp_size` | Параметр исходного C-объявления. |
| `d_prec` | `mp_size` | Параметр исходного C-объявления. |

```c
mp_result mp_rat_init_size ( mp_rat r , mp_size n_prec , mp_size d_prec )
```

Инициализирует `r`, используя не менее `n_prec` цифр для хранения числителя и `d_prec` цифр для хранения знаменателя, а также нулевое значение.

Если любая точность равна нулю, используется точность по умолчанию, округленная до ближайшего размера слова.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_rat_init_size(r := input_r; n_prec := input_n_prec; d_prec := input_d_prec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imrat.h:71](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L71) · [imrat.h:76](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L76)


<a id="method-capi_18774102c75c9d7c"></a>
## `mp_rat_is_integer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `mp_rat` | Параметр исходного C-объявления. |

```c
bool mp_rat_is_integer ( mp_rat r )
```

Сообщает, является ли `r` integer с каноническим знаменателем 1.

**Native result:** `bool`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_rat_is_integer(r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imrat.h:191](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L191) · [imrat.h:192](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L192)


<a id="method-capi_a803704972e074a1"></a>
## `mp_rat_mul`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_rat` | Параметр исходного C-объявления. |
| `b` | `mp_rat` | Параметр исходного C-объявления. |
| `c` | `mp_rat` | Параметр исходного C-объявления. |

```c
mp_result mp_rat_mul ( mp_rat a , mp_rat b , mp_rat c )
```

Устанавливает `c` в продукт `a` и `b`.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_rat_mul(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imrat.h:144](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L144) · [imrat.h:145](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L145)


<a id="method-capi_9105874e25186fd0"></a>
## `mp_rat_mul_int`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_rat` | Параметр исходного C-объявления. |
| `b` | `mp_int` | Параметр исходного C-объявления. |
| `c` | `mp_rat` | Параметр исходного C-объявления. |

```c
mp_result mp_rat_mul_int ( mp_rat a , mp_int b , mp_rat c )
```

Устанавливает `c` в произведение `a` и integer `b`.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_rat_mul_int(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imrat.h:157](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L157) · [imrat.h:158](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L158)


<a id="method-capi_00a85e93572b2406"></a>
## `mp_rat_neg`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_rat` | Параметр исходного C-объявления. |
| `c` | `mp_rat` | Параметр исходного C-объявления. |

```c
mp_result mp_rat_neg ( mp_rat a , mp_rat c )
```

Устанавливает `c` в абсолютное значение `a`.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_rat_neg(a := input_a; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imrat.h:131](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L131) · [imrat.h:132](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L132)


<a id="method-capi_e08e388871cc6a1d"></a>
## `mp_rat_numer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `mp_rat` | Параметр исходного C-объявления. |
| `z` | `mp_int` | Параметр исходного C-объявления. |

```c
mp_result mp_rat_numer ( mp_rat r , mp_int z )
```

Устанавливает `z` в копию числителя `r`.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_rat_numer(r := input_r; z := input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imrat.h:105](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L105) · [imrat.h:106](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L106)


<a id="method-capi_34578fcb3935d52c"></a>
## `mp_rat_numer_ref`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `mp_rat` | Параметр исходного C-объявления. |

```c
mp_int mp_rat_numer_ref ( mp_rat r )
```

Возвращает pointer на числитель `r`.

**Native result:** `mp_int`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_rat_numer_ref(r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imrat.h:108](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L108) · [imrat.h:109](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L109)


<a id="method-capi_6324c619a1c48b7e"></a>
## `mp_rat_read_cdecimal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `mp_rat` | Параметр исходного C-объявления. |
| `radix` | `mp_size` | Параметр исходного C-объявления. |
| `str` | `const char *` | Параметр исходного C-объявления. |
| `end` | `char * *` | Параметр исходного C-объявления. |

```c
mp_result mp_rat_read_cdecimal ( mp_rat r , mp_size radix , const char * str , char * * end )
```

Устанавливает `r` в значение, представленное string с нулевым завершением `str` в format `"z.ffff"`, включая flag знака. Он возвращает `MP_UNDEF`, если эффективный знаменатель равен нулю. Если `end` не NULL, то `*end` устанавливается так, чтобы указывать на первый неиспользуемый символ в string после анализа.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_rat_read_cdecimal(r := input_r; radix := input_radix; str := input_str; end := input_end)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imrat.h:277](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L277) · [imrat.h:282](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L282)


<a id="method-capi_f1a0b5ecc56967b4"></a>
## `mp_rat_read_cstring`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `mp_rat` | Параметр исходного C-объявления. |
| `radix` | `mp_size` | Параметр исходного C-объявления. |
| `str` | `const char *` | Параметр исходного C-объявления. |
| `end` | `char * *` | Параметр исходного C-объявления. |

```c
mp_result mp_rat_read_cstring ( mp_rat r , mp_size radix , const char * str , char * * end )
```

Устанавливает `r` в значение, представленное string с нулевым завершением `str` в format `"n/d"`, включая flag знака. Он возвращает `MP_UNDEF`, если закодированный знаменатель имеет нулевое значение. Если `end` не NULL, то `*end` устанавливается так, чтобы указывать на первый неиспользуемый символ в string после анализа.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_rat_read_cstring(r := input_r; radix := input_radix; str := input_str; end := input_end)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imrat.h:250](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L250) · [imrat.h:255](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L255)


<a id="method-capi_b693b785233c4072"></a>
## `mp_rat_read_decimal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `mp_rat` | Параметр исходного C-объявления. |
| `radix` | `mp_size` | Параметр исходного C-объявления. |
| `str` | `const char *` | Параметр исходного C-объявления. |

```c
mp_result mp_rat_read_decimal ( mp_rat r , mp_size radix , const char * str )
```

Устанавливает `r` в значение, представленное string с нулевым завершением `str` в format `"z.ffff"`, включая flag знака. Он возвращает `MP_UNDEF`, если эффективный знаменатель равен нулю.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_rat_read_decimal(r := input_r; radix := input_radix; str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imrat.h:272](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L272) · [imrat.h:275](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L275)


<a id="method-capi_5e217f5e6e1ed70a"></a>
## `mp_rat_read_string`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `mp_rat` | Параметр исходного C-объявления. |
| `radix` | `mp_size` | Параметр исходного C-объявления. |
| `str` | `const char *` | Параметр исходного C-объявления. |

```c
mp_result mp_rat_read_string ( mp_rat r , mp_size radix , const char * str )
```

Устанавливает `r` в значение, представленное string с нулевым завершением `str` в format `"n/d"`, включая flag знака. Он возвращает `MP_UNDEF`, если закодированный знаменатель имеет нулевое значение.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_rat_read_string(r := input_r; radix := input_radix; str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imrat.h:245](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L245) · [imrat.h:248](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L248)


<a id="method-capi_c21089cb931a2c21"></a>
## `mp_rat_read_ustring`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `mp_rat` | Параметр исходного C-объявления. |
| `radix` | `mp_size` | Параметр исходного C-объявления. |
| `str` | `const char *` | Параметр исходного C-объявления. |
| `end` | `char * *` | Параметр исходного C-объявления. |

```c
mp_result mp_rat_read_ustring ( mp_rat r , mp_size radix , const char * str , char * * end )
```

Устанавливает `r` в значение, представленное string с нулевым завершением `str`, имеющей один из следующих format, каждый из которых имеет необязательный flag ведущего знака:

n : integer format, например. "123" n/d : format соотношения, например, "-12/5" z.ffff : десятичный format, например, "1.627"

Он возвращает `MP_UNDEF`, если эффективный знаменатель равен нулю. Если `end` не NULL, то `*end` устанавливается так, чтобы указывать на первый неиспользуемый символ в string после анализа.

Прочитайте string и выясните, в каком она format. Чтобы использовать поведение "default", можно указать нулевое число.

Эта function принимает либо обозначение a/b, либо десятичное обозначение.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_rat_read_ustring(r := input_r; radix := input_radix; str := input_str; end := input_end)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imrat.c:697](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.c#L697) · [imrat.h:258](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L258) · [imrat.h:269](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L269)


<a id="method-capi_093edffecb5608ac"></a>
## `mp_rat_recip`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_rat` | Параметр исходного C-объявления. |
| `c` | `mp_rat` | Параметр исходного C-объявления. |

```c
mp_result mp_rat_recip ( mp_rat a , mp_rat c )
```

Устанавливает `c` в значение, обратное `a`, если обратное значение определено. Он возвращает `MP_UNDEF`, если `a` равен нулю.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_rat_recip(a := input_a; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imrat.h:134](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L134) · [imrat.h:136](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L136)


<a id="method-capi_6729cd18774009a5"></a>
## `mp_rat_reduce`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `mp_rat` | Параметр исходного C-объявления. |

```c
mp_result mp_rat_reduce ( mp_rat r )
```

Сокращает `r` на месте до наименьших значений и канонической формы.

Ноль представлен как 0/1, one как 1/1, , а знаки корректируются таким образом, чтобы знак значения переносился в числитель.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_rat_reduce(r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imrat.h:65](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L65) · [imrat.h:69](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L69)


<a id="method-capi_1c8f971181dceefa"></a>
## `mp_rat_set`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `mp_rat` | Параметр исходного C-объявления. |
| `numer` | `mp_int` | Параметр исходного C-объявления. |
| `denom` | `mp_int` | Параметр исходного C-объявления. |

```c
mp_result mp_rat_set ( mp_rat r , mp_int numer , mp_int denom )
```

Устанавливает значение `r` в соотношении подписанного `numer` к подписанному `denom`. Он возвращает `MP_UNDEF`, если `denom` равен нулю.

По крайней мере один из `numer` и `denom` не должен быть NULL.
Если `numer` равно NULL, значение `r` установлено на 1 / `denom`.
. Если `denom` равно NULL, значение `r` установлено на `numer` / 1..

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_rat_set(r := input_r; numer := input_numer; denom := input_denom)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imrat.h:82](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L82) · [imrat.h:88](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L88)


<a id="method-capi_3b166587f8914a12"></a>
## `mp_rat_set_uvalue`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `mp_rat` | Параметр исходного C-объявления. |
| `numer` | `mp_usmall` | Параметр исходного C-объявления. |
| `denom` | `mp_usmall` | Параметр исходного C-объявления. |

```c
mp_result mp_rat_set_uvalue ( mp_rat r , mp_usmall numer , mp_usmall denom )
```

Устанавливает значение `r` как отношение unsigned `numer` к unsigned `denom`. Он возвращает `MP_UNDEF`, если `denom` равен нулю.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_rat_set_uvalue(r := input_r; numer := input_numer; denom := input_denom)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imrat.h:94](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L94) · [imrat.h:96](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L96)


<a id="method-capi_bb4bf10c19d0be68"></a>
## `mp_rat_set_value`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `mp_rat` | Параметр исходного C-объявления. |
| `numer` | `mp_small` | Параметр исходного C-объявления. |
| `denom` | `mp_small` | Параметр исходного C-объявления. |

```c
mp_result mp_rat_set_value ( mp_rat r , mp_small numer , mp_small denom )
```

Устанавливает значение `r` в соотношении подписанного `numer` к подписанному `denom`. Он возвращает `MP_UNDEF`, если `denom` равен нулю.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_rat_set_value(r := input_r; numer := input_numer; denom := input_denom)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imrat.h:90](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L90) · [imrat.h:92](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L92)


<a id="method-capi_a4bd8d6caacebd86"></a>
## `mp_rat_sign`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `mp_rat` | Параметр исходного C-объявления. |

```c
mp_sign mp_rat_sign ( mp_rat r )
```

Сообщает знак `r`.

**Native result:** `mp_sign`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_rat_sign(r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imrat.h:117](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L117) · [imrat.h:118](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L118)


<a id="method-capi_399cc43d1c10239e"></a>
## `mp_rat_string_len`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `mp_rat` | Параметр исходного C-объявления. |
| `radix` | `mp_size` | Параметр исходного C-объявления. |

```c
mp_size mp_rat_string_len ( mp_rat r , mp_size radix )
```

Сообщает минимальное количество символов, необходимое для представления `r` как string с нулевым завершением в заданном `radix`. Требуется `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

**Native result:** `mp_size`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_rat_string_len(r := input_r; radix := input_radix)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imrat.h:235](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L235) · [imrat.h:238](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L238)


<a id="method-capi_9c2acb0d119e956d"></a>
## `mp_rat_sub`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_rat` | Параметр исходного C-объявления. |
| `b` | `mp_rat` | Параметр исходного C-объявления. |
| `c` | `mp_rat` | Параметр исходного C-объявления. |

```c
mp_result mp_rat_sub ( mp_rat a , mp_rat b , mp_rat c )
```

Устанавливает `c` на разницу `a` минус `b`.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_rat_sub(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imrat.h:141](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L141) · [imrat.h:142](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L142)


<a id="method-capi_46f5bce4b1b8dd63"></a>
## `mp_rat_sub_int`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_rat` | Параметр исходного C-объявления. |
| `b` | `mp_int` | Параметр исходного C-объявления. |
| `c` | `mp_rat` | Параметр исходного C-объявления. |

```c
mp_result mp_rat_sub_int ( mp_rat a , mp_int b , mp_rat c )
```

Устанавливает `c` на разницу `a` минус integer `b`.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_rat_sub_int(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imrat.h:154](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L154) · [imrat.h:155](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L155)


<a id="method-capi_d9b61b5273142beb"></a>
## `mp_rat_to_decimal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `mp_rat` | Параметр исходного C-объявления. |
| `radix` | `mp_size` | Параметр исходного C-объявления. |
| `prec` | `mp_size` | Параметр исходного C-объявления. |
| `round` | `mp_round_mode` | Параметр исходного C-объявления. |
| `str` | `char *` | Параметр исходного C-объявления. |
| `limit` | `int` | Параметр исходного C-объявления. |

```c
mp_result mp_rat_to_decimal ( mp_rat r , mp_size radix , mp_size prec , mp_round_mode round , char * str , int limit )
```

Преобразует значение `r` в string в формате десятичной точки с указанным основанием, записывая не более `limit` byte данных в заданный output buffer. Он генерирует цифры точности `prec` и требует `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

Коэффициенты обычно необходимо округлять при их преобразовании для вывода в виде десятичных значений.  В настоящее время поддерживаются четыре режима округления:

MP_ROUND_DOWN Усекает значение до нуля.
Пример: 12.009 до 2dp становится 12.00

MP_ROUND_UP
 Округляет значение от нуля:
Пример: 12.001 до 2dp становится 12.01, но 12.000 до 2dp остается 12.00

MP_ROUND_HALF_DOWN
 Округляет значение до ближайшей цифры, половина стремится к нулю.
Пример: 12.005 до 2dp становится 12.00, а 12.006 до 2dp становится 12.01

MP_ROUND_HALF_UP
 Округляет значение до ближайшей цифры, округляя половину вверх.
Пример: 12.005 в 2dp становится 12.01, а 12.004 в 2dp становится 12.00.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_rat_to_decimal(r := input_r; radix := input_radix; prec := input_prec; round := input_round; str := input_str; limit := input_limit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imrat.h:205](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L205) · [imrat.h:232](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L232)


<a id="method-capi_70ad8bb14b39f78a"></a>
## `mp_rat_to_ints`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `mp_rat` | Параметр исходного C-объявления. |
| `num` | `mp_small *` | Параметр исходного C-объявления. |
| `den` | `mp_small *` | Параметр исходного C-объявления. |

```c
mp_result mp_rat_to_ints ( mp_rat r , mp_small * num , mp_small * den )
```

Сообщает, могут ли числитель и знаменатель `r` быть представлены в виде небольших целых чисел со знаком, и если да, то сохраняет соответствующие значения в `num` и `den`. Он возвращает `MP_RANGE`, если любой из них не может быть представлен таким образом.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_rat_to_ints(r := input_r; num := input_num; den := input_den)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imrat.h:194](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L194) · [imrat.h:197](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L197)


<a id="method-capi_b1d2133d4906fdef"></a>
## `mp_rat_to_string`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `mp_rat` | Параметр исходного C-объявления. |
| `radix` | `mp_size` | Параметр исходного C-объявления. |
| `str` | `char *` | Параметр исходного C-объявления. |
| `limit` | `int` | Параметр исходного C-объявления. |

```c
mp_result mp_rat_to_string ( mp_rat r , mp_size radix , char * str , int limit )
```

Преобразует `r` в string с нулевым завершением format `"n/d"` с `n` и `d` в указанном основании и записывает не более `limit` byte в заданный output buffer `str`. Выходные данные числителя включают flag знака, если `r` отрицательный. Требуется `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

**Native result:** `mp_result`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_rat_to_string(r := input_r; radix := input_radix; str := input_str; limit := input_limit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imrat.h:199](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L199) · [imrat.h:203](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L203)


<a id="method-capi_6b770423b24a6e73"></a>
## `mp_rat_zero`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `mp_rat` | Параметр исходного C-объявления. |

```c
void mp_rat_zero ( mp_rat r )
```

Устанавливает `r` в ноль. Выделенное storage `r` не изменяется.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\bigint\imath\mp_rat_zero(r := input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [imrat.h:125](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L125) · [imrat.h:126](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L126)
