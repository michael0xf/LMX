# numeric_extra:imath — справка по методам

Закреплённая версия исходников: `snapshot b7271d046214`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `mp_int_compare_zero`

Запишем 42 в целое число произвольной точности `mp_int` и сравним его с нулём.

```lm2
PositiveInteger:
    number\bigint\imath\mp_int: integerValue
    return: int
    run:
        int: sign := number\bigint\imath\mp_int_compare_zero(integerValue)
        return: sign > 0
```

Результат 1 означает положительное число. Проверка не требует переводить число в машинный `int`.

[`mp_int_compare_zero`](#method-capi_c005a5e48cc4df6e)

## Практические примеры

- [Сумма точных дробей](#scenario-more_science_exact_fraction_sum)

## Примеры вызовов

[`mp_int_binary_len`](#worked-capi_4d775b35e5bd191f) · [`mp_int_count_bits`](#worked-capi_4035b2b0b90684c3) · [`mp_int_default_precision`](#worked-capi_c4a5d88c5d657b33) · [`mp_int_divisible_value`](#worked-capi_931e35ff38e82c55)

[`mp_int_is_odd`](#worked-capi_dfac7ebaa3ab30bf) · [`mp_int_sqrt`](#worked-capi_329d8178587c8d73) · [`mp_rat_init_size`](#worked-capi_99022c396b0b89b3) · [`mp_rat_numer_ref`](#worked-capi_34578fcb3935d52c)

[`mp_rat_reduce`](#worked-capi_6729cd18774009a5) · [`mp_rat_zero`](#worked-capi_6b770423b24a6e73)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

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

**Форма вызова [`MP_ALLOC`](../number.lm2#L830):**

```lm2
number\bigint\imath\MP_ALLOC(input_Z)
```

**Реализация в заголовке:** [imath.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-67) · [Адаптер LMX: number.lm2:824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-824)

Источник: [imath.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-67) · [Адаптер LMX: number.lm2:824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-824) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-824)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:67 (imath: MP_ALLOC)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-67) · [Адаптер LMX: number.lm2:824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-824)


<a id="method-capi_6c029f92d5d97c0f"></a>
## `MP_DENOM_P`

Вернуть pointer на знаменатель.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Q` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |

**Тип результата LMX:** `mp_int`.

```c
static inline mp_int MP_DENOM_P ( mp_rat Q )
```

**Нативный результат:** `mp_int`.

**Форма вызова [`MP_DENOM_P`](../number.lm2#L1275):**

```lm2
number\bigint\imath\MP_DENOM_P(input_Q)
```

**Реализация в заголовке:** [imrat.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-47) · [Адаптер LMX: number.lm2:1269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1269)

Источник: [imrat.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-46) · [Адаптер LMX: number.lm2:1269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1269) · [imrat.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-47) · [Адаптер LMX: number.lm2:1269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1269) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-39) · [Адаптер LMX: number.lm2:1269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1269)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:47 (imath: MP_DENOM_P)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-47) · [Адаптер LMX: number.lm2:1269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1269)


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

**Форма вызова [`MP_DIGITS`](../number.lm2#L846):**

```lm2
number\bigint\imath\MP_DIGITS(input_Z)
```

**Реализация в заголовке:** [imath.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-66) · [Адаптер LMX: number.lm2:840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-840)

Источник: [imath.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-66) · [Адаптер LMX: number.lm2:840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-840) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-840)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:66 (imath: MP_DIGITS)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-66) · [Адаптер LMX: number.lm2:840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-840)


<a id="method-capi_2066ad8a01c5a038"></a>
## `MP_NUMER_P`

Вернуть pointer на числитель.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Q` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |

**Тип результата LMX:** `mp_int`.

```c
static inline mp_int MP_NUMER_P ( mp_rat Q )
```

**Нативный результат:** `mp_int`.

**Форма вызова [`MP_NUMER_P`](../number.lm2#L1281):**

```lm2
number\bigint\imath\MP_NUMER_P(input_Q)
```

**Реализация в заголовке:** [imrat.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-44) · [Адаптер LMX: number.lm2:1269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1269)

Источник: [imrat.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-43) · [Адаптер LMX: number.lm2:1269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1269) · [imrat.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-44) · [Адаптер LMX: number.lm2:1269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1269) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-39) · [Адаптер LMX: number.lm2:1269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1269)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:44 (imath: MP_NUMER_P)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-44) · [Адаптер LMX: number.lm2:1269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1269)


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

**Форма вызова [`MP_SIGN`](../number.lm2#L820):**

```lm2
number\bigint\imath\MP_SIGN(input_Z)
```

**Реализация в заголовке:** [imath.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-69) · [Адаптер LMX: number.lm2:814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-814)

Источник: [imath.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-69) · [Адаптер LMX: number.lm2:814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-814) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-814)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:69 (imath: MP_SIGN)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-69) · [Адаптер LMX: number.lm2:814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-814)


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

**Форма вызова [`MP_USED`](../number.lm2#L836):**

```lm2
number\bigint\imath\MP_USED(input_Z)
```

**Реализация в заголовке:** [imath.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-68) · [Адаптер LMX: number.lm2:824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-824)

Источник: [imath.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-68) · [Адаптер LMX: number.lm2:824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-824) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-824)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:68 (imath: MP_USED)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-68) · [Адаптер LMX: number.lm2:824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-824)


<a id="method-capi_61613ec43d1f13c1"></a>
## `mp_error_string`

Возвращает pointer на короткую, удобочитаемую string с нулевым завершением, описывающую `res`. Возвращаемая string статически выделяется и не может быть освобождена вызывающей стороной.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `mp_result` | Код результата или состояния Imath для пояснения. † |

**Тип результата LMX:** `const: @char`.

```c
const char * mp_error_string ( mp_result res )
```

**Нативный результат:** `const char *`.

**Форма вызова [`mp_error_string`](../number.lm2#L1492):**

```lm2
number\bigint\imath\mp_error_string(input_res)
```

**Реализация C:** [imath.c:1630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1630)

Источник: [imath.h:414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-414) · [Адаптер LMX: number.lm2:1485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1485) · [imath.h:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-417) · [Адаптер LMX: number.lm2:1485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1485)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:417 (imath: mp_error_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-417) · [Адаптер LMX: number.lm2:1485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1485)


<a id="method-capi_31a805f6f25f2a2e"></a>
## `mp_int_abs`

Устанавливает `c` в абсолютное значение `a`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `c` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_abs ( mp_int a , mp_int c )
```

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_abs`](../number.lm2#L1046):**

```lm2
number\bigint\imath\mp_int_abs(input_a input_c)
```

**Реализация C:** [imath.c:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-476)

Источник: [imath.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-159) · [Адаптер LMX: number.lm2:1036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1036) · [imath.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-160) · [Адаптер LMX: number.lm2:1036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1036) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:1036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1036)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:160 (imath: mp_int_abs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-160) · [Адаптер LMX: number.lm2:1036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1036)


<a id="method-capi_8c73713c543b2e41"></a>
## `mp_int_add`

Устанавливает `c` в сумму `a` и `b`.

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

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_add`](../number.lm2#L911):**

```lm2
number\bigint\imath\mp_int_add(input_a input_b input_c)
```

**Реализация C:** [imath.c:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-497)

Источник: [imath.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-165) · [Адаптер LMX: number.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-898) · [imath.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-166) · [Адаптер LMX: number.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-898) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-898)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:166 (imath: mp_int_add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-166) · [Адаптер LMX: number.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-898)


<a id="method-capi_6c32e66a4cd2e18c"></a>
## `mp_int_add_value`

Устанавливает `c` в сумму `a` и `value`.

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

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_add_value`](../number.lm2#L178):**

```lm2
number\bigint\imath\mp_int_add_value(input_a input_value input_c)
```

**Реализация C:** [imath.c:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-554)

Источник: [imath.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-168) · [Адаптер LMX: number.lm2:166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-166) · [imath.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-169) · [Адаптер LMX: number.lm2:166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-166) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-166)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:169 (imath: mp_int_add_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-169) · [Адаптер LMX: number.lm2:166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-166)


<a id="method-capi_5d2ffadd6783e2b3"></a>
## `mp_int_alloc`

Выделяет в heap новый `mpz_t` с нулевым значением, возвращая NULL в случае ошибки. Единственная возможная ошибка — нехватка memory.

### Аргументы

Без аргументов.

**Тип результата LMX:** `mp_int`.

```c
mp_int mp_int_alloc ( void )
```

**Нативный результат:** `mp_int`.

**Форма вызова [`mp_int_alloc`](../number.lm2#L1572):**

```lm2
number\bigint\imath\mp_int_alloc()
```

**Реализация C:** [imath.c:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-338)

Источник: [imath.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-117) · [Адаптер LMX: number.lm2:1565](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1565) · [imath.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-119) · [Адаптер LMX: number.lm2:1565](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1565)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:119 (imath: mp_int_alloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-119) · [Адаптер LMX: number.lm2:1565](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1565)


<a id="method-capi_4d775b35e5bd191f"></a>
## `mp_int_binary_len`

Возвращает количество byte, представляющих `z` в дополнительном двоичном файле 2.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_size`.

```c
mp_size mp_int_binary_len ( mp_int z )
```

**Нативный результат:** `mp_size`.

**Форма вызова [`mp_int_binary_len`](../number.lm2#L1197):**

```lm2
number\bigint\imath\mp_int_binary_len(input_z)
```

<a id="worked-capi_4d775b35e5bd191f"></a>
**Пример на LMX · `mp_int_binary_len`**

Соберём входные данные для `mp_int_binary_len` в одном описании метода.

```lm2
ReadMpIntBinaryLen:
    number\bigint\imath\mp_int: z
    return: number\bigint\imath\mp_size
    run:
        return: number\bigint\imath\mp_int_binary_len(z)
```

При вызове `run` получим значение типа `mp_size`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [imath.c:1584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1584)

Источник: [imath.h:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-391) · [Адаптер LMX: number.lm2:1190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1190) · [imath.h:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-392) · [Адаптер LMX: number.lm2:1190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1190) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:1190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1190)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:392 (imath: mp_int_binary_len)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-392) · [Адаптер LMX: number.lm2:1190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1190)


<a id="method-capi_f6555e5f00705415"></a>
## `mp_int_clear`

Освобождает storage, используемое `z`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

```c
void mp_int_clear ( mp_int z )
```

**Нативный результат:** `void`.

**Форма вызова [`mp_int_clear`](../number.lm2#L1239):**

```lm2
number\bigint\imath\mp_int_clear(input_z)
```

**Реализация C:** [imath.c:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-419)

Источник: [imath.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-142) · [Адаптер LMX: number.lm2:1233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1233) · [imath.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-143) · [Адаптер LMX: number.lm2:1233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1233) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:1233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1233)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:143 (imath: mp_int_clear)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-143) · [Адаптер LMX: number.lm2:1233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1233)


<a id="method-capi_28ef9e3874b200d0"></a>
## `mp_int_compare`

Возвращает компаратор `a` и `b`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `b` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `int`.

```c
int mp_int_compare ( mp_int a , mp_int b )
```

**Нативный результат:** `int`.

**Форма вызова [`mp_int_compare`](../number.lm2#L884):**

```lm2
number\bigint\imath\mp_int_compare(input_a input_b)
```

**Реализация C:** [imath.c:939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-939)

Источник: [imath.h:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-232) · [Адаптер LMX: number.lm2:874](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-874) · [imath.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-233) · [Адаптер LMX: number.lm2:874](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-874) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:874](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-874)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:233 (imath: mp_int_compare)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-233) · [Адаптер LMX: number.lm2:874](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-874)


<a id="method-capi_58741ae668a8c73a"></a>
## `mp_int_compare_unsigned`

Возвращает компаратор величин `a` и `b`, независимо от их знаков. Ни `a`, ни `b` не изменяются при сравнении.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `b` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `int`.

```c
int mp_int_compare_unsigned ( mp_int a , mp_int b )
```

**Нативный результат:** `int`.

**Форма вызова [`mp_int_compare_unsigned`](../number.lm2#L894):**

```lm2
number\bigint\imath\mp_int_compare_unsigned(input_a input_b)
```

**Реализация C:** [imath.c:960](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-960)

Источник: [imath.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-235) · [Адаптер LMX: number.lm2:874](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-874) · [imath.h:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-237) · [Адаптер LMX: number.lm2:874](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-874) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:874](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-874)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:237 (imath: mp_int_compare_unsigned)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-237) · [Адаптер LMX: number.lm2:874](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-874)


<a id="method-capi_ed591dcb02fc1dd1"></a>
## `mp_int_compare_uvalue`

Возвращает компаратор `z` и unsigned значения `uv`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `uv` | `mp_usmall` | Нативное целое для сравнения с длинным целым. † |

**Тип результата LMX:** `int`.

```c
int mp_int_compare_uvalue ( mp_int z , mp_usmall uv )
```

**Нативный результат:** `int`.

**Форма вызова [`mp_int_compare_uvalue`](../number.lm2#L317):**

```lm2
number\bigint\imath\mp_int_compare_uvalue(input_z input_uv)
```

**Реализация C:** [imath.c:991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-991)

Источник: [imath.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-245) · [Адаптер LMX: number.lm2:308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-308) · [imath.h:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-246) · [Адаптер LMX: number.lm2:308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-308) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-308)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:246 (imath: mp_int_compare_uvalue)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-246) · [Адаптер LMX: number.lm2:308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-308)


<a id="method-capi_49f432690079a7f5"></a>
## `mp_int_compare_value`

Возвращает компаратор `z` и значения со знаком `v`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `v` | `mp_small` | Нативное целое для сравнения с длинным целым. † |

**Тип результата LMX:** `int`.

```c
int mp_int_compare_value ( mp_int z , mp_small v )
```

**Нативный результат:** `int`.

**Форма вызова [`mp_int_compare_value`](../number.lm2#L145):**

```lm2
number\bigint\imath\mp_int_compare_value(input_z input_v)
```

**Реализация C:** [imath.c:978](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-978)

Источник: [imath.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-242) · [Адаптер LMX: number.lm2:136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-136) · [imath.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-243) · [Адаптер LMX: number.lm2:136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-136) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-136)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:243 (imath: mp_int_compare_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-243) · [Адаптер LMX: number.lm2:136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-136)


<a id="method-capi_c005a5e48cc4df6e"></a>
## `mp_int_compare_zero`

Возвращает компаратор `z` и нуля.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `int`.

```c
int mp_int_compare_zero ( mp_int z )
```

**Нативный результат:** `int`.

**Форма вызова [`mp_int_compare_zero`](../number.lm2#L1168):**

```lm2
number\bigint\imath\mp_int_compare_zero(input_z)
```

**Реализация C:** [imath.c:966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-966)

Источник: [imath.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-239) · [Адаптер LMX: number.lm2:1161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1161) · [imath.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-240) · [Адаптер LMX: number.lm2:1161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1161) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:1161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1161)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:240 (imath: mp_int_compare_zero)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-240) · [Адаптер LMX: number.lm2:1161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1161)


<a id="method-capi_d243b2a5a275e3e0"></a>
## `mp_int_copy`

Заменяет значение `c` копией значения `a`. Новая memory не выделяется, если `a` не имеет более значащих цифр, чем выделено `c`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `c` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_copy ( mp_int a , mp_int c )
```

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_copy`](../number.lm2#L1056):**

```lm2
number\bigint\imath\mp_int_copy(input_a input_c)
```

**Реализация C:** [imath.c:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-436)

Источник: [imath.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-149) · [Адаптер LMX: number.lm2:1036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1036) · [imath.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-151) · [Адаптер LMX: number.lm2:1036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1036) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:1036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1036)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:151 (imath: mp_int_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-151) · [Адаптер LMX: number.lm2:1036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1036)


<a id="method-capi_4035b2b0b90684c3"></a>
## `mp_int_count_bits`

Возвращает количество значащих bit в `z`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_size`.

```c
mp_size mp_int_count_bits ( mp_int z )
```

**Нативный результат:** `mp_size`.

**Форма вызова [`mp_int_count_bits`](../number.lm2#L1204):**

```lm2
number\bigint\imath\mp_int_count_bits(input_z)
```

<a id="worked-capi_4035b2b0b90684c3"></a>
**Пример на LMX · `mp_int_count_bits`**

Соберём входные данные для `mp_int_count_bits` в одном описании метода.

```lm2
ReadMpIntCountBits:
    number\bigint\imath\mp_int: z
    return: number\bigint\imath\mp_size
    run:
        return: number\bigint\imath\mp_int_count_bits(z)
```

При вызове `run` получим значение типа `mp_size`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [imath.c:1524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1524)

Источник: [imath.h:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-368) · [Адаптер LMX: number.lm2:1190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1190) · [imath.h:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-369) · [Адаптер LMX: number.lm2:1190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1190) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:1190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1190)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:369 (imath: mp_int_count_bits)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-369) · [Адаптер LMX: number.lm2:1190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1190)


<a id="method-capi_c4a5d88c5d657b33"></a>
## `mp_int_default_precision`

Устанавливает количество цифр по умолчанию, выделенное для `mp_int`, созданного `mp_int_init_size()` с помощью `prec == 0`. Распределения округляются до кратных этому значению. `MP_DEFAULT_PREC` — значение по умолчанию. Требуется `ndigits > 0`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ndigits` | `mp_size` | Начальная вместимость по умолчанию во внутренних разрядах. † |

```c
void mp_int_default_precision ( mp_size ndigits )
```

**Нативный результат:** `void`.

**Форма вызова [`mp_int_default_precision`](../number.lm2#L1534):**

```lm2
number\bigint\imath\mp_int_default_precision(input_ndigits)
```

<a id="worked-capi_c4a5d88c5d657b33"></a>
**Пример на LMX · `mp_int_default_precision`**

Посчитаем вызовы `mp_int_default_precision` при обработке очередного элемента.

```lm2
if: hasItem
    number\bigint\imath\mp_int_default_precision(ndigits)
    calls += 1
```

Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

**Реализация C:** [imath.c:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-158)

Источник: [imath.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-90) · [Адаптер LMX: number.lm2:1527](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1527) · [imath.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-94) · [Адаптер LMX: number.lm2:1527](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1527)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:94 (imath: mp_int_default_precision)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-94) · [Адаптер LMX: number.lm2:1527](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1527)


<a id="method-capi_31417285b56fcab7"></a>
## `mp_int_div`

Устанавливает `q` и `r` в частное и остаток от `a / b`, так что уравнение `a == b*q + r` удовлетворяется и `0 <= |r| < |b|`. Деление по степеням 2 обнаруживается и эффективно обрабатывается.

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

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_div`](../number.lm2#L1032):**

```lm2
number\bigint\imath\mp_int_div(input_a input_b input_q input_r)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Любой из `q` или `r` может быть NULL, но не оба, и `q` и `r` не могут указывать на одно и то же значение.

</details>

**Реализация C:** [imath.c:734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-734)

Источник: [imath.h:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-189) · [Адаптер LMX: number.lm2:1015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1015) · [imath.h:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-195) · [Адаптер LMX: number.lm2:1015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1015) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:1015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1015)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:195 (imath: mp_int_div)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-195) · [Адаптер LMX: number.lm2:1015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1015)


<a id="method-capi_3f3907bcb31b2ee0"></a>
## `mp_int_div_pow2`

Устанавливает `q` и `r` в частное и остаток от `a / 2^p2`. Это особый случай деления на степени двойки, который более эффективен, чем обычное деление. Обратите внимание, что `mp_int_div()` автоматически обрабатывает этот случай. Эта function предназначена для случаев, когда у вас есть только показатель степени.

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

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_div_pow2`](../number.lm2#L247):**

```lm2
number\bigint\imath\mp_int_div_pow2(input_a input_p2 input_q input_r)
```

**Реализация C:** [imath.c:850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-850)

Источник: [imath.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-202) · [Адаптер LMX: number.lm2:230](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-230) · [imath.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-206) · [Адаптер LMX: number.lm2:230](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-230) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:230](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-230)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Возведение в степень](https://ru.wikipedia.org/wiki/%D0%92%D0%BE%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5_%D0%B2_%D1%81%D1%82%D0%B5%D0%BF%D0%B5%D0%BD%D1%8C) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:206 (imath: mp_int_div_pow2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-206) · [Адаптер LMX: number.lm2:230](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-230)


<a id="method-capi_226aaceb3fbbdfe0"></a>
## `mp_int_div_value`

Устанавливает `q` и `*r` в частное и остаток от `a / value`. Деление по степеням 2 обнаруживается и эффективно обрабатывается. Остаток закреплен за `0 <= *r < b`. Любой из `q` или `r` может быть NULL.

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

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_div_value`](../number.lm2#L287):**

```lm2
number\bigint\imath\mp_int_div_value(input_a input_value input_q input_r)
```

**Реализация C:** [imath.c:836](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-836)

Источник: [imath.h:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-197) · [Адаптер LMX: number.lm2:272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-272) · [imath.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-200) · [Адаптер LMX: number.lm2:272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-272) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-272)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:200 (imath: mp_int_div_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-200) · [Адаптер LMX: number.lm2:272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-272)


<a id="method-capi_931e35ff38e82c55"></a>
## `mp_int_divisible_value`

Сообщает, делится ли `a` на `v`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `v` | `mp_small` | Нативный целый делитель для проверки делимости. † |

**Тип результата LMX:** `native_bool`.

```c
bool mp_int_divisible_value ( mp_int a , mp_small v )
```

**Нативный результат:** `bool`.

**Форма вызова [`mp_int_divisible_value`](../number.lm2#L111):**

```lm2
number\bigint\imath\mp_int_divisible_value(input_a input_v)
```

<a id="worked-capi_931e35ff38e82c55"></a>
**Пример на LMX · `mp_int_divisible_value`**

Сохраним ответ `mp_int_divisible_value` и отметим его в счётчике истинных ответов.

```lm2
int: matches := 0
native_bool: flag := number\bigint\imath\mp_int_divisible_value(a v)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

**Реализация C:** [imath.c:1291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1291)

Источник: [imath.h:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-248) · [Адаптер LMX: number.lm2:102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-102) · [imath.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-249) · [Адаптер LMX: number.lm2:102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-102) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-102)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:249 (imath: mp_int_divisible_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-249) · [Адаптер LMX: number.lm2:102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-102)


<a id="method-capi_0cd46d6c9fb571c6"></a>
## `mp_int_egcd`

Устанавливает для `c` наибольший общий делитель `a` и `b`, а для `x` и `y` — значения, удовлетворяющие тождеству Безу `gcd(a, b) = ax + by`.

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

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_egcd`](../number.lm2#L990):**

```lm2
number\bigint\imath\mp_int_egcd(input_a input_b input_c input_x input_y)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Он возвращает `MP_UNDEF`, если GCD не определен, например, если `a` и `b` оба равны нулю.

Это снова двоичный алгоритм GCD, но на этот раз мы отслеживаем элементарные матричные операции по ходу дела, поэтому мы можем получить значения x и y, удовлетворяющие c = ax + by.

</details>

**Реализация C:** [imath.c:1175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1175)

Источник: [imath.c:1171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1171) · [imath.h:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-291) · [Адаптер LMX: number.lm2:970](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-970) · [imath.h:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-296) · [Адаптер LMX: number.lm2:970](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-970) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:970](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-970)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Наибольший общий делитель](https://ru.wikipedia.org/wiki/%D0%9D%D0%B0%D0%B8%D0%B1%D0%BE%D0%BB%D1%8C%D1%88%D0%B8%D0%B9_%D0%BE%D0%B1%D1%89%D0%B8%D0%B9_%D0%B4%D0%B5%D0%BB%D0%B8%D1%82%D0%B5%D0%BB%D1%8C) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:296 (imath: mp_int_egcd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-296) · [Адаптер LMX: number.lm2:970](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-970)


<a id="method-capi_f662a9524940e68c"></a>
## `mp_int_expt`

Устанавливает для `c` значение `a`, возведенное в степень `b`. Он возвращает `MP_RANGE`, если `b < 0`.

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

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_expt`](../number.lm2#L214):**

```lm2
number\bigint\imath\mp_int_expt(input_a input_b input_c)
```

**Реализация C:** [imath.c:865](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-865)

Источник: [imath.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-213) · [Адаптер LMX: number.lm2:202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-202) · [imath.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-215) · [Адаптер LMX: number.lm2:202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-202) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-202)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:215 (imath: mp_int_expt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-215) · [Адаптер LMX: number.lm2:202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-202)


<a id="method-capi_c1beb035c3b8a404"></a>
## `mp_int_expt_full`

Устанавливает для `c` значение `a`, возведенное в степень `b`. Он возвращает `MP_RANGE`), если `b < 0`.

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

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_expt_full`](../number.lm2#L922):**

```lm2
number\bigint\imath\mp_int_expt_full(input_a input_b input_c)
```

**Реализация C:** [imath.c:913](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-913)

Источник: [imath.h:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-221) · [Адаптер LMX: number.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-898) · [imath.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-223) · [Адаптер LMX: number.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-898) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-898)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:223 (imath: mp_int_expt_full)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-223) · [Адаптер LMX: number.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-898)


<a id="method-capi_3797a1aa9e1d36b9"></a>
## `mp_int_expt_value`

Устанавливает для `c` значение `a`, возведенное в степень `b`. Он возвращает `MP_RANGE`, если `b < 0`.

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

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_expt_value`](../number.lm2#L789):**

```lm2
number\bigint\imath\mp_int_expt_value(input_a input_b input_c)
```

**Реализация C:** [imath.c:889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-889)

Источник: [imath.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-217) · [Адаптер LMX: number.lm2:778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-778) · [imath.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-219) · [Адаптер LMX: number.lm2:778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-778) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-778)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:219 (imath: mp_int_expt_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-219) · [Адаптер LMX: number.lm2:778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-778)


<a id="method-capi_e364ac30c62b8c42"></a>
## `mp_int_exptmod`

Устанавливает для `c` значение `a`, возведенное в степень `b`, уменьшенное по модулю `m`. Он возвращает `MP_RANGE`, если `b < 0`, или `MP_UNDEF`, если `m == 0`.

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

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_exptmod`](../number.lm2#L1011):**

```lm2
number\bigint\imath\mp_int_exptmod(input_a input_b input_m input_c)
```

**Реализация C:** [imath.c:1001](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1001)

Источник: [imath.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-255) · [Адаптер LMX: number.lm2:994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-994) · [imath.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-257) · [Адаптер LMX: number.lm2:994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-994) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-994)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:257 (imath: mp_int_exptmod)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-257) · [Адаптер LMX: number.lm2:994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-994)


<a id="method-capi_b2ba632e27016e7a"></a>
## `mp_int_exptmod_bvalue`

Устанавливает для `c` значение `value`, возведенное в степень `b` по модулю `m`. Он возвращает `MP_RANGE`, если `b < 0`, или `MP_UNDEF`, если `m == 0`.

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

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_exptmod_bvalue`](../number.lm2#L773):**

```lm2
number\bigint\imath\mp_int_exptmod_bvalue(input_value input_b input_m input_c)
```

**Реализация C:** [imath.c:1039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1039)

Источник: [imath.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-263) · [Адаптер LMX: number.lm2:757](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-757) · [imath.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-265) · [Адаптер LMX: number.lm2:757](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-757) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:757](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-757)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:265 (imath: mp_int_exptmod_bvalue)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-265) · [Адаптер LMX: number.lm2:757](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-757)


<a id="method-capi_1310bc4b8815a33e"></a>
## `mp_int_exptmod_evalue`

Устанавливает для `c` значение `a`, возведенное в степень `value` по модулю `m`. Он возвращает `MP_RANGE`, если `value < 0`, или `MP_UNDEF`, если `m == 0`.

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

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_exptmod_evalue`](../number.lm2#L267):**

```lm2
number\bigint\imath\mp_int_exptmod_evalue(input_a input_value input_m input_c)
```

**Реализация C:** [imath.c:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1030)

Источник: [imath.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-259) · [Адаптер LMX: number.lm2:251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-251) · [imath.h:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-261) · [Адаптер LMX: number.lm2:251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-251) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-251)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:261 (imath: mp_int_exptmod_evalue)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-261) · [Адаптер LMX: number.lm2:251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-251)


<a id="method-capi_fea09f096e2b1d49"></a>
## `mp_int_exptmod_known`

Устанавливает `c` в значение `a`, возведенное в степень `b`, уменьшенное по модулю `m`, с учетом заранее вычисленной константы приведения `mu`, определенной для алгоритма модульного приведения Барретта.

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

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_exptmod_known`](../number.lm2#L870):**

```lm2
number\bigint\imath\mp_int_exptmod_known(input_a input_b input_m input_mu input_c)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Он возвращает `MP_RANGE`, если `b < 0`, или `MP_UNDEF`, если `m == 0`.

</details>

**Реализация C:** [imath.c:1048](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1048)

Источник: [imath.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-267) · [Адаптер LMX: number.lm2:850](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-850) · [imath.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-272) · [Адаптер LMX: number.lm2:850](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-850) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:850](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-850)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:272 (imath: mp_int_exptmod_known)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-272) · [Адаптер LMX: number.lm2:850](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-850)


<a id="method-capi_1c6d156e5ad62687"></a>
## `mp_int_free`

Освобождает storage, используемое `z`, а также сам `z`. Это следует использовать только для `z`, выделенного `mp_int_alloc()`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

```c
void mp_int_free ( mp_int z )
```

**Нативный результат:** `void`.

**Форма вызова [`mp_int_free`](../number.lm2#L1247):**

```lm2
number\bigint\imath\mp_int_free(input_z)
```

**Реализация C:** [imath.c:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-429)

Источник: [imath.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-145) · [Адаптер LMX: number.lm2:1233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1233) · [imath.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-147) · [Адаптер LMX: number.lm2:1233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1233) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:1233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1233)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:147 (imath: mp_int_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-147) · [Адаптер LMX: number.lm2:1233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1233)


<a id="method-capi_f23ac49ce2bca728"></a>
## `mp_int_gcd`

Устанавливает `c` как наибольший общий делитель `a` и `b`.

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

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_gcd`](../number.lm2#L933):**

```lm2
number\bigint\imath\mp_int_gcd(input_a input_b input_c)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Он возвращает `MP_UNDEF`, если GCD не определен, например, если `a` и `b` оба равны нулю.

Бинарный алгоритм GCD Йозефа Штейна, 1961

</details>

**Реализация C:** [imath.c:1114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1114)

Источник: [imath.c:1113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1113) · [imath.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-285) · [Адаптер LMX: number.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-898) · [imath.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-289) · [Адаптер LMX: number.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-898) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-898)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Наибольший общий делитель](https://ru.wikipedia.org/wiki/%D0%9D%D0%B0%D0%B8%D0%B1%D0%BE%D0%BB%D1%8C%D1%88%D0%B8%D0%B9_%D0%BE%D0%B1%D1%89%D0%B8%D0%B9_%D0%B4%D0%B5%D0%BB%D0%B8%D1%82%D0%B5%D0%BB%D1%8C) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:289 (imath: mp_int_gcd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-289) · [Адаптер LMX: number.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-898)


<a id="method-capi_9cd02ab70e1ad721"></a>
## `mp_int_init`

Инициализирует `z` с точностью в один разряд и устанавливает его значение в ноль. function не может завершиться ошибкой, кроме случая `z == NULL`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_init ( mp_int z )
```

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_init`](../number.lm2#L1186):**

```lm2
number\bigint\imath\mp_int_init(input_z)
```

**Реализация C:** [imath.c:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-326)

Источник: [imath.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-113) · [Адаптер LMX: number.lm2:1179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1179) · [imath.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-115) · [Адаптер LMX: number.lm2:1179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1179) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:1179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1179)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:115 (imath: mp_int_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-115) · [Адаптер LMX: number.lm2:1179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1179)


<a id="method-capi_70ec603aec211b81"></a>
## `mp_int_init_copy`

Инициализирует `z` как копию уже инициализированного значения в `old`. Новая копия не использует общее storage с оригиналом.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `old` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_init_copy ( mp_int z , mp_int old )
```

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_init_copy`](../number.lm2#L1157):**

```lm2
number\bigint\imath\mp_int_init_copy(input_z input_old)
```

**Реализация C:** [imath.c:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-368)

Источник: [imath.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-126) · [Адаптер LMX: number.lm2:1146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1146) · [imath.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-128) · [Адаптер LMX: number.lm2:1146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1146) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:1146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1146)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:128 (imath: mp_int_init_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-128) · [Адаптер LMX: number.lm2:1146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1146)


<a id="method-capi_59bd4bcdd34f3bda"></a>
## `mp_int_init_size`

Инициализирует `z`, используя не менее `prec` цифр памяти, и устанавливает его в ноль. Если `prec` равен нулю, используется точность по умолчанию. В любом случае размер округляется до ближайшего кратного размера слова.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `prec` | `mp_size` | Требуемая арифметическая точность операции. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_init_size ( mp_int z , mp_size prec )
```

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_init_size`](../number.lm2#L26):**

```lm2
number\bigint\imath\mp_int_init_size(input_z input_prec)
```

**Реализация C:** [imath.c:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-346)

Источник: [imath.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-121) · [Адаптер LMX: number.lm2:16](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16) · [imath.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-124) · [Адаптер LMX: number.lm2:16](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:16](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:124 (imath: mp_int_init_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-124) · [Адаптер LMX: number.lm2:16](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16)


<a id="method-capi_5508fc498619a890"></a>
## `mp_int_init_uvalue`

Инициализирует `z` указанным unsigned `value` с точностью по умолчанию.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `uvalue` | `mp_usmall` | Нативное целое для записи в длинное целое. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_init_uvalue ( mp_int z , mp_usmall uvalue )
```

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_init_uvalue`](../number.lm2#L330):**

```lm2
number\bigint\imath\mp_int_init_uvalue(input_z input_uvalue)
```

**Реализация C:** [imath.c:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-395)

Источник: [imath.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-133) · [Адаптер LMX: number.lm2:321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-321) · [imath.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-134) · [Адаптер LMX: number.lm2:321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-321) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-321)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:134 (imath: mp_int_init_uvalue)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-134) · [Адаптер LMX: number.lm2:321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-321)


<a id="method-capi_b56e9ea04452b660"></a>
## `mp_int_init_value`

Инициализирует `z` указанным знаком `value` с точностью по умолчанию.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `value` | `mp_small` | Нативное целое для записи в длинное целое. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_init_value ( mp_int z , mp_small value )
```

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_init_value`](../number.lm2#L124):**

```lm2
number\bigint\imath\mp_int_init_value(input_z input_value)
```

**Реализация C:** [imath.c:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-387)

Источник: [imath.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-130) · [Адаптер LMX: number.lm2:115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-115) · [imath.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-131) · [Адаптер LMX: number.lm2:115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-115) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-115)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:131 (imath: mp_int_init_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-131) · [Адаптер LMX: number.lm2:115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-115)


<a id="method-capi_bfef9b59978f030f"></a>
## `mp_int_invmod`

Устанавливает `c` в мультипликативное значение, обратное `a` по модулю `m`, если он существует. Вычисляется наименьший неотрицательный представитель class конгруэнтности.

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

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_invmod`](../number.lm2#L1115):**

```lm2
number\bigint\imath\mp_int_invmod(input_a input_m input_c)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Он возвращает `MP_UNDEF`, если инверсия не существует, или `MP_RANGE`, если `a == 0` or `m <= 0`.

</details>

**Реализация C:** [imath.c:1082](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1082)

Источник: [imath.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-278) · [Адаптер LMX: number.lm2:1101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1101) · [imath.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-283) · [Адаптер LMX: number.lm2:1101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1101) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:1101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1101)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Обратное по модулю число](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D0%BE%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E_%D1%87%D0%B8%D1%81%D0%BB%D0%BE) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:283 (imath: mp_int_invmod)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-283) · [Адаптер LMX: number.lm2:1101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1101)


<a id="method-capi_c2a6fddac5e7cdd7"></a>
## `mp_int_is_even`

Сообщает, является ли `z` четным, имея остаток 0 при делении на 2.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `native_bool`.

```c
static inline bool mp_int_is_even ( mp_int z )
```

**Нативный результат:** `bool`.

**Форма вызова [`mp_int_is_even`](../number.lm2#L1222):**

```lm2
number\bigint\imath\mp_int_is_even(input_z)
```

**Реализация в заголовке:** [imath.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-111) · [Адаптер LMX: number.lm2:1215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1215)

Источник: [imath.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-110) · [Адаптер LMX: number.lm2:1215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1215) · [imath.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-111) · [Адаптер LMX: number.lm2:1215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1215) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:1215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1215)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:111 (imath: mp_int_is_even)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-111) · [Адаптер LMX: number.lm2:1215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1215)


<a id="method-capi_dfac7ebaa3ab30bf"></a>
## `mp_int_is_odd`

Сообщает, является ли `z` нечетным, имея остаток 1 при делении на 2.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `native_bool`.

```c
static inline bool mp_int_is_odd ( mp_int z )
```

**Нативный результат:** `bool`.

**Форма вызова [`mp_int_is_odd`](../number.lm2#L1229):**

```lm2
number\bigint\imath\mp_int_is_odd(input_z)
```

<a id="worked-capi_dfac7ebaa3ab30bf"></a>
**Пример на LMX · `mp_int_is_odd`**

Сохраним ответ `mp_int_is_odd` и отметим его в счётчике истинных ответов.

```lm2
int: matches := 0
native_bool: flag := number\bigint\imath\mp_int_is_odd(z)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

**Реализация в заголовке:** [imath.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-108) · [Адаптер LMX: number.lm2:1215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1215)

Источник: [imath.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-107) · [Адаптер LMX: number.lm2:1215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1215) · [imath.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-108) · [Адаптер LMX: number.lm2:1215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1215) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:1215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1215)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:108 (imath: mp_int_is_odd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-108) · [Адаптер LMX: number.lm2:1215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1215)


<a id="method-capi_c6478bccac6c5fc4"></a>
## `mp_int_is_pow2`

Возвращает `k >= 0` так, что `z` — это `2^k`, если такой `k` существует. Если такого `k` не существует, function возвращает -1.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `int`.

```c
int mp_int_is_pow2 ( mp_int z )
```

**Нативный результат:** `int`.

**Форма вызова [`mp_int_is_pow2`](../number.lm2#L1175):**

```lm2
number\bigint\imath\mp_int_is_pow2(input_z)
```

**Реализация C:** [imath.c:1300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1300)

Источник: [imath.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-251) · [Адаптер LMX: number.lm2:1161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1161) · [imath.h:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-253) · [Адаптер LMX: number.lm2:1161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1161) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:1161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1161)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Возведение в степень](https://ru.wikipedia.org/wiki/%D0%92%D0%BE%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5_%D0%B2_%D1%81%D1%82%D0%B5%D0%BF%D0%B5%D0%BD%D1%8C) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:253 (imath: mp_int_is_pow2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-253) · [Адаптер LMX: number.lm2:1161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1161)


<a id="method-capi_24fc9dc031de6058"></a>
## `mp_int_lcm`

Устанавливает `c` как наименьшее общее кратное `a` и `b`.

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

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_lcm`](../number.lm2#L944):**

```lm2
number\bigint\imath\mp_int_lcm(input_a input_b input_c)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Он возвращает `MP_UNDEF`, если LCM не определен, например, если `a` и `b` оба равны нулю.

</details>

**Реализация C:** [imath.c:1272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1272)

Источник: [imath.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-298) · [Адаптер LMX: number.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-898) · [imath.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-302) · [Адаптер LMX: number.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-898) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-898)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Наименьшее общее кратное](https://ru.wikipedia.org/wiki/%D0%9D%D0%B0%D0%B8%D0%BC%D0%B5%D0%BD%D1%8C%D1%88%D0%B5%D0%B5_%D0%BE%D0%B1%D1%89%D0%B5%D0%B5_%D0%BA%D1%80%D0%B0%D1%82%D0%BD%D0%BE%D0%B5) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:302 (imath: mp_int_lcm)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-302) · [Адаптер LMX: number.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-898)


<a id="method-capi_f872e5d5283e216b"></a>
## `mp_int_mod`

Устанавливает `c` в остаток `a / m`. Он возвращает `MP_UNDEF`, если `m == 0`, или `MP_RANGE`, если `m < 0`. В противном случае остаток закрепляется за `0 <= c < m`.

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

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_mod`](../number.lm2#L1127):**

```lm2
number\bigint\imath\mp_int_mod(input_a input_m input_c)
```

**Реализация C:** [imath.c:819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-819)

Источник: [imath.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-208) · [Адаптер LMX: number.lm2:1101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1101) · [imath.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-211) · [Адаптер LMX: number.lm2:1101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1101) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:1101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1101)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:211 (imath: mp_int_mod)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-211) · [Адаптер LMX: number.lm2:1101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1101)


<a id="method-capi_17ed5bf29462926b"></a>
## `mp_int_mod_value`

Устанавливает `*r` в остаток `a / value`. Остаток закреплен за `0 <= r < value`.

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

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_mod_value`](../number.lm2#L303):**

```lm2
number\bigint\imath\mp_int_mod_value(input_a input_value input_r)
```

**Реализация в заголовке:** [imath.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-228) · [Адаптер LMX: number.lm2:292](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-292)

Источник: [imath.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-225) · [Адаптер LMX: number.lm2:292](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-292) · [imath.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-228) · [Адаптер LMX: number.lm2:292](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-292) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:292](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-292)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:228 (imath: mp_int_mod_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-228) · [Адаптер LMX: number.lm2:292](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-292)


<a id="method-capi_d66396d4601772dd"></a>
## `mp_int_mul`

Устанавливает `c` в продукт `a` и `b`.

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

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_mul`](../number.lm2#L955):**

```lm2
number\bigint\imath\mp_int_mul(input_a input_b input_c)
```

**Реализация C:** [imath.c:625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-625)

Источник: [imath.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-177) · [Адаптер LMX: number.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-898) · [imath.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-178) · [Адаптер LMX: number.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-898) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-898)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:178 (imath: mp_int_mul)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-178) · [Адаптер LMX: number.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-898)


<a id="method-capi_e60f0ab22992d195"></a>
## `mp_int_mul_pow2`

Устанавливает `c` в продукт `a` и `2^p2`. Требуется `p2 >= 0`.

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

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_mul_pow2`](../number.lm2#L162):**

```lm2
number\bigint\imath\mp_int_mul_pow2(input_a input_p2 input_c)
```

**Реализация C:** [imath.c:684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-684)

Источник: [imath.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-183) · [Адаптер LMX: number.lm2:150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-150) · [imath.h:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-184) · [Адаптер LMX: number.lm2:150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-150) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-150)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Возведение в степень](https://ru.wikipedia.org/wiki/%D0%92%D0%BE%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5_%D0%B2_%D1%81%D1%82%D0%B5%D0%BF%D0%B5%D0%BD%D1%8C) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:184 (imath: mp_int_mul_pow2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-184) · [Адаптер LMX: number.lm2:150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-150)


<a id="method-capi_8d09e862e98daecd"></a>
## `mp_int_mul_value`

Устанавливает `c` в продукт `a` и `value`.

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

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_mul_value`](../number.lm2#L188):**

```lm2
number\bigint\imath\mp_int_mul_value(input_a input_value input_c)
```

**Реализация C:** [imath.c:675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-675)

Источник: [imath.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-180) · [Адаптер LMX: number.lm2:166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-166) · [imath.h:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-181) · [Адаптер LMX: number.lm2:166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-166) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-166)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:181 (imath: mp_int_mul_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-181) · [Адаптер LMX: number.lm2:166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-166)


<a id="method-capi_b52ac918d1653fb7"></a>
## `mp_int_multiply_threshold`

Устанавливает количество цифр, ниже которого при умножении будет использоваться стандартный алгоритм квадратичного умножения "schoolbook", а не алгоритм Карацубы-Офмана. Требуется `ndigits >= sizeof(mp_word)`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ndigits` | `mp_size` | Порог во внутренних разрядах между школьным умножением и алгоритмом Карацубы. † |

```c
void mp_int_multiply_threshold ( mp_size ndigits )
```

**Нативный результат:** `void`.

**Форма вызова [`mp_int_multiply_threshold`](../number.lm2#L1541):**

```lm2
number\bigint\imath\mp_int_multiply_threshold(input_ndigits)
```

**Реализация C:** [imath.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-166)

Источник: [imath.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-96) · [Адаптер LMX: number.lm2:1527](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1527) · [imath.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-99) · [Адаптер LMX: number.lm2:1527](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1527)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:99 (imath: mp_int_multiply_threshold)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-99) · [Адаптер LMX: number.lm2:1527](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1527)


<a id="method-capi_ba2bc2199161c812"></a>
## `mp_int_neg`

Устанавливает `c` в аддитивную инверсию (отрицание) `a`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `c` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_neg ( mp_int a , mp_int c )
```

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_neg`](../number.lm2#L1065):**

```lm2
number\bigint\imath\mp_int_neg(input_a input_c)
```

**Реализация C:** [imath.c:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-486)

Источник: [imath.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-162) · [Адаптер LMX: number.lm2:1036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1036) · [imath.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-163) · [Адаптер LMX: number.lm2:1036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1036) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:1036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1036)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:163 (imath: mp_int_neg)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-163) · [Адаптер LMX: number.lm2:1036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1036)


<a id="method-capi_d847595ac8c9ac00"></a>
## `mp_int_read_binary`

Считывает двоичное значение, дополняющее 2, из `buf` в `z`, где `len` — длина buffer. Содержимое `buf` может быть перезаписано во время обработки, однако оно будет восстановлено при возврате function.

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

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_read_binary`](../number.lm2#L385):**

```lm2
number\bigint\imath\mp_int_read_binary(input_z input_buf input_len)
```

**Реализация C:** [imath.c:1555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1555)

Источник: [imath.h:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-386) · [Адаптер LMX: number.lm2:373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-373) · [imath.h:389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-389) · [Адаптер LMX: number.lm2:373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-373) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-373)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:389 (imath: mp_int_read_binary)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-389) · [Адаптер LMX: number.lm2:373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-373)


<a id="method-capi_d6d75c8af1de6e1a"></a>
## `mp_int_read_cstring`

Считывает string цифр ASCII в указанном `radix` из `str` с нулевым завершением, предоставленного в `z`. Для значений `radix > 10` принимаются буквы `A`..`Z`  или `a`..`z` a. Буквы интерпретируются без учета регистра.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `radix` | `mp_size` | Основание системы счисления для преобразования числа. † |
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `end` | `@@char` | Место для указателя на первый неразобранный символ после чтения числа. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_read_cstring ( mp_int z , mp_size radix , const char * str , char * * end )
```

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_read_cstring`](../number.lm2#L78):**

```lm2
number\bigint\imath\mp_int_read_cstring(input_z input_radix input_str input_end)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Ведущие пробелы игнорируются, а ведущие `+` или `-` интерпретируются как знаковый flag. Обработка останавливается, когда встречается NUL или любой другой символ, выходящий за пределы диапазона для цифры в данном основании.

Если вся string была использована, возвращается `MP_OK`; в противном случае `MP_TRUNC`. возвращается. Если `end` не равен NULL, `*end` , он указывает на первый неиспользуемый byte входной string (byte NUL, если была использована вся string). Это эмулирует поведение стандартной function C `strtol()`.

Требуется `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

</details>

**Реализация C:** [imath.c:1471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1471)

Источник: [imath.h:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-350) · [Адаптер LMX: number.lm2:63](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-63) · [imath.h:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-366) · [Адаптер LMX: number.lm2:63](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-63) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:63](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-63)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:366 (imath: mp_int_read_cstring)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-366) · [Адаптер LMX: number.lm2:63](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-63)


<a id="method-capi_84623b25606c0555"></a>
## `mp_int_read_string`

Считывает string цифр ASCII в указанном `radix` из `str` с нулевым завершением, предоставленного в `z`. Для значений `radix > 10` принимаются буквы `A`..`Z`  или `a`..`z` a. Буквы интерпретируются без учета регистра.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `radix` | `mp_size` | Основание системы счисления для преобразования числа. † |
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_read_string ( mp_int z , mp_size radix , const char * str )
```

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_read_string`](../number.lm2#L58):**

```lm2
number\bigint\imath\mp_int_read_string(input_z input_radix input_str)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Ведущие пробелы игнорируются, а ведущие `+` или `-` интерпретируются как знаковый flag. Обработка останавливается, когда встречается NUL или любой другой символ, выходящий за пределы диапазона для цифры в данном основании.

Если вся string была использована, возвращается `MP_OK`; в противном случае `MP_TRUNC`. возвращается.

Требуется `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

Считать string с нулевым завершением в z

</details>

**Реализация C:** [imath.c:1467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1467)

Источник: [imath.c:1466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1466) · [imath.h:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-335) · [Адаптер LMX: number.lm2:45](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-45) · [imath.h:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-348) · [Адаптер LMX: number.lm2:45](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-45) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:45](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:348 (imath: mp_int_read_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-348) · [Адаптер LMX: number.lm2:45](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-45)


<a id="method-capi_0ed53a411b8f7a17"></a>
## `mp_int_read_unsigned`

Считывает unsigned двоичное значение из `buf` в `z`, где `len` — длина buffer. Содержимое `buf` не изменяется во время обработки.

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

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_read_unsigned`](../number.lm2#L395):**

```lm2
number\bigint\imath\mp_int_read_unsigned(input_z input_buf input_len)
```

**Реализация C:** [imath.c:1606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1606)

Источник: [imath.h:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-405) · [Адаптер LMX: number.lm2:373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-373) · [imath.h:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-408) · [Адаптер LMX: number.lm2:373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-373) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-373)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:408 (imath: mp_int_read_unsigned)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-408) · [Адаптер LMX: number.lm2:373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-373)


<a id="method-capi_9bfc475f99818b9b"></a>
## `mp_int_redux_const`

Устанавливает `c` в константу уменьшения Барретта по модулю `m`. Требуется, чтобы `c` и `m` указывали на разные местоположения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `m` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `c` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_redux_const ( mp_int m , mp_int c )
```

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_redux_const`](../number.lm2#L1142):**

```lm2
number\bigint\imath\mp_int_redux_const(input_m input_c)
```

**Реализация C:** [imath.c:1076](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1076)

Источник: [imath.h:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-274) · [Адаптер LMX: number.lm2:1131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1131) · [imath.h:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-276) · [Адаптер LMX: number.lm2:1131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1131) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:1131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1131)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:276 (imath: mp_int_redux_const)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-276) · [Адаптер LMX: number.lm2:1131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1131)


<a id="method-capi_d4756115fe9df6f5"></a>
## `mp_int_root`

Устанавливает для `c` наибольшее integer, не меньшее `b`-го корня из `a`, используя алгоритм поиска корня Ньютона. Он возвращает `MP_UNDEF`, если `a < 0` и `b` четные.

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

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_root`](../number.lm2#L225):**

```lm2
number\bigint\imath\mp_int_root(input_a input_b input_c)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Реализация method поиска корня Ньютона, основанная на патче, предоставленном Хэлом Финкелем <half@halssoftware.com>, модифицированном М. Дж. Фромбергером.

</details>

**Реализация C:** [imath.c:1310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1310)

Источник: [imath.c:1306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1306) · [imath.h:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-304) · [Адаптер LMX: number.lm2:202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-202) · [imath.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-307) · [Адаптер LMX: number.lm2:202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-202) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-202)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:307 (imath: mp_int_root)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-307) · [Адаптер LMX: number.lm2:202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-202)


<a id="method-capi_f9108b91d68b06c1"></a>
## `mp_int_set_uvalue`

Устанавливает `z` в значение указанного unsigned `value`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `uvalue` | `mp_usmall` | Нативное целое для записи в длинное целое. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_set_uvalue ( mp_int z , mp_usmall uvalue )
```

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_set_uvalue`](../number.lm2#L338):**

```lm2
number\bigint\imath\mp_int_set_uvalue(input_z input_uvalue)
```

**Реализация C:** [imath.c:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-411)

Источник: [imath.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-139) · [Адаптер LMX: number.lm2:321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-321) · [imath.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-140) · [Адаптер LMX: number.lm2:321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-321) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-321)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:140 (imath: mp_int_set_uvalue)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-140) · [Адаптер LMX: number.lm2:321](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-321)


<a id="method-capi_2717fa8493ff6241"></a>
## `mp_int_set_value`

Устанавливает `z` в значение указанного `value` со знаком.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `value` | `mp_small` | Нативное целое для записи в длинное целое. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_set_value ( mp_int z , mp_small value )
```

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_set_value`](../number.lm2#L132):**

```lm2
number\bigint\imath\mp_int_set_value(input_z input_value)
```

**Реализация C:** [imath.c:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-403)

Источник: [imath.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-136) · [Адаптер LMX: number.lm2:115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-115) · [imath.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-137) · [Адаптер LMX: number.lm2:115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-115) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-115)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:137 (imath: mp_int_set_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-137) · [Адаптер LMX: number.lm2:115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-115)


<a id="method-capi_b82de3fe9268837b"></a>
## `mp_int_sqr`

Устанавливает `c` в квадрат `a`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `c` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_sqr ( mp_int a , mp_int c )
```

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_sqr`](../number.lm2#L1074):**

```lm2
number\bigint\imath\mp_int_sqr(input_a input_c)
```

**Реализация C:** [imath.c:697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-697)

Источник: [imath.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-186) · [Адаптер LMX: number.lm2:1036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1036) · [imath.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-187) · [Адаптер LMX: number.lm2:1036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1036) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:1036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1036)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:187 (imath: mp_int_sqr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-187) · [Адаптер LMX: number.lm2:1036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1036)


<a id="method-capi_329d8178587c8d73"></a>
## `mp_int_sqrt`

Устанавливает для `c` наибольшее integer, не меньшее квадратного корня из `a`. Это частный случай `mp_int_root()`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `c` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_result`.

```c
static inline mp_result mp_int_sqrt ( mp_int a , mp_int c )
```

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_sqrt`](../number.lm2#L1084):**

```lm2
number\bigint\imath\mp_int_sqrt(input_a input_c)
```

<a id="worked-capi_329d8178587c8d73"></a>
**Пример на LMX · `mp_int_sqrt`**

Соберём входные данные для `mp_int_sqrt` в одном описании метода.

```lm2
ReadMpIntSqrt:
    number\bigint\imath\mp_int: a
    number\bigint\imath\mp_int: c
    return: number\bigint\imath\mp_result
    run:
        return: number\bigint\imath\mp_int_sqrt(a c)
```

При вызове `run` получим значение типа `mp_result`. Его можно передать следующему методу с таким же типом входа.

**Реализация в заголовке:** [imath.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-312) · [Адаптер LMX: number.lm2:1036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1036)

Источник: [imath.h:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-309) · [Адаптер LMX: number.lm2:1036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1036) · [imath.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-312) · [Адаптер LMX: number.lm2:1036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1036) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:1036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1036)

**По теме:** [DevDocs: sqrt (связанная операция C)](https://devdocs.io/c/numeric/math/sqrt) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:312 (imath: mp_int_sqrt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-312) · [Адаптер LMX: number.lm2:1036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1036)


<a id="method-capi_b80bee1c7d2efbfd"></a>
## `mp_int_string_len`

Сообщает минимальное количество символов, необходимое для представления `z` как string с нулевым завершением в заданном `radix`. Требуется `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `radix` | `mp_size` | Основание системы счисления для преобразования числа. † |

**Тип результата LMX:** `mp_size`.

```c
mp_size mp_int_string_len ( mp_int z , mp_size radix )
```

**Нативный результат:** `mp_size`.

**Форма вызова [`mp_int_string_len`](../number.lm2#L40):**

```lm2
number\bigint\imath\mp_int_string_len(input_z input_radix)
```

**Реализация C:** [imath.c:1454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1454)

Источник: [imath.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-330) · [Адаптер LMX: number.lm2:30](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-30) · [imath.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-333) · [Адаптер LMX: number.lm2:30](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-30) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:30](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-30)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:333 (imath: mp_int_string_len)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-333) · [Адаптер LMX: number.lm2:30](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-30)


<a id="method-capi_e6f519e77770ae96"></a>
## `mp_int_sub`

Устанавливает `c` на разницу `a` минус `b`.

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

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_sub`](../number.lm2#L966):**

```lm2
number\bigint\imath\mp_int_sub(input_a input_b input_c)
```

**Реализация C:** [imath.c:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-563)

Источник: [imath.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-171) · [Адаптер LMX: number.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-898) · [imath.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-172) · [Адаптер LMX: number.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-898) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-898)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:172 (imath: mp_int_sub)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-172) · [Адаптер LMX: number.lm2:898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-898)


<a id="method-capi_d3be7e16a782a2e5"></a>
## `mp_int_sub_value`

Устанавливает `c` на разницу `a` минус `value`.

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

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_sub_value`](../number.lm2#L198):**

```lm2
number\bigint\imath\mp_int_sub_value(input_a input_value input_c)
```

**Реализация C:** [imath.c:616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-616)

Источник: [imath.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-174) · [Адаптер LMX: number.lm2:166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-166) · [imath.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-175) · [Адаптер LMX: number.lm2:166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-166) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-166)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:175 (imath: mp_int_sub_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-175) · [Адаптер LMX: number.lm2:166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-166)


<a id="method-capi_eb88df08dc4c6244"></a>
## `mp_int_swap`

Меняет местами значения и storage между `a` и `c`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `c` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

```c
void mp_int_swap ( mp_int a , mp_int c )
```

**Нативный результат:** `void`.

**Форма вызова [`mp_int_swap`](../number.lm2#L1097):**

```lm2
number\bigint\imath\mp_int_swap(input_a input_c)
```

**Реализация C:** [imath.c:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-456)

Источник: [imath.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-153) · [Адаптер LMX: number.lm2:1088](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1088) · [imath.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-154) · [Адаптер LMX: number.lm2:1088](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1088) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:1088](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1088)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:154 (imath: mp_int_swap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-154) · [Адаптер LMX: number.lm2:1088](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1088)


<a id="method-capi_286a280fb38ca646"></a>
## `mp_int_to_binary`

Преобразует `z` в дополнительный двоичный файл 2, записывая не более byte `limit` в заданный `buf`. Возвращает `MP_TRUNC`, если предел buffer слишком мал, чтобы вместить все значение. Если это произойдет, содержимое buf будет фактически мусором, поскольку function использует buffer как scratch space.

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

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_to_binary`](../number.lm2#L412):**

```lm2
number\bigint\imath\mp_int_to_binary(input_z input_buf input_limit)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Двоичное представление `z` находится в базе 256, где цифры упорядочены от наиболее значимого к наименее значимому (сетевой порядок byte).  Старший bit первого byte устанавливается для отрицательных значений и очищается для неотрицательных значений.

В результате неотрицательные значения будут дополнены начальным нулевым byte, если установлен старший byte базовой величины 256.  Этот дополнительный byte учитывается function `mp_int_binary_len()`.

</details>

**Реализация C:** [imath.c:1542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1542)

Источник: [imath.h:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-371) · [Адаптер LMX: number.lm2:399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-399) · [imath.h:384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-384) · [Адаптер LMX: number.lm2:399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-399) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-399)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:384 (imath: mp_int_to_binary)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-384) · [Адаптер LMX: number.lm2:399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-399)


<a id="method-capi_473f2adc8e8f2f24"></a>
## `mp_int_to_int`

Возвращает `MP_OK`, если `z` можно представить как `mp_small`, иначе `MP_RANGE`. Если `out` не равен NULL, `*out` , то для `MP_OK` устанавливается значение `z`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `out` | `@mp_small` | Место для преобразованного нативного целого. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_to_int ( mp_int z , mp_small * out )
```

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_to_int`](../number.lm2#L353):**

```lm2
number\bigint\imath\mp_int_to_int(input_z input_out)
```

**Реализация C:** [imath.c:1357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1357)

Источник: [imath.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-314) · [Адаптер LMX: number.lm2:343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-343) · [imath.h:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-316) · [Адаптер LMX: number.lm2:343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-343) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-343)

**По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:316 (imath: mp_int_to_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-316) · [Адаптер LMX: number.lm2:343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-343)


<a id="method-capi_68fcae8ec425509c"></a>
## `mp_int_to_string`

Преобразует `z` в string символов с нулевым завершением в указанном `radix`, записывая не более символов `limit` в `str`, включая завершающее значение NUL. Ведущий `-` используется для обозначения отрицательного значения.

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

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_to_string`](../number.lm2#L97):**

```lm2
number\bigint\imath\mp_int_to_string(input_z input_radix input_str input_limit)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает `MP_TRUNC`, если `limit` слишком мал для записи всего `z`.
Требуется `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

</details>

**Реализация C:** [imath.c:1405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1405)

Источник: [imath.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-322) · [Адаптер LMX: number.lm2:83](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-83) · [imath.h:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-328) · [Адаптер LMX: number.lm2:83](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-83) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:83](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-83)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:328 (imath: mp_int_to_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-328) · [Адаптер LMX: number.lm2:83](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-83)


<a id="method-capi_369b5a6d6e82f4f4"></a>
## `mp_int_to_uint`

Возвращает `MP_OK`, если `z` можно представить как `mp_usmall` или `MP_RANGE`. Если `out` не равен NULL, `*out` , то для `MP_OK` устанавливается значение `z`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |
| `out` | `@mp_usmall` | Место для преобразованного нативного целого. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_int_to_uint ( mp_int z , mp_usmall * out )
```

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_to_uint`](../number.lm2#L368):**

```lm2
number\bigint\imath\mp_int_to_uint(input_z input_out)
```

**Реализация C:** [imath.c:1381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1381)

Источник: [imath.h:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-318) · [Адаптер LMX: number.lm2:358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-358) · [imath.h:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-320) · [Адаптер LMX: number.lm2:358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-358) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-358)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:320 (imath: mp_int_to_uint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-320) · [Адаптер LMX: number.lm2:358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-358)


<a id="method-capi_46528c690621ca17"></a>
## `mp_int_to_unsigned`

Преобразует величину `z` в unsigned двоичный формат, записывая не более byte `limit` в заданный `buf`. Знак `z` игнорируется, но `z` не изменяется. Возвращает `MP_TRUNC`, если предел buffer слишком мал, чтобы вместить все значение. Если это произойдет, содержимое `buf` будет фактически мусором, поскольку function использует buffer в качестве scratch space во время преобразования.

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

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_int_to_unsigned`](../number.lm2#L424):**

```lm2
number\bigint\imath\mp_int_to_unsigned(input_z input_buf input_limit)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Двоичное представление `z` находится в базе 256, где цифры упорядочены от наиболее значимого к наименее значимому (сетевой порядок byte).

</details>

**Реализация C:** [imath.c:1598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1598)

Источник: [imath.h:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-394) · [Адаптер LMX: number.lm2:399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-399) · [imath.h:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-403) · [Адаптер LMX: number.lm2:399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-399) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-399)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:403 (imath: mp_int_to_unsigned)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-403) · [Адаптер LMX: number.lm2:399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-399)


<a id="method-capi_c824387efddb610e"></a>
## `mp_int_unsigned_len`

Возвращает количество byte, необходимое для представления `z` как unsigned двоичного значения в базе 256.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_size`.

```c
mp_size mp_int_unsigned_len ( mp_int z )
```

**Нативный результат:** `mp_size`.

**Форма вызова [`mp_int_unsigned_len`](../number.lm2#L1211):**

```lm2
number\bigint\imath\mp_int_unsigned_len(input_z)
```

**Реализация C:** [imath.c:1624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-1624)

Источник: [imath.h:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-410) · [Адаптер LMX: number.lm2:1190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1190) · [imath.h:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-412) · [Адаптер LMX: number.lm2:1190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1190) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:1190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1190)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:412 (imath: mp_int_unsigned_len)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-412) · [Адаптер LMX: number.lm2:1190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1190)


<a id="method-capi_b795f89fa70a50ac"></a>
## `mp_int_zero`

Устанавливает `z` в ноль. Выделенное storage `z` не изменяется.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

```c
void mp_int_zero ( mp_int z )
```

**Нативный результат:** `void`.

**Форма вызова [`mp_int_zero`](../number.lm2#L1254):**

```lm2
number\bigint\imath\mp_int_zero(input_z)
```

**Реализация C:** [imath.c:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=ru#line-468)

Источник: [imath.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-156) · [Адаптер LMX: number.lm2:1233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1233) · [imath.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-157) · [Адаптер LMX: number.lm2:1233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1233) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:1233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1233)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imath.h:157 (imath: mp_int_zero)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-157) · [Адаптер LMX: number.lm2:1233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1233)


<a id="method-capi_f07f86521bc86108"></a>
## `mp_rat_abs`

Устанавливает `c` в абсолютное значение `a`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `c` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_rat_abs ( mp_rat a , mp_rat c )
```

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_abs`](../number.lm2#L1351):**

```lm2
number\bigint\imath\mp_rat_abs(input_a input_c)
```

**Реализация C:** [imrat.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-197)

Источник: [imrat.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-128) · [Адаптер LMX: number.lm2:1343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1343) · [imrat.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-129) · [Адаптер LMX: number.lm2:1343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1343) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-39) · [Адаптер LMX: number.lm2:1343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1343)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:129 (imath: mp_rat_abs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-129) · [Адаптер LMX: number.lm2:1343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1343)


<a id="method-capi_c4eb05351ba24690"></a>
## `mp_rat_add`

Устанавливает `c` в сумму `a` и `b`.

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

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_add`](../number.lm2#L1315):**

```lm2
number\bigint\imath\mp_rat_add(input_a input_b input_c)
```

**Реализация C:** [imrat.c:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-239)

Источник: [imrat.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-138) · [Адаптер LMX: number.lm2:1305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1305) · [imrat.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-139) · [Адаптер LMX: number.lm2:1305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1305) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-39) · [Адаптер LMX: number.lm2:1305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1305)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:139 (imath: mp_rat_add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-139) · [Адаптер LMX: number.lm2:1305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1305)

<a id="scenario-more_science_exact_fraction_sum"></a>
**Сумма точных дробей**

Сложим рациональные числа 1/6 и 1/3. Imath хранит числитель и знаменатель как целые числа произвольной точности и сокращает дробь.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/extensions/numeric_extra_imath.lm2"

ExactFractionSum:
    return: int
    run:
        number\bigint\imath\mp_rat: a := number\bigint\mp_rat_alloc()
        number\bigint\imath\mp_rat: b := number\bigint\mp_rat_alloc()
        number\bigint\imath\mp_rat: sum := number\bigint\mp_rat_alloc()
        Standard\assert(a != 0 && b != 0 && sum != 0)
        [32]char: text
        Standard\assert(number\bigint\mp_rat_set_value(a 1 6) = ImathNative\okay())
        Standard\assert(number\bigint\mp_rat_set_value(b 1 3) = ImathNative\okay())
        Standard\assert(number\bigint\mp_rat_add(a b sum) = ImathNative\okay())
        Standard\assert(number\bigint\mp_rat_to_string(sum 10 @text[0] 32) = ImathNative\okay())
        Standard\assert(Standard\strcmp(@text[0] "1/2") = 0)
        number\bigint\mp_rat_free(sum)
        number\bigint\mp_rat_free(b)
        number\bigint\mp_rat_free(a)
        Standard\puts("1/6 + 1/3 = 1/2")
        return: 0
```

Строковое представление результата равно 1/2. Все три рациональных числа освобождаются после проверки.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_exact_fraction_sum.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_exact_fraction_sum.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_b23fb5c0f7f1da01"></a>
## `mp_rat_add_int`

Устанавливает `c` в сумму `a` и integer `b`.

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

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_add_int`](../number.lm2#L480):**

```lm2
number\bigint\imath\mp_rat_add_int(input_a input_b input_c)
```

**Реализация C:** [imrat.c:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-291)

Источник: [imrat.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-151) · [Адаптер LMX: number.lm2:469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-469) · [imrat.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-152) · [Адаптер LMX: number.lm2:469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-469) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-39) · [Адаптер LMX: number.lm2:469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-469) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-469)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:152 (imath: mp_rat_add_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-152) · [Адаптер LMX: number.lm2:469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-469)


<a id="method-capi_6f86228b28f84d07"></a>
## `mp_rat_alloc`

Выделяет в heap новый `mpq_t` с нулевым значением, возвращая NULL в случае ошибки. Единственная возможная ошибка — нехватка memory.

### Аргументы

Без аргументов.

**Тип результата LMX:** `mp_rat`.

```c
mp_rat mp_rat_alloc ( void )
```

**Нативный результат:** `mp_rat`.

**Форма вызова [`mp_rat_alloc`](../number.lm2#L1582):**

```lm2
number\bigint\imath\mp_rat_alloc()
```

**Реализация C:** [imrat.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-61)

Источник: [imrat.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-61) · [Адаптер LMX: number.lm2:1575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1575) · [imrat.h:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-63) · [Адаптер LMX: number.lm2:1575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1575)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:63 (imath: mp_rat_alloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-63) · [Адаптер LMX: number.lm2:1575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1575)


<a id="method-capi_30bff19178cfebf1"></a>
## `mp_rat_clear`

Освобождает storage, используемое `r`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |

```c
void mp_rat_clear ( mp_rat r )
```

**Нативный результат:** `void`.

**Форма вызова [`mp_rat_clear`](../number.lm2#L1457):**

```lm2
number\bigint\imath\mp_rat_clear(input_r)
```

**Реализация C:** [imrat.c:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-154)

Источник: [imrat.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-98) · [Адаптер LMX: number.lm2:1452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1452) · [imrat.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-99) · [Адаптер LMX: number.lm2:1452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1452) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-39) · [Адаптер LMX: number.lm2:1452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1452)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:99 (imath: mp_rat_clear)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-99) · [Адаптер LMX: number.lm2:1452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1452)


<a id="method-capi_6f1c6f444a15142b"></a>
## `mp_rat_compare`

Возвращает компаратор `a` и `b`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `b` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |

**Тип результата LMX:** `int`.

```c
int mp_rat_compare ( mp_rat a , mp_rat b )
```

**Нативный результат:** `int`.

**Форма вызова [`mp_rat_compare`](../number.lm2#L1293):**

```lm2
number\bigint\imath\mp_rat_compare(input_a input_b)
```

**Реализация C:** [imrat.c:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-400)

Источник: [imrat.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-177) · [Адаптер LMX: number.lm2:1285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1285) · [imrat.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-178) · [Адаптер LMX: number.lm2:1285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1285) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-39) · [Адаптер LMX: number.lm2:1285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1285)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:178 (imath: mp_rat_compare)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-178) · [Адаптер LMX: number.lm2:1285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1285)


<a id="method-capi_24fed9fa4d24941e"></a>
## `mp_rat_compare_unsigned`

Возвращает компаратор величин `a` и `b`, независимо от их знаков. Ни `a`, ни `b` не изменяются при сравнении.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `b` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |

**Тип результата LMX:** `int`.

```c
int mp_rat_compare_unsigned ( mp_rat a , mp_rat b )
```

**Нативный результат:** `int`.

**Форма вызова [`mp_rat_compare_unsigned`](../number.lm2#L1301):**

```lm2
number\bigint\imath\mp_rat_compare_unsigned(input_a input_b)
```

**Реализация C:** [imrat.c:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-422)

Источник: [imrat.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-180) · [Адаптер LMX: number.lm2:1285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1285) · [imrat.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-182) · [Адаптер LMX: number.lm2:1285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1285) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-39) · [Адаптер LMX: number.lm2:1285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1285)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:182 (imath: mp_rat_compare_unsigned)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-182) · [Адаптер LMX: number.lm2:1285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1285)


<a id="method-capi_a1086fd046ebdd7c"></a>
## `mp_rat_compare_value`

Возвращает компаратор `r` и signed отношения `n / d`. Он возвращает `MP_UNDEF`, если `d` равен нулю.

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

**Нативный результат:** `int`.

**Форма вызова [`mp_rat_compare_value`](../number.lm2#L720):**

```lm2
number\bigint\imath\mp_rat_compare_value(input_r input_n input_d)
```

**Реализация C:** [imrat.c:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-454)

Источник: [imrat.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-187) · [Адаптер LMX: number.lm2:710](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-710) · [imrat.h:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-189) · [Адаптер LMX: number.lm2:710](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-710) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-39) · [Адаптер LMX: number.lm2:710](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-710)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:189 (imath: mp_rat_compare_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-189) · [Адаптер LMX: number.lm2:710](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-710)


<a id="method-capi_2cd1b46b20b44186"></a>
## `mp_rat_compare_zero`

Возвращает компаратор `r` и нуля.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |

**Тип результата LMX:** `int`.

```c
int mp_rat_compare_zero ( mp_rat r )
```

**Нативный результат:** `int`.

**Форма вызова [`mp_rat_compare_zero`](../number.lm2#L1396):**

```lm2
number\bigint\imath\mp_rat_compare_zero(input_r)
```

**Реализация C:** [imrat.c:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-452)

Источник: [imrat.h:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-184) · [Адаптер LMX: number.lm2:1390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1390) · [imrat.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-185) · [Адаптер LMX: number.lm2:1390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1390) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-39) · [Адаптер LMX: number.lm2:1390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1390)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:185 (imath: mp_rat_compare_zero)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-185) · [Адаптер LMX: number.lm2:1390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1390)


<a id="method-capi_7a4fc3b0b31d2e1c"></a>
## `mp_rat_copy`

Устанавливает `c` в копию значения `a`. Новая memory не выделяется, если только терм `a` не имеет более значащих цифр, чем выделенный соответствующий терм `c`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `c` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_rat_copy ( mp_rat a , mp_rat c )
```

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_copy`](../number.lm2#L1359):**

```lm2
number\bigint\imath\mp_rat_copy(input_a input_c)
```

**Реализация C:** [imrat.c:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-181)

Источник: [imrat.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-120) · [Адаптер LMX: number.lm2:1343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1343) · [imrat.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-123) · [Адаптер LMX: number.lm2:1343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1343) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-39) · [Адаптер LMX: number.lm2:1343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1343)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:123 (imath: mp_rat_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-123) · [Адаптер LMX: number.lm2:1343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1343)


<a id="method-capi_936f8596980e70a6"></a>
## `mp_rat_decimal_len`

Сообщает длину в byte buffer, необходимого для преобразования `r` с помощью function `mp_rat_to_decimal()` с указанными `radix` и `prec`. Оценка размера buffer может немного превышать фактическую требуемую емкость.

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

**Нативный результат:** `mp_size`.

**Форма вызова [`mp_rat_decimal_len`](../number.lm2#L633):**

```lm2
number\bigint\imath\mp_rat_decimal_len(input_r input_radix input_prec)
```

**Реализация C:** [imrat.c:642](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-642)

Источник: [imrat.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-240) · [Адаптер LMX: number.lm2:622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-622) · [imrat.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-243) · [Адаптер LMX: number.lm2:622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-622) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-39) · [Адаптер LMX: number.lm2:622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-622)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:243 (imath: mp_rat_decimal_len)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-243) · [Адаптер LMX: number.lm2:622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-622)


<a id="method-capi_895d13f9d2c85fec"></a>
## `mp_rat_decompose`

Устанавливает `ipart` в целую часть `r`, а `fpart` в разность `r - ipart`. Если `r < 0`, то знаки `ipart` и `fpart` также будут отрицательными, если только они не равны нулю.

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

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_decompose`](../number.lm2#L523):**

```lm2
number\bigint\imath\mp_rat_decompose(input_r input_ipart input_fpart)
```

<details>
<summary>Подробности из документации библиотеки</summary>

По крайней мере один из `ipart` и `fpart` не должен быть NULL.
Если `ipart` равен NULL, целая часть отбрасывается.
Если `fpart` равен NULL, дробная часть отбрасывается.

</details>

**Реализация C:** [imrat.c:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-359)

Источник: [imrat.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-168) · [Адаптер LMX: number.lm2:511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-511) · [imrat.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-175) · [Адаптер LMX: number.lm2:511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-511) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-39) · [Адаптер LMX: number.lm2:511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-511) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-511)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:175 (imath: mp_rat_decompose)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-175) · [Адаптер LMX: number.lm2:511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-511)


<a id="method-capi_b8554b551bafdefc"></a>
## `mp_rat_denom`

Устанавливает `z` в копию знаменателя `r`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_rat_denom ( mp_rat r , mp_int z )
```

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_denom`](../number.lm2#L438):**

```lm2
number\bigint\imath\mp_rat_denom(input_r input_z)
```

**Реализация C:** [imrat.c:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-173)

Источник: [imrat.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-111) · [Адаптер LMX: number.lm2:429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-429) · [imrat.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-112) · [Адаптер LMX: number.lm2:429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-429) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-39) · [Адаптер LMX: number.lm2:429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-429) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-429)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:112 (imath: mp_rat_denom)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-112) · [Адаптер LMX: number.lm2:429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-429)


<a id="method-capi_da4c46ca09d72adc"></a>
## `mp_rat_denom_ref`

Возвращает pointer на знаменатель `r`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |

**Тип результата LMX:** `mp_int`.

```c
mp_int mp_rat_denom_ref ( mp_rat r )
```

**Нативный результат:** `mp_int`.

**Форма вызова [`mp_rat_denom_ref`](../number.lm2#L1406):**

```lm2
number\bigint\imath\mp_rat_denom_ref(input_r)
```

**Реализация C:** [imrat.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-177)

Источник: [imrat.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-114) · [Адаптер LMX: number.lm2:1400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1400) · [imrat.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-115) · [Адаптер LMX: number.lm2:1400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1400) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-39) · [Адаптер LMX: number.lm2:1400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1400)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:115 (imath: mp_rat_denom_ref)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-115) · [Адаптер LMX: number.lm2:1400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1400)


<a id="method-capi_2b90c0fcb939a8b5"></a>
## `mp_rat_div`

Устанавливает для `c` соотношение `a / b`, если это соотношение определено. Он возвращает `MP_UNDEF`, если `b` равен нулю.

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

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_div`](../number.lm2#L1323):**

```lm2
number\bigint\imath\mp_rat_div(input_a input_b input_c)
```

**Реализация C:** [imrat.c:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-263)

Источник: [imrat.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-147) · [Адаптер LMX: number.lm2:1305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1305) · [imrat.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-149) · [Адаптер LMX: number.lm2:1305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1305) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-39) · [Адаптер LMX: number.lm2:1305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1305)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:149 (imath: mp_rat_div)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-149) · [Адаптер LMX: number.lm2:1305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1305)


<a id="method-capi_7756f6525637e8ac"></a>
## `mp_rat_div_int`

Устанавливает для `c` соотношение `a / b`, если это соотношение определено. Он возвращает `MP_UNDEF`, если `b` равен нулю.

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

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_div_int`](../number.lm2#L489):**

```lm2
number\bigint\imath\mp_rat_div_int(input_a input_b input_c)
```

**Реализация C:** [imrat.c:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-324)

Источник: [imrat.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-160) · [Адаптер LMX: number.lm2:469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-469) · [imrat.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-162) · [Адаптер LMX: number.lm2:469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-469) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-39) · [Адаптер LMX: number.lm2:469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-469) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-469)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:162 (imath: mp_rat_div_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-162) · [Адаптер LMX: number.lm2:469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-469)


<a id="method-capi_6f728d6bf0d2ed23"></a>
## `mp_rat_expt`

Устанавливает для `c` значение `a`, возведенное в степень `b`. Он возвращает `MP_RANGE`, если `b < 0`.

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

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_expt`](../number.lm2#L690):**

```lm2
number\bigint\imath\mp_rat_expt(input_a input_b input_c)
```

**Реализация C:** [imrat.c:340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-340)

Источник: [imrat.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-164) · [Адаптер LMX: number.lm2:680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-680) · [imrat.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-166) · [Адаптер LMX: number.lm2:680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-680) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-39) · [Адаптер LMX: number.lm2:680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-680)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:166 (imath: mp_rat_expt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-166) · [Адаптер LMX: number.lm2:680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-680)


<a id="method-capi_3b6f7a46509d55ae"></a>
## `mp_rat_free`

Освобождает storage, используемое `r`, а также сам `r`. Это следует использовать только для `r`, выделенного `mp_rat_alloc()`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |

```c
void mp_rat_free ( mp_rat r )
```

**Нативный результат:** `void`.

**Форма вызова [`mp_rat_free`](../number.lm2#L1464):**

```lm2
number\bigint\imath\mp_rat_free(input_r)
```

**Реализация C:** [imrat.c:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-159)

Источник: [imrat.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-101) · [Адаптер LMX: number.lm2:1452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1452) · [imrat.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-103) · [Адаптер LMX: number.lm2:1452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1452) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-39) · [Адаптер LMX: number.lm2:1452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1452)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:103 (imath: mp_rat_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-103) · [Адаптер LMX: number.lm2:1452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1452)


<a id="method-capi_207f48dc405c5b5b"></a>
## `mp_rat_init`

Инициализирует `r` с точностью до цифры 1 и устанавливает ее в ноль. Эта function не может завершиться ошибкой, если `r` не равен NULL.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_rat_init ( mp_rat r )
```

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_init`](../number.lm2#L1422):**

```lm2
number\bigint\imath\mp_rat_init(input_r)
```

**Реализация C:** [imrat.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-49)

Источник: [imrat.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-57) · [Адаптер LMX: number.lm2:1416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1416) · [imrat.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-59) · [Адаптер LMX: number.lm2:1416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1416) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-39) · [Адаптер LMX: number.lm2:1416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1416)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:59 (imath: mp_rat_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-59) · [Адаптер LMX: number.lm2:1416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1416)


<a id="method-capi_b8a62edcae53a666"></a>
## `mp_rat_init_copy`

Инициализирует `r` как копию уже инициализированного значения в `old`. Новая копия не использует общее storage с оригиналом.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `old` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_rat_init_copy ( mp_rat r , mp_rat old )
```

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_init_copy`](../number.lm2#L1386):**

```lm2
number\bigint\imath\mp_rat_init_copy(input_r input_old)
```

**Реализация C:** [imrat.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-90)

Источник: [imrat.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-78) · [Адаптер LMX: number.lm2:1377](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1377) · [imrat.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-80) · [Адаптер LMX: number.lm2:1377](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1377) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-39) · [Адаптер LMX: number.lm2:1377](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1377)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:80 (imath: mp_rat_init_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-80) · [Адаптер LMX: number.lm2:1377](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1377)


<a id="method-capi_99022c396b0b89b3"></a>
## `mp_rat_init_size`

Инициализирует `r`, используя не менее `n_prec` цифр для хранения числителя и `d_prec` цифр для хранения знаменателя, а также нулевое значение.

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

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_init_size`](../number.lm2#L618):**

```lm2
number\bigint\imath\mp_rat_init_size(input_r input_n_prec input_d_prec)
```

<a id="worked-capi_99022c396b0b89b3"></a>
**Пример на LMX · `mp_rat_init_size`**

Соберём входные данные для `mp_rat_init_size` в одном описании метода.

```lm2
ReadMpRatInitSize:
    number\bigint\imath\mp_rat: r
    number\bigint\imath\mp_size: n_prec
    number\bigint\imath\mp_size: d_prec
    return: number\bigint\imath\mp_result
    run:
        return: number\bigint\imath\mp_rat_init_size(r n_prec d_prec)
```

При вызове `run` получим значение типа `mp_result`. Его можно передать следующему методу с таким же типом входа.

<details>
<summary>Подробности из документации библиотеки</summary>

Если любая точность равна нулю, используется точность по умолчанию, округленная до ближайшего размера слова.

</details>

**Реализация C:** [imrat.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-76)

Источник: [imrat.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-71) · [Адаптер LMX: number.lm2:607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-607) · [imrat.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-76) · [Адаптер LMX: number.lm2:607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-607) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-39) · [Адаптер LMX: number.lm2:607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-607)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:76 (imath: mp_rat_init_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-76) · [Адаптер LMX: number.lm2:607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-607)


<a id="method-capi_18774102c75c9d7c"></a>
## `mp_rat_is_integer`

Сообщает, является ли `r` integer с каноническим знаменателем 1.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |

**Тип результата LMX:** `native_bool`.

```c
bool mp_rat_is_integer ( mp_rat r )
```

**Нативный результат:** `bool`.

**Форма вызова [`mp_rat_is_integer`](../number.lm2#L1448):**

```lm2
number\bigint\imath\mp_rat_is_integer(input_r)
```

**Реализация C:** [imrat.c:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-473)

Источник: [imrat.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-191) · [Адаптер LMX: number.lm2:1442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1442) · [imrat.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-192) · [Адаптер LMX: number.lm2:1442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1442) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-39) · [Адаптер LMX: number.lm2:1442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1442)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:192 (imath: mp_rat_is_integer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-192) · [Адаптер LMX: number.lm2:1442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1442)


<a id="method-capi_a803704972e074a1"></a>
## `mp_rat_mul`

Устанавливает `c` в продукт `a` и `b`.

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

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_mul`](../number.lm2#L1331):**

```lm2
number\bigint\imath\mp_rat_mul(input_a input_b input_c)
```

**Реализация C:** [imrat.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-247)

Источник: [imrat.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-144) · [Адаптер LMX: number.lm2:1305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1305) · [imrat.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-145) · [Адаптер LMX: number.lm2:1305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1305) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-39) · [Адаптер LMX: number.lm2:1305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1305)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:145 (imath: mp_rat_mul)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-145) · [Адаптер LMX: number.lm2:1305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1305)


<a id="method-capi_9105874e25186fd0"></a>
## `mp_rat_mul_int`

Устанавливает `c` в произведение `a` и integer `b`.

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

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_mul_int`](../number.lm2#L498):**

```lm2
number\bigint\imath\mp_rat_mul_int(input_a input_b input_c)
```

**Реализация C:** [imrat.c:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-311)

Источник: [imrat.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-157) · [Адаптер LMX: number.lm2:469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-469) · [imrat.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-158) · [Адаптер LMX: number.lm2:469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-469) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-39) · [Адаптер LMX: number.lm2:469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-469) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-469)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:158 (imath: mp_rat_mul_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-158) · [Адаптер LMX: number.lm2:469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-469)


<a id="method-capi_00a85e93572b2406"></a>
## `mp_rat_neg`

Устанавливает `c` в абсолютное значение `a`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `c` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_rat_neg ( mp_rat a , mp_rat c )
```

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_neg`](../number.lm2#L1366):**

```lm2
number\bigint\imath\mp_rat_neg(input_a input_c)
```

**Реализация C:** [imrat.c:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-208)

Источник: [imrat.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-131) · [Адаптер LMX: number.lm2:1343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1343) · [imrat.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-132) · [Адаптер LMX: number.lm2:1343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1343) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-39) · [Адаптер LMX: number.lm2:1343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1343)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:132 (imath: mp_rat_neg)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-132) · [Адаптер LMX: number.lm2:1343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1343)


<a id="method-capi_e08e388871cc6a1d"></a>
## `mp_rat_numer`

Устанавливает `z` в копию числителя `r`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `z` | `mp_int` | Знаковое целое число произвольной точности: хранимые разряды, их занятая и выделенная длина и знак. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_rat_numer ( mp_rat r , mp_int z )
```

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_numer`](../number.lm2#L446):**

```lm2
number\bigint\imath\mp_rat_numer(input_r input_z)
```

**Реализация C:** [imrat.c:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-167)

Источник: [imrat.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-105) · [Адаптер LMX: number.lm2:429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-429) · [imrat.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-106) · [Адаптер LMX: number.lm2:429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-429) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-39) · [Адаптер LMX: number.lm2:429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-429) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-429)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:106 (imath: mp_rat_numer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-106) · [Адаптер LMX: number.lm2:429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-429)


<a id="method-capi_34578fcb3935d52c"></a>
## `mp_rat_numer_ref`

Возвращает pointer на числитель `r`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |

**Тип результата LMX:** `mp_int`.

```c
mp_int mp_rat_numer_ref ( mp_rat r )
```

**Нативный результат:** `mp_int`.

**Форма вызова [`mp_rat_numer_ref`](../number.lm2#L1412):**

```lm2
number\bigint\imath\mp_rat_numer_ref(input_r)
```

<a id="worked-capi_34578fcb3935d52c"></a>
**Пример на LMX · `mp_rat_numer_ref`**

Соберём входные данные для `mp_rat_numer_ref` в одном описании метода.

```lm2
ReadMpRatNumerRef:
    number\bigint\imath\mp_rat: r
    return: number\bigint\imath\mp_int
    run:
        return: number\bigint\imath\mp_rat_numer_ref(r)
```

При вызове `run` получим значение типа `mp_int`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [imrat.c:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-171)

Источник: [imrat.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-108) · [Адаптер LMX: number.lm2:1400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1400) · [imrat.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-109) · [Адаптер LMX: number.lm2:1400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1400) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-39) · [Адаптер LMX: number.lm2:1400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1400)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:109 (imath: mp_rat_numer_ref)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-109) · [Адаптер LMX: number.lm2:1400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1400)


<a id="method-capi_6324c619a1c48b7e"></a>
## `mp_rat_read_cdecimal`

Устанавливает `r` в значение, представленное string с нулевым завершением `str` в format `"z.ffff"`, включая flag знака. Он возвращает `MP_UNDEF`, если эффективный знаменатель равен нулю. Если `end` не NULL, то `*end` устанавливается так, чтобы указывать на первый неиспользуемый символ в string после анализа.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `radix` | `mp_size` | Основание системы счисления для преобразования числа. † |
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `end` | `@@char` | Место для указателя на первый неразобранный символ после чтения числа. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_rat_read_cdecimal ( mp_rat r , mp_size radix , const char * str , char * * end )
```

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_read_cdecimal`](../number.lm2#L581):**

```lm2
number\bigint\imath\mp_rat_read_cdecimal(input_r input_radix input_str input_end)
```

**Реализация C:** [imrat.c:721](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-721)

Источник: [imrat.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-277) · [Адаптер LMX: number.lm2:567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-567) · [imrat.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-282) · [Адаптер LMX: number.lm2:567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-567) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-39) · [Адаптер LMX: number.lm2:567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-567)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:282 (imath: mp_rat_read_cdecimal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-282) · [Адаптер LMX: number.lm2:567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-567)


<a id="method-capi_f1a0b5ecc56967b4"></a>
## `mp_rat_read_cstring`

Устанавливает `r` в значение, представленное string с нулевым завершением `str` в format `"n/d"`, включая flag знака. Он возвращает `MP_UNDEF`, если закодированный знаменатель имеет нулевое значение. Если `end` не NULL, то `*end` устанавливается так, чтобы указывать на первый неиспользуемый символ в string после анализа.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `radix` | `mp_size` | Основание системы счисления для преобразования числа. † |
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `end` | `@@char` | Место для указателя на первый неразобранный символ после чтения числа. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_rat_read_cstring ( mp_rat r , mp_size radix , const char * str , char * * end )
```

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_read_cstring`](../number.lm2#L592):**

```lm2
number\bigint\imath\mp_rat_read_cstring(input_r input_radix input_str input_end)
```

**Реализация C:** [imrat.c:659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-659)

Источник: [imrat.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-250) · [Адаптер LMX: number.lm2:567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-567) · [imrat.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-255) · [Адаптер LMX: number.lm2:567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-567) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-39) · [Адаптер LMX: number.lm2:567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-567)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:255 (imath: mp_rat_read_cstring)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-255) · [Адаптер LMX: number.lm2:567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-567)


<a id="method-capi_b693b785233c4072"></a>
## `mp_rat_read_decimal`

Устанавливает `r` в значение, представленное string с нулевым завершением `str` в format `"z.ffff"`, включая flag знака. Он возвращает `MP_UNDEF`, если эффективный знаменатель равен нулю.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `radix` | `mp_size` | Основание системы счисления для преобразования числа. † |
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_rat_read_decimal ( mp_rat r , mp_size radix , const char * str )
```

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_read_decimal`](../number.lm2#L553):**

```lm2
number\bigint\imath\mp_rat_read_decimal(input_r input_radix input_str)
```

**Реализация C:** [imrat.c:717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-717)

Источник: [imrat.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-272) · [Адаптер LMX: number.lm2:542](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-542) · [imrat.h:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-275) · [Адаптер LMX: number.lm2:542](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-542) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-39) · [Адаптер LMX: number.lm2:542](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-542)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:275 (imath: mp_rat_read_decimal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-275) · [Адаптер LMX: number.lm2:542](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-542)


<a id="method-capi_5e217f5e6e1ed70a"></a>
## `mp_rat_read_string`

Устанавливает `r` в значение, представленное string с нулевым завершением `str` в format `"n/d"`, включая flag знака. Он возвращает `MP_UNDEF`, если закодированный знаменатель имеет нулевое значение.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `radix` | `mp_size` | Основание системы счисления для преобразования числа. † |
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_rat_read_string ( mp_rat r , mp_size radix , const char * str )
```

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_read_string`](../number.lm2#L562):**

```lm2
number\bigint\imath\mp_rat_read_string(input_r input_radix input_str)
```

**Реализация C:** [imrat.c:655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-655)

Источник: [imrat.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-245) · [Адаптер LMX: number.lm2:542](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-542) · [imrat.h:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-248) · [Адаптер LMX: number.lm2:542](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-542) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-39) · [Адаптер LMX: number.lm2:542](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-542)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:248 (imath: mp_rat_read_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-248) · [Адаптер LMX: number.lm2:542](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-542)


<a id="method-capi_c21089cb931a2c21"></a>
## `mp_rat_read_ustring`

Устанавливает `r` в значение, представленное string с нулевым завершением `str`, имеющей один из следующих format, каждый из которых имеет необязательный flag ведущего знака:

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `radix` | `mp_size` | Основание системы счисления для преобразования числа. † |
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `end` | `@@char` | Место для указателя на первый неразобранный символ после чтения числа. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_rat_read_ustring ( mp_rat r , mp_size radix , const char * str , char * * end )
```

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_read_ustring`](../number.lm2#L602):**

```lm2
number\bigint\imath\mp_rat_read_ustring(input_r input_radix input_str input_end)
```

<details>
<summary>Подробности из документации библиотеки</summary>

n : integer format, например. "123" n/d : format соотношения, например, "-12/5" z.ffff : десятичный format, например, "1.627"

Он возвращает `MP_UNDEF`, если эффективный знаменатель равен нулю. Если `end` не NULL, то `*end` устанавливается так, чтобы указывать на первый неиспользуемый символ в string после анализа.

Прочитайте string и выясните, в каком она format. Чтобы использовать поведение "default", можно указать нулевое число.

Эта function принимает либо обозначение a/b, либо десятичное обозначение.

</details>

**Реализация C:** [imrat.c:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-702)

Источник: [imrat.c:697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-697) · [imrat.h:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-258) · [Адаптер LMX: number.lm2:567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-567) · [imrat.h:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-269) · [Адаптер LMX: number.lm2:567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-567) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-39) · [Адаптер LMX: number.lm2:567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-567)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:269 (imath: mp_rat_read_ustring)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-269) · [Адаптер LMX: number.lm2:567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-567)


<a id="method-capi_093edffecb5608ac"></a>
## `mp_rat_recip`

Устанавливает `c` в значение, обратное `a`, если обратное значение определено. Он возвращает `MP_UNDEF`, если `a` равен нулю.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `c` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_rat_recip ( mp_rat a , mp_rat c )
```

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_recip`](../number.lm2#L1373):**

```lm2
number\bigint\imath\mp_rat_recip(input_a input_c)
```

**Реализация C:** [imrat.c:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-219)

Источник: [imrat.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-134) · [Адаптер LMX: number.lm2:1343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1343) · [imrat.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-136) · [Адаптер LMX: number.lm2:1343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1343) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-39) · [Адаптер LMX: number.lm2:1343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1343)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:136 (imath: mp_rat_recip)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-136) · [Адаптер LMX: number.lm2:1343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1343)


<a id="method-capi_6729cd18774009a5"></a>
## `mp_rat_reduce`

Сокращает `r` на месте до наименьших значений и канонической формы.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |

**Тип результата LMX:** `mp_result`.

```c
mp_result mp_rat_reduce ( mp_rat r )
```

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_reduce`](../number.lm2#L1428):**

```lm2
number\bigint\imath\mp_rat_reduce(input_r)
```

<a id="worked-capi_6729cd18774009a5"></a>
**Пример на LMX · `mp_rat_reduce`**

Соберём входные данные для `mp_rat_reduce` в одном описании метода.

```lm2
ReadMpRatReduce:
    number\bigint\imath\mp_rat: r
    return: number\bigint\imath\mp_result
    run:
        return: number\bigint\imath\mp_rat_reduce(r)
```

При вызове `run` получим значение типа `mp_result`. Его можно передать следующему методу с таким же типом входа.

<details>
<summary>Подробности из документации библиотеки</summary>

Ноль представлен как 0/1, one как 1/1, , а знаки корректируются таким образом, чтобы знак значения переносился в числитель.

</details>

**Реализация C:** [imrat.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-74)

Источник: [imrat.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-65) · [Адаптер LMX: number.lm2:1416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1416) · [imrat.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-69) · [Адаптер LMX: number.lm2:1416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1416) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-39) · [Адаптер LMX: number.lm2:1416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1416)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:69 (imath: mp_rat_reduce)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-69) · [Адаптер LMX: number.lm2:1416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1416)


<a id="method-capi_1c8f971181dceefa"></a>
## `mp_rat_set`

Устанавливает значение `r` в соотношении подписанного `numer` к подписанному `denom`. Он возвращает `MP_UNDEF`, если `denom` равен нулю.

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

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_set`](../number.lm2#L464):**

```lm2
number\bigint\imath\mp_rat_set(input_r input_numer input_denom)
```

<details>
<summary>Подробности из документации библиотеки</summary>

По крайней мере один из `numer` и `denom` не должен быть NULL.
Если `numer` равно NULL, значение `r` установлено на 1 / `denom`.
. Если `denom` равно NULL, значение `r` установлено на `numer` / 1..

</details>

**Реализация C:** [imrat.c:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-102)

Источник: [imrat.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-82) · [Адаптер LMX: number.lm2:451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-451) · [imrat.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-88) · [Адаптер LMX: number.lm2:451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-451) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-451) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-39) · [Адаптер LMX: number.lm2:451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-451)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:88 (imath: mp_rat_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-88) · [Адаптер LMX: number.lm2:451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-451)


<a id="method-capi_3b166587f8914a12"></a>
## `mp_rat_set_uvalue`

Устанавливает значение `r` как отношение unsigned `numer` к unsigned `denom`. Он возвращает `MP_UNDEF`, если `denom` равен нулю.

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

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_set_uvalue`](../number.lm2#L736):**

```lm2
number\bigint\imath\mp_rat_set_uvalue(input_r input_numer input_denom)
```

**Реализация C:** [imrat.c:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-139)

Источник: [imrat.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-94) · [Адаптер LMX: number.lm2:725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-725) · [imrat.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-96) · [Адаптер LMX: number.lm2:725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-725) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-39) · [Адаптер LMX: number.lm2:725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-725)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:96 (imath: mp_rat_set_uvalue)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-96) · [Адаптер LMX: number.lm2:725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-725)


<a id="method-capi_bb4bf10c19d0be68"></a>
## `mp_rat_set_value`

Устанавливает значение `r` в соотношении подписанного `numer` к подписанному `denom`. Он возвращает `MP_UNDEF`, если `denom` равен нулю.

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

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_set_value`](../number.lm2#L706):**

```lm2
number\bigint\imath\mp_rat_set_value(input_r input_numer input_denom)
```

**Реализация C:** [imrat.c:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-124)

Источник: [imrat.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-90) · [Адаптер LMX: number.lm2:695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-695) · [imrat.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-92) · [Адаптер LMX: number.lm2:695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-695) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-39) · [Адаптер LMX: number.lm2:695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-695)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:92 (imath: mp_rat_set_value)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-92) · [Адаптер LMX: number.lm2:695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-695)


<a id="method-capi_a4bd8d6caacebd86"></a>
## `mp_rat_sign`

Сообщает знак `r`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |

**Тип результата LMX:** `mp_sign`.

```c
mp_sign mp_rat_sign ( mp_rat r )
```

**Нативный результат:** `mp_sign`.

**Форма вызова [`mp_rat_sign`](../number.lm2#L1438):**

```lm2
number\bigint\imath\mp_rat_sign(input_r)
```

**Реализация C:** [imrat.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-179)

Источник: [imrat.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-117) · [Адаптер LMX: number.lm2:1432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1432) · [imrat.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-118) · [Адаптер LMX: number.lm2:1432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1432) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-39) · [Адаптер LMX: number.lm2:1432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1432)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:118 (imath: mp_rat_sign)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-118) · [Адаптер LMX: number.lm2:1432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1432)


<a id="method-capi_399cc43d1c10239e"></a>
## `mp_rat_string_len`

Сообщает минимальное количество символов, необходимое для представления `r` как string с нулевым завершением в заданном `radix`. Требуется `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |
| `radix` | `mp_size` | Основание системы счисления для преобразования числа. † |

**Тип результата LMX:** `mp_size`.

```c
mp_size mp_rat_string_len ( mp_rat r , mp_size radix )
```

**Нативный результат:** `mp_size`.

**Форма вызова [`mp_rat_string_len`](../number.lm2#L537):**

```lm2
number\bigint\imath\mp_rat_string_len(input_r input_radix)
```

**Реализация C:** [imrat.c:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-626)

Источник: [imrat.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-235) · [Адаптер LMX: number.lm2:528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-528) · [imrat.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-238) · [Адаптер LMX: number.lm2:528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-528) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-39) · [Адаптер LMX: number.lm2:528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-528)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:238 (imath: mp_rat_string_len)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-238) · [Адаптер LMX: number.lm2:528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-528)


<a id="method-capi_9c2acb0d119e956d"></a>
## `mp_rat_sub`

Устанавливает `c` на разницу `a` минус `b`.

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

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_sub`](../number.lm2#L1339):**

```lm2
number\bigint\imath\mp_rat_sub(input_a input_b input_c)
```

**Реализация C:** [imrat.c:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-243)

Источник: [imrat.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-141) · [Адаптер LMX: number.lm2:1305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1305) · [imrat.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-142) · [Адаптер LMX: number.lm2:1305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1305) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-39) · [Адаптер LMX: number.lm2:1305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1305)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:142 (imath: mp_rat_sub)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-142) · [Адаптер LMX: number.lm2:1305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1305)


<a id="method-capi_46f5bce4b1b8dd63"></a>
## `mp_rat_sub_int`

Устанавливает `c` на разницу `a` минус integer `b`.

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

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_sub_int`](../number.lm2#L507):**

```lm2
number\bigint\imath\mp_rat_sub_int(input_a input_b input_c)
```

**Реализация C:** [imrat.c:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-301)

Источник: [imrat.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-154) · [Адаптер LMX: number.lm2:469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-469) · [imrat.h:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-155) · [Адаптер LMX: number.lm2:469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-469) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-39) · [Адаптер LMX: number.lm2:469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-469) · [imath.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=ru#line-45) · [Адаптер LMX: number.lm2:469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-469)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:155 (imath: mp_rat_sub_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-155) · [Адаптер LMX: number.lm2:469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-469)


<a id="method-capi_d9b61b5273142beb"></a>
## `mp_rat_to_decimal`

Преобразует значение `r` в string в формате десятичной точки с указанным основанием, записывая не более `limit` byte данных в заданный output buffer. Он генерирует цифры точности `prec` и требует `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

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

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_to_decimal`](../number.lm2#L656):**

```lm2
number\bigint\imath\mp_rat_to_decimal(input_r input_radix input_prec input_round input_str input_limit)
```

<details>
<summary>Подробности из документации библиотеки</summary>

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

</details>

**Реализация C:** [imrat.c:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-514)

Источник: [imrat.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-205) · [Адаптер LMX: number.lm2:638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-638) · [imrat.h:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-232) · [Адаптер LMX: number.lm2:638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-638) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-39) · [Адаптер LMX: number.lm2:638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-638)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:232 (imath: mp_rat_to_decimal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-232) · [Адаптер LMX: number.lm2:638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-638)


<a id="method-capi_70ad8bb14b39f78a"></a>
## `mp_rat_to_ints`

Сообщает, могут ли числитель и знаменатель `r` быть представлены в виде небольших целых чисел со знаком, и если да, то сохраняет соответствующие значения в `num` и `den`. Он возвращает `MP_RANGE`, если любой из них не может быть представлен таким образом.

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

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_to_ints`](../number.lm2#L752):**

```lm2
number\bigint\imath\mp_rat_to_ints(input_r input_num input_den)
```

**Реализация C:** [imrat.c:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-477)

Источник: [imrat.h:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-194) · [Адаптер LMX: number.lm2:741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-741) · [imrat.h:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-197) · [Адаптер LMX: number.lm2:741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-741) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-39) · [Адаптер LMX: number.lm2:741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-741)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:197 (imath: mp_rat_to_ints)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-197) · [Адаптер LMX: number.lm2:741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-741)


<a id="method-capi_b1d2133d4906fdef"></a>
## `mp_rat_to_string`

Преобразует `r` в string с нулевым завершением format `"n/d"` с `n` и `d` в указанном основании и записывает не более `limit` byte в заданный output buffer `str`. Выходные данные числителя включают flag знака, если `r` отрицательный. Требуется `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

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

**Нативный результат:** `mp_result`.

**Форма вызова [`mp_rat_to_string`](../number.lm2#L675):**

```lm2
number\bigint\imath\mp_rat_to_string(input_r input_radix input_str input_limit)
```

**Реализация C:** [imrat.c:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-488)

Источник: [imrat.h:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-199) · [Адаптер LMX: number.lm2:661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-661) · [imrat.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-203) · [Адаптер LMX: number.lm2:661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-661) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-39) · [Адаптер LMX: number.lm2:661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-661)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:203 (imath: mp_rat_to_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-203) · [Адаптер LMX: number.lm2:661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-661)


<a id="method-capi_6b770423b24a6e73"></a>
## `mp_rat_zero`

Устанавливает `r` в ноль. Выделенное storage `r` не изменяется.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `mp_rat` | Рациональное число с числителем и знаменателем в виде целых чисел произвольной точности. † |

```c
void mp_rat_zero ( mp_rat r )
```

**Нативный результат:** `void`.

**Форма вызова [`mp_rat_zero`](../number.lm2#L1470):**

```lm2
number\bigint\imath\mp_rat_zero(input_r)
```

<a id="worked-capi_6b770423b24a6e73"></a>
**Пример на LMX · `mp_rat_zero`**

Посчитаем вызовы `mp_rat_zero` при обработке очередного элемента.

```lm2
if: hasItem
    number\bigint\imath\mp_rat_zero(r)
    calls += 1
```

Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

**Реализация C:** [imrat.c:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=ru#line-192)

Источник: [imrat.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-125) · [Адаптер LMX: number.lm2:1452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1452) · [imrat.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-126) · [Адаптер LMX: number.lm2:1452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1452) · [imrat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-39) · [Адаптер LMX: number.lm2:1452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1452)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходник C: imrat.h:126 (imath: mp_rat_zero)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=ru#line-126) · [Адаптер LMX: number.lm2:1452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1452)
