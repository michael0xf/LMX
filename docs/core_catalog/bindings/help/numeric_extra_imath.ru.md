# numeric_extra:imath — справка по методам

Закреплённая версия исходников: `snapshot b7271d046214`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_ceb94e7caef29233"></a>
## `MP_ALLOC`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_size`.

```c
static inline mp_size MP_ALLOC ( mp_int Z )
```

**Нативный результат:** `mp_size`.

**Форма вызова [`MP_ALLOC`](../number.lm2#L776):**

```lm2
number\bigint\imath\MP_ALLOC(input_Z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [imath.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-67)

Источник: [imath.h:67](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L67) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: MP_ALLOC](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L67)


<a id="method-capi_6c029f92d5d97c0f"></a>
## `MP_DENOM_P`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Q` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |

**Тип результата LMX:** `mp_int`.

```c
static inline mp_int MP_DENOM_P ( mp_rat Q )
```

Вернуть pointer на знаменатель.

**Нативный результат:** `mp_int`.

**Форма вызова [`MP_DENOM_P`](../number.lm2#L1146):**

```lm2
number\bigint\imath\MP_DENOM_P(input_Q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [imrat.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-47)

Источник: [imrat.h:46](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L46) · [imrat.h:47](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L47) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: MP_DENOM_P](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L47)


<a id="method-capi_cf43fab1583f7689"></a>
## `MP_DIGITS`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `@mp_digit`.

```c
static inline mp_digit * MP_DIGITS ( mp_int Z )
```

**Нативный результат:** `mp_digit *`.

**Форма вызова [`MP_DIGITS`](../number.lm2#L790):**

```lm2
number\bigint\imath\MP_DIGITS(input_Z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [imath.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-66)

Источник: [imath.h:66](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L66) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: MP_DIGITS](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L66)


<a id="method-capi_2066ad8a01c5a038"></a>
## `MP_NUMER_P`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Q` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |

**Тип результата LMX:** `mp_int`.

```c
static inline mp_int MP_NUMER_P ( mp_rat Q )
```

Вернуть pointer на числитель.

**Нативный результат:** `mp_int`.

**Форма вызова [`MP_NUMER_P`](../number.lm2#L1152):**

```lm2
number\bigint\imath\MP_NUMER_P(input_Q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [imrat.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-44)

Источник: [imrat.h:43](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L43) · [imrat.h:44](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L44) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: MP_NUMER_P](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L44)


<a id="method-capi_0241d12befccdc4d"></a>
## `MP_SIGN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_sign`.

```c
static inline mp_sign MP_SIGN ( mp_int Z )
```

**Нативный результат:** `mp_sign`.

**Форма вызова [`MP_SIGN`](../number.lm2#L767):**

```lm2
number\bigint\imath\MP_SIGN(input_Z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [imath.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-69)

Источник: [imath.h:69](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L69) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: MP_SIGN](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L69)


<a id="method-capi_8259ec6d432ff155"></a>
## `MP_USED`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_size`.

```c
static inline mp_size MP_USED ( mp_int Z )
```

**Нативный результат:** `mp_size`.

**Форма вызова [`MP_USED`](../number.lm2#L781):**

```lm2
number\bigint\imath\MP_USED(input_Z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [imath.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-68)

Источник: [imath.h:68](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L68) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: MP_USED](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L68)


<a id="method-capi_61613ec43d1f13c1"></a>
## `mp_error_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `mp_result` | Код результата или состояния Imath для пояснения. † |

**Тип результата LMX:** `const_char_ptr`.

```c
const char * mp_error_string ( mp_result res )
```

Возвращает pointer на короткую, удобочитаемую string с нулевым завершением, описывающую `res`. Возвращаемая string статически выделяется и не может быть освобождена вызывающей стороной.

**Нативный результат:** `const char *`.

**Форма вызова [`mp_error_string`](../number.lm2#L1363):**

```lm2
number\bigint\imath\mp_error_string(input_res)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:1630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1630)

Источник: [imath.h:414](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L414) · [imath.h:417](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L417)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_error_string](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L417)


<a id="method-capi_31a805f6f25f2a2e"></a>
## `mp_int_abs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `c` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_abs ( mp_int a , mp_int c )
```

Устанавливает `c` в абсолютное значение `a`.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_abs`](../number.lm2#L948):**

```lm2
number\bigint\imath\mp_int_abs(input_a input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-476)

Источник: [imath.h:159](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L159) · [imath.h:160](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L160) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_abs](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L160)


<a id="method-capi_8c73713c543b2e41"></a>
## `mp_int_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `b` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `c` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_add ( mp_int a , mp_int b , mp_int c )
```

Устанавливает `c` в сумму `a` и `b`.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_add`](../number.lm2#L843):**

```lm2
number\bigint\imath\mp_int_add(input_a input_b input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-497)

Источник: [imath.h:165](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L165) · [imath.h:166](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L166) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_add](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L166)


<a id="method-capi_6c32e66a4cd2e18c"></a>
## `mp_int_add_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `value` | `mp_small` | Нативное целое слагаемое. † |
| `c` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_add_value ( mp_int a , mp_small value , mp_int c )
```

Устанавливает `c` в сумму `a` и `value`.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_add_value`](../number.lm2#L165):**

```lm2
number\bigint\imath\mp_int_add_value(input_a input_value input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-554)

Источник: [imath.h:168](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L168) · [imath.h:169](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L169) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_add_value](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L169)


<a id="method-capi_5d2ffadd6783e2b3"></a>
## `mp_int_alloc`

### Аргументы

Без аргументов.

**Тип результата LMX:** `mp_int`.

```c
mp_int mp_int_alloc ( void )
```

Выделяет в heap новый `mpz_t` с нулевым значением, возвращая NULL в случае ошибки. Единственная возможная ошибка — нехватка memory.

**Нативный результат:** `mp_int`.

**Форма вызова [`mp_int_alloc`](../number.lm2#L1443):**

```lm2
number\bigint\imath\mp_int_alloc()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [imath.c:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-338)

Источник: [imath.h:117](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L117) · [imath.h:119](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L119)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_alloc](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L119)


<a id="method-capi_4d775b35e5bd191f"></a>
## `mp_int_binary_len`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_size`.

```c
mp_size mp_int_binary_len ( mp_int z )
```

Возвращает количество byte, представляющих `z` в дополнительном двоичном файле 2.

**Нативный результат:** `mp_size`.

**Форма вызова [`mp_int_binary_len`](../number.lm2#L1075):**

```lm2
number\bigint\imath\mp_int_binary_len(input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:1584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1584)

Источник: [imath.h:391](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L391) · [imath.h:392](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L392) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_binary_len](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L392)


<a id="method-capi_f6555e5f00705415"></a>
## `mp_int_clear`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

```c
void mp_int_clear ( mp_int z )
```

Освобождает storage, используемое `z`.

**Нативный результат:** `void`.

**Форма вызова [`mp_int_clear`](../number.lm2#L1112):**

```lm2
number\bigint\imath\mp_int_clear(input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-419)

Источник: [imath.h:142](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L142) · [imath.h:143](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L143) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_clear](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L143)


<a id="method-capi_28ef9e3874b200d0"></a>
## `mp_int_compare`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `b` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `int`.

```c
int mp_int_compare ( mp_int a , mp_int b )
```

Возвращает компаратор `a` и `b`.

**Нативный результат:** `int`.

**Форма вызова [`mp_int_compare`](../number.lm2#L821):**

```lm2
number\bigint\imath\mp_int_compare(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-939)

Источник: [imath.h:232](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L232) · [imath.h:233](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L233) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_compare](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L233)


<a id="method-capi_58741ae668a8c73a"></a>
## `mp_int_compare_unsigned`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `b` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `int`.

```c
int mp_int_compare_unsigned ( mp_int a , mp_int b )
```

Возвращает компаратор величин `a` и `b`, независимо от их знаков. Ни `a`, ни `b` не изменяются при сравнении.

**Нативный результат:** `int`.

**Форма вызова [`mp_int_compare_unsigned`](../number.lm2#L829):**

```lm2
number\bigint\imath\mp_int_compare_unsigned(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:960](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-960)

Источник: [imath.h:235](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L235) · [imath.h:237](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L237) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_compare_unsigned](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L237)


<a id="method-capi_ed591dcb02fc1dd1"></a>
## `mp_int_compare_uvalue`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `uv` | `mp_usmall` | Нативное целое для сравнения с длинным целым. † |

**Тип результата LMX:** `int`.

```c
int mp_int_compare_uvalue ( mp_int z , mp_usmall uv )
```

Возвращает компаратор `z` и unsigned значения `uv`.

**Нативный результат:** `int`.

**Форма вызова [`mp_int_compare_uvalue`](../number.lm2#L286):**

```lm2
number\bigint\imath\mp_int_compare_uvalue(input_z input_uv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-991)

Источник: [imath.h:245](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L245) · [imath.h:246](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L246) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_compare_uvalue](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L246)


<a id="method-capi_49f432690079a7f5"></a>
## `mp_int_compare_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `v` | `mp_small` | Нативное целое для сравнения с длинным целым. † |

**Тип результата LMX:** `int`.

```c
int mp_int_compare_value ( mp_int z , mp_small v )
```

Возвращает компаратор `z` и значения со знаком `v`.

**Нативный результат:** `int`.

**Форма вызова [`mp_int_compare_value`](../number.lm2#L136):**

```lm2
number\bigint\imath\mp_int_compare_value(input_z input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:978](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-978)

Источник: [imath.h:242](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L242) · [imath.h:243](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L243) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_compare_value](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L243)


<a id="method-capi_c005a5e48cc4df6e"></a>
## `mp_int_compare_zero`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `int`.

```c
int mp_int_compare_zero ( mp_int z )
```

Возвращает компаратор `z` и нуля.

**Нативный результат:** `int`.

**Форма вызова [`mp_int_compare_zero`](../number.lm2#L1049):**

```lm2
number\bigint\imath\mp_int_compare_zero(input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-966)

Источник: [imath.h:239](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L239) · [imath.h:240](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L240) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_compare_zero](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L240)


<a id="method-capi_d243b2a5a275e3e0"></a>
## `mp_int_copy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `c` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_copy ( mp_int a , mp_int c )
```

Заменяет значение `c` копией значения `a`. Новая memory не выделяется, если `a` не имеет более значащих цифр, чем выделено `c`.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_copy`](../number.lm2#L956):**

```lm2
number\bigint\imath\mp_int_copy(input_a input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-436)

Источник: [imath.h:149](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L149) · [imath.h:151](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L151) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_copy](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L151)


<a id="method-capi_4035b2b0b90684c3"></a>
## `mp_int_count_bits`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_size`.

```c
mp_size mp_int_count_bits ( mp_int z )
```

Возвращает количество значащих bit в `z`.

**Нативный результат:** `mp_size`.

**Форма вызова [`mp_int_count_bits`](../number.lm2#L1081):**

```lm2
number\bigint\imath\mp_int_count_bits(input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:1524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1524)

Источник: [imath.h:368](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L368) · [imath.h:369](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L369) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_count_bits](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L369)


<a id="method-capi_c4a5d88c5d657b33"></a>
## `mp_int_default_precision`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ndigits` | `mp_size` | Начальная вместимость по умолчанию во внутренних разрядах. † |

```c
void mp_int_default_precision ( mp_size ndigits )
```

Устанавливает количество цифр по умолчанию, выделенное для `mp_int`, созданного `mp_int_init_size()` с помощью `prec == 0`. Распределения округляются до кратных этому значению. `MP_DEFAULT_PREC` — значение по умолчанию. Требуется `ndigits > 0`.

**Нативный результат:** `void`.

**Форма вызова [`mp_int_default_precision`](../number.lm2#L1405):**

```lm2
number\bigint\imath\mp_int_default_precision(input_ndigits)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-158)

Источник: [imath.h:90](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L90) · [imath.h:94](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L94)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_default_precision](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L94)


<a id="method-capi_31417285b56fcab7"></a>
## `mp_int_div`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `b` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `q` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `r` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_div ( mp_int a , mp_int b , mp_int q , mp_int r )
```

Устанавливает `q` и `r` в частное и остаток от `a / b`, так что уравнение `a == b*q + r` удовлетворяется и `0 <= |r| < |b|`. Деление по степеням 2 обнаруживается и эффективно обрабатывается.

Любой из `q` или `r` может быть NULL, но не оба, и `q` и `r` не могут указывать на одно и то же значение.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_div`](../number.lm2#L936):**

```lm2
number\bigint\imath\mp_int_div(input_a input_b input_q input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-734)

Источник: [imath.h:189](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L189) · [imath.h:195](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L195) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_div](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L195)


<a id="method-capi_3f3907bcb31b2ee0"></a>
## `mp_int_div_pow2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `p2` | `mp_small` | Двоичный показатель степени двух — множителя или делителя. † |
| `q` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `r` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_div_pow2 ( mp_int a , mp_small p2 , mp_int q , mp_int r )
```

Устанавливает `q` и `r` в частное и остаток от `a / 2^p2`. Это особый случай деления на степени двойки, который более эффективен, чем обычное деление. Обратите внимание, что `mp_int_div()` автоматически обрабатывает этот случай. Эта function предназначена для случаев, когда у вас есть только показатель степени.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_div_pow2`](../number.lm2#L223):**

```lm2
number\bigint\imath\mp_int_div_pow2(input_a input_p2 input_q input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-850)

Источник: [imath.h:202](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L202) · [imath.h:206](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L206) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Возведение в степень](https://ru.wikipedia.org/wiki/%D0%92%D0%BE%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5_%D0%B2_%D1%81%D1%82%D0%B5%D0%BF%D0%B5%D0%BD%D1%8C) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_div_pow2](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L206)


<a id="method-capi_226aaceb3fbbdfe0"></a>
## `mp_int_div_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `value` | `mp_small` | Нативное целое — делитель или модуль. † |
| `q` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `r` | `@mp_small` | Место для нативного целого остатка. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_div_value ( mp_int a , mp_small value , mp_int q , mp_small * r )
```

Устанавливает `q` и `*r` в частное и остаток от `a / value`. Деление по степеням 2 обнаруживается и эффективно обрабатывается. Остаток закреплен за `0 <= *r < b`. Любой из `q` или `r` может быть NULL.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_div_value`](../number.lm2#L258):**

```lm2
number\bigint\imath\mp_int_div_value(input_a input_value input_q input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:836](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-836)

Источник: [imath.h:197](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L197) · [imath.h:200](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L200) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_div_value](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L200)


<a id="method-capi_931e35ff38e82c55"></a>
## `mp_int_divisible_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `v` | `mp_small` | Нативный целый делитель для проверки делимости. † |

**Тип результата LMX:** `native_bool`.

```c
bool mp_int_divisible_value ( mp_int a , mp_small v )
```

Сообщает, делится ли `a` на `v`.

**Нативный результат:** `bool`.

**Форма вызова [`mp_int_divisible_value`](../number.lm2#L105):**

```lm2
number\bigint\imath\mp_int_divisible_value(input_a input_v)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:1291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1291)

Источник: [imath.h:248](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L248) · [imath.h:249](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L249) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_divisible_value](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L249)


<a id="method-capi_0cd46d6c9fb571c6"></a>
## `mp_int_egcd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `b` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `c` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `x` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `y` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_egcd ( mp_int a , mp_int b , mp_int c , mp_int x , mp_int y )
```

Устанавливает для `c` наибольший общий делитель `a` и `b`, а для `x` и `y` — значения, удовлетворяющие тождеству Безу `gcd(a, b) = ax + by`.

Он возвращает `MP_UNDEF`, если GCD не определен, например, если `a` и `b` оба равны нулю.

Это снова двоичный алгоритм GCD, но на этот раз мы отслеживаем элементарные матричные операции по ходу дела, поэтому мы можем получить значения x и y, удовлетворяющие c = ax + by.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_egcd`](../number.lm2#L902):**

```lm2
number\bigint\imath\mp_int_egcd(input_a input_b input_c input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:1175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1175)

Источник: [imath.c:1171](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.c#L1171) · [imath.h:291](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L291) · [imath.h:296](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L296) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Наибольший общий делитель](https://ru.wikipedia.org/wiki/%D0%9D%D0%B0%D0%B8%D0%B1%D0%BE%D0%BB%D1%8C%D1%88%D0%B8%D0%B9_%D0%BE%D0%B1%D1%89%D0%B8%D0%B9_%D0%B4%D0%B5%D0%BB%D0%B8%D1%82%D0%B5%D0%BB%D1%8C) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_egcd](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L296)


<a id="method-capi_f662a9524940e68c"></a>
## `mp_int_expt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `b` | `mp_small` | Целый показатель степени целого или рационального основания. † |
| `c` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_expt ( mp_int a , mp_small b , mp_int c )
```

Устанавливает для `c` значение `a`, возведенное в степень `b`. Он возвращает `MP_RANGE`, если `b < 0`.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_expt`](../number.lm2#L195):**

```lm2
number\bigint\imath\mp_int_expt(input_a input_b input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:865](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-865)

Источник: [imath.h:213](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L213) · [imath.h:215](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L215) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_expt](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L215)


<a id="method-capi_c1beb035c3b8a404"></a>
## `mp_int_expt_full`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `b` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `c` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_expt_full ( mp_int a , mp_int b , mp_int c )
```

Устанавливает для `c` значение `a`, возведенное в степень `b`. Он возвращает `MP_RANGE`), если `b < 0`.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_expt_full`](../number.lm2#L851):**

```lm2
number\bigint\imath\mp_int_expt_full(input_a input_b input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:913](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-913)

Источник: [imath.h:221](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L221) · [imath.h:223](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L223) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_expt_full](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L223)


<a id="method-capi_3797a1aa9e1d36b9"></a>
## `mp_int_expt_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_small` | Нативное целое основание в степени b. † |
| `b` | `mp_small` | Целый показатель степени целого или рационального основания. † |
| `c` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_expt_value ( mp_small a , mp_small b , mp_int c )
```

Устанавливает для `c` значение `a`, возведенное в степень `b`. Он возвращает `MP_RANGE`, если `b < 0`.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_expt_value`](../number.lm2#L737):**

```lm2
number\bigint\imath\mp_int_expt_value(input_a input_b input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-889)

Источник: [imath.h:217](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L217) · [imath.h:219](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L219) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_expt_value](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L219)


<a id="method-capi_e364ac30c62b8c42"></a>
## `mp_int_exptmod`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `b` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `m` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `c` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_exptmod ( mp_int a , mp_int b , mp_int m , mp_int c )
```

Устанавливает для `c` значение `a`, возведенное в степень `b`, уменьшенное по модулю `m`. Он возвращает `MP_RANGE`, если `b < 0`, или `MP_UNDEF`, если `m == 0`.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_exptmod`](../number.lm2#L919):**

```lm2
number\bigint\imath\mp_int_exptmod(input_a input_b input_m input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:1001](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1001)

Источник: [imath.h:255](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L255) · [imath.h:257](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L257) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_exptmod](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L257)


<a id="method-capi_b2ba632e27016e7a"></a>
## `mp_int_exptmod_bvalue`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `mp_small` | Нативное целое основание модульного возведения в степень. † |
| `b` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `m` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `c` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_exptmod_bvalue ( mp_small value , mp_int b , mp_int m , mp_int c )
```

Устанавливает для `c` значение `value`, возведенное в степень `b` по модулю `m`. Он возвращает `MP_RANGE`, если `b < 0`, или `MP_UNDEF`, если `m == 0`.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_exptmod_bvalue`](../number.lm2#L722):**

```lm2
number\bigint\imath\mp_int_exptmod_bvalue(input_value input_b input_m input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:1039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1039)

Источник: [imath.h:263](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L263) · [imath.h:265](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L265) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_exptmod_bvalue](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L265)


<a id="method-capi_1310bc4b8815a33e"></a>
## `mp_int_exptmod_evalue`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `value` | `mp_small` | Нативный целый показатель модульного возведения в степень. † |
| `m` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `c` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_exptmod_evalue ( mp_int a , mp_small value , mp_int m , mp_int c )
```

Устанавливает для `c` значение `a`, возведенное в степень `value` по модулю `m`. Он возвращает `MP_RANGE`, если `value < 0`, или `MP_UNDEF`, если `m == 0`.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_exptmod_evalue`](../number.lm2#L240):**

```lm2
number\bigint\imath\mp_int_exptmod_evalue(input_a input_value input_m input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1030)

Источник: [imath.h:259](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L259) · [imath.h:261](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L261) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_exptmod_evalue](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L261)


<a id="method-capi_fea09f096e2b1d49"></a>
## `mp_int_exptmod_known`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `b` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `m` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `mu` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `c` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_exptmod_known ( mp_int a , mp_int b , mp_int m , mp_int mu , mp_int c )
```

Устанавливает `c` в значение `a`, возведенное в степень `b`, уменьшенное по модулю `m`, с учетом заранее вычисленной константы приведения `mu`, определенной для алгоритма модульного приведения Барретта.

Он возвращает `MP_RANGE`, если `b < 0`, или `MP_UNDEF`, если `m == 0`.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_exptmod_known`](../number.lm2#L809):**

```lm2
number\bigint\imath\mp_int_exptmod_known(input_a input_b input_m input_mu input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:1048](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1048)

Источник: [imath.h:267](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L267) · [imath.h:272](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L272) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_exptmod_known](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L272)


<a id="method-capi_1c6d156e5ad62687"></a>
## `mp_int_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

```c
void mp_int_free ( mp_int z )
```

Освобождает storage, используемое `z`, а также сам `z`. Это следует использовать только для `z`, выделенного `mp_int_alloc()`.

**Нативный результат:** `void`.

**Форма вызова [`mp_int_free`](../number.lm2#L1119):**

```lm2
number\bigint\imath\mp_int_free(input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-429)

Источник: [imath.h:145](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L145) · [imath.h:147](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L147) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_free](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L147)


<a id="method-capi_f23ac49ce2bca728"></a>
## `mp_int_gcd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `b` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `c` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_gcd ( mp_int a , mp_int b , mp_int c )
```

Устанавливает `c` как наибольший общий делитель `a` и `b`.

Он возвращает `MP_UNDEF`, если GCD не определен, например, если `a` и `b` оба равны нулю.

Бинарный алгоритм GCD Йозефа Штейна, 1961

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_gcd`](../number.lm2#L859):**

```lm2
number\bigint\imath\mp_int_gcd(input_a input_b input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:1114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1114)

Источник: [imath.c:1113](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.c#L1113) · [imath.h:285](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L285) · [imath.h:289](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L289) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Наибольший общий делитель](https://ru.wikipedia.org/wiki/%D0%9D%D0%B0%D0%B8%D0%B1%D0%BE%D0%BB%D1%8C%D1%88%D0%B8%D0%B9_%D0%BE%D0%B1%D1%89%D0%B8%D0%B9_%D0%B4%D0%B5%D0%BB%D0%B8%D1%82%D0%B5%D0%BB%D1%8C) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_gcd](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L289)


<a id="method-capi_9cd02ab70e1ad721"></a>
## `mp_int_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_init ( mp_int z )
```

Инициализирует `z` с точностью в один разряд и устанавливает его значение в ноль. function не может завершиться ошибкой, кроме случая `z == NULL`.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_init`](../number.lm2#L1065):**

```lm2
number\bigint\imath\mp_int_init(input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-326)

Источник: [imath.h:113](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L113) · [imath.h:115](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L115) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_init](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L115)


<a id="method-capi_70ec603aec211b81"></a>
## `mp_int_init_copy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `old` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_init_copy ( mp_int z , mp_int old )
```

Инициализирует `z` как копию уже инициализированного значения в `old`. Новая копия не использует общее storage с оригиналом.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_init_copy`](../number.lm2#L1039):**

```lm2
number\bigint\imath\mp_int_init_copy(input_z input_old)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-368)

Источник: [imath.h:126](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L126) · [imath.h:128](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L128) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_init_copy](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L128)


<a id="method-capi_59bd4bcdd34f3bda"></a>
## `mp_int_init_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `prec` | `mp_size` | Требуемая арифметическая точность операции. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_init_size ( mp_int z , mp_size prec )
```

Инициализирует `z`, используя не менее `prec` цифр памяти, и устанавливает его в ноль. Если `prec` равен нулю, используется точность по умолчанию. В любом случае размер округляется до ближайшего кратного размера слова.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_init_size`](../number.lm2#L25):**

```lm2
number\bigint\imath\mp_int_init_size(input_z input_prec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-346)

Источник: [imath.h:121](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L121) · [imath.h:124](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L124) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_init_size](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L124)


<a id="method-capi_5508fc498619a890"></a>
## `mp_int_init_uvalue`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `uvalue` | `mp_usmall` | Нативное целое для записи в длинное целое. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_init_uvalue ( mp_int z , mp_usmall uvalue )
```

Инициализирует `z` указанным unsigned `value` с точностью по умолчанию.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_init_uvalue`](../number.lm2#L298):**

```lm2
number\bigint\imath\mp_int_init_uvalue(input_z input_uvalue)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-395)

Источник: [imath.h:133](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L133) · [imath.h:134](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L134) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_init_uvalue](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L134)


<a id="method-capi_b56e9ea04452b660"></a>
## `mp_int_init_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `value` | `mp_small` | Нативное целое для записи в длинное целое. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_init_value ( mp_int z , mp_small value )
```

Инициализирует `z` указанным знаком `value` с точностью по умолчанию.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_init_value`](../number.lm2#L117):**

```lm2
number\bigint\imath\mp_int_init_value(input_z input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-387)

Источник: [imath.h:130](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L130) · [imath.h:131](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L131) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_init_value](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L131)


<a id="method-capi_bfef9b59978f030f"></a>
## `mp_int_invmod`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `m` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `c` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_invmod ( mp_int a , mp_int m , mp_int c )
```

Устанавливает `c` в мультипликативное значение, обратное `a` по модулю `m`, если он существует. Вычисляется наименьший неотрицательный представитель class конгруэнтности.

Он возвращает `MP_UNDEF`, если инверсия не существует, или `MP_RANGE`, если `a == 0` or `m <= 0`.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_invmod`](../number.lm2#L1004):**

```lm2
number\bigint\imath\mp_int_invmod(input_a input_m input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:1082](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1082)

Источник: [imath.h:278](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L278) · [imath.h:283](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L283) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Обратное по модулю число](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D0%BE%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E_%D1%87%D0%B8%D1%81%D0%BB%D0%BE) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_invmod](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L283)


<a id="method-capi_c2a6fddac5e7cdd7"></a>
## `mp_int_is_even`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `native_bool`.

```c
static inline bool mp_int_is_even ( mp_int z )
```

Сообщает, является ли `z` четным, имея остаток 0 при делении на 2.

**Нативный результат:** `bool`.

**Форма вызова [`mp_int_is_even`](../number.lm2#L1097):**

```lm2
number\bigint\imath\mp_int_is_even(input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [imath.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-111)

Источник: [imath.h:110](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L110) · [imath.h:111](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L111) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_is_even](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L111)


<a id="method-capi_dfac7ebaa3ab30bf"></a>
## `mp_int_is_odd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `native_bool`.

```c
static inline bool mp_int_is_odd ( mp_int z )
```

Сообщает, является ли `z` нечетным, имея остаток 1 при делении на 2.

**Нативный результат:** `bool`.

**Форма вызова [`mp_int_is_odd`](../number.lm2#L1103):**

```lm2
number\bigint\imath\mp_int_is_odd(input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [imath.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-108)

Источник: [imath.h:107](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L107) · [imath.h:108](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L108) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_is_odd](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L108)


<a id="method-capi_c6478bccac6c5fc4"></a>
## `mp_int_is_pow2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `int`.

```c
int mp_int_is_pow2 ( mp_int z )
```

Возвращает `k >= 0` так, что `z` — это `2^k`, если такой `k` существует. Если такого `k` не существует, function возвращает -1.

**Нативный результат:** `int`.

**Форма вызова [`mp_int_is_pow2`](../number.lm2#L1055):**

```lm2
number\bigint\imath\mp_int_is_pow2(input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:1300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1300)

Источник: [imath.h:251](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L251) · [imath.h:253](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L253) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Возведение в степень](https://ru.wikipedia.org/wiki/%D0%92%D0%BE%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5_%D0%B2_%D1%81%D1%82%D0%B5%D0%BF%D0%B5%D0%BD%D1%8C) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_is_pow2](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L253)


<a id="method-capi_24fc9dc031de6058"></a>
## `mp_int_lcm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `b` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `c` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_lcm ( mp_int a , mp_int b , mp_int c )
```

Устанавливает `c` как наименьшее общее кратное `a` и `b`.

Он возвращает `MP_UNDEF`, если LCM не определен, например, если `a` и `b` оба равны нулю.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_lcm`](../number.lm2#L867):**

```lm2
number\bigint\imath\mp_int_lcm(input_a input_b input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:1272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1272)

Источник: [imath.h:298](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L298) · [imath.h:302](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L302) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Наименьшее общее кратное](https://ru.wikipedia.org/wiki/%D0%9D%D0%B0%D0%B8%D0%BC%D0%B5%D0%BD%D1%8C%D1%88%D0%B5%D0%B5_%D0%BE%D0%B1%D1%89%D0%B5%D0%B5_%D0%BA%D1%80%D0%B0%D1%82%D0%BD%D0%BE%D0%B5) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_lcm](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L302)


<a id="method-capi_f872e5d5283e216b"></a>
## `mp_int_mod`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `m` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `c` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_mod ( mp_int a , mp_int m , mp_int c )
```

Устанавливает `c` в остаток `a / m`. Он возвращает `MP_UNDEF`, если `m == 0`, или `MP_RANGE`, если `m < 0`. В противном случае остаток закрепляется за `0 <= c < m`.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_mod`](../number.lm2#L1013):**

```lm2
number\bigint\imath\mp_int_mod(input_a input_m input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-819)

Источник: [imath.h:208](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L208) · [imath.h:211](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L211) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_mod](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L211)


<a id="method-capi_17ed5bf29462926b"></a>
## `mp_int_mod_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `value` | `mp_small` | Нативное целое — делитель или модуль. † |
| `r` | `@mp_small` | Место для нативного целого остатка. † |

**Тип результата LMX:** `mp_result`.

```c
static inline mp_result mp_int_mod_value ( mp_int a , mp_small value , mp_small * r )
```

Устанавливает `*r` в остаток `a / value`. Остаток закреплен за `0 <= r < value`.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_mod_value`](../number.lm2#L273):**

```lm2
number\bigint\imath\mp_int_mod_value(input_a input_value input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [imath.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-228)

Источник: [imath.h:225](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L225) · [imath.h:228](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L228) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_mod_value](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L228)


<a id="method-capi_d66396d4601772dd"></a>
## `mp_int_mul`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `b` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `c` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_mul ( mp_int a , mp_int b , mp_int c )
```

Устанавливает `c` в продукт `a` и `b`.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_mul`](../number.lm2#L875):**

```lm2
number\bigint\imath\mp_int_mul(input_a input_b input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-625)

Источник: [imath.h:177](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L177) · [imath.h:178](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L178) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_mul](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L178)


<a id="method-capi_e60f0ab22992d195"></a>
## `mp_int_mul_pow2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `p2` | `mp_small` | Двоичный показатель степени двух — множителя или делителя. † |
| `c` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_mul_pow2 ( mp_int a , mp_small p2 , mp_int c )
```

Устанавливает `c` в продукт `a` и `2^p2`. Требуется `p2 >= 0`.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_mul_pow2`](../number.lm2#L151):**

```lm2
number\bigint\imath\mp_int_mul_pow2(input_a input_p2 input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-684)

Источник: [imath.h:183](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L183) · [imath.h:184](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L184) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Возведение в степень](https://ru.wikipedia.org/wiki/%D0%92%D0%BE%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5_%D0%B2_%D1%81%D1%82%D0%B5%D0%BF%D0%B5%D0%BD%D1%8C) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_mul_pow2](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L184)


<a id="method-capi_8d09e862e98daecd"></a>
## `mp_int_mul_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `value` | `mp_small` | Нативное целое множитель. † |
| `c` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_mul_value ( mp_int a , mp_small value , mp_int c )
```

Устанавливает `c` в продукт `a` и `value`.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_mul_value`](../number.lm2#L173):**

```lm2
number\bigint\imath\mp_int_mul_value(input_a input_value input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-675)

Источник: [imath.h:180](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L180) · [imath.h:181](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L181) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_mul_value](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L181)


<a id="method-capi_b52ac918d1653fb7"></a>
## `mp_int_multiply_threshold`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ndigits` | `mp_size` | Порог во внутренних разрядах между школьным умножением и алгоритмом Карацубы. † |

```c
void mp_int_multiply_threshold ( mp_size ndigits )
```

Устанавливает количество цифр, ниже которого при умножении будет использоваться стандартный алгоритм квадратичного умножения "schoolbook", а не алгоритм Карацубы-Офмана. Требуется `ndigits >= sizeof(mp_word)`.

**Нативный результат:** `void`.

**Форма вызова [`mp_int_multiply_threshold`](../number.lm2#L1412):**

```lm2
number\bigint\imath\mp_int_multiply_threshold(input_ndigits)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-166)

Источник: [imath.h:96](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L96) · [imath.h:99](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L99)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_multiply_threshold](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L99)


<a id="method-capi_ba2bc2199161c812"></a>
## `mp_int_neg`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `c` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_neg ( mp_int a , mp_int c )
```

Устанавливает `c` в аддитивную инверсию (отрицание) `a`.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_neg`](../number.lm2#L963):**

```lm2
number\bigint\imath\mp_int_neg(input_a input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-486)

Источник: [imath.h:162](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L162) · [imath.h:163](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L163) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_neg](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L163)


<a id="method-capi_d847595ac8c9ac00"></a>
## `mp_int_read_binary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `buf` | `@uchar` | Исходные байты знакового дополнительного кода либо беззнакового представления целого. † |
| `len` | `int` | Число байтов исходного представления. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_read_binary ( mp_int z , unsigned char * buf , int len )
```

Считывает двоичное значение, дополняющее 2, из `buf` в `z`, где `len` — длина buffer. Содержимое `buf` может быть перезаписано во время обработки, однако оно будет восстановлено при возврате function.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_read_binary`](../number.lm2#L349):**

```lm2
number\bigint\imath\mp_int_read_binary(input_z input_buf input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:1555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1555)

Источник: [imath.h:386](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L386) · [imath.h:389](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L389) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_read_binary](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L389)


<a id="method-capi_d6d75c8af1de6e1a"></a>
## `mp_int_read_cstring`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `radix` | `mp_size` | Основание системы счисления для преобразования числа. † |
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `end` | `@@char` | Место для указателя на первый неразобранный символ после чтения числа. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_read_cstring ( mp_int z , mp_size radix , const char * str , char * * end )
```

Считывает string цифр ASCII в указанном `radix` из `str` с нулевым завершением, предоставленного в `z`. Для значений `radix > 10` принимаются буквы `A`..`Z`  или `a`..`z` a. Буквы интерпретируются без учета регистра.

Ведущие пробелы игнорируются, а ведущие `+` или `-` интерпретируются как знаковый flag. Обработка останавливается, когда встречается NUL или любой другой символ, выходящий за пределы диапазона для цифры в данном основании.

Если вся string была использована, возвращается `MP_OK`; в противном случае `MP_TRUNC`. возвращается. Если `end` не равен NULL, `*end` , он указывает на первый неиспользуемый byte входной string (byte NUL, если была использована вся string). Это эмулирует поведение стандартной function C `strtol()`.

Требуется `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_read_cstring`](../number.lm2#L74):**

```lm2
number\bigint\imath\mp_int_read_cstring(input_z input_radix input_str input_end)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:1471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1471)

Источник: [imath.h:350](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L350) · [imath.h:366](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L366) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_read_cstring](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L366)


<a id="method-capi_84623b25606c0555"></a>
## `mp_int_read_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `radix` | `mp_size` | Основание системы счисления для преобразования числа. † |
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_read_string ( mp_int z , mp_size radix , const char * str )
```

Считывает string цифр ASCII в указанном `radix` из `str` с нулевым завершением, предоставленного в `z`. Для значений `radix > 10` принимаются буквы `A`..`Z`  или `a`..`z` a. Буквы интерпретируются без учета регистра.

Ведущие пробелы игнорируются, а ведущие `+` или `-` интерпретируются как знаковый flag. Обработка останавливается, когда встречается NUL или любой другой символ, выходящий за пределы диапазона для цифры в данном основании.

Если вся string была использована, возвращается `MP_OK`; в противном случае `MP_TRUNC`. возвращается.

Требуется `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

Считать string с нулевым завершением в z

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_read_string`](../number.lm2#L55):**

```lm2
number\bigint\imath\mp_int_read_string(input_z input_radix input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:1467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1467)

Источник: [imath.c:1466](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.c#L1466) · [imath.h:335](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L335) · [imath.h:348](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L348) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_read_string](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L348)


<a id="method-capi_0ed53a411b8f7a17"></a>
## `mp_int_read_unsigned`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `buf` | `@uchar` | Исходные байты знакового дополнительного кода либо беззнакового представления целого. † |
| `len` | `int` | Число байтов исходного представления. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_read_unsigned ( mp_int z , unsigned char * buf , int len )
```

Считывает unsigned двоичное значение из `buf` в `z`, где `len` — длина buffer. Содержимое `buf` не изменяется во время обработки.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_read_unsigned`](../number.lm2#L358):**

```lm2
number\bigint\imath\mp_int_read_unsigned(input_z input_buf input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:1606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1606)

Источник: [imath.h:405](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L405) · [imath.h:408](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L408) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_read_unsigned](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L408)


<a id="method-capi_9bfc475f99818b9b"></a>
## `mp_int_redux_const`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `c` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_redux_const ( mp_int m , mp_int c )
```

Устанавливает `c` в константу уменьшения Барретта по модулю `m`. Требуется, чтобы `c` и `m` указывали на разные местоположения.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_redux_const`](../number.lm2#L1026):**

```lm2
number\bigint\imath\mp_int_redux_const(input_m input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:1076](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1076)

Источник: [imath.h:274](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L274) · [imath.h:276](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L276) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_redux_const](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L276)


<a id="method-capi_d4756115fe9df6f5"></a>
## `mp_int_root`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `b` | `mp_small` | Положительная степень целочисленного корня. † |
| `c` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_root ( mp_int a , mp_small b , mp_int c )
```

Устанавливает для `c` наибольшее integer, не меньшее `b`-го корня из `a`, используя алгоритм поиска корня Ньютона. Он возвращает `MP_UNDEF`, если `a < 0` и `b` четные.

Реализация method поиска корня Ньютона, основанная на патче, предоставленном Хэлом Финкелем <half@halssoftware.com>, модифицированном М. Дж. Фромбергером.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_root`](../number.lm2#L204):**

```lm2
number\bigint\imath\mp_int_root(input_a input_b input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:1310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1310)

Источник: [imath.c:1306](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.c#L1306) · [imath.h:304](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L304) · [imath.h:307](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L307) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_root](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L307)


<a id="method-capi_f9108b91d68b06c1"></a>
## `mp_int_set_uvalue`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `uvalue` | `mp_usmall` | Нативное целое для записи в длинное целое. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_set_uvalue ( mp_int z , mp_usmall uvalue )
```

Устанавливает `z` в значение указанного unsigned `value`.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_set_uvalue`](../number.lm2#L305):**

```lm2
number\bigint\imath\mp_int_set_uvalue(input_z input_uvalue)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-411)

Источник: [imath.h:139](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L139) · [imath.h:140](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L140) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_set_uvalue](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L140)


<a id="method-capi_2717fa8493ff6241"></a>
## `mp_int_set_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `value` | `mp_small` | Нативное целое для записи в длинное целое. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_set_value ( mp_int z , mp_small value )
```

Устанавливает `z` в значение указанного `value` со знаком.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_set_value`](../number.lm2#L124):**

```lm2
number\bigint\imath\mp_int_set_value(input_z input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-403)

Источник: [imath.h:136](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L136) · [imath.h:137](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L137) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_set_value](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L137)


<a id="method-capi_b82de3fe9268837b"></a>
## `mp_int_sqr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `c` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_sqr ( mp_int a , mp_int c )
```

Устанавливает `c` в квадрат `a`.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_sqr`](../number.lm2#L970):**

```lm2
number\bigint\imath\mp_int_sqr(input_a input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-697)

Источник: [imath.h:186](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L186) · [imath.h:187](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L187) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_sqr](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L187)


<a id="method-capi_329d8178587c8d73"></a>
## `mp_int_sqrt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `c` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_result`.

```c
static inline mp_result mp_int_sqrt ( mp_int a , mp_int c )
```

Устанавливает для `c` наибольшее integer, не меньшее квадратного корня из `a`. Это частный случай `mp_int_root()`.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_sqrt`](../number.lm2#L978):**

```lm2
number\bigint\imath\mp_int_sqrt(input_a input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [imath.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-312)

Источник: [imath.h:309](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L309) · [imath.h:312](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L312) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: sqrt (связанная операция C)](https://devdocs.io/c/numeric/math/sqrt) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_sqrt](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L312)


<a id="method-capi_b80bee1c7d2efbfd"></a>
## `mp_int_string_len`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `radix` | `mp_size` | Основание системы счисления для преобразования числа. † |

**Тип результата LMX:** `mp_size`.

```c
mp_size mp_int_string_len ( mp_int z , mp_size radix )
```

Сообщает минимальное количество символов, необходимое для представления `z` как string с нулевым завершением в заданном `radix`. Требуется `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

**Нативный результат:** `mp_size`.

**Форма вызова [`mp_int_string_len`](../number.lm2#L38):**

```lm2
number\bigint\imath\mp_int_string_len(input_z input_radix)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:1454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1454)

Источник: [imath.h:330](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L330) · [imath.h:333](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L333) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_string_len](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L333)


<a id="method-capi_e6f519e77770ae96"></a>
## `mp_int_sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `b` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `c` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_sub ( mp_int a , mp_int b , mp_int c )
```

Устанавливает `c` на разницу `a` минус `b`.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_sub`](../number.lm2#L883):**

```lm2
number\bigint\imath\mp_int_sub(input_a input_b input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-563)

Источник: [imath.h:171](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L171) · [imath.h:172](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L172) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_sub](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L172)


<a id="method-capi_d3be7e16a782a2e5"></a>
## `mp_int_sub_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `value` | `mp_small` | Нативное целое вычитаемое. † |
| `c` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_sub_value ( mp_int a , mp_small value , mp_int c )
```

Устанавливает `c` на разницу `a` минус `value`.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_sub_value`](../number.lm2#L181):**

```lm2
number\bigint\imath\mp_int_sub_value(input_a input_value input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-616)

Источник: [imath.h:174](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L174) · [imath.h:175](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L175) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_sub_value](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L175)


<a id="method-capi_eb88df08dc4c6244"></a>
## `mp_int_swap`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `c` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

```c
void mp_int_swap ( mp_int a , mp_int c )
```

Меняет местами значения и storage между `a` и `c`.

**Нативный результат:** `void`.

**Форма вызова [`mp_int_swap`](../number.lm2#L989):**

```lm2
number\bigint\imath\mp_int_swap(input_a input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-456)

Источник: [imath.h:153](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L153) · [imath.h:154](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L154) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_swap](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L154)


<a id="method-capi_286a280fb38ca646"></a>
## `mp_int_to_binary`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `buf` | `@uchar` | Буфер для двоичного представления целого. † |
| `limit` | `int` | Предельный размер выходного буфера в байтах или символах. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_to_binary ( mp_int z , unsigned char * buf , int limit )
```

Преобразует `z` в дополнительный двоичный файл 2, записывая не более byte `limit` в заданный `buf`. Возвращает `MP_TRUNC`, если предел buffer слишком мал, чтобы вместить все значение. Если это произойдет, содержимое buf будет фактически мусором, поскольку function использует buffer как scratch space.

Двоичное представление `z` находится в базе 256, где цифры упорядочены от наиболее значимого к наименее значимому (сетевой порядок byte).  Старший bit первого byte устанавливается для отрицательных значений и очищается для неотрицательных значений.

В результате неотрицательные значения будут дополнены начальным нулевым byte, если установлен старший byte базовой величины 256.  Этот дополнительный byte учитывается function `mp_int_binary_len()`.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_to_binary`](../number.lm2#L374):**

```lm2
number\bigint\imath\mp_int_to_binary(input_z input_buf input_limit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:1542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1542)

Источник: [imath.h:371](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L371) · [imath.h:384](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L384) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_to_binary](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L384)


<a id="method-capi_473f2adc8e8f2f24"></a>
## `mp_int_to_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `out` | `@mp_small` | Место для преобразованного нативного целого. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_to_int ( mp_int z , mp_small * out )
```

Возвращает `MP_OK`, если `z` можно представить как `mp_small`, иначе `MP_RANGE`. Если `out` не равен NULL, `*out` , то для `MP_OK` устанавливается значение `z`.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_to_int`](../number.lm2#L319):**

```lm2
number\bigint\imath\mp_int_to_int(input_z input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:1357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1357)

Источник: [imath.h:314](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L314) · [imath.h:316](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L316) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_to_int](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L316)


<a id="method-capi_68fcae8ec425509c"></a>
## `mp_int_to_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `radix` | `mp_size` | Основание системы счисления для преобразования числа. † |
| `str` | `@char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `limit` | `int` | Предельный размер выходного буфера в байтах или символах. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_to_string ( mp_int z , mp_size radix , char * str , int limit )
```

Преобразует `z` в string символов с нулевым завершением в указанном `radix`, записывая не более символов `limit` в `str`, включая завершающее значение NUL. Ведущий `-` используется для обозначения отрицательного значения.

Возвращает `MP_TRUNC`, если `limit` слишком мал для записи всего `z`.
Требуется `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_to_string`](../number.lm2#L92):**

```lm2
number\bigint\imath\mp_int_to_string(input_z input_radix input_str input_limit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:1405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1405)

Источник: [imath.h:322](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L322) · [imath.h:328](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L328) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_to_string](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L328)


<a id="method-capi_369b5a6d6e82f4f4"></a>
## `mp_int_to_uint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `out` | `@mp_usmall` | Место для преобразованного нативного целого. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_to_uint ( mp_int z , mp_usmall * out )
```

Возвращает `MP_OK`, если `z` можно представить как `mp_usmall` или `MP_RANGE`. Если `out` не равен NULL, `*out` , то для `MP_OK` устанавливается значение `z`.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_to_uint`](../number.lm2#L333):**

```lm2
number\bigint\imath\mp_int_to_uint(input_z input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:1381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1381)

Источник: [imath.h:318](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L318) · [imath.h:320](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L320) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_to_uint](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L320)


<a id="method-capi_46528c690621ca17"></a>
## `mp_int_to_unsigned`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `buf` | `@uchar` | Буфер для двоичного представления целого. † |
| `limit` | `int` | Предельный размер выходного буфера в байтах или символах. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_to_unsigned ( mp_int z , unsigned char * buf , int limit )
```

Преобразует величину `z` в unsigned двоичный формат, записывая не более byte `limit` в заданный `buf`. Знак `z` игнорируется, но `z` не изменяется. Возвращает `MP_TRUNC`, если предел buffer слишком мал, чтобы вместить все значение. Если это произойдет, содержимое `buf` будет фактически мусором, поскольку function использует buffer в качестве scratch space во время преобразования.

Двоичное представление `z` находится в базе 256, где цифры упорядочены от наиболее значимого к наименее значимому (сетевой порядок byte).

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_to_unsigned`](../number.lm2#L385):**

```lm2
number\bigint\imath\mp_int_to_unsigned(input_z input_buf input_limit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:1598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1598)

Источник: [imath.h:394](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L394) · [imath.h:403](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L403) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_to_unsigned](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L403)


<a id="method-capi_c824387efddb610e"></a>
## `mp_int_unsigned_len`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_size`.

```c
mp_size mp_int_unsigned_len ( mp_int z )
```

Возвращает количество byte, необходимое для представления `z` как unsigned двоичного значения в базе 256.

**Нативный результат:** `mp_size`.

**Форма вызова [`mp_int_unsigned_len`](../number.lm2#L1087):**

```lm2
number\bigint\imath\mp_int_unsigned_len(input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:1624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1624)

Источник: [imath.h:410](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L410) · [imath.h:412](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L412) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_unsigned_len](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L412)


<a id="method-capi_b795f89fa70a50ac"></a>
## `mp_int_zero`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

```c
void mp_int_zero ( mp_int z )
```

Устанавливает `z` в ноль. Выделенное storage `z` не изменяется.

**Нативный результат:** `void`.

**Форма вызова [`mp_int_zero`](../number.lm2#L1125):**

```lm2
number\bigint\imath\mp_int_zero(input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imath.c:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-468)

Источник: [imath.h:156](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L156) · [imath.h:157](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L157) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_int_zero](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L157)


<a id="method-capi_f07f86521bc86108"></a>
## `mp_rat_abs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `c` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_rat_abs ( mp_rat a , mp_rat c )
```

Устанавливает `c` в абсолютное значение `a`.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_abs`](../number.lm2#L1222):**

```lm2
number\bigint\imath\mp_rat_abs(input_a input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imrat.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-197)

Источник: [imrat.h:128](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L128) · [imrat.h:129](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L129) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_abs](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L129)


<a id="method-capi_c4eb05351ba24690"></a>
## `mp_rat_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `b` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `c` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_rat_add ( mp_rat a , mp_rat b , mp_rat c )
```

Устанавливает `c` в сумму `a` и `b`.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_add`](../number.lm2#L1186):**

```lm2
number\bigint\imath\mp_rat_add(input_a input_b input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imrat.c:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-239)

Источник: [imrat.h:138](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L138) · [imrat.h:139](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L139) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_add](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L139)


<a id="method-capi_b23fb5c0f7f1da01"></a>
## `mp_rat_add_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `b` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `c` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_rat_add_int ( mp_rat a , mp_int b , mp_rat c )
```

Устанавливает `c` в сумму `a` и integer `b`.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_add_int`](../number.lm2#L436):**

```lm2
number\bigint\imath\mp_rat_add_int(input_a input_b input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imrat.c:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-291)

Источник: [imrat.h:151](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L151) · [imrat.h:152](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L152) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_add_int](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L152)


<a id="method-capi_6f86228b28f84d07"></a>
## `mp_rat_alloc`

### Аргументы

Без аргументов.

**Тип результата LMX:** `mp_rat`.

```c
mp_rat mp_rat_alloc ( void )
```

Выделяет в heap новый `mpq_t` с нулевым значением, возвращая NULL в случае ошибки. Единственная возможная ошибка — нехватка memory.

**Нативный результат:** `mp_rat`.

**Форма вызова [`mp_rat_alloc`](../number.lm2#L1453):**

```lm2
number\bigint\imath\mp_rat_alloc()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [imrat.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-61)

Источник: [imrat.h:61](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L61) · [imrat.h:63](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L63)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_alloc](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L63)


<a id="method-capi_30bff19178cfebf1"></a>
## `mp_rat_clear`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |

```c
void mp_rat_clear ( mp_rat r )
```

Освобождает storage, используемое `r`.

**Нативный результат:** `void`.

**Форма вызова [`mp_rat_clear`](../number.lm2#L1328):**

```lm2
number\bigint\imath\mp_rat_clear(input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imrat.c:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-154)

Источник: [imrat.h:98](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L98) · [imrat.h:99](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L99) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_clear](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L99)


<a id="method-capi_6f1c6f444a15142b"></a>
## `mp_rat_compare`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `b` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |

**Тип результата LMX:** `int`.

```c
int mp_rat_compare ( mp_rat a , mp_rat b )
```

Возвращает компаратор `a` и `b`.

**Нативный результат:** `int`.

**Форма вызова [`mp_rat_compare`](../number.lm2#L1164):**

```lm2
number\bigint\imath\mp_rat_compare(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imrat.c:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-400)

Источник: [imrat.h:177](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L177) · [imrat.h:178](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L178) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_compare](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L178)


<a id="method-capi_24fed9fa4d24941e"></a>
## `mp_rat_compare_unsigned`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `b` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |

**Тип результата LMX:** `int`.

```c
int mp_rat_compare_unsigned ( mp_rat a , mp_rat b )
```

Возвращает компаратор величин `a` и `b`, независимо от их знаков. Ни `a`, ни `b` не изменяются при сравнении.

**Нативный результат:** `int`.

**Форма вызова [`mp_rat_compare_unsigned`](../number.lm2#L1172):**

```lm2
number\bigint\imath\mp_rat_compare_unsigned(input_a input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imrat.c:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-422)

Источник: [imrat.h:180](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L180) · [imrat.h:182](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L182) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_compare_unsigned](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L182)


<a id="method-capi_a1086fd046ebdd7c"></a>
## `mp_rat_compare_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `n` | `mp_small` | Нативное целое — числитель рационального значения. † |
| `d` | `mp_small` | Нативное целое — знаменатель рационального значения. † |

**Тип результата LMX:** `int`.

```c
int mp_rat_compare_value ( mp_rat r , mp_small n , mp_small d )
```

Возвращает компаратор `r` и signed отношения `n / d`. Он возвращает `MP_UNDEF`, если `d` равен нулю.

**Нативный результат:** `int`.

**Форма вызова [`mp_rat_compare_value`](../number.lm2#L672):**

```lm2
number\bigint\imath\mp_rat_compare_value(input_r input_n input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imrat.c:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-454)

Источник: [imrat.h:187](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L187) · [imrat.h:189](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L189) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_compare_value](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L189)


<a id="method-capi_2cd1b46b20b44186"></a>
## `mp_rat_compare_zero`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |

**Тип результата LMX:** `int`.

```c
int mp_rat_compare_zero ( mp_rat r )
```

Возвращает компаратор `r` и нуля.

**Нативный результат:** `int`.

**Форма вызова [`mp_rat_compare_zero`](../number.lm2#L1267):**

```lm2
number\bigint\imath\mp_rat_compare_zero(input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imrat.c:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-452)

Источник: [imrat.h:184](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L184) · [imrat.h:185](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L185) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_compare_zero](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L185)


<a id="method-capi_7a4fc3b0b31d2e1c"></a>
## `mp_rat_copy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `c` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_rat_copy ( mp_rat a , mp_rat c )
```

Устанавливает `c` в копию значения `a`. Новая memory не выделяется, если только терм `a` не имеет более значащих цифр, чем выделенный соответствующий терм `c`.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_copy`](../number.lm2#L1230):**

```lm2
number\bigint\imath\mp_rat_copy(input_a input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imrat.c:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-181)

Источник: [imrat.h:120](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L120) · [imrat.h:123](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L123) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_copy](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L123)


<a id="method-capi_936f8596980e70a6"></a>
## `mp_rat_decimal_len`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `radix` | `mp_size` | Основание системы счисления для преобразования числа. † |
| `prec` | `mp_size` | Требуемая арифметическая точность операции. † |

**Тип результата LMX:** `mp_size`.

```c
mp_size mp_rat_decimal_len ( mp_rat r , mp_size radix , mp_size prec )
```

Сообщает длину в byte buffer, необходимого для преобразования `r` с помощью function `mp_rat_to_decimal()` с указанными `radix` и `prec`. Оценка размера buffer может немного превышать фактическую требуемую емкость.

**Нативный результат:** `mp_size`.

**Форма вызова [`mp_rat_decimal_len`](../number.lm2#L585):**

```lm2
number\bigint\imath\mp_rat_decimal_len(input_r input_radix input_prec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imrat.c:642](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-642)

Источник: [imrat.h:240](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L240) · [imrat.h:243](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L243) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_decimal_len](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L243)


<a id="method-capi_895d13f9d2c85fec"></a>
## `mp_rat_decompose`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `ipart` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `fpart` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_rat_decompose ( mp_rat r , mp_int ipart , mp_rat fpart )
```

Устанавливает `ipart` в целую часть `r`, а `fpart` в разность `r - ipart`. Если `r < 0`, то знаки `ipart` и `fpart` также будут отрицательными, если только они не равны нулю.

По крайней мере один из `ipart` и `fpart` не должен быть NULL.
Если `ipart` равен NULL, целая часть отбрасывается.
Если `fpart` равен NULL, дробная часть отбрасывается.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_decompose`](../number.lm2#L475):**

```lm2
number\bigint\imath\mp_rat_decompose(input_r input_ipart input_fpart)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imrat.c:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-359)

Источник: [imrat.h:168](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L168) · [imrat.h:175](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L175) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_decompose](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L175)


<a id="method-capi_b8554b551bafdefc"></a>
## `mp_rat_denom`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_rat_denom ( mp_rat r , mp_int z )
```

Устанавливает `z` в копию знаменателя `r`.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_denom`](../number.lm2#L398):**

```lm2
number\bigint\imath\mp_rat_denom(input_r input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imrat.c:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-173)

Источник: [imrat.h:111](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L111) · [imrat.h:112](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L112) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_denom](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L112)


<a id="method-capi_da4c46ca09d72adc"></a>
## `mp_rat_denom_ref`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |

**Тип результата LMX:** `mp_int`.

```c
mp_int mp_rat_denom_ref ( mp_rat r )
```

Возвращает pointer на знаменатель `r`.

**Нативный результат:** `mp_int`.

**Форма вызова [`mp_rat_denom_ref`](../number.lm2#L1277):**

```lm2
number\bigint\imath\mp_rat_denom_ref(input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imrat.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-177)

Источник: [imrat.h:114](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L114) · [imrat.h:115](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L115) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_denom_ref](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L115)


<a id="method-capi_2b90c0fcb939a8b5"></a>
## `mp_rat_div`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `b` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `c` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_rat_div ( mp_rat a , mp_rat b , mp_rat c )
```

Устанавливает для `c` соотношение `a / b`, если это соотношение определено. Он возвращает `MP_UNDEF`, если `b` равен нулю.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_div`](../number.lm2#L1194):**

```lm2
number\bigint\imath\mp_rat_div(input_a input_b input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imrat.c:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-263)

Источник: [imrat.h:147](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L147) · [imrat.h:149](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L149) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_div](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L149)


<a id="method-capi_7756f6525637e8ac"></a>
## `mp_rat_div_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `b` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `c` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_rat_div_int ( mp_rat a , mp_int b , mp_rat c )
```

Устанавливает для `c` соотношение `a / b`, если это соотношение определено. Он возвращает `MP_UNDEF`, если `b` равен нулю.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_div_int`](../number.lm2#L444):**

```lm2
number\bigint\imath\mp_rat_div_int(input_a input_b input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imrat.c:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-324)

Источник: [imrat.h:160](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L160) · [imrat.h:162](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L162) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_div_int](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L162)


<a id="method-capi_6f728d6bf0d2ed23"></a>
## `mp_rat_expt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `b` | `mp_small` | Целый показатель степени целого или рационального основания. † |
| `c` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_rat_expt ( mp_rat a , mp_small b , mp_rat c )
```

Устанавливает для `c` значение `a`, возведенное в степень `b`. Он возвращает `MP_RANGE`, если `b < 0`.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_expt`](../number.lm2#L642):**

```lm2
number\bigint\imath\mp_rat_expt(input_a input_b input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imrat.c:340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-340)

Источник: [imrat.h:164](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L164) · [imrat.h:166](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L166) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_expt](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L166)


<a id="method-capi_3b6f7a46509d55ae"></a>
## `mp_rat_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |

```c
void mp_rat_free ( mp_rat r )
```

Освобождает storage, используемое `r`, а также сам `r`. Это следует использовать только для `r`, выделенного `mp_rat_alloc()`.

**Нативный результат:** `void`.

**Форма вызова [`mp_rat_free`](../number.lm2#L1335):**

```lm2
number\bigint\imath\mp_rat_free(input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imrat.c:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-159)

Источник: [imrat.h:101](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L101) · [imrat.h:103](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L103) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_free](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L103)


<a id="method-capi_207f48dc405c5b5b"></a>
## `mp_rat_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_rat_init ( mp_rat r )
```

Инициализирует `r` с точностью до цифры 1 и устанавливает ее в ноль. Эта function не может завершиться ошибкой, если `r` не равен NULL.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_init`](../number.lm2#L1293):**

```lm2
number\bigint\imath\mp_rat_init(input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imrat.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-49)

Источник: [imrat.h:57](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L57) · [imrat.h:59](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L59) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_init](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L59)


<a id="method-capi_b8a62edcae53a666"></a>
## `mp_rat_init_copy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `old` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_rat_init_copy ( mp_rat r , mp_rat old )
```

Инициализирует `r` как копию уже инициализированного значения в `old`. Новая копия не использует общее storage с оригиналом.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_init_copy`](../number.lm2#L1257):**

```lm2
number\bigint\imath\mp_rat_init_copy(input_r input_old)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imrat.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-90)

Источник: [imrat.h:78](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L78) · [imrat.h:80](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L80) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_init_copy](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L80)


<a id="method-capi_99022c396b0b89b3"></a>
## `mp_rat_init_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `n_prec` | `mp_size` | Начальная вместимость во внутренних разрядах для числителя или знаменателя соответственно. † |
| `d_prec` | `mp_size` | Начальная вместимость во внутренних разрядах для числителя или знаменателя соответственно. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_rat_init_size ( mp_rat r , mp_size n_prec , mp_size d_prec )
```

Инициализирует `r`, используя не менее `n_prec` цифр для хранения числителя и `d_prec` цифр для хранения знаменателя, а также нулевое значение.

Если любая точность равна нулю, используется точность по умолчанию, округленная до ближайшего размера слова.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_init_size`](../number.lm2#L570):**

```lm2
number\bigint\imath\mp_rat_init_size(input_r input_n_prec input_d_prec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imrat.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-76)

Источник: [imrat.h:71](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L71) · [imrat.h:76](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L76) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_init_size](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L76)


<a id="method-capi_18774102c75c9d7c"></a>
## `mp_rat_is_integer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |

**Тип результата LMX:** `native_bool`.

```c
bool mp_rat_is_integer ( mp_rat r )
```

Сообщает, является ли `r` integer с каноническим знаменателем 1.

**Нативный результат:** `bool`.

**Форма вызова [`mp_rat_is_integer`](../number.lm2#L1319):**

```lm2
number\bigint\imath\mp_rat_is_integer(input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imrat.c:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-473)

Источник: [imrat.h:191](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L191) · [imrat.h:192](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L192) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_is_integer](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L192)


<a id="method-capi_a803704972e074a1"></a>
## `mp_rat_mul`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `b` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `c` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_rat_mul ( mp_rat a , mp_rat b , mp_rat c )
```

Устанавливает `c` в продукт `a` и `b`.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_mul`](../number.lm2#L1202):**

```lm2
number\bigint\imath\mp_rat_mul(input_a input_b input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imrat.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-247)

Источник: [imrat.h:144](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L144) · [imrat.h:145](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L145) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_mul](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L145)


<a id="method-capi_9105874e25186fd0"></a>
## `mp_rat_mul_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `b` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `c` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_rat_mul_int ( mp_rat a , mp_int b , mp_rat c )
```

Устанавливает `c` в произведение `a` и integer `b`.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_mul_int`](../number.lm2#L452):**

```lm2
number\bigint\imath\mp_rat_mul_int(input_a input_b input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imrat.c:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-311)

Источник: [imrat.h:157](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L157) · [imrat.h:158](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L158) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_mul_int](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L158)


<a id="method-capi_00a85e93572b2406"></a>
## `mp_rat_neg`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `c` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_rat_neg ( mp_rat a , mp_rat c )
```

Устанавливает `c` в абсолютное значение `a`.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_neg`](../number.lm2#L1237):**

```lm2
number\bigint\imath\mp_rat_neg(input_a input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imrat.c:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-208)

Источник: [imrat.h:131](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L131) · [imrat.h:132](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L132) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_neg](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L132)


<a id="method-capi_e08e388871cc6a1d"></a>
## `mp_rat_numer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_rat_numer ( mp_rat r , mp_int z )
```

Устанавливает `z` в копию числителя `r`.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_numer`](../number.lm2#L405):**

```lm2
number\bigint\imath\mp_rat_numer(input_r input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imrat.c:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-167)

Источник: [imrat.h:105](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L105) · [imrat.h:106](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L106) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_numer](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L106)


<a id="method-capi_34578fcb3935d52c"></a>
## `mp_rat_numer_ref`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |

**Тип результата LMX:** `mp_int`.

```c
mp_int mp_rat_numer_ref ( mp_rat r )
```

Возвращает pointer на числитель `r`.

**Нативный результат:** `mp_int`.

**Форма вызова [`mp_rat_numer_ref`](../number.lm2#L1283):**

```lm2
number\bigint\imath\mp_rat_numer_ref(input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imrat.c:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-171)

Источник: [imrat.h:108](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L108) · [imrat.h:109](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L109) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_numer_ref](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L109)


<a id="method-capi_6324c619a1c48b7e"></a>
## `mp_rat_read_cdecimal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `radix` | `mp_size` | Основание системы счисления для преобразования числа. † |
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `end` | `@@char` | Место для указателя на первый неразобранный символ после чтения числа. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_rat_read_cdecimal ( mp_rat r , mp_size radix , const char * str , char * * end )
```

Устанавливает `r` в значение, представленное string с нулевым завершением `str` в format `"z.ffff"`, включая flag знака. Он возвращает `MP_UNDEF`, если эффективный знаменатель равен нулю. Если `end` не NULL, то `*end` устанавливается так, чтобы указывать на первый неиспользуемый символ в string после анализа.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_read_cdecimal`](../number.lm2#L533):**

```lm2
number\bigint\imath\mp_rat_read_cdecimal(input_r input_radix input_str input_end)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imrat.c:721](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-721)

Источник: [imrat.h:277](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L277) · [imrat.h:282](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L282) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_read_cdecimal](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L282)


<a id="method-capi_f1a0b5ecc56967b4"></a>
## `mp_rat_read_cstring`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `radix` | `mp_size` | Основание системы счисления для преобразования числа. † |
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `end` | `@@char` | Место для указателя на первый неразобранный символ после чтения числа. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_rat_read_cstring ( mp_rat r , mp_size radix , const char * str , char * * end )
```

Устанавливает `r` в значение, представленное string с нулевым завершением `str` в format `"n/d"`, включая flag знака. Он возвращает `MP_UNDEF`, если закодированный знаменатель имеет нулевое значение. Если `end` не NULL, то `*end` устанавливается так, чтобы указывать на первый неиспользуемый символ в string после анализа.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_read_cstring`](../number.lm2#L544):**

```lm2
number\bigint\imath\mp_rat_read_cstring(input_r input_radix input_str input_end)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imrat.c:659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-659)

Источник: [imrat.h:250](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L250) · [imrat.h:255](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L255) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_read_cstring](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L255)


<a id="method-capi_b693b785233c4072"></a>
## `mp_rat_read_decimal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `radix` | `mp_size` | Основание системы счисления для преобразования числа. † |
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_rat_read_decimal ( mp_rat r , mp_size radix , const char * str )
```

Устанавливает `r` в значение, представленное string с нулевым завершением `str` в format `"z.ffff"`, включая flag знака. Он возвращает `MP_UNDEF`, если эффективный знаменатель равен нулю.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_read_decimal`](../number.lm2#L505):**

```lm2
number\bigint\imath\mp_rat_read_decimal(input_r input_radix input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imrat.c:717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-717)

Источник: [imrat.h:272](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L272) · [imrat.h:275](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L275) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_read_decimal](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L275)


<a id="method-capi_5e217f5e6e1ed70a"></a>
## `mp_rat_read_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `radix` | `mp_size` | Основание системы счисления для преобразования числа. † |
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_rat_read_string ( mp_rat r , mp_size radix , const char * str )
```

Устанавливает `r` в значение, представленное string с нулевым завершением `str` в format `"n/d"`, включая flag знака. Он возвращает `MP_UNDEF`, если закодированный знаменатель имеет нулевое значение.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_read_string`](../number.lm2#L514):**

```lm2
number\bigint\imath\mp_rat_read_string(input_r input_radix input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imrat.c:655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-655)

Источник: [imrat.h:245](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L245) · [imrat.h:248](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L248) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_read_string](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L248)


<a id="method-capi_c21089cb931a2c21"></a>
## `mp_rat_read_ustring`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `radix` | `mp_size` | Основание системы счисления для преобразования числа. † |
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `end` | `@@char` | Место для указателя на первый неразобранный символ после чтения числа. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_rat_read_ustring ( mp_rat r , mp_size radix , const char * str , char * * end )
```

Устанавливает `r` в значение, представленное string с нулевым завершением `str`, имеющей один из следующих format, каждый из которых имеет необязательный flag ведущего знака:

n : integer format, например. "123" n/d : format соотношения, например, "-12/5" z.ffff : десятичный format, например, "1.627"

Он возвращает `MP_UNDEF`, если эффективный знаменатель равен нулю. Если `end` не NULL, то `*end` устанавливается так, чтобы указывать на первый неиспользуемый символ в string после анализа.

Прочитайте string и выясните, в каком она format. Чтобы использовать поведение "default", можно указать нулевое число.

Эта function принимает либо обозначение a/b, либо десятичное обозначение.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_read_ustring`](../number.lm2#L554):**

```lm2
number\bigint\imath\mp_rat_read_ustring(input_r input_radix input_str input_end)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imrat.c:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-702)

Источник: [imrat.c:697](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.c#L697) · [imrat.h:258](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L258) · [imrat.h:269](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L269) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_read_ustring](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L269)


<a id="method-capi_093edffecb5608ac"></a>
## `mp_rat_recip`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `c` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_rat_recip ( mp_rat a , mp_rat c )
```

Устанавливает `c` в значение, обратное `a`, если обратное значение определено. Он возвращает `MP_UNDEF`, если `a` равен нулю.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_recip`](../number.lm2#L1244):**

```lm2
number\bigint\imath\mp_rat_recip(input_a input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imrat.c:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-219)

Источник: [imrat.h:134](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L134) · [imrat.h:136](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L136) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_recip](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L136)


<a id="method-capi_6729cd18774009a5"></a>
## `mp_rat_reduce`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_rat_reduce ( mp_rat r )
```

Сокращает `r` на месте до наименьших значений и канонической формы.

Ноль представлен как 0/1, one как 1/1, , а знаки корректируются таким образом, чтобы знак значения переносился в числитель.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_reduce`](../number.lm2#L1299):**

```lm2
number\bigint\imath\mp_rat_reduce(input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imrat.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-74)

Источник: [imrat.h:65](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L65) · [imrat.h:69](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L69) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_reduce](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L69)


<a id="method-capi_1c8f971181dceefa"></a>
## `mp_rat_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `numer` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `denom` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_rat_set ( mp_rat r , mp_int numer , mp_int denom )
```

Устанавливает значение `r` в соотношении подписанного `numer` к подписанному `denom`. Он возвращает `MP_UNDEF`, если `denom` равен нулю.

По крайней мере один из `numer` и `denom` не должен быть NULL.
Если `numer` равно NULL, значение `r` установлено на 1 / `denom`.
. Если `denom` равно NULL, значение `r` установлено на `numer` / 1..

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_set`](../number.lm2#L421):**

```lm2
number\bigint\imath\mp_rat_set(input_r input_numer input_denom)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imrat.c:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-102)

Источник: [imrat.h:82](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L82) · [imrat.h:88](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L88) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_set](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L88)


<a id="method-capi_3b166587f8914a12"></a>
## `mp_rat_set_uvalue`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `numer` | `mp_usmall` | Нативное целое — числитель рационального значения. † |
| `denom` | `mp_usmall` | Нативное целое — знаменатель рационального значения. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_rat_set_uvalue ( mp_rat r , mp_usmall numer , mp_usmall denom )
```

Устанавливает значение `r` как отношение unsigned `numer` к unsigned `denom`. Он возвращает `MP_UNDEF`, если `denom` равен нулю.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_set_uvalue`](../number.lm2#L688):**

```lm2
number\bigint\imath\mp_rat_set_uvalue(input_r input_numer input_denom)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imrat.c:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-139)

Источник: [imrat.h:94](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L94) · [imrat.h:96](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L96) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_set_uvalue](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L96)


<a id="method-capi_bb4bf10c19d0be68"></a>
## `mp_rat_set_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `numer` | `mp_small` | Нативное целое — числитель рационального значения. † |
| `denom` | `mp_small` | Нативное целое — знаменатель рационального значения. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_rat_set_value ( mp_rat r , mp_small numer , mp_small denom )
```

Устанавливает значение `r` в соотношении подписанного `numer` к подписанному `denom`. Он возвращает `MP_UNDEF`, если `denom` равен нулю.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_set_value`](../number.lm2#L658):**

```lm2
number\bigint\imath\mp_rat_set_value(input_r input_numer input_denom)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imrat.c:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-124)

Источник: [imrat.h:90](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L90) · [imrat.h:92](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L92) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_set_value](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L92)


<a id="method-capi_a4bd8d6caacebd86"></a>
## `mp_rat_sign`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |

**Тип результата LMX:** `mp_sign`.

```c
mp_sign mp_rat_sign ( mp_rat r )
```

Сообщает знак `r`.

**Нативный результат:** `mp_sign`.

**Форма вызова [`mp_rat_sign`](../number.lm2#L1309):**

```lm2
number\bigint\imath\mp_rat_sign(input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imrat.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-179)

Источник: [imrat.h:117](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L117) · [imrat.h:118](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L118) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_sign](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L118)


<a id="method-capi_399cc43d1c10239e"></a>
## `mp_rat_string_len`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `radix` | `mp_size` | Основание системы счисления для преобразования числа. † |

**Тип результата LMX:** `mp_size`.

```c
mp_size mp_rat_string_len ( mp_rat r , mp_size radix )
```

Сообщает минимальное количество символов, необходимое для представления `r` как string с нулевым завершением в заданном `radix`. Требуется `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

**Нативный результат:** `mp_size`.

**Форма вызова [`mp_rat_string_len`](../number.lm2#L489):**

```lm2
number\bigint\imath\mp_rat_string_len(input_r input_radix)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imrat.c:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-626)

Источник: [imrat.h:235](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L235) · [imrat.h:238](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L238) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_string_len](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L238)


<a id="method-capi_9c2acb0d119e956d"></a>
## `mp_rat_sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `b` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `c` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_rat_sub ( mp_rat a , mp_rat b , mp_rat c )
```

Устанавливает `c` на разницу `a` минус `b`.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_sub`](../number.lm2#L1210):**

```lm2
number\bigint\imath\mp_rat_sub(input_a input_b input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imrat.c:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-243)

Источник: [imrat.h:141](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L141) · [imrat.h:142](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L142) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_sub](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L142)


<a id="method-capi_46f5bce4b1b8dd63"></a>
## `mp_rat_sub_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `b` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `c` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_rat_sub_int ( mp_rat a , mp_int b , mp_rat c )
```

Устанавливает `c` на разницу `a` минус integer `b`.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_sub_int`](../number.lm2#L460):**

```lm2
number\bigint\imath\mp_rat_sub_int(input_a input_b input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imrat.c:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-301)

Источник: [imrat.h:154](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L154) · [imrat.h:155](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L155) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_sub_int](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L155)


<a id="method-capi_d9b61b5273142beb"></a>
## `mp_rat_to_decimal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `radix` | `mp_size` | Основание системы счисления для преобразования числа. † |
| `prec` | `mp_size` | Требуемая арифметическая точность операции. † |
| `round` | `mp_round_mode` | Режим округления при ограничении точности дробной части вывода. † |
| `str` | `@char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `limit` | `int` | Предельный размер выходного буфера в байтах или символах. † |

**Тип результата LMX:** `mp_result`.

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

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_to_decimal`](../number.lm2#L608):**

```lm2
number\bigint\imath\mp_rat_to_decimal(input_r input_radix input_prec input_round input_str input_limit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imrat.c:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-514)

Источник: [imrat.h:205](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L205) · [imrat.h:232](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L232) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_to_decimal](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L232)


<a id="method-capi_70ad8bb14b39f78a"></a>
## `mp_rat_to_ints`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `num` | `@mp_small` | Место для нативного числителя или знаменателя после преобразования соответственно. † |
| `den` | `@mp_small` | Место для нативного числителя или знаменателя после преобразования соответственно. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_rat_to_ints ( mp_rat r , mp_small * num , mp_small * den )
```

Сообщает, могут ли числитель и знаменатель `r` быть представлены в виде небольших целых чисел со знаком, и если да, то сохраняет соответствующие значения в `num` и `den`. Он возвращает `MP_RANGE`, если любой из них не может быть представлен таким образом.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_to_ints`](../number.lm2#L704):**

```lm2
number\bigint\imath\mp_rat_to_ints(input_r input_num input_den)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imrat.c:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-477)

Источник: [imrat.h:194](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L194) · [imrat.h:197](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L197) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_to_ints](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L197)


<a id="method-capi_b1d2133d4906fdef"></a>
## `mp_rat_to_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `radix` | `mp_size` | Основание системы счисления для преобразования числа. † |
| `str` | `@char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `limit` | `int` | Предельный размер выходного буфера в байтах или символах. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_rat_to_string ( mp_rat r , mp_size radix , char * str , int limit )
```

Преобразует `r` в string с нулевым завершением format `"n/d"` с `n` и `d` в указанном основании и записывает не более `limit` byte в заданный output buffer `str`. Выходные данные числителя включают flag знака, если `r` отрицательный. Требуется `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_to_string`](../number.lm2#L627):**

```lm2
number\bigint\imath\mp_rat_to_string(input_r input_radix input_str input_limit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imrat.c:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-488)

Источник: [imrat.h:199](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L199) · [imrat.h:203](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L203) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_to_string](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L203)


<a id="method-capi_6b770423b24a6e73"></a>
## `mp_rat_zero`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |

```c
void mp_rat_zero ( mp_rat r )
```

Устанавливает `r` в ноль. Выделенное storage `r` не изменяется.

**Нативный результат:** `void`.

**Форма вызова [`mp_rat_zero`](../number.lm2#L1341):**

```lm2
number\bigint\imath\mp_rat_zero(input_r)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [imrat.c:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-192)

Источник: [imrat.h:125](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L125) · [imrat.h:126](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L126) · [imrat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imrat.h#L39)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: imath: mp_rat_zero](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L126)
