# numeric_extra:softfloat — справка по методам

Закреплённая версия исходников: `3e (2018-01-20)`. Лицензия: BSD-3-Clause.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_94277bf8aba65950"></a>
## `extF80M_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `@const_extFloat80_t` | Второй числовой операнд арифметической операции или сравнения. † |
| `arg3` | `@extFloat80_t` | Место для полученного значения с плавающей точкой. † |

```c
void extF80M_add ( const extFloat80_t * , const extFloat80_t * , extFloat80_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`extF80M_add`](../number.lm2#L14461):**

```lm2
number\float\softfloat\extF80M_add(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [extF80M_add.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_add.c&lang=ru#line-45) · [extF80M_add.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_add.c&lang=ru#line-86)

Источник: [softfloat.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L294) · [extF80M_add.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_add.c#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_db92bdb30b64849a"></a>
## `extF80M_div`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `@const_extFloat80_t` | Второй числовой операнд арифметической операции или сравнения. † |
| `arg3` | `@extFloat80_t` | Место для полученного значения с плавающей точкой. † |

```c
void extF80M_div ( const extFloat80_t * , const extFloat80_t * , extFloat80_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`extF80M_div`](../number.lm2#L14468):**

```lm2
number\float\softfloat\extF80M_div(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [extF80M_div.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_div.c&lang=ru#line-47) · [extF80M_div.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_div.c&lang=ru#line-58)

Источник: [softfloat.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L297) · [extF80M_div.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_div.c#L47)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_9c10f0333a91d9a1"></a>
## `extF80M_eq`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `@const_extFloat80_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool extF80M_eq ( const extFloat80_t * , const extFloat80_t * )
```

**Нативный результат:** `bool`.

**Форма вызова [`extF80M_eq`](../number.lm2#L14826):**

```lm2
number\float\softfloat\extF80M_eq(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [extF80M_eq.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq.c&lang=ru#line-46) · [extF80M_eq.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq.c&lang=ru#line-55)

Источник: [softfloat.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L300) · [extF80M_eq.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_eq.c#L46)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_e22a675c48404dea"></a>
## `extF80M_eq_signaling`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `@const_extFloat80_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool extF80M_eq_signaling ( const extFloat80_t * , const extFloat80_t * )
```

**Нативный результат:** `bool`.

**Форма вызова [`extF80M_eq_signaling`](../number.lm2#L14832):**

```lm2
number\float\softfloat\extF80M_eq_signaling(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [extF80M_eq_signaling.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq_signaling.c&lang=ru#line-45) · [extF80M_eq_signaling.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq_signaling.c&lang=ru#line-54)

Источник: [softfloat.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L303) · [extF80M_eq_signaling.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_eq_signaling.c#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_53f0887eb8142be3"></a>
## `extF80M_isSignalingNaN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `native_bool`.

```c
bool extF80M_isSignalingNaN ( const extFloat80_t * )
```

**Нативный результат:** `bool`.

**Форма вызова [`extF80M_isSignalingNaN`](../number.lm2#L14892):**

```lm2
number\float\softfloat\extF80M_isSignalingNaN(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [extF80M_isSignalingNaN.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2FextF80M_isSignalingNaN.c&lang=ru#line-44)

Источник: [softfloat.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L306) · [extF80M_isSignalingNaN.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/8086-SSE/extF80M_isSignalingNaN.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_4cb8d3c3b0a5f3cd"></a>
## `extF80M_le`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `@const_extFloat80_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool extF80M_le ( const extFloat80_t * , const extFloat80_t * )
```

**Нативный результат:** `bool`.

**Форма вызова [`extF80M_le`](../number.lm2#L14838):**

```lm2
number\float\softfloat\extF80M_le(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [extF80M_le.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le.c&lang=ru#line-45) · [extF80M_le.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le.c&lang=ru#line-54)

Источник: [softfloat.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L301) · [extF80M_le.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_le.c#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_ca16ee433bf305b2"></a>
## `extF80M_le_quiet`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `@const_extFloat80_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool extF80M_le_quiet ( const extFloat80_t * , const extFloat80_t * )
```

**Нативный результат:** `bool`.

**Форма вызова [`extF80M_le_quiet`](../number.lm2#L14844):**

```lm2
number\float\softfloat\extF80M_le_quiet(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [extF80M_le_quiet.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le_quiet.c&lang=ru#line-46) · [extF80M_le_quiet.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le_quiet.c&lang=ru#line-55)

Источник: [softfloat.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L304) · [extF80M_le_quiet.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_le_quiet.c#L46)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_a69c627293310b0b"></a>
## `extF80M_lt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `@const_extFloat80_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool extF80M_lt ( const extFloat80_t * , const extFloat80_t * )
```

**Нативный результат:** `bool`.

**Форма вызова [`extF80M_lt`](../number.lm2#L14850):**

```lm2
number\float\softfloat\extF80M_lt(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [extF80M_lt.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt.c&lang=ru#line-45) · [extF80M_lt.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt.c&lang=ru#line-54)

Источник: [softfloat.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L302) · [extF80M_lt.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_lt.c#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_1e24a37a703d0176"></a>
## `extF80M_lt_quiet`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `@const_extFloat80_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool extF80M_lt_quiet ( const extFloat80_t * , const extFloat80_t * )
```

**Нативный результат:** `bool`.

**Форма вызова [`extF80M_lt_quiet`](../number.lm2#L14856):**

```lm2
number\float\softfloat\extF80M_lt_quiet(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [extF80M_lt_quiet.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt_quiet.c&lang=ru#line-46) · [extF80M_lt_quiet.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt_quiet.c&lang=ru#line-55)

Источник: [softfloat.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L305) · [extF80M_lt_quiet.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_lt_quiet.c#L46)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_56152a505740c0f5"></a>
## `extF80M_mul`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `@const_extFloat80_t` | Второй числовой операнд арифметической операции или сравнения. † |
| `arg3` | `@extFloat80_t` | Место для полученного значения с плавающей точкой. † |

```c
void extF80M_mul ( const extFloat80_t * , const extFloat80_t * , extFloat80_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`extF80M_mul`](../number.lm2#L14475):**

```lm2
number\float\softfloat\extF80M_mul(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [extF80M_mul.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_mul.c&lang=ru#line-47) · [extF80M_mul.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_mul.c&lang=ru#line-58)

Источник: [softfloat.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L296) · [extF80M_mul.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_mul.c#L47)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_60d73e88105d0653"></a>
## `extF80M_rem`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `@const_extFloat80_t` | Второй числовой операнд арифметической операции или сравнения. † |
| `arg3` | `@extFloat80_t` | Место для полученного значения с плавающей точкой. † |

```c
void extF80M_rem ( const extFloat80_t * , const extFloat80_t * , extFloat80_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`extF80M_rem`](../number.lm2#L14482):**

```lm2
number\float\softfloat\extF80M_rem(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [extF80M_rem.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_rem.c&lang=ru#line-47) · [extF80M_rem.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_rem.c&lang=ru#line-58)

Источник: [softfloat.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L298) · [extF80M_rem.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_rem.c#L47)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_1002d6d4221d7474"></a>
## `extF80M_roundToInt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `uint_fast8_t` | Режим округления для преобразования или операции округления. † |
| `arg3` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |
| `arg4` | `@extFloat80_t` | Место для полученного значения с плавающей точкой. † |

```c
void extF80M_roundToInt ( const extFloat80_t * , uint_fast8_t , bool , extFloat80_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`extF80M_roundToInt`](../number.lm2#L14579):**

```lm2
number\float\softfloat\extF80M_roundToInt(input_arg1 input_arg2 input_arg3 input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [extF80M_roundToInt.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_roundToInt.c&lang=ru#line-47) · [extF80M_roundToInt.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_roundToInt.c&lang=ru#line-62)

Источник: [softfloat.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L292) · [extF80M_roundToInt.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_roundToInt.c#L47) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_6e187ecc809b35af"></a>
## `extF80M_sqrt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `@extFloat80_t` | Место для полученного значения с плавающей точкой. † |

```c
void extF80M_sqrt ( const extFloat80_t * , extFloat80_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`extF80M_sqrt`](../number.lm2#L14500):**

```lm2
number\float\softfloat\extF80M_sqrt(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [extF80M_sqrt.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sqrt.c&lang=ru#line-46) · [extF80M_sqrt.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sqrt.c&lang=ru#line-55)

Источник: [softfloat.h:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L299) · [extF80M_sqrt.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_sqrt.c#L46)

**По теме:** [DevDocs: sqrt (связанная операция C)](https://devdocs.io/c/numeric/math/sqrt) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_f4e8658ddc100e61"></a>
## `extF80M_sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `@const_extFloat80_t` | Второй числовой операнд арифметической операции или сравнения. † |
| `arg3` | `@extFloat80_t` | Место для полученного значения с плавающей точкой. † |

```c
void extF80M_sub ( const extFloat80_t * , const extFloat80_t * , extFloat80_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`extF80M_sub`](../number.lm2#L14489):**

```lm2
number\float\softfloat\extF80M_sub(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [extF80M_sub.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sub.c&lang=ru#line-45) · [extF80M_sub.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sub.c&lang=ru#line-86)

Источник: [softfloat.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L295) · [extF80M_sub.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_sub.c#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_0f856cf795768cc3"></a>
## `extF80M_to_f128M`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `@float128_t` | Место для полученного значения с плавающей точкой. † |

```c
void extF80M_to_f128M ( const extFloat80_t * , float128_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`extF80M_to_f128M`](../number.lm2#L14511):**

```lm2
number\float\softfloat\extF80M_to_f128M(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [extF80M_to_f128M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f128M.c&lang=ru#line-46) · [extF80M_to_f128M.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f128M.c&lang=ru#line-55)

Источник: [softfloat.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L290) · [extF80M_to_f128M.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_to_f128M.c#L46)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_fddd1b965fde99e8"></a>
## `extF80M_to_f16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `float16_t`.

```c
float16_t extF80M_to_f16 ( const extFloat80_t * )
```

**Нативный результат:** `float16_t`.

**Форма вызова [`extF80M_to_f16`](../number.lm2#L14865):**

```lm2
number\float\softfloat\extF80M_to_f16(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [extF80M_to_f16.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f16.c&lang=ru#line-46) · [extF80M_to_f16.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f16.c&lang=ru#line-55)

Источник: [softfloat.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L287) · [extF80M_to_f16.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_to_f16.c#L46)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_f73e8cd9ef67150f"></a>
## `extF80M_to_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `float32_t`.

```c
float32_t extF80M_to_f32 ( const extFloat80_t * )
```

**Нативный результат:** `float32_t`.

**Форма вызова [`extF80M_to_f32`](../number.lm2#L14874):**

```lm2
number\float\softfloat\extF80M_to_f32(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [extF80M_to_f32.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f32.c&lang=ru#line-46) · [extF80M_to_f32.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f32.c&lang=ru#line-55)

Источник: [softfloat.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L288) · [extF80M_to_f32.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_to_f32.c#L46)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_f3a52bcc6461a1d6"></a>
## `extF80M_to_f64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `float64_t`.

```c
float64_t extF80M_to_f64 ( const extFloat80_t * )
```

**Нативный результат:** `float64_t`.

**Форма вызова [`extF80M_to_f64`](../number.lm2#L14883):**

```lm2
number\float\softfloat\extF80M_to_f64(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [extF80M_to_f64.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f64.c&lang=ru#line-46) · [extF80M_to_f64.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f64.c&lang=ru#line-55)

Источник: [softfloat.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L289) · [extF80M_to_f64.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_to_f64.c#L46)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_1f2b0b61dd1bb3d5"></a>
## `extF80M_to_i32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `uint_fast8_t` | Режим округления для преобразования или операции округления. † |
| `arg3` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `int_fast32_t`.

```c
int_fast32_t extF80M_to_i32 ( const extFloat80_t * , uint_fast8_t , bool )
```

**Нативный результат:** `int_fast32_t`.

**Форма вызова [`extF80M_to_i32`](../number.lm2#L14525):**

```lm2
number\float\softfloat\extF80M_to_i32(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [extF80M_to_i32.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32.c&lang=ru#line-47) · [extF80M_to_i32.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32.c&lang=ru#line-58)

Источник: [softfloat.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L281) · [extF80M_to_i32.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_to_i32.c#L47) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_479160f805fe7565"></a>
## `extF80M_to_i32_r_minMag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `int_fast32_t`.

```c
int_fast32_t extF80M_to_i32_r_minMag ( const extFloat80_t * , bool )
```

**Нативный результат:** `int_fast32_t`.

**Форма вызова [`extF80M_to_i32_r_minMag`](../number.lm2#L14415):**

```lm2
number\float\softfloat\extF80M_to_i32_r_minMag(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [extF80M_to_i32_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32_r_minMag.c&lang=ru#line-46) · [extF80M_to_i32_r_minMag.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32_r_minMag.c&lang=ru#line-55)

Источник: [softfloat.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L285) · [extF80M_to_i32_r_minMag.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_to_i32_r_minMag.c#L46) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_3494e5a8f4002ac5"></a>
## `extF80M_to_i64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `uint_fast8_t` | Режим округления для преобразования или операции округления. † |
| `arg3` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `int_fast64_t`.

```c
int_fast64_t extF80M_to_i64 ( const extFloat80_t * , uint_fast8_t , bool )
```

**Нативный результат:** `int_fast64_t`.

**Форма вызова [`extF80M_to_i64`](../number.lm2#L14538):**

```lm2
number\float\softfloat\extF80M_to_i64(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [extF80M_to_i64.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64.c&lang=ru#line-47) · [extF80M_to_i64.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64.c&lang=ru#line-58)

Источник: [softfloat.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L282) · [extF80M_to_i64.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_to_i64.c#L47) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_9fbbe1d1c470c333"></a>
## `extF80M_to_i64_r_minMag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `int_fast64_t`.

```c
int_fast64_t extF80M_to_i64_r_minMag ( const extFloat80_t * , bool )
```

**Нативный результат:** `int_fast64_t`.

**Форма вызова [`extF80M_to_i64_r_minMag`](../number.lm2#L14426):**

```lm2
number\float\softfloat\extF80M_to_i64_r_minMag(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [extF80M_to_i64_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64_r_minMag.c&lang=ru#line-46) · [extF80M_to_i64_r_minMag.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64_r_minMag.c&lang=ru#line-55)

Источник: [softfloat.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L286) · [extF80M_to_i64_r_minMag.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_to_i64_r_minMag.c#L46) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_dc14c34e1eedc9d0"></a>
## `extF80M_to_ui32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `uint_fast8_t` | Режим округления для преобразования или операции округления. † |
| `arg3` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `uint_fast32_t`.

```c
uint_fast32_t extF80M_to_ui32 ( const extFloat80_t * , uint_fast8_t , bool )
```

**Нативный результат:** `uint_fast32_t`.

**Форма вызова [`extF80M_to_ui32`](../number.lm2#L14551):**

```lm2
number\float\softfloat\extF80M_to_ui32(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [extF80M_to_ui32.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32.c&lang=ru#line-47) · [extF80M_to_ui32.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32.c&lang=ru#line-58)

Источник: [softfloat.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L279) · [extF80M_to_ui32.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_to_ui32.c#L47) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_f3bdf9cfce9935cb"></a>
## `extF80M_to_ui32_r_minMag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `uint_fast32_t`.

```c
uint_fast32_t extF80M_to_ui32_r_minMag ( const extFloat80_t * , bool )
```

**Нативный результат:** `uint_fast32_t`.

**Форма вызова [`extF80M_to_ui32_r_minMag`](../number.lm2#L14437):**

```lm2
number\float\softfloat\extF80M_to_ui32_r_minMag(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [extF80M_to_ui32_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32_r_minMag.c&lang=ru#line-46) · [extF80M_to_ui32_r_minMag.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32_r_minMag.c&lang=ru#line-55)

Источник: [softfloat.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L283) · [extF80M_to_ui32_r_minMag.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_to_ui32_r_minMag.c#L46) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_f610bb96bf8609d0"></a>
## `extF80M_to_ui64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `uint_fast8_t` | Режим округления для преобразования или операции округления. † |
| `arg3` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `uint_fast64_t`.

```c
uint_fast64_t extF80M_to_ui64 ( const extFloat80_t * , uint_fast8_t , bool )
```

**Нативный результат:** `uint_fast64_t`.

**Форма вызова [`extF80M_to_ui64`](../number.lm2#L14564):**

```lm2
number\float\softfloat\extF80M_to_ui64(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [extF80M_to_ui64.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64.c&lang=ru#line-47) · [extF80M_to_ui64.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64.c&lang=ru#line-58)

Источник: [softfloat.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L280) · [extF80M_to_ui64.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_to_ui64.c#L47) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_951a27482d72f6be"></a>
## `extF80M_to_ui64_r_minMag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `uint_fast64_t`.

```c
uint_fast64_t extF80M_to_ui64_r_minMag ( const extFloat80_t * , bool )
```

**Нативный результат:** `uint_fast64_t`.

**Форма вызова [`extF80M_to_ui64_r_minMag`](../number.lm2#L14448):**

```lm2
number\float\softfloat\extF80M_to_ui64_r_minMag(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [extF80M_to_ui64_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64_r_minMag.c&lang=ru#line-46) · [extF80M_to_ui64_r_minMag.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64_r_minMag.c&lang=ru#line-55)

Источник: [softfloat.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L284) · [extF80M_to_ui64_r_minMag.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80M_to_ui64_r_minMag.c#L46) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_2c57de8a60a96b38"></a>
## `extF80_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `extFloat80_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `extFloat80_t`.

```c
extFloat80_t extF80_add ( extFloat80_t , extFloat80_t )
```

**Нативный результат:** `extFloat80_t`.

**Форма вызова [`extF80_add`](../number.lm2#L12920):**

```lm2
number\float\softfloat\extF80_add(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [extF80_add.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_add.c&lang=ru#line-43)

Источник: [softfloat.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L265) · [extF80_add.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_add.c#L43)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_02c7fee9df80acbe"></a>
## `extF80_div`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `extFloat80_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `extFloat80_t`.

```c
extFloat80_t extF80_div ( extFloat80_t , extFloat80_t )
```

**Нативный результат:** `extFloat80_t`.

**Форма вызова [`extF80_div`](../number.lm2#L12926):**

```lm2
number\float\softfloat\extF80_div(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [extF80_div.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_div.c&lang=ru#line-44)

Источник: [softfloat.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L268) · [extF80_div.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_div.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_4927f978f652b68d"></a>
## `extF80_eq`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `extFloat80_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool extF80_eq ( extFloat80_t , extFloat80_t )
```

**Нативный результат:** `bool`.

**Форма вызова [`extF80_eq`](../number.lm2#L12955):**

```lm2
number\float\softfloat\extF80_eq(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [extF80_eq.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_eq.c&lang=ru#line-44)

Источник: [softfloat.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L271) · [extF80_eq.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_eq.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_f2c93a4c8c3dc3b9"></a>
## `extF80_eq_signaling`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `extFloat80_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool extF80_eq_signaling ( extFloat80_t , extFloat80_t )
```

**Нативный результат:** `bool`.

**Форма вызова [`extF80_eq_signaling`](../number.lm2#L12961):**

```lm2
number\float\softfloat\extF80_eq_signaling(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [extF80_eq_signaling.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_eq_signaling.c&lang=ru#line-43)

Источник: [softfloat.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L274) · [extF80_eq_signaling.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_eq_signaling.c#L43)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_e7f3d13c0dab62a7"></a>
## `extF80_isSignalingNaN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `native_bool`.

```c
bool extF80_isSignalingNaN ( extFloat80_t )
```

**Нативный результат:** `bool`.

**Форма вызова [`extF80_isSignalingNaN`](../number.lm2#L13030):**

```lm2
number\float\softfloat\extF80_isSignalingNaN(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [extF80_isSignalingNaN.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_isSignalingNaN.c&lang=ru#line-43)

Источник: [softfloat.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L277) · [extF80_isSignalingNaN.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_isSignalingNaN.c#L43)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_2fb942029a90981d"></a>
## `extF80_le`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `extFloat80_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool extF80_le ( extFloat80_t , extFloat80_t )
```

**Нативный результат:** `bool`.

**Форма вызова [`extF80_le`](../number.lm2#L12967):**

```lm2
number\float\softfloat\extF80_le(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [extF80_le.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_le.c&lang=ru#line-44)

Источник: [softfloat.h:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L272) · [extF80_le.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_le.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_1bf2f94eeb71d1c3"></a>
## `extF80_le_quiet`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `extFloat80_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool extF80_le_quiet ( extFloat80_t , extFloat80_t )
```

**Нативный результат:** `bool`.

**Форма вызова [`extF80_le_quiet`](../number.lm2#L12973):**

```lm2
number\float\softfloat\extF80_le_quiet(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [extF80_le_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_le_quiet.c&lang=ru#line-44)

Источник: [softfloat.h:275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L275) · [extF80_le_quiet.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_le_quiet.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_d67e2002221dfbe5"></a>
## `extF80_lt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `extFloat80_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool extF80_lt ( extFloat80_t , extFloat80_t )
```

**Нативный результат:** `bool`.

**Форма вызова [`extF80_lt`](../number.lm2#L12979):**

```lm2
number\float\softfloat\extF80_lt(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [extF80_lt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_lt.c&lang=ru#line-44)

Источник: [softfloat.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L273) · [extF80_lt.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_lt.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_938ef553ab52c13d"></a>
## `extF80_lt_quiet`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `extFloat80_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool extF80_lt_quiet ( extFloat80_t , extFloat80_t )
```

**Нативный результат:** `bool`.

**Форма вызова [`extF80_lt_quiet`](../number.lm2#L12985):**

```lm2
number\float\softfloat\extF80_lt_quiet(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [extF80_lt_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_lt_quiet.c&lang=ru#line-44)

Источник: [softfloat.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L276) · [extF80_lt_quiet.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_lt_quiet.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_bbdda61bdb64d6aa"></a>
## `extF80_mul`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `extFloat80_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `extFloat80_t`.

```c
extFloat80_t extF80_mul ( extFloat80_t , extFloat80_t )
```

**Нативный результат:** `extFloat80_t`.

**Форма вызова [`extF80_mul`](../number.lm2#L12932):**

```lm2
number\float\softfloat\extF80_mul(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [extF80_mul.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_mul.c&lang=ru#line-44)

Источник: [softfloat.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L267) · [extF80_mul.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_mul.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_32b5b9b54c923e1c"></a>
## `extF80_rem`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `extFloat80_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `extFloat80_t`.

```c
extFloat80_t extF80_rem ( extFloat80_t , extFloat80_t )
```

**Нативный результат:** `extFloat80_t`.

**Форма вызова [`extF80_rem`](../number.lm2#L12938):**

```lm2
number\float\softfloat\extF80_rem(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [extF80_rem.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_rem.c&lang=ru#line-44)

Источник: [softfloat.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L269) · [extF80_rem.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_rem.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_9b12329295901522"></a>
## `extF80_roundToInt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `uint_fast8_t` | Режим округления для преобразования или операции округления. † |
| `arg3` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `extFloat80_t`.

```c
extFloat80_t extF80_roundToInt ( extFloat80_t , uint_fast8_t , bool )
```

**Нативный результат:** `extFloat80_t`.

**Форма вызова [`extF80_roundToInt`](../number.lm2#L13797):**

```lm2
number\float\softfloat\extF80_roundToInt(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [extF80_roundToInt.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_roundToInt.c&lang=ru#line-45)

Источник: [softfloat.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L264) · [extF80_roundToInt.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_roundToInt.c#L45) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_60b84e9cfac9b587"></a>
## `extF80_sqrt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `extFloat80_t`.

```c
extFloat80_t extF80_sqrt ( extFloat80_t )
```

**Нативный результат:** `extFloat80_t`.

**Форма вызова [`extF80_sqrt`](../number.lm2#L12909):**

```lm2
number\float\softfloat\extF80_sqrt(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [extF80_sqrt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_sqrt.c&lang=ru#line-44)

Источник: [softfloat.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L270) · [extF80_sqrt.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_sqrt.c#L44)

**По теме:** [DevDocs: sqrt (связанная операция C)](https://devdocs.io/c/numeric/math/sqrt) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_e45a72ced8c7af0f"></a>
## `extF80_sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `extFloat80_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `extFloat80_t`.

```c
extFloat80_t extF80_sub ( extFloat80_t , extFloat80_t )
```

**Нативный результат:** `extFloat80_t`.

**Форма вызова [`extF80_sub`](../number.lm2#L12944):**

```lm2
number\float\softfloat\extF80_sub(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [extF80_sub.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_sub.c&lang=ru#line-43)

Источник: [softfloat.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L266) · [extF80_sub.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_sub.c#L43)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_7e3c8db0562c27d1"></a>
## `extF80_to_f128`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `float128_t`.

```c
float128_t extF80_to_f128 ( extFloat80_t )
```

**Нативный результат:** `float128_t`.

**Форма вызова [`extF80_to_f128`](../number.lm2#L12994):**

```lm2
number\float\softfloat\extF80_to_f128(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [extF80_to_f128.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f128.c&lang=ru#line-44)

Источник: [softfloat.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L263) · [extF80_to_f128.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_to_f128.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_ee6225fb6690d562"></a>
## `extF80_to_f16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `float16_t`.

```c
float16_t extF80_to_f16 ( extFloat80_t )
```

**Нативный результат:** `float16_t`.

**Форма вызова [`extF80_to_f16`](../number.lm2#L13003):**

```lm2
number\float\softfloat\extF80_to_f16(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [extF80_to_f16.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f16.c&lang=ru#line-44)

Источник: [softfloat.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L260) · [extF80_to_f16.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_to_f16.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_74c51d8a56a4db89"></a>
## `extF80_to_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `float32_t`.

```c
float32_t extF80_to_f32 ( extFloat80_t )
```

**Нативный результат:** `float32_t`.

**Форма вызова [`extF80_to_f32`](../number.lm2#L13012):**

```lm2
number\float\softfloat\extF80_to_f32(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [extF80_to_f32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f32.c&lang=ru#line-44)

Источник: [softfloat.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L261) · [extF80_to_f32.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_to_f32.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_b34b4a89521e94b1"></a>
## `extF80_to_f64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `float64_t`.

```c
float64_t extF80_to_f64 ( extFloat80_t )
```

**Нативный результат:** `float64_t`.

**Форма вызова [`extF80_to_f64`](../number.lm2#L13021):**

```lm2
number\float\softfloat\extF80_to_f64(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [extF80_to_f64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f64.c&lang=ru#line-44)

Источник: [softfloat.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L262) · [extF80_to_f64.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_to_f64.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_7e49cbd5044ea73e"></a>
## `extF80_to_i32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `uint_fast8_t` | Режим округления для преобразования или операции округления. † |
| `arg3` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `int_fast32_t`.

```c
int_fast32_t extF80_to_i32 ( extFloat80_t , uint_fast8_t , bool )
```

**Нативный результат:** `int_fast32_t`.

**Форма вызова [`extF80_to_i32`](../number.lm2#L13810):**

```lm2
number\float\softfloat\extF80_to_i32(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [extF80_to_i32.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i32.c&lang=ru#line-45)

Источник: [softfloat.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L254) · [extF80_to_i32.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_to_i32.c#L45) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_9f9363ccebc9918d"></a>
## `extF80_to_i32_r_minMag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `int_fast32_t`.

```c
int_fast32_t extF80_to_i32_r_minMag ( extFloat80_t , bool )
```

**Нативный результат:** `int_fast32_t`.

**Форма вызова [`extF80_to_i32_r_minMag`](../number.lm2#L13750):**

```lm2
number\float\softfloat\extF80_to_i32_r_minMag(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [extF80_to_i32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i32_r_minMag.c&lang=ru#line-44)

Источник: [softfloat.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L258) · [extF80_to_i32_r_minMag.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_to_i32_r_minMag.c#L44) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_4af99881e5570623"></a>
## `extF80_to_i64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `uint_fast8_t` | Режим округления для преобразования или операции округления. † |
| `arg3` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `int_fast64_t`.

```c
int_fast64_t extF80_to_i64 ( extFloat80_t , uint_fast8_t , bool )
```

**Нативный результат:** `int_fast64_t`.

**Форма вызова [`extF80_to_i64`](../number.lm2#L13823):**

```lm2
number\float\softfloat\extF80_to_i64(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [extF80_to_i64.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i64.c&lang=ru#line-45)

Источник: [softfloat.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L255) · [extF80_to_i64.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_to_i64.c#L45) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_55a2c4313a72ae71"></a>
## `extF80_to_i64_r_minMag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `int_fast64_t`.

```c
int_fast64_t extF80_to_i64_r_minMag ( extFloat80_t , bool )
```

**Нативный результат:** `int_fast64_t`.

**Форма вызова [`extF80_to_i64_r_minMag`](../number.lm2#L13761):**

```lm2
number\float\softfloat\extF80_to_i64_r_minMag(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [extF80_to_i64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i64_r_minMag.c&lang=ru#line-44)

Источник: [softfloat.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L259) · [extF80_to_i64_r_minMag.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_to_i64_r_minMag.c#L44) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_7be9f46360556049"></a>
## `extF80_to_ui32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `uint_fast8_t` | Режим округления для преобразования или операции округления. † |
| `arg3` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `uint_fast32_t`.

```c
uint_fast32_t extF80_to_ui32 ( extFloat80_t , uint_fast8_t , bool )
```

**Нативный результат:** `uint_fast32_t`.

**Форма вызова [`extF80_to_ui32`](../number.lm2#L13836):**

```lm2
number\float\softfloat\extF80_to_ui32(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [extF80_to_ui32.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui32.c&lang=ru#line-45)

Источник: [softfloat.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L252) · [extF80_to_ui32.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_to_ui32.c#L45) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_9dcfba27417bd69a"></a>
## `extF80_to_ui32_r_minMag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `uint_fast32_t`.

```c
uint_fast32_t extF80_to_ui32_r_minMag ( extFloat80_t , bool )
```

**Нативный результат:** `uint_fast32_t`.

**Форма вызова [`extF80_to_ui32_r_minMag`](../number.lm2#L13772):**

```lm2
number\float\softfloat\extF80_to_ui32_r_minMag(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [extF80_to_ui32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui32_r_minMag.c&lang=ru#line-44)

Источник: [softfloat.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L256) · [extF80_to_ui32_r_minMag.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_to_ui32_r_minMag.c#L44) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_5c42ca9c97b4b34e"></a>
## `extF80_to_ui64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `uint_fast8_t` | Режим округления для преобразования или операции округления. † |
| `arg3` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `uint_fast64_t`.

```c
uint_fast64_t extF80_to_ui64 ( extFloat80_t , uint_fast8_t , bool )
```

**Нативный результат:** `uint_fast64_t`.

**Форма вызова [`extF80_to_ui64`](../number.lm2#L13849):**

```lm2
number\float\softfloat\extF80_to_ui64(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [extF80_to_ui64.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui64.c&lang=ru#line-45)

Источник: [softfloat.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L253) · [extF80_to_ui64.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_to_ui64.c#L45) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_444b15c67f4f881e"></a>
## `extF80_to_ui64_r_minMag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `uint_fast64_t`.

```c
uint_fast64_t extF80_to_ui64_r_minMag ( extFloat80_t , bool )
```

**Нативный результат:** `uint_fast64_t`.

**Форма вызова [`extF80_to_ui64_r_minMag`](../number.lm2#L13783):**

```lm2
number\float\softfloat\extF80_to_ui64_r_minMag(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [extF80_to_ui64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui64_r_minMag.c&lang=ru#line-44)

Источник: [softfloat.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L257) · [extF80_to_ui64_r_minMag.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/extF80_to_ui64_r_minMag.c#L44) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_4a5d22ceae5fac7e"></a>
## `f128M_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `@const_float128_t` | Второй числовой операнд арифметической операции или сравнения. † |
| `arg3` | `@float128_t` | Место для полученного значения с плавающей точкой. † |

```c
void f128M_add ( const float128_t * , const float128_t * , float128_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`f128M_add`](../number.lm2#L14652):**

```lm2
number\float\softfloat\f128M_add(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [f128M_add.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_add.c&lang=ru#line-46) · [f128M_add.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_add.c&lang=ru#line-84)

Источник: [softfloat.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L353) · [f128M_add.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_add.c#L46)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_27187426189e1c3d"></a>
## `f128M_div`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `@const_float128_t` | Второй числовой операнд арифметической операции или сравнения. † |
| `arg3` | `@float128_t` | Место для полученного значения с плавающей точкой. † |

```c
void f128M_div ( const float128_t * , const float128_t * , float128_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`f128M_div`](../number.lm2#L14659):**

```lm2
number\float\softfloat\f128M_div(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [f128M_div.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_div.c&lang=ru#line-47) · [f128M_div.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_div.c&lang=ru#line-57)

Источник: [softfloat.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L360) · [f128M_div.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_div.c#L47)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_367e49654803618c"></a>
## `f128M_eq`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `@const_float128_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool f128M_eq ( const float128_t * , const float128_t * )
```

**Нативный результат:** `bool`.

**Форма вызова [`f128M_eq`](../number.lm2#L14904):**

```lm2
number\float\softfloat\f128M_eq(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [f128M_eq.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq.c&lang=ru#line-46) · [f128M_eq.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq.c&lang=ru#line-55)

Источник: [softfloat.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L363) · [f128M_eq.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_eq.c#L46)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_9ffe5a187fec92f8"></a>
## `f128M_eq_signaling`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `@const_float128_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool f128M_eq_signaling ( const float128_t * , const float128_t * )
```

**Нативный результат:** `bool`.

**Форма вызова [`f128M_eq_signaling`](../number.lm2#L14910):**

```lm2
number\float\softfloat\f128M_eq_signaling(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [f128M_eq_signaling.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq_signaling.c&lang=ru#line-46) · [f128M_eq_signaling.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq_signaling.c&lang=ru#line-55)

Источник: [softfloat.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L366) · [f128M_eq_signaling.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_eq_signaling.c#L46)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_5e30659d2e11738f"></a>
## `f128M_isSignalingNaN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_float128_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `native_bool`.

```c
bool f128M_isSignalingNaN ( const float128_t * )
```

**Нативный результат:** `bool`.

**Форма вызова [`f128M_isSignalingNaN`](../number.lm2#L14970):**

```lm2
number\float\softfloat\f128M_isSignalingNaN(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f128M_isSignalingNaN.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2Ff128M_isSignalingNaN.c&lang=ru#line-45)

Источник: [softfloat.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L369) · [f128M_isSignalingNaN.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/8086-SSE/f128M_isSignalingNaN.c#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_16e05efc015b3bbf"></a>
## `f128M_le`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `@const_float128_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool f128M_le ( const float128_t * , const float128_t * )
```

**Нативный результат:** `bool`.

**Форма вызова [`f128M_le`](../number.lm2#L14916):**

```lm2
number\float\softfloat\f128M_le(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [f128M_le.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le.c&lang=ru#line-45) · [f128M_le.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le.c&lang=ru#line-54)

Источник: [softfloat.h:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L364) · [f128M_le.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_le.c#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_78b28f0b8494876f"></a>
## `f128M_le_quiet`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `@const_float128_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool f128M_le_quiet ( const float128_t * , const float128_t * )
```

**Нативный результат:** `bool`.

**Форма вызова [`f128M_le_quiet`](../number.lm2#L14922):**

```lm2
number\float\softfloat\f128M_le_quiet(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [f128M_le_quiet.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le_quiet.c&lang=ru#line-46) · [f128M_le_quiet.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le_quiet.c&lang=ru#line-55)

Источник: [softfloat.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L367) · [f128M_le_quiet.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_le_quiet.c#L46)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_75a53630764a7267"></a>
## `f128M_lt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `@const_float128_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool f128M_lt ( const float128_t * , const float128_t * )
```

**Нативный результат:** `bool`.

**Форма вызова [`f128M_lt`](../number.lm2#L14928):**

```lm2
number\float\softfloat\f128M_lt(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [f128M_lt.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt.c&lang=ru#line-45) · [f128M_lt.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt.c&lang=ru#line-54)

Источник: [softfloat.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L365) · [f128M_lt.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_lt.c#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_1165404494c28f93"></a>
## `f128M_lt_quiet`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `@const_float128_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool f128M_lt_quiet ( const float128_t * , const float128_t * )
```

**Нативный результат:** `bool`.

**Форма вызова [`f128M_lt_quiet`](../number.lm2#L14934):**

```lm2
number\float\softfloat\f128M_lt_quiet(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [f128M_lt_quiet.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt_quiet.c&lang=ru#line-46) · [f128M_lt_quiet.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt_quiet.c&lang=ru#line-55)

Источник: [softfloat.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L368) · [f128M_lt_quiet.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_lt_quiet.c#L46)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_388180e5480360b7"></a>
## `f128M_mul`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `@const_float128_t` | Второй числовой операнд арифметической операции или сравнения. † |
| `arg3` | `@float128_t` | Место для полученного значения с плавающей точкой. † |

```c
void f128M_mul ( const float128_t * , const float128_t * , float128_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`f128M_mul`](../number.lm2#L14666):**

```lm2
number\float\softfloat\f128M_mul(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [f128M_mul.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mul.c&lang=ru#line-47) · [f128M_mul.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mul.c&lang=ru#line-57)

Источник: [softfloat.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L355) · [f128M_mul.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_mul.c#L47)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_64d66187fe2ef2b8"></a>
## `f128M_mulAdd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `@const_float128_t` | Второй числовой операнд арифметической операции или сравнения. † |
| `arg3` | `@const_float128_t` | Слагаемое объединённой операции умножения и сложения. † |
| `arg4` | `@float128_t` | Место для полученного значения с плавающей точкой. † |

```c
void f128M_mulAdd ( const float128_t * , const float128_t * , const float128_t * , float128_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`f128M_mulAdd`](../number.lm2#L14639):**

```lm2
number\float\softfloat\f128M_mulAdd(input_arg1 input_arg2 input_arg3 input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [f128M_mulAdd.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mulAdd.c&lang=ru#line-45) · [f128M_mulAdd.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mulAdd.c&lang=ru#line-73)

Источник: [softfloat.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L357) · [f128M_mulAdd.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_mulAdd.c#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_cd5109b49ce58b90"></a>
## `f128M_rem`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `@const_float128_t` | Второй числовой операнд арифметической операции или сравнения. † |
| `arg3` | `@float128_t` | Место для полученного значения с плавающей точкой. † |

```c
void f128M_rem ( const float128_t * , const float128_t * , float128_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`f128M_rem`](../number.lm2#L14673):**

```lm2
number\float\softfloat\f128M_rem(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [f128M_rem.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_rem.c&lang=ru#line-47) · [f128M_rem.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_rem.c&lang=ru#line-57)

Источник: [softfloat.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L361) · [f128M_rem.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_rem.c#L47)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_cf3c9892d0592494"></a>
## `f128M_roundToInt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `uint_fast8_t` | Режим округления для преобразования или операции округления. † |
| `arg3` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |
| `arg4` | `@float128_t` | Место для полученного значения с плавающей точкой. † |

```c
void f128M_roundToInt ( const float128_t * , uint_fast8_t , bool , float128_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`f128M_roundToInt`](../number.lm2#L14770):**

```lm2
number\float\softfloat\f128M_roundToInt(input_arg1 input_arg2 input_arg3 input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [f128M_roundToInt.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_roundToInt.c&lang=ru#line-47) · [f128M_roundToInt.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_roundToInt.c&lang=ru#line-62)

Источник: [softfloat.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L352) · [f128M_roundToInt.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_roundToInt.c#L47) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_c9458016fc81db43"></a>
## `f128M_sqrt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `@float128_t` | Место для полученного значения с плавающей точкой. † |

```c
void f128M_sqrt ( const float128_t * , float128_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`f128M_sqrt`](../number.lm2#L14702):**

```lm2
number\float\softfloat\f128M_sqrt(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [f128M_sqrt.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sqrt.c&lang=ru#line-46) · [f128M_sqrt.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sqrt.c&lang=ru#line-55)

Источник: [softfloat.h:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L362) · [f128M_sqrt.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_sqrt.c#L46)

**По теме:** [DevDocs: sqrt (связанная операция C)](https://devdocs.io/c/numeric/math/sqrt) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_2e028c130dffa245"></a>
## `f128M_sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `@const_float128_t` | Второй числовой операнд арифметической операции или сравнения. † |
| `arg3` | `@float128_t` | Место для полученного значения с плавающей точкой. † |

```c
void f128M_sub ( const float128_t * , const float128_t * , float128_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`f128M_sub`](../number.lm2#L14680):**

```lm2
number\float\softfloat\f128M_sub(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [f128M_sub.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sub.c&lang=ru#line-46) · [f128M_sub.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sub.c&lang=ru#line-84)

Источник: [softfloat.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L354) · [f128M_sub.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_sub.c#L46)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_e4dce6287b99599c"></a>
## `f128M_to_extF80M`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `@extFloat80_t` | Место для полученного значения с плавающей точкой. † |

```c
void f128M_to_extF80M ( const float128_t * , extFloat80_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`f128M_to_extF80M`](../number.lm2#L14691):**

```lm2
number\float\softfloat\f128M_to_extF80M(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [f128M_to_extF80M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_extF80M.c&lang=ru#line-46) · [f128M_to_extF80M.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_extF80M.c&lang=ru#line-55)

Источник: [softfloat.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L351) · [f128M_to_extF80M.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_to_extF80M.c#L46)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_fe112ec86e2f1854"></a>
## `f128M_to_f16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_float128_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `float16_t`.

```c
float16_t f128M_to_f16 ( const float128_t * )
```

**Нативный результат:** `float16_t`.

**Форма вызова [`f128M_to_f16`](../number.lm2#L14943):**

```lm2
number\float\softfloat\f128M_to_f16(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [f128M_to_f16.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f16.c&lang=ru#line-46) · [f128M_to_f16.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f16.c&lang=ru#line-55)

Источник: [softfloat.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L348) · [f128M_to_f16.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_to_f16.c#L46)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_63eb14305637199b"></a>
## `f128M_to_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_float128_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `float32_t`.

```c
float32_t f128M_to_f32 ( const float128_t * )
```

**Нативный результат:** `float32_t`.

**Форма вызова [`f128M_to_f32`](../number.lm2#L14952):**

```lm2
number\float\softfloat\f128M_to_f32(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [f128M_to_f32.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f32.c&lang=ru#line-46) · [f128M_to_f32.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f32.c&lang=ru#line-55)

Источник: [softfloat.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L349) · [f128M_to_f32.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_to_f32.c#L46)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_615a7a184f1fcd3c"></a>
## `f128M_to_f64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_float128_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `float64_t`.

```c
float64_t f128M_to_f64 ( const float128_t * )
```

**Нативный результат:** `float64_t`.

**Форма вызова [`f128M_to_f64`](../number.lm2#L14961):**

```lm2
number\float\softfloat\f128M_to_f64(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [f128M_to_f64.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f64.c&lang=ru#line-46) · [f128M_to_f64.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f64.c&lang=ru#line-55)

Источник: [softfloat.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L350) · [f128M_to_f64.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_to_f64.c#L46)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_b40a4221f0c1f748"></a>
## `f128M_to_i32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `uint_fast8_t` | Режим округления для преобразования или операции округления. † |
| `arg3` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `int_fast32_t`.

```c
int_fast32_t f128M_to_i32 ( const float128_t * , uint_fast8_t , bool )
```

**Нативный результат:** `int_fast32_t`.

**Форма вызова [`f128M_to_i32`](../number.lm2#L14716):**

```lm2
number\float\softfloat\f128M_to_i32(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [f128M_to_i32.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32.c&lang=ru#line-47) · [f128M_to_i32.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32.c&lang=ru#line-57)

Источник: [softfloat.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L342) · [f128M_to_i32.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_to_i32.c#L47) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_56869a0fb2313354"></a>
## `f128M_to_i32_r_minMag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `int_fast32_t`.

```c
int_fast32_t f128M_to_i32_r_minMag ( const float128_t * , bool )
```

**Нативный результат:** `int_fast32_t`.

**Форма вызова [`f128M_to_i32_r_minMag`](../number.lm2#L14591):**

```lm2
number\float\softfloat\f128M_to_i32_r_minMag(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [f128M_to_i32_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32_r_minMag.c&lang=ru#line-46) · [f128M_to_i32_r_minMag.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32_r_minMag.c&lang=ru#line-55)

Источник: [softfloat.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L346) · [f128M_to_i32_r_minMag.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_to_i32_r_minMag.c#L46) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_ea172e43efc039f4"></a>
## `f128M_to_i64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `uint_fast8_t` | Режим округления для преобразования или операции округления. † |
| `arg3` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `int_fast64_t`.

```c
int_fast64_t f128M_to_i64 ( const float128_t * , uint_fast8_t , bool )
```

**Нативный результат:** `int_fast64_t`.

**Форма вызова [`f128M_to_i64`](../number.lm2#L14729):**

```lm2
number\float\softfloat\f128M_to_i64(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [f128M_to_i64.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64.c&lang=ru#line-47) · [f128M_to_i64.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64.c&lang=ru#line-57)

Источник: [softfloat.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L343) · [f128M_to_i64.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_to_i64.c#L47) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_eeadbaa9f5e38b21"></a>
## `f128M_to_i64_r_minMag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `int_fast64_t`.

```c
int_fast64_t f128M_to_i64_r_minMag ( const float128_t * , bool )
```

**Нативный результат:** `int_fast64_t`.

**Форма вызова [`f128M_to_i64_r_minMag`](../number.lm2#L14602):**

```lm2
number\float\softfloat\f128M_to_i64_r_minMag(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [f128M_to_i64_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64_r_minMag.c&lang=ru#line-46) · [f128M_to_i64_r_minMag.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64_r_minMag.c&lang=ru#line-55)

Источник: [softfloat.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L347) · [f128M_to_i64_r_minMag.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_to_i64_r_minMag.c#L46) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_114faffd429aa6bd"></a>
## `f128M_to_ui32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `uint_fast8_t` | Режим округления для преобразования или операции округления. † |
| `arg3` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `uint_fast32_t`.

```c
uint_fast32_t f128M_to_ui32 ( const float128_t * , uint_fast8_t , bool )
```

**Нативный результат:** `uint_fast32_t`.

**Форма вызова [`f128M_to_ui32`](../number.lm2#L14742):**

```lm2
number\float\softfloat\f128M_to_ui32(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [f128M_to_ui32.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32.c&lang=ru#line-47) · [f128M_to_ui32.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32.c&lang=ru#line-57)

Источник: [softfloat.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L340) · [f128M_to_ui32.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_to_ui32.c#L47) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_0de0a220ec2b84f8"></a>
## `f128M_to_ui32_r_minMag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `uint_fast32_t`.

```c
uint_fast32_t f128M_to_ui32_r_minMag ( const float128_t * , bool )
```

**Нативный результат:** `uint_fast32_t`.

**Форма вызова [`f128M_to_ui32_r_minMag`](../number.lm2#L14613):**

```lm2
number\float\softfloat\f128M_to_ui32_r_minMag(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [f128M_to_ui32_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32_r_minMag.c&lang=ru#line-46) · [f128M_to_ui32_r_minMag.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32_r_minMag.c&lang=ru#line-55)

Источник: [softfloat.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L344) · [f128M_to_ui32_r_minMag.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_to_ui32_r_minMag.c#L46) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_9db65facb3c89e48"></a>
## `f128M_to_ui64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `uint_fast8_t` | Режим округления для преобразования или операции округления. † |
| `arg3` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `uint_fast64_t`.

```c
uint_fast64_t f128M_to_ui64 ( const float128_t * , uint_fast8_t , bool )
```

**Нативный результат:** `uint_fast64_t`.

**Форма вызова [`f128M_to_ui64`](../number.lm2#L14755):**

```lm2
number\float\softfloat\f128M_to_ui64(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [f128M_to_ui64.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64.c&lang=ru#line-47) · [f128M_to_ui64.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64.c&lang=ru#line-57)

Источник: [softfloat.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L341) · [f128M_to_ui64.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_to_ui64.c#L47) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_9fda389957813416"></a>
## `f128M_to_ui64_r_minMag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `uint_fast64_t`.

```c
uint_fast64_t f128M_to_ui64_r_minMag ( const float128_t * , bool )
```

**Нативный результат:** `uint_fast64_t`.

**Форма вызова [`f128M_to_ui64_r_minMag`](../number.lm2#L14624):**

```lm2
number\float\softfloat\f128M_to_ui64_r_minMag(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [f128M_to_ui64_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64_r_minMag.c&lang=ru#line-46) · [f128M_to_ui64_r_minMag.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64_r_minMag.c&lang=ru#line-55)

Источник: [softfloat.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L345) · [f128M_to_ui64_r_minMag.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128M_to_ui64_r_minMag.c#L46) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_e70e656bfc1fd2cc"></a>
## `f128_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `float128_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `float128_t`.

```c
float128_t f128_add ( float128_t , float128_t )
```

**Нативный результат:** `float128_t`.

**Форма вызова [`f128_add`](../number.lm2#L13061):**

```lm2
number\float\softfloat\f128_add(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f128_add.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_add.c&lang=ru#line-43)

Источник: [softfloat.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L325) · [f128_add.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_add.c#L43)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_1157ef3729ce03f4"></a>
## `f128_div`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `float128_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `float128_t`.

```c
float128_t f128_div ( float128_t , float128_t )
```

**Нативный результат:** `float128_t`.

**Форма вызова [`f128_div`](../number.lm2#L13067):**

```lm2
number\float\softfloat\f128_div(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f128_div.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_div.c&lang=ru#line-44)

Источник: [softfloat.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L329) · [f128_div.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_div.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_21bab0c7a628db79"></a>
## `f128_eq`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `float128_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool f128_eq ( float128_t , float128_t )
```

**Нативный результат:** `bool`.

**Форма вызова [`f128_eq`](../number.lm2#L13109):**

```lm2
number\float\softfloat\f128_eq(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f128_eq.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_eq.c&lang=ru#line-44)

Источник: [softfloat.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L332) · [f128_eq.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_eq.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_a4eae39389ab0bdc"></a>
## `f128_eq_signaling`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `float128_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool f128_eq_signaling ( float128_t , float128_t )
```

**Нативный результат:** `bool`.

**Форма вызова [`f128_eq_signaling`](../number.lm2#L13115):**

```lm2
number\float\softfloat\f128_eq_signaling(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f128_eq_signaling.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_eq_signaling.c&lang=ru#line-43)

Источник: [softfloat.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L335) · [f128_eq_signaling.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_eq_signaling.c#L43)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_28cd63699e3b2710"></a>
## `f128_isSignalingNaN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float128_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `native_bool`.

```c
bool f128_isSignalingNaN ( float128_t )
```

**Нативный результат:** `bool`.

**Форма вызова [`f128_isSignalingNaN`](../number.lm2#L13184):**

```lm2
number\float\softfloat\f128_isSignalingNaN(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f128_isSignalingNaN.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_isSignalingNaN.c&lang=ru#line-43)

Источник: [softfloat.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L338) · [f128_isSignalingNaN.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_isSignalingNaN.c#L43)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_e03647c6046b8b6b"></a>
## `f128_le`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `float128_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool f128_le ( float128_t , float128_t )
```

**Нативный результат:** `bool`.

**Форма вызова [`f128_le`](../number.lm2#L13121):**

```lm2
number\float\softfloat\f128_le(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f128_le.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_le.c&lang=ru#line-43)

Источник: [softfloat.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L333) · [f128_le.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_le.c#L43)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_c034cf49c61de0ba"></a>
## `f128_le_quiet`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `float128_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool f128_le_quiet ( float128_t , float128_t )
```

**Нативный результат:** `bool`.

**Форма вызова [`f128_le_quiet`](../number.lm2#L13127):**

```lm2
number\float\softfloat\f128_le_quiet(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f128_le_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_le_quiet.c&lang=ru#line-44)

Источник: [softfloat.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L336) · [f128_le_quiet.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_le_quiet.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_f4a88891c2ff3da4"></a>
## `f128_lt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `float128_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool f128_lt ( float128_t , float128_t )
```

**Нативный результат:** `bool`.

**Форма вызова [`f128_lt`](../number.lm2#L13133):**

```lm2
number\float\softfloat\f128_lt(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f128_lt.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_lt.c&lang=ru#line-43)

Источник: [softfloat.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L334) · [f128_lt.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_lt.c#L43)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_1f57d8d5e6c976a2"></a>
## `f128_lt_quiet`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `float128_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool f128_lt_quiet ( float128_t , float128_t )
```

**Нативный результат:** `bool`.

**Форма вызова [`f128_lt_quiet`](../number.lm2#L13139):**

```lm2
number\float\softfloat\f128_lt_quiet(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f128_lt_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_lt_quiet.c&lang=ru#line-44)

Источник: [softfloat.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L337) · [f128_lt_quiet.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_lt_quiet.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_bf405d39bea7a8d2"></a>
## `f128_mul`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `float128_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `float128_t`.

```c
float128_t f128_mul ( float128_t , float128_t )
```

**Нативный результат:** `float128_t`.

**Форма вызова [`f128_mul`](../number.lm2#L13073):**

```lm2
number\float\softfloat\f128_mul(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f128_mul.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_mul.c&lang=ru#line-44)

Источник: [softfloat.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L327) · [f128_mul.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_mul.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_73c59907436a802e"></a>
## `f128_mulAdd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `float128_t` | Второй числовой операнд арифметической операции или сравнения. † |
| `arg3` | `float128_t` | Слагаемое объединённой операции умножения и сложения. † |

**Тип результата LMX:** `float128_t`.

```c
float128_t f128_mulAdd ( float128_t , float128_t , float128_t )
```

**Нативный результат:** `float128_t`.

**Форма вызова [`f128_mulAdd`](../number.lm2#L13098):**

```lm2
number\float\softfloat\f128_mulAdd(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f128_mulAdd.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_mulAdd.c&lang=ru#line-42)

Источник: [softfloat.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L328) · [f128_mulAdd.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_mulAdd.c#L42)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_38b5224be755b261"></a>
## `f128_rem`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `float128_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `float128_t`.

```c
float128_t f128_rem ( float128_t , float128_t )
```

**Нативный результат:** `float128_t`.

**Форма вызова [`f128_rem`](../number.lm2#L13079):**

```lm2
number\float\softfloat\f128_rem(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f128_rem.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_rem.c&lang=ru#line-44)

Источник: [softfloat.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L330) · [f128_rem.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_rem.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_c4b78dec8c708a76"></a>
## `f128_roundToInt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `uint_fast8_t` | Режим округления для преобразования или операции округления. † |
| `arg3` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `float128_t`.

```c
float128_t f128_roundToInt ( float128_t , uint_fast8_t , bool )
```

**Нативный результат:** `float128_t`.

**Форма вызова [`f128_roundToInt`](../number.lm2#L13908):**

```lm2
number\float\softfloat\f128_roundToInt(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f128_roundToInt.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_roundToInt.c&lang=ru#line-45)

Источник: [softfloat.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L324) · [f128_roundToInt.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_roundToInt.c#L45) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_5ff6f7af24468277"></a>
## `f128_sqrt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float128_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `float128_t`.

```c
float128_t f128_sqrt ( float128_t )
```

**Нативный результат:** `float128_t`.

**Форма вызова [`f128_sqrt`](../number.lm2#L13050):**

```lm2
number\float\softfloat\f128_sqrt(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f128_sqrt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_sqrt.c&lang=ru#line-44)

Источник: [softfloat.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L331) · [f128_sqrt.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_sqrt.c#L44)

**По теме:** [DevDocs: sqrt (связанная операция C)](https://devdocs.io/c/numeric/math/sqrt) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_49b20d79936d47eb"></a>
## `f128_sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `float128_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `float128_t`.

```c
float128_t f128_sub ( float128_t , float128_t )
```

**Нативный результат:** `float128_t`.

**Форма вызова [`f128_sub`](../number.lm2#L13085):**

```lm2
number\float\softfloat\f128_sub(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f128_sub.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_sub.c&lang=ru#line-43)

Источник: [softfloat.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L326) · [f128_sub.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_sub.c#L43)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_75099c018224a30c"></a>
## `f128_to_extF80`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float128_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `extFloat80_t`.

```c
extFloat80_t f128_to_extF80 ( float128_t )
```

**Нативный результат:** `extFloat80_t`.

**Форма вызова [`f128_to_extF80`](../number.lm2#L13148):**

```lm2
number\float\softfloat\f128_to_extF80(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f128_to_extF80.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_extF80.c&lang=ru#line-44)

Источник: [softfloat.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L323) · [f128_to_extF80.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_to_extF80.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_1cba2a4a0bb6c817"></a>
## `f128_to_f16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float128_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `float16_t`.

```c
float16_t f128_to_f16 ( float128_t )
```

**Нативный результат:** `float16_t`.

**Форма вызова [`f128_to_f16`](../number.lm2#L13157):**

```lm2
number\float\softfloat\f128_to_f16(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f128_to_f16.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_f16.c&lang=ru#line-44)

Источник: [softfloat.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L320) · [f128_to_f16.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_to_f16.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_538a348f4e11022f"></a>
## `f128_to_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float128_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `float32_t`.

```c
float32_t f128_to_f32 ( float128_t )
```

**Нативный результат:** `float32_t`.

**Форма вызова [`f128_to_f32`](../number.lm2#L13166):**

```lm2
number\float\softfloat\f128_to_f32(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f128_to_f32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_f32.c&lang=ru#line-44)

Источник: [softfloat.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L321) · [f128_to_f32.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_to_f32.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_1bca971257a2f4c7"></a>
## `f128_to_f64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float128_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `float64_t`.

```c
float64_t f128_to_f64 ( float128_t )
```

**Нативный результат:** `float64_t`.

**Форма вызова [`f128_to_f64`](../number.lm2#L13175):**

```lm2
number\float\softfloat\f128_to_f64(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f128_to_f64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_f64.c&lang=ru#line-44)

Источник: [softfloat.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L322) · [f128_to_f64.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_to_f64.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_c26d786613038bba"></a>
## `f128_to_i32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `uint_fast8_t` | Режим округления для преобразования или операции округления. † |
| `arg3` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `int_fast32_t`.

```c
int_fast32_t f128_to_i32 ( float128_t , uint_fast8_t , bool )
```

**Нативный результат:** `int_fast32_t`.

**Форма вызова [`f128_to_i32`](../number.lm2#L13921):**

```lm2
number\float\softfloat\f128_to_i32(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f128_to_i32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i32.c&lang=ru#line-44)

Источник: [softfloat.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L314) · [f128_to_i32.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_to_i32.c#L44) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_82c6dfae1e837a3b"></a>
## `f128_to_i32_r_minMag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `int_fast32_t`.

```c
int_fast32_t f128_to_i32_r_minMag ( float128_t , bool )
```

**Нативный результат:** `int_fast32_t`.

**Форма вызова [`f128_to_i32_r_minMag`](../number.lm2#L13861):**

```lm2
number\float\softfloat\f128_to_i32_r_minMag(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f128_to_i32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i32_r_minMag.c&lang=ru#line-44)

Источник: [softfloat.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L318) · [f128_to_i32_r_minMag.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_to_i32_r_minMag.c#L44) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_c51bbf6ac76cfb0d"></a>
## `f128_to_i64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `uint_fast8_t` | Режим округления для преобразования или операции округления. † |
| `arg3` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `int_fast64_t`.

```c
int_fast64_t f128_to_i64 ( float128_t , uint_fast8_t , bool )
```

**Нативный результат:** `int_fast64_t`.

**Форма вызова [`f128_to_i64`](../number.lm2#L13934):**

```lm2
number\float\softfloat\f128_to_i64(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f128_to_i64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i64.c&lang=ru#line-44)

Источник: [softfloat.h:315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L315) · [f128_to_i64.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_to_i64.c#L44) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_03015f5808cacba7"></a>
## `f128_to_i64_r_minMag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `int_fast64_t`.

```c
int_fast64_t f128_to_i64_r_minMag ( float128_t , bool )
```

**Нативный результат:** `int_fast64_t`.

**Форма вызова [`f128_to_i64_r_minMag`](../number.lm2#L13872):**

```lm2
number\float\softfloat\f128_to_i64_r_minMag(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f128_to_i64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i64_r_minMag.c&lang=ru#line-44)

Источник: [softfloat.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L319) · [f128_to_i64_r_minMag.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_to_i64_r_minMag.c#L44) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_be678feda884549a"></a>
## `f128_to_ui32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `uint_fast8_t` | Режим округления для преобразования или операции округления. † |
| `arg3` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `uint_fast32_t`.

```c
uint_fast32_t f128_to_ui32 ( float128_t , uint_fast8_t , bool )
```

**Нативный результат:** `uint_fast32_t`.

**Форма вызова [`f128_to_ui32`](../number.lm2#L13947):**

```lm2
number\float\softfloat\f128_to_ui32(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f128_to_ui32.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui32.c&lang=ru#line-45)

Источник: [softfloat.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L312) · [f128_to_ui32.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_to_ui32.c#L45) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_ff7fd6ecdfdfdff5"></a>
## `f128_to_ui32_r_minMag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `uint_fast32_t`.

```c
uint_fast32_t f128_to_ui32_r_minMag ( float128_t , bool )
```

**Нативный результат:** `uint_fast32_t`.

**Форма вызова [`f128_to_ui32_r_minMag`](../number.lm2#L13883):**

```lm2
number\float\softfloat\f128_to_ui32_r_minMag(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f128_to_ui32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui32_r_minMag.c&lang=ru#line-44)

Источник: [softfloat.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L316) · [f128_to_ui32_r_minMag.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_to_ui32_r_minMag.c#L44) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_eeeabac9cea86602"></a>
## `f128_to_ui64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `uint_fast8_t` | Режим округления для преобразования или операции округления. † |
| `arg3` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `uint_fast64_t`.

```c
uint_fast64_t f128_to_ui64 ( float128_t , uint_fast8_t , bool )
```

**Нативный результат:** `uint_fast64_t`.

**Форма вызова [`f128_to_ui64`](../number.lm2#L13960):**

```lm2
number\float\softfloat\f128_to_ui64(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f128_to_ui64.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui64.c&lang=ru#line-45)

Источник: [softfloat.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L313) · [f128_to_ui64.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_to_ui64.c#L45) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_166b74eb3ea18aa4"></a>
## `f128_to_ui64_r_minMag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `uint_fast64_t`.

```c
uint_fast64_t f128_to_ui64_r_minMag ( float128_t , bool )
```

**Нативный результат:** `uint_fast64_t`.

**Форма вызова [`f128_to_ui64_r_minMag`](../number.lm2#L13894):**

```lm2
number\float\softfloat\f128_to_ui64_r_minMag(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f128_to_ui64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui64_r_minMag.c&lang=ru#line-44)

Источник: [softfloat.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L317) · [f128_to_ui64_r_minMag.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f128_to_ui64_r_minMag.c#L44) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_5480714c999883ca"></a>
## `f16_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float16_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `float16_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `float16_t`.

```c
float16_t f16_add ( float16_t , float16_t )
```

**Нативный результат:** `float16_t`.

**Форма вызова [`f16_add`](../number.lm2#L13215):**

```lm2
number\float\softfloat\f16_add(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f16_add.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_add.c&lang=ru#line-43)

Источник: [softfloat.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L157) · [f16_add.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_add.c#L43)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_5d3c905956ae4dcc"></a>
## `f16_div`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float16_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `float16_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `float16_t`.

```c
float16_t f16_div ( float16_t , float16_t )
```

**Нативный результат:** `float16_t`.

**Форма вызова [`f16_div`](../number.lm2#L13221):**

```lm2
number\float\softfloat\f16_div(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f16_div.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_div.c&lang=ru#line-47)

Источник: [softfloat.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L161) · [f16_div.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_div.c#L47)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_1e5ece3dd9a6085b"></a>
## `f16_eq`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float16_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `float16_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool f16_eq ( float16_t , float16_t )
```

**Нативный результат:** `bool`.

**Форма вызова [`f16_eq`](../number.lm2#L13263):**

```lm2
number\float\softfloat\f16_eq(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f16_eq.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_eq.c&lang=ru#line-44)

Источник: [softfloat.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L164) · [f16_eq.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_eq.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_2cedf6ac2fef4200"></a>
## `f16_eq_signaling`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float16_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `float16_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool f16_eq_signaling ( float16_t , float16_t )
```

**Нативный результат:** `bool`.

**Форма вызова [`f16_eq_signaling`](../number.lm2#L13269):**

```lm2
number\float\softfloat\f16_eq_signaling(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f16_eq_signaling.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_eq_signaling.c&lang=ru#line-43)

Источник: [softfloat.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L167) · [f16_eq_signaling.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_eq_signaling.c#L43)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_eeb4e8e65c25d83e"></a>
## `f16_isSignalingNaN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float16_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `native_bool`.

```c
bool f16_isSignalingNaN ( float16_t )
```

**Нативный результат:** `bool`.

**Форма вызова [`f16_isSignalingNaN`](../number.lm2#L13338):**

```lm2
number\float\softfloat\f16_isSignalingNaN(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f16_isSignalingNaN.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_isSignalingNaN.c&lang=ru#line-43)

Источник: [softfloat.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L170) · [f16_isSignalingNaN.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_isSignalingNaN.c#L43)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_53f4e66b4d14c5ec"></a>
## `f16_le`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float16_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `float16_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool f16_le ( float16_t , float16_t )
```

**Нативный результат:** `bool`.

**Форма вызова [`f16_le`](../number.lm2#L13275):**

```lm2
number\float\softfloat\f16_le(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f16_le.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_le.c&lang=ru#line-43)

Источник: [softfloat.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L165) · [f16_le.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_le.c#L43)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_c38367ae37aafbb7"></a>
## `f16_le_quiet`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float16_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `float16_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool f16_le_quiet ( float16_t , float16_t )
```

**Нативный результат:** `bool`.

**Форма вызова [`f16_le_quiet`](../number.lm2#L13281):**

```lm2
number\float\softfloat\f16_le_quiet(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f16_le_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_le_quiet.c&lang=ru#line-44)

Источник: [softfloat.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L168) · [f16_le_quiet.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_le_quiet.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_b33be2445b6e9bdc"></a>
## `f16_lt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float16_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `float16_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool f16_lt ( float16_t , float16_t )
```

**Нативный результат:** `bool`.

**Форма вызова [`f16_lt`](../number.lm2#L13287):**

```lm2
number\float\softfloat\f16_lt(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f16_lt.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_lt.c&lang=ru#line-43)

Источник: [softfloat.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L166) · [f16_lt.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_lt.c#L43)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_9a47e8520825d2af"></a>
## `f16_lt_quiet`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float16_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `float16_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool f16_lt_quiet ( float16_t , float16_t )
```

**Нативный результат:** `bool`.

**Форма вызова [`f16_lt_quiet`](../number.lm2#L13293):**

```lm2
number\float\softfloat\f16_lt_quiet(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f16_lt_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_lt_quiet.c&lang=ru#line-44)

Источник: [softfloat.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L169) · [f16_lt_quiet.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_lt_quiet.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_840d3e110aae4c0b"></a>
## `f16_mul`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float16_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `float16_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `float16_t`.

```c
float16_t f16_mul ( float16_t , float16_t )
```

**Нативный результат:** `float16_t`.

**Форма вызова [`f16_mul`](../number.lm2#L13227):**

```lm2
number\float\softfloat\f16_mul(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f16_mul.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_mul.c&lang=ru#line-44)

Источник: [softfloat.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L159) · [f16_mul.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_mul.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_644e0c15c30540a4"></a>
## `f16_mulAdd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float16_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `float16_t` | Второй числовой операнд арифметической операции или сравнения. † |
| `arg3` | `float16_t` | Слагаемое объединённой операции умножения и сложения. † |

**Тип результата LMX:** `float16_t`.

```c
float16_t f16_mulAdd ( float16_t , float16_t , float16_t )
```

**Нативный результат:** `float16_t`.

**Форма вызова [`f16_mulAdd`](../number.lm2#L13252):**

```lm2
number\float\softfloat\f16_mulAdd(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f16_mulAdd.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_mulAdd.c&lang=ru#line-42)

Источник: [softfloat.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L160) · [f16_mulAdd.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_mulAdd.c#L42)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_432477f7a1b7ed24"></a>
## `f16_rem`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float16_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `float16_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `float16_t`.

```c
float16_t f16_rem ( float16_t , float16_t )
```

**Нативный результат:** `float16_t`.

**Форма вызова [`f16_rem`](../number.lm2#L13233):**

```lm2
number\float\softfloat\f16_rem(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f16_rem.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_rem.c&lang=ru#line-44)

Источник: [softfloat.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L162) · [f16_rem.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_rem.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_febe3b1bfaf41f4f"></a>
## `f16_roundToInt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float16_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `uint_fast8_t` | Режим округления для преобразования или операции округления. † |
| `arg3` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `float16_t`.

```c
float16_t f16_roundToInt ( float16_t , uint_fast8_t , bool )
```

**Нативный результат:** `float16_t`.

**Форма вызова [`f16_roundToInt`](../number.lm2#L14041):**

```lm2
number\float\softfloat\f16_roundToInt(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f16_roundToInt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_roundToInt.c&lang=ru#line-44)

Источник: [softfloat.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L156) · [f16_roundToInt.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_roundToInt.c#L44) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_6c9d879d129b7849"></a>
## `f16_sqrt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float16_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `float16_t`.

```c
float16_t f16_sqrt ( float16_t )
```

**Нативный результат:** `float16_t`.

**Форма вызова [`f16_sqrt`](../number.lm2#L13204):**

```lm2
number\float\softfloat\f16_sqrt(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f16_sqrt.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_sqrt.c&lang=ru#line-47)

Источник: [softfloat.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L163) · [f16_sqrt.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_sqrt.c#L47)

**По теме:** [DevDocs: sqrt (связанная операция C)](https://devdocs.io/c/numeric/math/sqrt) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_eedc30f6086699d9"></a>
## `f16_sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float16_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `float16_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `float16_t`.

```c
float16_t f16_sub ( float16_t , float16_t )
```

**Нативный результат:** `float16_t`.

**Форма вызова [`f16_sub`](../number.lm2#L13239):**

```lm2
number\float\softfloat\f16_sub(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f16_sub.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_sub.c&lang=ru#line-43)

Источник: [softfloat.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L158) · [f16_sub.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_sub.c#L43)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_dfc4ff11c45061d1"></a>
## `f16_to_extF80`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float16_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `extFloat80_t`.

```c
extFloat80_t f16_to_extF80 ( float16_t )
```

**Нативный результат:** `extFloat80_t`.

**Форма вызова [`f16_to_extF80`](../number.lm2#L13302):**

```lm2
number\float\softfloat\f16_to_extF80(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f16_to_extF80.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_extF80.c&lang=ru#line-44)

Источник: [softfloat.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L151) · [f16_to_extF80.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_to_extF80.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_6f7e94b216025de0"></a>
## `f16_to_extF80M`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float16_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `@extFloat80_t` | Место для полученного значения с плавающей точкой. † |

```c
void f16_to_extF80M ( float16_t , extFloat80_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`f16_to_extF80M`](../number.lm2#L14016):**

```lm2
number\float\softfloat\f16_to_extF80M(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [f16_to_extF80M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_extF80M.c&lang=ru#line-46) · [f16_to_extF80M.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_extF80M.c&lang=ru#line-55)

Источник: [softfloat.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L154) · [f16_to_extF80M.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_to_extF80M.c#L46)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_3aed9e2361e75396"></a>
## `f16_to_f128`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float16_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `float128_t`.

```c
float128_t f16_to_f128 ( float16_t )
```

**Нативный результат:** `float128_t`.

**Форма вызова [`f16_to_f128`](../number.lm2#L13311):**

```lm2
number\float\softfloat\f16_to_f128(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f16_to_f128.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f128.c&lang=ru#line-44)

Источник: [softfloat.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L152) · [f16_to_f128.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_to_f128.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_addf765250d37a86"></a>
## `f16_to_f128M`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float16_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `@float128_t` | Место для полученного значения с плавающей точкой. † |

```c
void f16_to_f128M ( float16_t , float128_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`f16_to_f128M`](../number.lm2#L14027):**

```lm2
number\float\softfloat\f16_to_f128M(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [f16_to_f128M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f128M.c&lang=ru#line-46) · [f16_to_f128M.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f128M.c&lang=ru#line-55)

Источник: [softfloat.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L155) · [f16_to_f128M.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_to_f128M.c#L46)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_37a8588cd062157d"></a>
## `f16_to_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float16_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `float32_t`.

```c
float32_t f16_to_f32 ( float16_t )
```

**Нативный результат:** `float32_t`.

**Форма вызова [`f16_to_f32`](../number.lm2#L13320):**

```lm2
number\float\softfloat\f16_to_f32(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f16_to_f32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f32.c&lang=ru#line-44)

Источник: [softfloat.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L148) · [f16_to_f32.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_to_f32.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_5cf6d280930e7ffd"></a>
## `f16_to_f64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float16_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `float64_t`.

```c
float64_t f16_to_f64 ( float16_t )
```

**Нативный результат:** `float64_t`.

**Форма вызова [`f16_to_f64`](../number.lm2#L13329):**

```lm2
number\float\softfloat\f16_to_f64(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f16_to_f64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f64.c&lang=ru#line-44)

Источник: [softfloat.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L149) · [f16_to_f64.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_to_f64.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_e47e41f55af57379"></a>
## `f16_to_i32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float16_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `uint_fast8_t` | Режим округления для преобразования или операции округления. † |
| `arg3` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `int_fast32_t`.

```c
int_fast32_t f16_to_i32 ( float16_t , uint_fast8_t , bool )
```

**Нативный результат:** `int_fast32_t`.

**Форма вызова [`f16_to_i32`](../number.lm2#L14054):**

```lm2
number\float\softfloat\f16_to_i32(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f16_to_i32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i32.c&lang=ru#line-44)

Источник: [softfloat.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L142) · [f16_to_i32.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_to_i32.c#L44) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_aafbfef62f72b831"></a>
## `f16_to_i32_r_minMag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float16_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `int_fast32_t`.

```c
int_fast32_t f16_to_i32_r_minMag ( float16_t , bool )
```

**Нативный результат:** `int_fast32_t`.

**Форма вызова [`f16_to_i32_r_minMag`](../number.lm2#L13972):**

```lm2
number\float\softfloat\f16_to_i32_r_minMag(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f16_to_i32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i32_r_minMag.c&lang=ru#line-44)

Источник: [softfloat.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L146) · [f16_to_i32_r_minMag.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_to_i32_r_minMag.c#L44) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_652e1bb744d6692f"></a>
## `f16_to_i64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float16_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `uint_fast8_t` | Режим округления для преобразования или операции округления. † |
| `arg3` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `int_fast64_t`.

```c
int_fast64_t f16_to_i64 ( float16_t , uint_fast8_t , bool )
```

**Нативный результат:** `int_fast64_t`.

**Форма вызова [`f16_to_i64`](../number.lm2#L14067):**

```lm2
number\float\softfloat\f16_to_i64(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f16_to_i64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i64.c&lang=ru#line-44)

Источник: [softfloat.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L143) · [f16_to_i64.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_to_i64.c#L44) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_eec5038a3ae861d2"></a>
## `f16_to_i64_r_minMag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float16_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `int_fast64_t`.

```c
int_fast64_t f16_to_i64_r_minMag ( float16_t , bool )
```

**Нативный результат:** `int_fast64_t`.

**Форма вызова [`f16_to_i64_r_minMag`](../number.lm2#L13983):**

```lm2
number\float\softfloat\f16_to_i64_r_minMag(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f16_to_i64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i64_r_minMag.c&lang=ru#line-44)

Источник: [softfloat.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L147) · [f16_to_i64_r_minMag.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_to_i64_r_minMag.c#L44) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_1a798365d89d4c60"></a>
## `f16_to_ui32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float16_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `uint_fast8_t` | Режим округления для преобразования или операции округления. † |
| `arg3` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `uint_fast32_t`.

```c
uint_fast32_t f16_to_ui32 ( float16_t , uint_fast8_t , bool )
```

**Нативный результат:** `uint_fast32_t`.

**Форма вызова [`f16_to_ui32`](../number.lm2#L14080):**

```lm2
number\float\softfloat\f16_to_ui32(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f16_to_ui32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui32.c&lang=ru#line-44)

Источник: [softfloat.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L140) · [f16_to_ui32.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_to_ui32.c#L44) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_18fc02fb3415981c"></a>
## `f16_to_ui32_r_minMag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float16_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `uint_fast32_t`.

```c
uint_fast32_t f16_to_ui32_r_minMag ( float16_t , bool )
```

**Нативный результат:** `uint_fast32_t`.

**Форма вызова [`f16_to_ui32_r_minMag`](../number.lm2#L13994):**

```lm2
number\float\softfloat\f16_to_ui32_r_minMag(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f16_to_ui32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui32_r_minMag.c&lang=ru#line-44)

Источник: [softfloat.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L144) · [f16_to_ui32_r_minMag.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_to_ui32_r_minMag.c#L44) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_056677fc1f126126"></a>
## `f16_to_ui64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float16_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `uint_fast8_t` | Режим округления для преобразования или операции округления. † |
| `arg3` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `uint_fast64_t`.

```c
uint_fast64_t f16_to_ui64 ( float16_t , uint_fast8_t , bool )
```

**Нативный результат:** `uint_fast64_t`.

**Форма вызова [`f16_to_ui64`](../number.lm2#L14093):**

```lm2
number\float\softfloat\f16_to_ui64(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f16_to_ui64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui64.c&lang=ru#line-44)

Источник: [softfloat.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L141) · [f16_to_ui64.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_to_ui64.c#L44) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_7a84325ff4a13c28"></a>
## `f16_to_ui64_r_minMag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float16_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `uint_fast64_t`.

```c
uint_fast64_t f16_to_ui64_r_minMag ( float16_t , bool )
```

**Нативный результат:** `uint_fast64_t`.

**Форма вызова [`f16_to_ui64_r_minMag`](../number.lm2#L14005):**

```lm2
number\float\softfloat\f16_to_ui64_r_minMag(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f16_to_ui64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui64_r_minMag.c&lang=ru#line-44)

Источник: [softfloat.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L145) · [f16_to_ui64_r_minMag.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f16_to_ui64_r_minMag.c#L44) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_1c243ee297004c7e"></a>
## `f32_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float32_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `float32_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `float32_t`.

```c
float32_t f32_add ( float32_t , float32_t )
```

**Нативный результат:** `float32_t`.

**Форма вызова [`f32_add`](../number.lm2#L13369):**

```lm2
number\float\softfloat\f32_add(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f32_add.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_add.c&lang=ru#line-43)

Источник: [softfloat.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L192) · [f32_add.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_add.c#L43)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_906bc918952e7d7c"></a>
## `f32_div`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float32_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `float32_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `float32_t`.

```c
float32_t f32_div ( float32_t , float32_t )
```

**Нативный результат:** `float32_t`.

**Форма вызова [`f32_div`](../number.lm2#L13375):**

```lm2
number\float\softfloat\f32_div(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f32_div.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_div.c&lang=ru#line-44)

Источник: [softfloat.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L196) · [f32_div.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_div.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_fd52152f1afd7d6e"></a>
## `f32_eq`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float32_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `float32_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool f32_eq ( float32_t , float32_t )
```

**Нативный результат:** `bool`.

**Форма вызова [`f32_eq`](../number.lm2#L13417):**

```lm2
number\float\softfloat\f32_eq(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f32_eq.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_eq.c&lang=ru#line-44)

Источник: [softfloat.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L199) · [f32_eq.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_eq.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_0de97c8e36c23621"></a>
## `f32_eq_signaling`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float32_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `float32_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool f32_eq_signaling ( float32_t , float32_t )
```

**Нативный результат:** `bool`.

**Форма вызова [`f32_eq_signaling`](../number.lm2#L13423):**

```lm2
number\float\softfloat\f32_eq_signaling(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f32_eq_signaling.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_eq_signaling.c&lang=ru#line-43)

Источник: [softfloat.h:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L202) · [f32_eq_signaling.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_eq_signaling.c#L43)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_85f75ff6579b686d"></a>
## `f32_isSignalingNaN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float32_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `native_bool`.

```c
bool f32_isSignalingNaN ( float32_t )
```

**Нативный результат:** `bool`.

**Форма вызова [`f32_isSignalingNaN`](../number.lm2#L13492):**

```lm2
number\float\softfloat\f32_isSignalingNaN(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f32_isSignalingNaN.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_isSignalingNaN.c&lang=ru#line-43)

Источник: [softfloat.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L205) · [f32_isSignalingNaN.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_isSignalingNaN.c#L43)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_7f0c90ad9c95c5e7"></a>
## `f32_le`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float32_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `float32_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool f32_le ( float32_t , float32_t )
```

**Нативный результат:** `bool`.

**Форма вызова [`f32_le`](../number.lm2#L13429):**

```lm2
number\float\softfloat\f32_le(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f32_le.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_le.c&lang=ru#line-43)

Источник: [softfloat.h:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L200) · [f32_le.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_le.c#L43)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_b381e09c412785d5"></a>
## `f32_le_quiet`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float32_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `float32_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool f32_le_quiet ( float32_t , float32_t )
```

**Нативный результат:** `bool`.

**Форма вызова [`f32_le_quiet`](../number.lm2#L13435):**

```lm2
number\float\softfloat\f32_le_quiet(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f32_le_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_le_quiet.c&lang=ru#line-44)

Источник: [softfloat.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L203) · [f32_le_quiet.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_le_quiet.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_514e1c00bc14146b"></a>
## `f32_lt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float32_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `float32_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool f32_lt ( float32_t , float32_t )
```

**Нативный результат:** `bool`.

**Форма вызова [`f32_lt`](../number.lm2#L13441):**

```lm2
number\float\softfloat\f32_lt(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f32_lt.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_lt.c&lang=ru#line-43)

Источник: [softfloat.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L201) · [f32_lt.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_lt.c#L43)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_afcb79a64d31dccf"></a>
## `f32_lt_quiet`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float32_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `float32_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool f32_lt_quiet ( float32_t , float32_t )
```

**Нативный результат:** `bool`.

**Форма вызова [`f32_lt_quiet`](../number.lm2#L13447):**

```lm2
number\float\softfloat\f32_lt_quiet(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f32_lt_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_lt_quiet.c&lang=ru#line-44)

Источник: [softfloat.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L204) · [f32_lt_quiet.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_lt_quiet.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_6610eaaa4e6c7374"></a>
## `f32_mul`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float32_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `float32_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `float32_t`.

```c
float32_t f32_mul ( float32_t , float32_t )
```

**Нативный результат:** `float32_t`.

**Форма вызова [`f32_mul`](../number.lm2#L13381):**

```lm2
number\float\softfloat\f32_mul(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f32_mul.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_mul.c&lang=ru#line-44)

Источник: [softfloat.h:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L194) · [f32_mul.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_mul.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_134c0c119f596a27"></a>
## `f32_mulAdd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float32_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `float32_t` | Второй числовой операнд арифметической операции или сравнения. † |
| `arg3` | `float32_t` | Слагаемое объединённой операции умножения и сложения. † |

**Тип результата LMX:** `float32_t`.

```c
float32_t f32_mulAdd ( float32_t , float32_t , float32_t )
```

**Нативный результат:** `float32_t`.

**Форма вызова [`f32_mulAdd`](../number.lm2#L13406):**

```lm2
number\float\softfloat\f32_mulAdd(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f32_mulAdd.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_mulAdd.c&lang=ru#line-42)

Источник: [softfloat.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L195) · [f32_mulAdd.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_mulAdd.c#L42)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_38a8e6fe8acdfb48"></a>
## `f32_rem`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float32_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `float32_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `float32_t`.

```c
float32_t f32_rem ( float32_t , float32_t )
```

**Нативный результат:** `float32_t`.

**Форма вызова [`f32_rem`](../number.lm2#L13387):**

```lm2
number\float\softfloat\f32_rem(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f32_rem.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_rem.c&lang=ru#line-44)

Источник: [softfloat.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L197) · [f32_rem.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_rem.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_4994121b4e3246b2"></a>
## `f32_roundToInt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float32_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `uint_fast8_t` | Режим округления для преобразования или операции округления. † |
| `arg3` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `float32_t`.

```c
float32_t f32_roundToInt ( float32_t , uint_fast8_t , bool )
```

**Нативный результат:** `float32_t`.

**Форма вызова [`f32_roundToInt`](../number.lm2#L14174):**

```lm2
number\float\softfloat\f32_roundToInt(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f32_roundToInt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_roundToInt.c&lang=ru#line-44)

Источник: [softfloat.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L191) · [f32_roundToInt.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_roundToInt.c#L44) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_da15f789be9e1d22"></a>
## `f32_sqrt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float32_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `float32_t`.

```c
float32_t f32_sqrt ( float32_t )
```

**Нативный результат:** `float32_t`.

**Форма вызова [`f32_sqrt`](../number.lm2#L13358):**

```lm2
number\float\softfloat\f32_sqrt(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f32_sqrt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_sqrt.c&lang=ru#line-44)

Источник: [softfloat.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L198) · [f32_sqrt.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_sqrt.c#L44)

**По теме:** [DevDocs: sqrt (связанная операция C)](https://devdocs.io/c/numeric/math/sqrt) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_59569f001979613b"></a>
## `f32_sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float32_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `float32_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `float32_t`.

```c
float32_t f32_sub ( float32_t , float32_t )
```

**Нативный результат:** `float32_t`.

**Форма вызова [`f32_sub`](../number.lm2#L13393):**

```lm2
number\float\softfloat\f32_sub(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f32_sub.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_sub.c&lang=ru#line-43)

Источник: [softfloat.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L193) · [f32_sub.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_sub.c#L43)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_849c49e7bb0fc719"></a>
## `f32_to_extF80`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float32_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `extFloat80_t`.

```c
extFloat80_t f32_to_extF80 ( float32_t )
```

**Нативный результат:** `extFloat80_t`.

**Форма вызова [`f32_to_extF80`](../number.lm2#L13456):**

```lm2
number\float\softfloat\f32_to_extF80(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f32_to_extF80.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_extF80.c&lang=ru#line-44)

Источник: [softfloat.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L186) · [f32_to_extF80.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_to_extF80.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_66e23123cc04b97a"></a>
## `f32_to_extF80M`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float32_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `@extFloat80_t` | Место для полученного значения с плавающей точкой. † |

```c
void f32_to_extF80M ( float32_t , extFloat80_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`f32_to_extF80M`](../number.lm2#L14149):**

```lm2
number\float\softfloat\f32_to_extF80M(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [f32_to_extF80M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_extF80M.c&lang=ru#line-46) · [f32_to_extF80M.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_extF80M.c&lang=ru#line-55)

Источник: [softfloat.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L189) · [f32_to_extF80M.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_to_extF80M.c#L46)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_3e1627ba868a04fc"></a>
## `f32_to_f128`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float32_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `float128_t`.

```c
float128_t f32_to_f128 ( float32_t )
```

**Нативный результат:** `float128_t`.

**Форма вызова [`f32_to_f128`](../number.lm2#L13465):**

```lm2
number\float\softfloat\f32_to_f128(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f32_to_f128.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f128.c&lang=ru#line-44)

Источник: [softfloat.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L187) · [f32_to_f128.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_to_f128.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_89df8c77abc0ff83"></a>
## `f32_to_f128M`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float32_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `@float128_t` | Место для полученного значения с плавающей точкой. † |

```c
void f32_to_f128M ( float32_t , float128_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`f32_to_f128M`](../number.lm2#L14160):**

```lm2
number\float\softfloat\f32_to_f128M(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [f32_to_f128M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f128M.c&lang=ru#line-46) · [f32_to_f128M.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f128M.c&lang=ru#line-55)

Источник: [softfloat.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L190) · [f32_to_f128M.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_to_f128M.c#L46)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_28aad585384401b0"></a>
## `f32_to_f16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float32_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `float16_t`.

```c
float16_t f32_to_f16 ( float32_t )
```

**Нативный результат:** `float16_t`.

**Форма вызова [`f32_to_f16`](../number.lm2#L13474):**

```lm2
number\float\softfloat\f32_to_f16(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f32_to_f16.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f16.c&lang=ru#line-44)

Источник: [softfloat.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L183) · [f32_to_f16.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_to_f16.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_7db3420859b1d046"></a>
## `f32_to_f64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float32_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `float64_t`.

```c
float64_t f32_to_f64 ( float32_t )
```

**Нативный результат:** `float64_t`.

**Форма вызова [`f32_to_f64`](../number.lm2#L13483):**

```lm2
number\float\softfloat\f32_to_f64(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f32_to_f64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f64.c&lang=ru#line-44)

Источник: [softfloat.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L184) · [f32_to_f64.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_to_f64.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_0b828faba2b87286"></a>
## `f32_to_i32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float32_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `uint_fast8_t` | Режим округления для преобразования или операции округления. † |
| `arg3` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `int_fast32_t`.

```c
int_fast32_t f32_to_i32 ( float32_t , uint_fast8_t , bool )
```

**Нативный результат:** `int_fast32_t`.

**Форма вызова [`f32_to_i32`](../number.lm2#L14187):**

```lm2
number\float\softfloat\f32_to_i32(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f32_to_i32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i32.c&lang=ru#line-44)

Источник: [softfloat.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L177) · [f32_to_i32.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_to_i32.c#L44) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_63eb69b936060ee4"></a>
## `f32_to_i32_r_minMag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float32_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `int_fast32_t`.

```c
int_fast32_t f32_to_i32_r_minMag ( float32_t , bool )
```

**Нативный результат:** `int_fast32_t`.

**Форма вызова [`f32_to_i32_r_minMag`](../number.lm2#L14105):**

```lm2
number\float\softfloat\f32_to_i32_r_minMag(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f32_to_i32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i32_r_minMag.c&lang=ru#line-44)

Источник: [softfloat.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L181) · [f32_to_i32_r_minMag.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_to_i32_r_minMag.c#L44) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_ddb89d6aa8b44a28"></a>
## `f32_to_i64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float32_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `uint_fast8_t` | Режим округления для преобразования или операции округления. † |
| `arg3` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `int_fast64_t`.

```c
int_fast64_t f32_to_i64 ( float32_t , uint_fast8_t , bool )
```

**Нативный результат:** `int_fast64_t`.

**Форма вызова [`f32_to_i64`](../number.lm2#L14200):**

```lm2
number\float\softfloat\f32_to_i64(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f32_to_i64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i64.c&lang=ru#line-44)

Источник: [softfloat.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L178) · [f32_to_i64.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_to_i64.c#L44) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_3f52f440eb3a21f2"></a>
## `f32_to_i64_r_minMag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float32_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `int_fast64_t`.

```c
int_fast64_t f32_to_i64_r_minMag ( float32_t , bool )
```

**Нативный результат:** `int_fast64_t`.

**Форма вызова [`f32_to_i64_r_minMag`](../number.lm2#L14116):**

```lm2
number\float\softfloat\f32_to_i64_r_minMag(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f32_to_i64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i64_r_minMag.c&lang=ru#line-44)

Источник: [softfloat.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L182) · [f32_to_i64_r_minMag.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_to_i64_r_minMag.c#L44) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_2028477b5d6154df"></a>
## `f32_to_ui32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float32_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `uint_fast8_t` | Режим округления для преобразования или операции округления. † |
| `arg3` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `uint_fast32_t`.

```c
uint_fast32_t f32_to_ui32 ( float32_t , uint_fast8_t , bool )
```

**Нативный результат:** `uint_fast32_t`.

**Форма вызова [`f32_to_ui32`](../number.lm2#L14213):**

```lm2
number\float\softfloat\f32_to_ui32(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f32_to_ui32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui32.c&lang=ru#line-44)

Источник: [softfloat.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L175) · [f32_to_ui32.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_to_ui32.c#L44) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_98a289244468c645"></a>
## `f32_to_ui32_r_minMag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float32_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `uint_fast32_t`.

```c
uint_fast32_t f32_to_ui32_r_minMag ( float32_t , bool )
```

**Нативный результат:** `uint_fast32_t`.

**Форма вызова [`f32_to_ui32_r_minMag`](../number.lm2#L14127):**

```lm2
number\float\softfloat\f32_to_ui32_r_minMag(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f32_to_ui32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui32_r_minMag.c&lang=ru#line-44)

Источник: [softfloat.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L179) · [f32_to_ui32_r_minMag.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_to_ui32_r_minMag.c#L44) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_d8aa5f118dccb1ad"></a>
## `f32_to_ui64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float32_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `uint_fast8_t` | Режим округления для преобразования или операции округления. † |
| `arg3` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `uint_fast64_t`.

```c
uint_fast64_t f32_to_ui64 ( float32_t , uint_fast8_t , bool )
```

**Нативный результат:** `uint_fast64_t`.

**Форма вызова [`f32_to_ui64`](../number.lm2#L14226):**

```lm2
number\float\softfloat\f32_to_ui64(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f32_to_ui64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui64.c&lang=ru#line-44)

Источник: [softfloat.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L176) · [f32_to_ui64.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_to_ui64.c#L44) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_236609e67e664ff8"></a>
## `f32_to_ui64_r_minMag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float32_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `uint_fast64_t`.

```c
uint_fast64_t f32_to_ui64_r_minMag ( float32_t , bool )
```

**Нативный результат:** `uint_fast64_t`.

**Форма вызова [`f32_to_ui64_r_minMag`](../number.lm2#L14138):**

```lm2
number\float\softfloat\f32_to_ui64_r_minMag(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f32_to_ui64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui64_r_minMag.c&lang=ru#line-44)

Источник: [softfloat.h:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L180) · [f32_to_ui64_r_minMag.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f32_to_ui64_r_minMag.c#L44) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_6be15be8fda95332"></a>
## `f64_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float64_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `float64_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `float64_t`.

```c
float64_t f64_add ( float64_t , float64_t )
```

**Нативный результат:** `float64_t`.

**Форма вызова [`f64_add`](../number.lm2#L13523):**

```lm2
number\float\softfloat\f64_add(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f64_add.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_add.c&lang=ru#line-43)

Источник: [softfloat.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L227) · [f64_add.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_add.c#L43)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_d4957181f28596f8"></a>
## `f64_div`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float64_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `float64_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `float64_t`.

```c
float64_t f64_div ( float64_t , float64_t )
```

**Нативный результат:** `float64_t`.

**Форма вызова [`f64_div`](../number.lm2#L13529):**

```lm2
number\float\softfloat\f64_div(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f64_div.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_div.c&lang=ru#line-44)

Источник: [softfloat.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L231) · [f64_div.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_div.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_313bcb4f4ad97903"></a>
## `f64_eq`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float64_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `float64_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool f64_eq ( float64_t , float64_t )
```

**Нативный результат:** `bool`.

**Форма вызова [`f64_eq`](../number.lm2#L13571):**

```lm2
number\float\softfloat\f64_eq(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f64_eq.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_eq.c&lang=ru#line-44)

Источник: [softfloat.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L234) · [f64_eq.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_eq.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_74b0c44f609a993c"></a>
## `f64_eq_signaling`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float64_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `float64_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool f64_eq_signaling ( float64_t , float64_t )
```

**Нативный результат:** `bool`.

**Форма вызова [`f64_eq_signaling`](../number.lm2#L13577):**

```lm2
number\float\softfloat\f64_eq_signaling(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f64_eq_signaling.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_eq_signaling.c&lang=ru#line-43)

Источник: [softfloat.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L237) · [f64_eq_signaling.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_eq_signaling.c#L43)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_4e35b65da2f7a2ec"></a>
## `f64_isSignalingNaN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float64_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `native_bool`.

```c
bool f64_isSignalingNaN ( float64_t )
```

**Нативный результат:** `bool`.

**Форма вызова [`f64_isSignalingNaN`](../number.lm2#L13646):**

```lm2
number\float\softfloat\f64_isSignalingNaN(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f64_isSignalingNaN.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_isSignalingNaN.c&lang=ru#line-43)

Источник: [softfloat.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L240) · [f64_isSignalingNaN.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_isSignalingNaN.c#L43)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_f724c59f96d68642"></a>
## `f64_le`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float64_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `float64_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool f64_le ( float64_t , float64_t )
```

**Нативный результат:** `bool`.

**Форма вызова [`f64_le`](../number.lm2#L13583):**

```lm2
number\float\softfloat\f64_le(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f64_le.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_le.c&lang=ru#line-43)

Источник: [softfloat.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L235) · [f64_le.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_le.c#L43)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_7989ee3a62904c78"></a>
## `f64_le_quiet`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float64_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `float64_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool f64_le_quiet ( float64_t , float64_t )
```

**Нативный результат:** `bool`.

**Форма вызова [`f64_le_quiet`](../number.lm2#L13589):**

```lm2
number\float\softfloat\f64_le_quiet(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f64_le_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_le_quiet.c&lang=ru#line-44)

Источник: [softfloat.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L238) · [f64_le_quiet.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_le_quiet.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_3fa1483a4dbf58de"></a>
## `f64_lt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float64_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `float64_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool f64_lt ( float64_t , float64_t )
```

**Нативный результат:** `bool`.

**Форма вызова [`f64_lt`](../number.lm2#L13595):**

```lm2
number\float\softfloat\f64_lt(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f64_lt.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_lt.c&lang=ru#line-43)

Источник: [softfloat.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L236) · [f64_lt.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_lt.c#L43)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_8e42d57607521465"></a>
## `f64_lt_quiet`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float64_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `float64_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool f64_lt_quiet ( float64_t , float64_t )
```

**Нативный результат:** `bool`.

**Форма вызова [`f64_lt_quiet`](../number.lm2#L13601):**

```lm2
number\float\softfloat\f64_lt_quiet(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f64_lt_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_lt_quiet.c&lang=ru#line-44)

Источник: [softfloat.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L239) · [f64_lt_quiet.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_lt_quiet.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_9420b1b8c354b179"></a>
## `f64_mul`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float64_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `float64_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `float64_t`.

```c
float64_t f64_mul ( float64_t , float64_t )
```

**Нативный результат:** `float64_t`.

**Форма вызова [`f64_mul`](../number.lm2#L13535):**

```lm2
number\float\softfloat\f64_mul(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f64_mul.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_mul.c&lang=ru#line-44)

Источник: [softfloat.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L229) · [f64_mul.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_mul.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_d1e7aa96cf23a65d"></a>
## `f64_mulAdd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float64_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `float64_t` | Второй числовой операнд арифметической операции или сравнения. † |
| `arg3` | `float64_t` | Слагаемое объединённой операции умножения и сложения. † |

**Тип результата LMX:** `float64_t`.

```c
float64_t f64_mulAdd ( float64_t , float64_t , float64_t )
```

**Нативный результат:** `float64_t`.

**Форма вызова [`f64_mulAdd`](../number.lm2#L13560):**

```lm2
number\float\softfloat\f64_mulAdd(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f64_mulAdd.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_mulAdd.c&lang=ru#line-42)

Источник: [softfloat.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L230) · [f64_mulAdd.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_mulAdd.c#L42)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_8aa8e33ed3f113fd"></a>
## `f64_rem`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float64_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `float64_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `float64_t`.

```c
float64_t f64_rem ( float64_t , float64_t )
```

**Нативный результат:** `float64_t`.

**Форма вызова [`f64_rem`](../number.lm2#L13541):**

```lm2
number\float\softfloat\f64_rem(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f64_rem.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_rem.c&lang=ru#line-44)

Источник: [softfloat.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L232) · [f64_rem.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_rem.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_4819eb8bf0337227"></a>
## `f64_roundToInt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float64_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `uint_fast8_t` | Режим округления для преобразования или операции округления. † |
| `arg3` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `float64_t`.

```c
float64_t f64_roundToInt ( float64_t , uint_fast8_t , bool )
```

**Нативный результат:** `float64_t`.

**Форма вызова [`f64_roundToInt`](../number.lm2#L14307):**

```lm2
number\float\softfloat\f64_roundToInt(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f64_roundToInt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_roundToInt.c&lang=ru#line-44)

Источник: [softfloat.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L226) · [f64_roundToInt.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_roundToInt.c#L44) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_f43747a304a4ec1f"></a>
## `f64_sqrt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float64_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `float64_t`.

```c
float64_t f64_sqrt ( float64_t )
```

**Нативный результат:** `float64_t`.

**Форма вызова [`f64_sqrt`](../number.lm2#L13512):**

```lm2
number\float\softfloat\f64_sqrt(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f64_sqrt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_sqrt.c&lang=ru#line-44)

Источник: [softfloat.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L233) · [f64_sqrt.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_sqrt.c#L44)

**По теме:** [DevDocs: sqrt (связанная операция C)](https://devdocs.io/c/numeric/math/sqrt) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_1b5a96a2a6076c40"></a>
## `f64_sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float64_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `float64_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `float64_t`.

```c
float64_t f64_sub ( float64_t , float64_t )
```

**Нативный результат:** `float64_t`.

**Форма вызова [`f64_sub`](../number.lm2#L13547):**

```lm2
number\float\softfloat\f64_sub(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f64_sub.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_sub.c&lang=ru#line-43)

Источник: [softfloat.h:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L228) · [f64_sub.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_sub.c#L43)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_38eafd6b6a8d08af"></a>
## `f64_to_extF80`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float64_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `extFloat80_t`.

```c
extFloat80_t f64_to_extF80 ( float64_t )
```

**Нативный результат:** `extFloat80_t`.

**Форма вызова [`f64_to_extF80`](../number.lm2#L13610):**

```lm2
number\float\softfloat\f64_to_extF80(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f64_to_extF80.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_extF80.c&lang=ru#line-44)

Источник: [softfloat.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L221) · [f64_to_extF80.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_to_extF80.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_aca2746ce08ddcac"></a>
## `f64_to_extF80M`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float64_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `@extFloat80_t` | Место для полученного значения с плавающей точкой. † |

```c
void f64_to_extF80M ( float64_t , extFloat80_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`f64_to_extF80M`](../number.lm2#L14282):**

```lm2
number\float\softfloat\f64_to_extF80M(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [f64_to_extF80M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_extF80M.c&lang=ru#line-46) · [f64_to_extF80M.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_extF80M.c&lang=ru#line-55)

Источник: [softfloat.h:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L224) · [f64_to_extF80M.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_to_extF80M.c#L46)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_ea491535809c2176"></a>
## `f64_to_f128`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float64_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `float128_t`.

```c
float128_t f64_to_f128 ( float64_t )
```

**Нативный результат:** `float128_t`.

**Форма вызова [`f64_to_f128`](../number.lm2#L13619):**

```lm2
number\float\softfloat\f64_to_f128(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f64_to_f128.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f128.c&lang=ru#line-44)

Источник: [softfloat.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L222) · [f64_to_f128.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_to_f128.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_3350cba54d40e24a"></a>
## `f64_to_f128M`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float64_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `@float128_t` | Место для полученного значения с плавающей точкой. † |

```c
void f64_to_f128M ( float64_t , float128_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`f64_to_f128M`](../number.lm2#L14293):**

```lm2
number\float\softfloat\f64_to_f128M(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [f64_to_f128M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f128M.c&lang=ru#line-46) · [f64_to_f128M.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f128M.c&lang=ru#line-55)

Источник: [softfloat.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L225) · [f64_to_f128M.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_to_f128M.c#L46)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_daba76c8b437021a"></a>
## `f64_to_f16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float64_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `float16_t`.

```c
float16_t f64_to_f16 ( float64_t )
```

**Нативный результат:** `float16_t`.

**Форма вызова [`f64_to_f16`](../number.lm2#L13628):**

```lm2
number\float\softfloat\f64_to_f16(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f64_to_f16.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f16.c&lang=ru#line-44)

Источник: [softfloat.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L218) · [f64_to_f16.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_to_f16.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_2469eaac1af29340"></a>
## `f64_to_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float64_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `float32_t`.

```c
float32_t f64_to_f32 ( float64_t )
```

**Нативный результат:** `float32_t`.

**Форма вызова [`f64_to_f32`](../number.lm2#L13637):**

```lm2
number\float\softfloat\f64_to_f32(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f64_to_f32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f32.c&lang=ru#line-44)

Источник: [softfloat.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L219) · [f64_to_f32.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_to_f32.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_b39fc24050b99e8f"></a>
## `f64_to_i32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float64_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `uint_fast8_t` | Режим округления для преобразования или операции округления. † |
| `arg3` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `int_fast32_t`.

```c
int_fast32_t f64_to_i32 ( float64_t , uint_fast8_t , bool )
```

**Нативный результат:** `int_fast32_t`.

**Форма вызова [`f64_to_i32`](../number.lm2#L14320):**

```lm2
number\float\softfloat\f64_to_i32(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f64_to_i32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i32.c&lang=ru#line-44)

Источник: [softfloat.h:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L212) · [f64_to_i32.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_to_i32.c#L44) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_4c7ece6c702a4992"></a>
## `f64_to_i32_r_minMag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float64_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `int_fast32_t`.

```c
int_fast32_t f64_to_i32_r_minMag ( float64_t , bool )
```

**Нативный результат:** `int_fast32_t`.

**Форма вызова [`f64_to_i32_r_minMag`](../number.lm2#L14238):**

```lm2
number\float\softfloat\f64_to_i32_r_minMag(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f64_to_i32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i32_r_minMag.c&lang=ru#line-44)

Источник: [softfloat.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L216) · [f64_to_i32_r_minMag.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_to_i32_r_minMag.c#L44) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_54311251a136ed87"></a>
## `f64_to_i64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float64_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `uint_fast8_t` | Режим округления для преобразования или операции округления. † |
| `arg3` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `int_fast64_t`.

```c
int_fast64_t f64_to_i64 ( float64_t , uint_fast8_t , bool )
```

**Нативный результат:** `int_fast64_t`.

**Форма вызова [`f64_to_i64`](../number.lm2#L14333):**

```lm2
number\float\softfloat\f64_to_i64(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f64_to_i64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i64.c&lang=ru#line-44)

Источник: [softfloat.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L213) · [f64_to_i64.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_to_i64.c#L44) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_0970eaa65dfa1645"></a>
## `f64_to_i64_r_minMag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float64_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `int_fast64_t`.

```c
int_fast64_t f64_to_i64_r_minMag ( float64_t , bool )
```

**Нативный результат:** `int_fast64_t`.

**Форма вызова [`f64_to_i64_r_minMag`](../number.lm2#L14249):**

```lm2
number\float\softfloat\f64_to_i64_r_minMag(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f64_to_i64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i64_r_minMag.c&lang=ru#line-44)

Источник: [softfloat.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L217) · [f64_to_i64_r_minMag.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_to_i64_r_minMag.c#L44) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_47df121659794e20"></a>
## `f64_to_ui32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float64_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `uint_fast8_t` | Режим округления для преобразования или операции округления. † |
| `arg3` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `uint_fast32_t`.

```c
uint_fast32_t f64_to_ui32 ( float64_t , uint_fast8_t , bool )
```

**Нативный результат:** `uint_fast32_t`.

**Форма вызова [`f64_to_ui32`](../number.lm2#L14346):**

```lm2
number\float\softfloat\f64_to_ui32(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f64_to_ui32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui32.c&lang=ru#line-44)

Источник: [softfloat.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L210) · [f64_to_ui32.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_to_ui32.c#L44) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_bb35110b97238306"></a>
## `f64_to_ui32_r_minMag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float64_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `uint_fast32_t`.

```c
uint_fast32_t f64_to_ui32_r_minMag ( float64_t , bool )
```

**Нативный результат:** `uint_fast32_t`.

**Форма вызова [`f64_to_ui32_r_minMag`](../number.lm2#L14260):**

```lm2
number\float\softfloat\f64_to_ui32_r_minMag(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f64_to_ui32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui32_r_minMag.c&lang=ru#line-44)

Источник: [softfloat.h:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L214) · [f64_to_ui32_r_minMag.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_to_ui32_r_minMag.c#L44) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_3dff10b9188e7a36"></a>
## `f64_to_ui64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float64_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `uint_fast8_t` | Режим округления для преобразования или операции округления. † |
| `arg3` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `uint_fast64_t`.

```c
uint_fast64_t f64_to_ui64 ( float64_t , uint_fast8_t , bool )
```

**Нативный результат:** `uint_fast64_t`.

**Форма вызова [`f64_to_ui64`](../number.lm2#L14359):**

```lm2
number\float\softfloat\f64_to_ui64(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f64_to_ui64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui64.c&lang=ru#line-44)

Источник: [softfloat.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L211) · [f64_to_ui64.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_to_ui64.c#L44) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_7a3ff5f38ab3dadf"></a>
## `f64_to_ui64_r_minMag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `float64_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `uint_fast64_t`.

```c
uint_fast64_t f64_to_ui64_r_minMag ( float64_t , bool )
```

**Нативный результат:** `uint_fast64_t`.

**Форма вызова [`f64_to_ui64_r_minMag`](../number.lm2#L14271):**

```lm2
number\float\softfloat\f64_to_ui64_r_minMag(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f64_to_ui64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui64_r_minMag.c&lang=ru#line-44)

Источник: [softfloat.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L215) · [f64_to_ui64_r_minMag.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/f64_to_ui64_r_minMag.c#L44) · [s_roundToI32.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/s_roundToI32.c#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_10b19992bd17699f"></a>
## `i32_to_extF80`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int32_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `extFloat80_t`.

```c
extFloat80_t i32_to_extF80 ( int32_t )
```

**Нативный результат:** `extFloat80_t`.

**Форма вызова [`i32_to_extF80`](../number.lm2#L13656):**

```lm2
number\float\softfloat\i32_to_extF80(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [i32_to_extF80.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_extF80.c&lang=ru#line-43)

Источник: [softfloat.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L122) · [i32_to_extF80.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/i32_to_extF80.c#L43)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_fcb4719d2ce6005d"></a>
## `i32_to_extF80M`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int32_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `@extFloat80_t` | Место для полученного значения с плавающей точкой. † |

```c
void i32_to_extF80M ( int32_t , extFloat80_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`i32_to_extF80M`](../number.lm2#L14370):**

```lm2
number\float\softfloat\i32_to_extF80M(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [i32_to_extF80M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_extF80M.c&lang=ru#line-44) · [i32_to_extF80M.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_extF80M.c&lang=ru#line-53)

Источник: [softfloat.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L125) · [i32_to_extF80M.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/i32_to_extF80M.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_5af0a93eec380674"></a>
## `i32_to_f128`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int32_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `float128_t`.

```c
float128_t i32_to_f128 ( int32_t )
```

**Нативный результат:** `float128_t`.

**Форма вызова [`i32_to_f128`](../number.lm2#L13665):**

```lm2
number\float\softfloat\i32_to_f128(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [i32_to_f128.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f128.c&lang=ru#line-42)

Источник: [softfloat.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L123) · [i32_to_f128.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/i32_to_f128.c#L42)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_df25cf787b40def7"></a>
## `i32_to_f128M`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int32_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `@float128_t` | Место для полученного значения с плавающей точкой. † |

```c
void i32_to_f128M ( int32_t , float128_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`i32_to_f128M`](../number.lm2#L14381):**

```lm2
number\float\softfloat\i32_to_f128M(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [i32_to_f128M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f128M.c&lang=ru#line-44) · [i32_to_f128M.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f128M.c&lang=ru#line-53)

Источник: [softfloat.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L126) · [i32_to_f128M.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/i32_to_f128M.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_22bda176c9691dbc"></a>
## `i32_to_f16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int32_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `float16_t`.

```c
float16_t i32_to_f16 ( int32_t )
```

**Нативный результат:** `float16_t`.

**Форма вызова [`i32_to_f16`](../number.lm2#L13674):**

```lm2
number\float\softfloat\i32_to_f16(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [i32_to_f16.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f16.c&lang=ru#line-43)

Источник: [softfloat.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L118) · [i32_to_f16.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/i32_to_f16.c#L43)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_5ed3a4857704fb89"></a>
## `i32_to_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int32_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `float32_t`.

```c
float32_t i32_to_f32 ( int32_t )
```

**Нативный результат:** `float32_t`.

**Форма вызова [`i32_to_f32`](../number.lm2#L13683):**

```lm2
number\float\softfloat\i32_to_f32(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [i32_to_f32.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f32.c&lang=ru#line-43)

Источник: [softfloat.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L119) · [i32_to_f32.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/i32_to_f32.c#L43)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_1a08f820bca338b0"></a>
## `i32_to_f64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int32_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `float64_t`.

```c
float64_t i32_to_f64 ( int32_t )
```

**Нативный результат:** `float64_t`.

**Форма вызова [`i32_to_f64`](../number.lm2#L13692):**

```lm2
number\float\softfloat\i32_to_f64(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [i32_to_f64.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f64.c&lang=ru#line-43)

Источник: [softfloat.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L120) · [i32_to_f64.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/i32_to_f64.c#L43)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_f78e2183c87fc9ea"></a>
## `i64_to_extF80`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int64_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `extFloat80_t`.

```c
extFloat80_t i64_to_extF80 ( int64_t )
```

**Нативный результат:** `extFloat80_t`.

**Форма вызова [`i64_to_extF80`](../number.lm2#L13702):**

```lm2
number\float\softfloat\i64_to_extF80(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [i64_to_extF80.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_extF80.c&lang=ru#line-43)

Источник: [softfloat.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L131) · [i64_to_extF80.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/i64_to_extF80.c#L43)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_5863428645b2266f"></a>
## `i64_to_extF80M`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int64_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `@extFloat80_t` | Место для полученного значения с плавающей точкой. † |

```c
void i64_to_extF80M ( int64_t , extFloat80_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`i64_to_extF80M`](../number.lm2#L14392):**

```lm2
number\float\softfloat\i64_to_extF80M(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [i64_to_extF80M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_extF80M.c&lang=ru#line-44) · [i64_to_extF80M.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_extF80M.c&lang=ru#line-53)

Источник: [softfloat.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L134) · [i64_to_extF80M.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/i64_to_extF80M.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_7c4d4013721787be"></a>
## `i64_to_f128`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int64_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `float128_t`.

```c
float128_t i64_to_f128 ( int64_t )
```

**Нативный результат:** `float128_t`.

**Форма вызова [`i64_to_f128`](../number.lm2#L13711):**

```lm2
number\float\softfloat\i64_to_f128(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [i64_to_f128.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f128.c&lang=ru#line-42)

Источник: [softfloat.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L132) · [i64_to_f128.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/i64_to_f128.c#L42)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_42151f4d9d1e3575"></a>
## `i64_to_f128M`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int64_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `@float128_t` | Место для полученного значения с плавающей точкой. † |

```c
void i64_to_f128M ( int64_t , float128_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`i64_to_f128M`](../number.lm2#L14403):**

```lm2
number\float\softfloat\i64_to_f128M(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [i64_to_f128M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f128M.c&lang=ru#line-44) · [i64_to_f128M.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f128M.c&lang=ru#line-53)

Источник: [softfloat.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L135) · [i64_to_f128M.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/i64_to_f128M.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_032dcfbe10dfe46c"></a>
## `i64_to_f16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int64_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `float16_t`.

```c
float16_t i64_to_f16 ( int64_t )
```

**Нативный результат:** `float16_t`.

**Форма вызова [`i64_to_f16`](../number.lm2#L13720):**

```lm2
number\float\softfloat\i64_to_f16(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [i64_to_f16.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f16.c&lang=ru#line-43)

Источник: [softfloat.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L127) · [i64_to_f16.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/i64_to_f16.c#L43)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_081060c4cf847de7"></a>
## `i64_to_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int64_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `float32_t`.

```c
float32_t i64_to_f32 ( int64_t )
```

**Нативный результат:** `float32_t`.

**Форма вызова [`i64_to_f32`](../number.lm2#L13729):**

```lm2
number\float\softfloat\i64_to_f32(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [i64_to_f32.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f32.c&lang=ru#line-43)

Источник: [softfloat.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L128) · [i64_to_f32.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/i64_to_f32.c#L43)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_1a54e23e7563eaa6"></a>
## `i64_to_f64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int64_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `float64_t`.

```c
float64_t i64_to_f64 ( int64_t )
```

**Нативный результат:** `float64_t`.

**Форма вызова [`i64_to_f64`](../number.lm2#L13738):**

```lm2
number\float\softfloat\i64_to_f64(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [i64_to_f64.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f64.c&lang=ru#line-43)

Источник: [softfloat.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L129) · [i64_to_f64.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/i64_to_f64.c#L43)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_6c03e5dc42ae5b4e"></a>
## `softfloat_raiseFlags`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `uint_fast8_t` | Флаги исключений арифметики с плавающей точкой, которые требуется установить. † |

```c
void softfloat_raiseFlags ( uint_fast8_t )
```

---------------------------------------------------------------------------- | Вызывает исключения, указанные `flags'. Floating-point traps can be | defined here if desired. It is currently not possible for such a trap | to substitute a result value. If traps are not implemented, this routine | should be simply `softfloat_exceptionFlags |= flags;'. ----------------------------------------------------------------------------

**Нативный результат:** `void`.

**Форма вызова [`softfloat_raiseFlags`](../number.lm2#L15074):**

```lm2
number\float\softfloat\softfloat_raiseFlags(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [softfloat_raiseFlags.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2Fsoftfloat_raiseFlags.c&lang=ru#line-46)

Источник: [softfloat_raiseFlags.c:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/8086-SSE/softfloat_raiseFlags.c#L40) · [softfloat.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L95) · [softfloat_raiseFlags.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/8086-SSE/softfloat_raiseFlags.c#L46)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_722ab3432edc31dc"></a>
## `ui32_to_extF80`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `uint32_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `extFloat80_t`.

```c
extFloat80_t ui32_to_extF80 ( uint32_t )
```

**Нативный результат:** `extFloat80_t`.

**Форма вызова [`ui32_to_extF80`](../number.lm2#L14980):**

```lm2
number\float\softfloat\ui32_to_extF80(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ui32_to_extF80.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_extF80.c&lang=ru#line-42)

Источник: [softfloat.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L104) · [ui32_to_extF80.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/ui32_to_extF80.c#L42)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_282ff5ae017532f1"></a>
## `ui32_to_extF80M`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `uint32_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `@extFloat80_t` | Место для полученного значения с плавающей точкой. † |

```c
void ui32_to_extF80M ( uint32_t , extFloat80_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`ui32_to_extF80M`](../number.lm2#L14781):**

```lm2
number\float\softfloat\ui32_to_extF80M(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [ui32_to_extF80M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_extF80M.c&lang=ru#line-44) · [ui32_to_extF80M.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_extF80M.c&lang=ru#line-53)

Источник: [softfloat.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L107) · [ui32_to_extF80M.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/ui32_to_extF80M.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_b2a4324e0d66d0a3"></a>
## `ui32_to_f128`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `uint32_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `float128_t`.

```c
float128_t ui32_to_f128 ( uint32_t )
```

**Нативный результат:** `float128_t`.

**Форма вызова [`ui32_to_f128`](../number.lm2#L14989):**

```lm2
number\float\softfloat\ui32_to_f128(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ui32_to_f128.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f128.c&lang=ru#line-42)

Источник: [softfloat.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L105) · [ui32_to_f128.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/ui32_to_f128.c#L42)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_ee11b7af19d433fd"></a>
## `ui32_to_f128M`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `uint32_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `@float128_t` | Место для полученного значения с плавающей точкой. † |

```c
void ui32_to_f128M ( uint32_t , float128_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`ui32_to_f128M`](../number.lm2#L14792):**

```lm2
number\float\softfloat\ui32_to_f128M(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [ui32_to_f128M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f128M.c&lang=ru#line-44) · [ui32_to_f128M.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f128M.c&lang=ru#line-53)

Источник: [softfloat.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L108) · [ui32_to_f128M.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/ui32_to_f128M.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_8bfbdb6e8f845964"></a>
## `ui32_to_f16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `uint32_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `float16_t`.

```c
float16_t ui32_to_f16 ( uint32_t )
```

**Нативный результат:** `float16_t`.

**Форма вызова [`ui32_to_f16`](../number.lm2#L14998):**

```lm2
number\float\softfloat\ui32_to_f16(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ui32_to_f16.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f16.c&lang=ru#line-42)

Источник: [softfloat.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L100) · [ui32_to_f16.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/ui32_to_f16.c#L42)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_99742a7a9cfc8820"></a>
## `ui32_to_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `uint32_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `float32_t`.

```c
float32_t ui32_to_f32 ( uint32_t )
```

**Нативный результат:** `float32_t`.

**Форма вызова [`ui32_to_f32`](../number.lm2#L15007):**

```lm2
number\float\softfloat\ui32_to_f32(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ui32_to_f32.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f32.c&lang=ru#line-42)

Источник: [softfloat.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L101) · [ui32_to_f32.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/ui32_to_f32.c#L42)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_52f05f046b9e3296"></a>
## `ui32_to_f64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `uint32_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `float64_t`.

```c
float64_t ui32_to_f64 ( uint32_t )
```

**Нативный результат:** `float64_t`.

**Форма вызова [`ui32_to_f64`](../number.lm2#L15016):**

```lm2
number\float\softfloat\ui32_to_f64(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ui32_to_f64.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f64.c&lang=ru#line-42)

Источник: [softfloat.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L102) · [ui32_to_f64.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/ui32_to_f64.c#L42)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_e8bdc436e2c60340"></a>
## `ui64_to_extF80`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `uint64_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `extFloat80_t`.

```c
extFloat80_t ui64_to_extF80 ( uint64_t )
```

**Нативный результат:** `extFloat80_t`.

**Форма вызова [`ui64_to_extF80`](../number.lm2#L15026):**

```lm2
number\float\softfloat\ui64_to_extF80(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ui64_to_extF80.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_extF80.c&lang=ru#line-42)

Источник: [softfloat.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L113) · [ui64_to_extF80.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/ui64_to_extF80.c#L42)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_2f3df2b04b59a405"></a>
## `ui64_to_extF80M`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `uint64_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `@extFloat80_t` | Место для полученного значения с плавающей точкой. † |

```c
void ui64_to_extF80M ( uint64_t , extFloat80_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`ui64_to_extF80M`](../number.lm2#L14803):**

```lm2
number\float\softfloat\ui64_to_extF80M(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [ui64_to_extF80M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_extF80M.c&lang=ru#line-44) · [ui64_to_extF80M.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_extF80M.c&lang=ru#line-53)

Источник: [softfloat.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L116) · [ui64_to_extF80M.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/ui64_to_extF80M.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_e31075d1ac295b39"></a>
## `ui64_to_f128`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `uint64_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `float128_t`.

```c
float128_t ui64_to_f128 ( uint64_t )
```

**Нативный результат:** `float128_t`.

**Форма вызова [`ui64_to_f128`](../number.lm2#L15035):**

```lm2
number\float\softfloat\ui64_to_f128(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ui64_to_f128.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f128.c&lang=ru#line-42)

Источник: [softfloat.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L114) · [ui64_to_f128.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/ui64_to_f128.c#L42)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_b5e816686d88197b"></a>
## `ui64_to_f128M`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `uint64_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `@float128_t` | Место для полученного значения с плавающей точкой. † |

```c
void ui64_to_f128M ( uint64_t , float128_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`ui64_to_f128M`](../number.lm2#L14814):**

```lm2
number\float\softfloat\ui64_to_f128M(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [ui64_to_f128M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f128M.c&lang=ru#line-44) · [ui64_to_f128M.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f128M.c&lang=ru#line-53)

Источник: [softfloat.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L117) · [ui64_to_f128M.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/ui64_to_f128M.c#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_2eae39082113d72b"></a>
## `ui64_to_f16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `uint64_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `float16_t`.

```c
float16_t ui64_to_f16 ( uint64_t )
```

**Нативный результат:** `float16_t`.

**Форма вызова [`ui64_to_f16`](../number.lm2#L15044):**

```lm2
number\float\softfloat\ui64_to_f16(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ui64_to_f16.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f16.c&lang=ru#line-42)

Источник: [softfloat.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L109) · [ui64_to_f16.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/ui64_to_f16.c#L42)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_06912acde5b8bfcf"></a>
## `ui64_to_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `uint64_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `float32_t`.

```c
float32_t ui64_to_f32 ( uint64_t )
```

**Нативный результат:** `float32_t`.

**Форма вызова [`ui64_to_f32`](../number.lm2#L15053):**

```lm2
number\float\softfloat\ui64_to_f32(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ui64_to_f32.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f32.c&lang=ru#line-42)

Источник: [softfloat.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L110) · [ui64_to_f32.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/ui64_to_f32.c#L42)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_3257adc27c9c1541"></a>
## `ui64_to_f64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `uint64_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `float64_t`.

```c
float64_t ui64_to_f64 ( uint64_t )
```

**Нативный результат:** `float64_t`.

**Форма вызова [`ui64_to_f64`](../number.lm2#L15062):**

```lm2
number\float\softfloat\ui64_to_f64(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [ui64_to_f64.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f64.c&lang=ru#line-42)

Источник: [softfloat.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h#L111) · [ui64_to_f64.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/softfloat/source/ui64_to_f64.c#L42)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)
