# numeric_extra:softfloat — справка по методам

Закреплённая версия исходников: `3e (2018-01-20)`. Лицензия: BSD-3-Clause.

<a id="example"></a>
## Пример на LMX · `f32_eq`

Два числа `float32_t` хранят разные записи нуля, `0x00000000` и `0x80000000`. Сравним их как числа по правилам IEEE 754.

```lm2
SignedZeros:
    positive :number\float\softfloat\float32_t
    negative :number\float\softfloat\float32_t
    return: native_bool
    run:
        return: number\float\softfloat\f32_eq(positive negative)
```

Результат истинен. Знаковый бит различается, но оба значения равны нулю.

[`f32_eq`](#method-capi_fd52152f1afd7d6e)

## Практические примеры

- [Точное сложение и флаг округления IEEE 754](#scenario-more_science_ieee_addition_flags)

## Примеры вызовов

[`extF80_add`](#worked-capi_2c57de8a60a96b38) · [`extF80_isSignalingNaN`](#worked-capi_e7f3d13c0dab62a7) · [`extF80_to_f16`](#worked-capi_ee6225fb6690d562) · [`f128_add`](#worked-capi_e70e656bfc1fd2cc)

[`f128_isSignalingNaN`](#worked-capi_28cd63699e3b2710) · [`f128_to_f16`](#worked-capi_1cba2a4a0bb6c817) · [`f16_add`](#worked-capi_5480714c999883ca) · [`f16_isSignalingNaN`](#worked-capi_eeb4e8e65c25d83e)

[`f16_sqrt`](#worked-capi_6c9d879d129b7849) · [`f32_add`](#worked-capi_1c243ee297004c7e) · [`f32_isSignalingNaN`](#worked-capi_85f75ff6579b686d) · [`f32_to_f16`](#worked-capi_28aad585384401b0)

[`f64_add`](#worked-capi_6be15be8fda95332) · [`f64_isSignalingNaN`](#worked-capi_4e35b65da2f7a2ec) · [`f64_to_f16`](#worked-capi_daba76c8b437021a) · [`i32_to_f16`](#worked-capi_22bda176c9691dbc)

[`softfloat_raiseFlags`](#worked-capi_6c03e5dc42ae5b4e)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_94277bf8aba65950"></a>
## `extF80M_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `const: @extFloat80_t` | Второй числовой операнд арифметической операции или сравнения. † |
| `arg3` | `@extFloat80_t` | Место для полученного значения с плавающей точкой. † |

```c
void extF80M_add ( const extFloat80_t * , const extFloat80_t * , extFloat80_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`extF80M_add`](../number.lm2#L14515):**

```lm2
number\float\softfloat\extF80M_add(input_arg1 input_arg2 input_arg3)
```

**Реализация C — варианты исходников:** [extF80M_add.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_add.c&lang=ru#line-45) · [extF80M_add.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_add.c&lang=ru#line-86)

Источник: [softfloat.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-294) · [Адаптер LMX: number.lm2:14508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14508) · [extF80M_add.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_add.c&lang=ru#line-45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_db92bdb30b64849a"></a>
## `extF80M_div`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `const: @extFloat80_t` | Второй числовой операнд арифметической операции или сравнения. † |
| `arg3` | `@extFloat80_t` | Место для полученного значения с плавающей точкой. † |

```c
void extF80M_div ( const extFloat80_t * , const extFloat80_t * , extFloat80_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`extF80M_div`](../number.lm2#L14522):**

```lm2
number\float\softfloat\extF80M_div(input_arg1 input_arg2 input_arg3)
```

**Реализация C — варианты исходников:** [extF80M_div.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_div.c&lang=ru#line-47) · [extF80M_div.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_div.c&lang=ru#line-58)

Источник: [softfloat.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-297) · [Адаптер LMX: number.lm2:14508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14508) · [extF80M_div.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_div.c&lang=ru#line-47)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_9c10f0333a91d9a1"></a>
## `extF80M_eq`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `const: @extFloat80_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool extF80M_eq ( const extFloat80_t * , const extFloat80_t * )
```

**Нативный результат:** `bool`.

**Форма вызова [`extF80M_eq`](../number.lm2#L14876):**

```lm2
number\float\softfloat\extF80M_eq(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [extF80M_eq.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq.c&lang=ru#line-46) · [extF80M_eq.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq.c&lang=ru#line-55)

Источник: [softfloat.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-300) · [Адаптер LMX: number.lm2:14870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14870) · [extF80M_eq.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq.c&lang=ru#line-46)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_e22a675c48404dea"></a>
## `extF80M_eq_signaling`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `const: @extFloat80_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool extF80M_eq_signaling ( const extFloat80_t * , const extFloat80_t * )
```

**Нативный результат:** `bool`.

**Форма вызова [`extF80M_eq_signaling`](../number.lm2#L14882):**

```lm2
number\float\softfloat\extF80M_eq_signaling(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [extF80M_eq_signaling.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq_signaling.c&lang=ru#line-45) · [extF80M_eq_signaling.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq_signaling.c&lang=ru#line-54)

Источник: [softfloat.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-303) · [Адаптер LMX: number.lm2:14870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14870) · [extF80M_eq_signaling.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_eq_signaling.c&lang=ru#line-45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_53f0887eb8142be3"></a>
## `extF80M_isSignalingNaN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `native_bool`.

```c
bool extF80M_isSignalingNaN ( const extFloat80_t * )
```

**Нативный результат:** `bool`.

**Форма вызова [`extF80M_isSignalingNaN`](../number.lm2#L14942):**

```lm2
number\float\softfloat\extF80M_isSignalingNaN(input_arg1)
```

**Реализация C:** [extF80M_isSignalingNaN.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2FextF80M_isSignalingNaN.c&lang=ru#line-44)

Источник: [softfloat.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-306) · [Адаптер LMX: number.lm2:14937](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14937) · [extF80M_isSignalingNaN.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2FextF80M_isSignalingNaN.c&lang=ru#line-44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_4cb8d3c3b0a5f3cd"></a>
## `extF80M_le`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `const: @extFloat80_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool extF80M_le ( const extFloat80_t * , const extFloat80_t * )
```

**Нативный результат:** `bool`.

**Форма вызова [`extF80M_le`](../number.lm2#L14888):**

```lm2
number\float\softfloat\extF80M_le(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [extF80M_le.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le.c&lang=ru#line-45) · [extF80M_le.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le.c&lang=ru#line-54)

Источник: [softfloat.h:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-301) · [Адаптер LMX: number.lm2:14870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14870) · [extF80M_le.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le.c&lang=ru#line-45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_ca16ee433bf305b2"></a>
## `extF80M_le_quiet`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `const: @extFloat80_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool extF80M_le_quiet ( const extFloat80_t * , const extFloat80_t * )
```

**Нативный результат:** `bool`.

**Форма вызова [`extF80M_le_quiet`](../number.lm2#L14894):**

```lm2
number\float\softfloat\extF80M_le_quiet(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [extF80M_le_quiet.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le_quiet.c&lang=ru#line-46) · [extF80M_le_quiet.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le_quiet.c&lang=ru#line-55)

Источник: [softfloat.h:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-304) · [Адаптер LMX: number.lm2:14870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14870) · [extF80M_le_quiet.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_le_quiet.c&lang=ru#line-46)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_a69c627293310b0b"></a>
## `extF80M_lt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `const: @extFloat80_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool extF80M_lt ( const extFloat80_t * , const extFloat80_t * )
```

**Нативный результат:** `bool`.

**Форма вызова [`extF80M_lt`](../number.lm2#L14900):**

```lm2
number\float\softfloat\extF80M_lt(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [extF80M_lt.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt.c&lang=ru#line-45) · [extF80M_lt.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt.c&lang=ru#line-54)

Источник: [softfloat.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-302) · [Адаптер LMX: number.lm2:14870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14870) · [extF80M_lt.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt.c&lang=ru#line-45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_1e24a37a703d0176"></a>
## `extF80M_lt_quiet`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `const: @extFloat80_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool extF80M_lt_quiet ( const extFloat80_t * , const extFloat80_t * )
```

**Нативный результат:** `bool`.

**Форма вызова [`extF80M_lt_quiet`](../number.lm2#L14906):**

```lm2
number\float\softfloat\extF80M_lt_quiet(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [extF80M_lt_quiet.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt_quiet.c&lang=ru#line-46) · [extF80M_lt_quiet.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt_quiet.c&lang=ru#line-55)

Источник: [softfloat.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-305) · [Адаптер LMX: number.lm2:14870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14870) · [extF80M_lt_quiet.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_lt_quiet.c&lang=ru#line-46)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_56152a505740c0f5"></a>
## `extF80M_mul`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `const: @extFloat80_t` | Второй числовой операнд арифметической операции или сравнения. † |
| `arg3` | `@extFloat80_t` | Место для полученного значения с плавающей точкой. † |

```c
void extF80M_mul ( const extFloat80_t * , const extFloat80_t * , extFloat80_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`extF80M_mul`](../number.lm2#L14529):**

```lm2
number\float\softfloat\extF80M_mul(input_arg1 input_arg2 input_arg3)
```

**Реализация C — варианты исходников:** [extF80M_mul.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_mul.c&lang=ru#line-47) · [extF80M_mul.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_mul.c&lang=ru#line-58)

Источник: [softfloat.h:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-296) · [Адаптер LMX: number.lm2:14508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14508) · [extF80M_mul.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_mul.c&lang=ru#line-47)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_60d73e88105d0653"></a>
## `extF80M_rem`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `const: @extFloat80_t` | Второй числовой операнд арифметической операции или сравнения. † |
| `arg3` | `@extFloat80_t` | Место для полученного значения с плавающей точкой. † |

```c
void extF80M_rem ( const extFloat80_t * , const extFloat80_t * , extFloat80_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`extF80M_rem`](../number.lm2#L14536):**

```lm2
number\float\softfloat\extF80M_rem(input_arg1 input_arg2 input_arg3)
```

**Реализация C — варианты исходников:** [extF80M_rem.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_rem.c&lang=ru#line-47) · [extF80M_rem.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_rem.c&lang=ru#line-58)

Источник: [softfloat.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-298) · [Адаптер LMX: number.lm2:14508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14508) · [extF80M_rem.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_rem.c&lang=ru#line-47)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_1002d6d4221d7474"></a>
## `extF80M_roundToInt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `uint_fast8_t` | Режим округления для преобразования или операции округления. † |
| `arg3` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |
| `arg4` | `@extFloat80_t` | Место для полученного значения с плавающей точкой. † |

```c
void extF80M_roundToInt ( const extFloat80_t * , uint_fast8_t , bool , extFloat80_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`extF80M_roundToInt`](../number.lm2#L14633):**

```lm2
number\float\softfloat\extF80M_roundToInt(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C — варианты исходников:** [extF80M_roundToInt.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_roundToInt.c&lang=ru#line-47) · [extF80M_roundToInt.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_roundToInt.c&lang=ru#line-62)

Источник: [softfloat.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-292) · [Адаптер LMX: number.lm2:14623](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14623) · [extF80M_roundToInt.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_roundToInt.c&lang=ru#line-47) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

**По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_6e187ecc809b35af"></a>
## `extF80M_sqrt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `@extFloat80_t` | Место для полученного значения с плавающей точкой. † |

```c
void extF80M_sqrt ( const extFloat80_t * , extFloat80_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`extF80M_sqrt`](../number.lm2#L14554):**

```lm2
number\float\softfloat\extF80M_sqrt(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [extF80M_sqrt.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sqrt.c&lang=ru#line-46) · [extF80M_sqrt.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sqrt.c&lang=ru#line-55)

Источник: [softfloat.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-299) · [Адаптер LMX: number.lm2:14548](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14548) · [extF80M_sqrt.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sqrt.c&lang=ru#line-46)

**По теме:** [DevDocs: sqrt (связанная операция C)](https://devdocs.io/c/numeric/math/sqrt) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_f4e8658ddc100e61"></a>
## `extF80M_sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `const: @extFloat80_t` | Второй числовой операнд арифметической операции или сравнения. † |
| `arg3` | `@extFloat80_t` | Место для полученного значения с плавающей точкой. † |

```c
void extF80M_sub ( const extFloat80_t * , const extFloat80_t * , extFloat80_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`extF80M_sub`](../number.lm2#L14543):**

```lm2
number\float\softfloat\extF80M_sub(input_arg1 input_arg2 input_arg3)
```

**Реализация C — варианты исходников:** [extF80M_sub.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sub.c&lang=ru#line-45) · [extF80M_sub.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sub.c&lang=ru#line-86)

Источник: [softfloat.h:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-295) · [Адаптер LMX: number.lm2:14508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14508) · [extF80M_sub.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_sub.c&lang=ru#line-45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_0f856cf795768cc3"></a>
## `extF80M_to_f128M`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `@float128_t` | Место для полученного значения с плавающей точкой. † |

```c
void extF80M_to_f128M ( const extFloat80_t * , float128_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`extF80M_to_f128M`](../number.lm2#L14565):**

```lm2
number\float\softfloat\extF80M_to_f128M(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [extF80M_to_f128M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f128M.c&lang=ru#line-46) · [extF80M_to_f128M.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f128M.c&lang=ru#line-55)

Источник: [softfloat.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-290) · [Адаптер LMX: number.lm2:14559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14559) · [extF80M_to_f128M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f128M.c&lang=ru#line-46)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_fddd1b965fde99e8"></a>
## `extF80M_to_f16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `float16_t`.

```c
float16_t extF80M_to_f16 ( const extFloat80_t * )
```

**Нативный результат:** `float16_t`.

**Форма вызова [`extF80M_to_f16`](../number.lm2#L14915):**

```lm2
number\float\softfloat\extF80M_to_f16(input_arg1)
```

**Реализация C — варианты исходников:** [extF80M_to_f16.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f16.c&lang=ru#line-46) · [extF80M_to_f16.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f16.c&lang=ru#line-55)

Источник: [softfloat.h:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-287) · [Адаптер LMX: number.lm2:14910](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14910) · [extF80M_to_f16.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f16.c&lang=ru#line-46)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_f73e8cd9ef67150f"></a>
## `extF80M_to_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `float32_t`.

```c
float32_t extF80M_to_f32 ( const extFloat80_t * )
```

**Нативный результат:** `float32_t`.

**Форма вызова [`extF80M_to_f32`](../number.lm2#L14924):**

```lm2
number\float\softfloat\extF80M_to_f32(input_arg1)
```

**Реализация C — варианты исходников:** [extF80M_to_f32.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f32.c&lang=ru#line-46) · [extF80M_to_f32.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f32.c&lang=ru#line-55)

Источник: [softfloat.h:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-288) · [Адаптер LMX: number.lm2:14919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14919) · [extF80M_to_f32.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f32.c&lang=ru#line-46)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_f3a52bcc6461a1d6"></a>
## `extF80M_to_f64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `float64_t`.

```c
float64_t extF80M_to_f64 ( const extFloat80_t * )
```

**Нативный результат:** `float64_t`.

**Форма вызова [`extF80M_to_f64`](../number.lm2#L14933):**

```lm2
number\float\softfloat\extF80M_to_f64(input_arg1)
```

**Реализация C — варианты исходников:** [extF80M_to_f64.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f64.c&lang=ru#line-46) · [extF80M_to_f64.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f64.c&lang=ru#line-55)

Источник: [softfloat.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-289) · [Адаптер LMX: number.lm2:14928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14928) · [extF80M_to_f64.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_f64.c&lang=ru#line-46)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_1f2b0b61dd1bb3d5"></a>
## `extF80M_to_i32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `uint_fast8_t` | Режим округления для преобразования или операции округления. † |
| `arg3` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `int_fast32_t`.

```c
int_fast32_t extF80M_to_i32 ( const extFloat80_t * , uint_fast8_t , bool )
```

**Нативный результат:** `int_fast32_t`.

**Форма вызова [`extF80M_to_i32`](../number.lm2#L14579):**

```lm2
number\float\softfloat\extF80M_to_i32(input_arg1 input_arg2 input_arg3)
```

**Реализация C — варианты исходников:** [extF80M_to_i32.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32.c&lang=ru#line-47) · [extF80M_to_i32.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32.c&lang=ru#line-58)

Источник: [softfloat.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-281) · [Адаптер LMX: number.lm2:14570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14570) · [extF80M_to_i32.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32.c&lang=ru#line-47) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_479160f805fe7565"></a>
## `extF80M_to_i32_r_minMag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `int_fast32_t`.

```c
int_fast32_t extF80M_to_i32_r_minMag ( const extFloat80_t * , bool )
```

**Нативный результат:** `int_fast32_t`.

**Форма вызова [`extF80M_to_i32_r_minMag`](../number.lm2#L14470):**

```lm2
number\float\softfloat\extF80M_to_i32_r_minMag(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [extF80M_to_i32_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32_r_minMag.c&lang=ru#line-46) · [extF80M_to_i32_r_minMag.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32_r_minMag.c&lang=ru#line-55)

Источник: [softfloat.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-285) · [Адаптер LMX: number.lm2:14463](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14463) · [extF80M_to_i32_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i32_r_minMag.c&lang=ru#line-46) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_3494e5a8f4002ac5"></a>
## `extF80M_to_i64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `uint_fast8_t` | Режим округления для преобразования или операции округления. † |
| `arg3` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `int_fast64_t`.

```c
int_fast64_t extF80M_to_i64 ( const extFloat80_t * , uint_fast8_t , bool )
```

**Нативный результат:** `int_fast64_t`.

**Форма вызова [`extF80M_to_i64`](../number.lm2#L14592):**

```lm2
number\float\softfloat\extF80M_to_i64(input_arg1 input_arg2 input_arg3)
```

**Реализация C — варианты исходников:** [extF80M_to_i64.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64.c&lang=ru#line-47) · [extF80M_to_i64.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64.c&lang=ru#line-58)

Источник: [softfloat.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-282) · [Адаптер LMX: number.lm2:14583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14583) · [extF80M_to_i64.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64.c&lang=ru#line-47) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_9fbbe1d1c470c333"></a>
## `extF80M_to_i64_r_minMag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `int_fast64_t`.

```c
int_fast64_t extF80M_to_i64_r_minMag ( const extFloat80_t * , bool )
```

**Нативный результат:** `int_fast64_t`.

**Форма вызова [`extF80M_to_i64_r_minMag`](../number.lm2#L14481):**

```lm2
number\float\softfloat\extF80M_to_i64_r_minMag(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [extF80M_to_i64_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64_r_minMag.c&lang=ru#line-46) · [extF80M_to_i64_r_minMag.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64_r_minMag.c&lang=ru#line-55)

Источник: [softfloat.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-286) · [Адаптер LMX: number.lm2:14474](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14474) · [extF80M_to_i64_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_i64_r_minMag.c&lang=ru#line-46) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_dc14c34e1eedc9d0"></a>
## `extF80M_to_ui32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `uint_fast8_t` | Режим округления для преобразования или операции округления. † |
| `arg3` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `uint_fast32_t`.

```c
uint_fast32_t extF80M_to_ui32 ( const extFloat80_t * , uint_fast8_t , bool )
```

**Нативный результат:** `uint_fast32_t`.

**Форма вызова [`extF80M_to_ui32`](../number.lm2#L14605):**

```lm2
number\float\softfloat\extF80M_to_ui32(input_arg1 input_arg2 input_arg3)
```

**Реализация C — варианты исходников:** [extF80M_to_ui32.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32.c&lang=ru#line-47) · [extF80M_to_ui32.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32.c&lang=ru#line-58)

Источник: [softfloat.h:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-279) · [Адаптер LMX: number.lm2:14596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14596) · [extF80M_to_ui32.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32.c&lang=ru#line-47) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_f3bdf9cfce9935cb"></a>
## `extF80M_to_ui32_r_minMag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `uint_fast32_t`.

```c
uint_fast32_t extF80M_to_ui32_r_minMag ( const extFloat80_t * , bool )
```

**Нативный результат:** `uint_fast32_t`.

**Форма вызова [`extF80M_to_ui32_r_minMag`](../number.lm2#L14492):**

```lm2
number\float\softfloat\extF80M_to_ui32_r_minMag(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [extF80M_to_ui32_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32_r_minMag.c&lang=ru#line-46) · [extF80M_to_ui32_r_minMag.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32_r_minMag.c&lang=ru#line-55)

Источник: [softfloat.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-283) · [Адаптер LMX: number.lm2:14485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14485) · [extF80M_to_ui32_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui32_r_minMag.c&lang=ru#line-46) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_f610bb96bf8609d0"></a>
## `extF80M_to_ui64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `uint_fast8_t` | Режим округления для преобразования или операции округления. † |
| `arg3` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `uint_fast64_t`.

```c
uint_fast64_t extF80M_to_ui64 ( const extFloat80_t * , uint_fast8_t , bool )
```

**Нативный результат:** `uint_fast64_t`.

**Форма вызова [`extF80M_to_ui64`](../number.lm2#L14618):**

```lm2
number\float\softfloat\extF80M_to_ui64(input_arg1 input_arg2 input_arg3)
```

**Реализация C — варианты исходников:** [extF80M_to_ui64.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64.c&lang=ru#line-47) · [extF80M_to_ui64.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64.c&lang=ru#line-58)

Источник: [softfloat.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-280) · [Адаптер LMX: number.lm2:14609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14609) · [extF80M_to_ui64.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64.c&lang=ru#line-47) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_951a27482d72f6be"></a>
## `extF80M_to_ui64_r_minMag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @extFloat80_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `uint_fast64_t`.

```c
uint_fast64_t extF80M_to_ui64_r_minMag ( const extFloat80_t * , bool )
```

**Нативный результат:** `uint_fast64_t`.

**Форма вызова [`extF80M_to_ui64_r_minMag`](../number.lm2#L14503):**

```lm2
number\float\softfloat\extF80M_to_ui64_r_minMag(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [extF80M_to_ui64_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64_r_minMag.c&lang=ru#line-46) · [extF80M_to_ui64_r_minMag.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64_r_minMag.c&lang=ru#line-55)

Источник: [softfloat.h:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-284) · [Адаптер LMX: number.lm2:14496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14496) · [extF80M_to_ui64_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80M_to_ui64_r_minMag.c&lang=ru#line-46) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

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

**Форма вызова [`extF80_add`](../number.lm2#L13032):**

```lm2
number\float\softfloat\extF80_add(input_arg1 input_arg2)
```

<a id="worked-capi_2c57de8a60a96b38"></a>
**Пример на LMX · `extF80_add`**

Соберём входные данные для `extF80_add` в одном описании метода.

```lm2
ReadExtF80Add:
    inputExtFloat80T1 :number\float\softfloat\extFloat80_t
    inputExtFloat80T2 :number\float\softfloat\extFloat80_t
    return: number\float\softfloat\extFloat80_t
    run:
        return: number\float\softfloat\extF80_add(inputExtFloat80T1 inputExtFloat80T2)
```

При вызове `run` получим значение типа `extFloat80_t`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [extF80_add.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_add.c&lang=ru#line-43)

Источник: [softfloat.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-265) · [Адаптер LMX: number.lm2:13026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13026) · [extF80_add.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_add.c&lang=ru#line-43)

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

**Форма вызова [`extF80_div`](../number.lm2#L13038):**

```lm2
number\float\softfloat\extF80_div(input_arg1 input_arg2)
```

**Реализация C:** [extF80_div.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_div.c&lang=ru#line-44)

Источник: [softfloat.h:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-268) · [Адаптер LMX: number.lm2:13026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13026) · [extF80_div.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_div.c&lang=ru#line-44)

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

**Форма вызова [`extF80_eq`](../number.lm2#L13066):**

```lm2
number\float\softfloat\extF80_eq(input_arg1 input_arg2)
```

**Реализация C:** [extF80_eq.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_eq.c&lang=ru#line-44)

Источник: [softfloat.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-271) · [Адаптер LMX: number.lm2:13060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13060) · [extF80_eq.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_eq.c&lang=ru#line-44)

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

**Форма вызова [`extF80_eq_signaling`](../number.lm2#L13072):**

```lm2
number\float\softfloat\extF80_eq_signaling(input_arg1 input_arg2)
```

**Реализация C:** [extF80_eq_signaling.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_eq_signaling.c&lang=ru#line-43)

Источник: [softfloat.h:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-274) · [Адаптер LMX: number.lm2:13060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13060) · [extF80_eq_signaling.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_eq_signaling.c&lang=ru#line-43)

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

**Форма вызова [`extF80_isSignalingNaN`](../number.lm2#L13141):**

```lm2
number\float\softfloat\extF80_isSignalingNaN(input_arg1)
```

<a id="worked-capi_e7f3d13c0dab62a7"></a>
**Пример на LMX · `extF80_isSignalingNaN`**

Сохраним ответ `extF80_isSignalingNaN` и отметим его в счётчике истинных ответов.

```lm2
matches :int 0
flag :native_bool number\float\softfloat\extF80_isSignalingNaN(inputExtFloat80T1)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

**Реализация C:** [extF80_isSignalingNaN.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_isSignalingNaN.c&lang=ru#line-43)

Источник: [softfloat.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-277) · [Адаптер LMX: number.lm2:13136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13136) · [extF80_isSignalingNaN.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_isSignalingNaN.c&lang=ru#line-43)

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

**Форма вызова [`extF80_le`](../number.lm2#L13078):**

```lm2
number\float\softfloat\extF80_le(input_arg1 input_arg2)
```

**Реализация C:** [extF80_le.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_le.c&lang=ru#line-44)

Источник: [softfloat.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-272) · [Адаптер LMX: number.lm2:13060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13060) · [extF80_le.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_le.c&lang=ru#line-44)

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

**Форма вызова [`extF80_le_quiet`](../number.lm2#L13084):**

```lm2
number\float\softfloat\extF80_le_quiet(input_arg1 input_arg2)
```

**Реализация C:** [extF80_le_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_le_quiet.c&lang=ru#line-44)

Источник: [softfloat.h:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-275) · [Адаптер LMX: number.lm2:13060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13060) · [extF80_le_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_le_quiet.c&lang=ru#line-44)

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

**Форма вызова [`extF80_lt`](../number.lm2#L13090):**

```lm2
number\float\softfloat\extF80_lt(input_arg1 input_arg2)
```

**Реализация C:** [extF80_lt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_lt.c&lang=ru#line-44)

Источник: [softfloat.h:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-273) · [Адаптер LMX: number.lm2:13060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13060) · [extF80_lt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_lt.c&lang=ru#line-44)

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

**Форма вызова [`extF80_lt_quiet`](../number.lm2#L13096):**

```lm2
number\float\softfloat\extF80_lt_quiet(input_arg1 input_arg2)
```

**Реализация C:** [extF80_lt_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_lt_quiet.c&lang=ru#line-44)

Источник: [softfloat.h:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-276) · [Адаптер LMX: number.lm2:13060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13060) · [extF80_lt_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_lt_quiet.c&lang=ru#line-44)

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

**Форма вызова [`extF80_mul`](../number.lm2#L13044):**

```lm2
number\float\softfloat\extF80_mul(input_arg1 input_arg2)
```

**Реализация C:** [extF80_mul.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_mul.c&lang=ru#line-44)

Источник: [softfloat.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-267) · [Адаптер LMX: number.lm2:13026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13026) · [extF80_mul.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_mul.c&lang=ru#line-44)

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

**Форма вызова [`extF80_rem`](../number.lm2#L13050):**

```lm2
number\float\softfloat\extF80_rem(input_arg1 input_arg2)
```

**Реализация C:** [extF80_rem.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_rem.c&lang=ru#line-44)

Источник: [softfloat.h:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-269) · [Адаптер LMX: number.lm2:13026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13026) · [extF80_rem.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_rem.c&lang=ru#line-44)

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

**Форма вызова [`extF80_roundToInt`](../number.lm2#L13852):**

```lm2
number\float\softfloat\extF80_roundToInt(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [extF80_roundToInt.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_roundToInt.c&lang=ru#line-45)

Источник: [softfloat.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-264) · [Адаптер LMX: number.lm2:13843](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13843) · [extF80_roundToInt.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_roundToInt.c&lang=ru#line-45) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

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

**Форма вызова [`extF80_sqrt`](../number.lm2#L13022):**

```lm2
number\float\softfloat\extF80_sqrt(input_arg1)
```

**Реализация C:** [extF80_sqrt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_sqrt.c&lang=ru#line-44)

Источник: [softfloat.h:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-270) · [Адаптер LMX: number.lm2:13017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13017) · [extF80_sqrt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_sqrt.c&lang=ru#line-44)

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

**Форма вызова [`extF80_sub`](../number.lm2#L13056):**

```lm2
number\float\softfloat\extF80_sub(input_arg1 input_arg2)
```

**Реализация C:** [extF80_sub.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_sub.c&lang=ru#line-43)

Источник: [softfloat.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-266) · [Адаптер LMX: number.lm2:13026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13026) · [extF80_sub.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_sub.c&lang=ru#line-43)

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

**Форма вызова [`extF80_to_f128`](../number.lm2#L13105):**

```lm2
number\float\softfloat\extF80_to_f128(input_arg1)
```

**Реализация C:** [extF80_to_f128.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f128.c&lang=ru#line-44)

Источник: [softfloat.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-263) · [Адаптер LMX: number.lm2:13100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13100) · [extF80_to_f128.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f128.c&lang=ru#line-44)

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

**Форма вызова [`extF80_to_f16`](../number.lm2#L13114):**

```lm2
number\float\softfloat\extF80_to_f16(input_arg1)
```

<a id="worked-capi_ee6225fb6690d562"></a>
**Пример на LMX · `extF80_to_f16`**

Соберём входные данные для `extF80_to_f16` в одном описании метода.

```lm2
ReadExtF80ToF16:
    inputExtFloat80T1 :number\float\softfloat\extFloat80_t
    return: number\float\softfloat\float16_t
    run:
        return: number\float\softfloat\extF80_to_f16(inputExtFloat80T1)
```

При вызове `run` получим значение типа `float16_t`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [extF80_to_f16.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f16.c&lang=ru#line-44)

Источник: [softfloat.h:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-260) · [Адаптер LMX: number.lm2:13109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13109) · [extF80_to_f16.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f16.c&lang=ru#line-44)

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

**Форма вызова [`extF80_to_f32`](../number.lm2#L13123):**

```lm2
number\float\softfloat\extF80_to_f32(input_arg1)
```

**Реализация C:** [extF80_to_f32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f32.c&lang=ru#line-44)

Источник: [softfloat.h:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-261) · [Адаптер LMX: number.lm2:13118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13118) · [extF80_to_f32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f32.c&lang=ru#line-44)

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

**Форма вызова [`extF80_to_f64`](../number.lm2#L13132):**

```lm2
number\float\softfloat\extF80_to_f64(input_arg1)
```

**Реализация C:** [extF80_to_f64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f64.c&lang=ru#line-44)

Источник: [softfloat.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-262) · [Адаптер LMX: number.lm2:13127](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13127) · [extF80_to_f64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_f64.c&lang=ru#line-44)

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

**Форма вызова [`extF80_to_i32`](../number.lm2#L13865):**

```lm2
number\float\softfloat\extF80_to_i32(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [extF80_to_i32.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i32.c&lang=ru#line-45)

Источник: [softfloat.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-254) · [Адаптер LMX: number.lm2:13856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13856) · [extF80_to_i32.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i32.c&lang=ru#line-45) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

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

**Форма вызова [`extF80_to_i32_r_minMag`](../number.lm2#L13805):**

```lm2
number\float\softfloat\extF80_to_i32_r_minMag(input_arg1 input_arg2)
```

**Реализация C:** [extF80_to_i32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i32_r_minMag.c&lang=ru#line-44)

Источник: [softfloat.h:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-258) · [Адаптер LMX: number.lm2:13798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13798) · [extF80_to_i32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i32_r_minMag.c&lang=ru#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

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

**Форма вызова [`extF80_to_i64`](../number.lm2#L13878):**

```lm2
number\float\softfloat\extF80_to_i64(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [extF80_to_i64.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i64.c&lang=ru#line-45)

Источник: [softfloat.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-255) · [Адаптер LMX: number.lm2:13869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13869) · [extF80_to_i64.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i64.c&lang=ru#line-45) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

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

**Форма вызова [`extF80_to_i64_r_minMag`](../number.lm2#L13816):**

```lm2
number\float\softfloat\extF80_to_i64_r_minMag(input_arg1 input_arg2)
```

**Реализация C:** [extF80_to_i64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i64_r_minMag.c&lang=ru#line-44)

Источник: [softfloat.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-259) · [Адаптер LMX: number.lm2:13809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13809) · [extF80_to_i64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_i64_r_minMag.c&lang=ru#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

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

**Форма вызова [`extF80_to_ui32`](../number.lm2#L13891):**

```lm2
number\float\softfloat\extF80_to_ui32(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [extF80_to_ui32.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui32.c&lang=ru#line-45)

Источник: [softfloat.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-252) · [Адаптер LMX: number.lm2:13882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13882) · [extF80_to_ui32.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui32.c&lang=ru#line-45) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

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

**Форма вызова [`extF80_to_ui32_r_minMag`](../number.lm2#L13827):**

```lm2
number\float\softfloat\extF80_to_ui32_r_minMag(input_arg1 input_arg2)
```

**Реализация C:** [extF80_to_ui32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui32_r_minMag.c&lang=ru#line-44)

Источник: [softfloat.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-256) · [Адаптер LMX: number.lm2:13820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13820) · [extF80_to_ui32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui32_r_minMag.c&lang=ru#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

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

**Форма вызова [`extF80_to_ui64`](../number.lm2#L13904):**

```lm2
number\float\softfloat\extF80_to_ui64(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [extF80_to_ui64.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui64.c&lang=ru#line-45)

Источник: [softfloat.h:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-253) · [Адаптер LMX: number.lm2:13895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13895) · [extF80_to_ui64.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui64.c&lang=ru#line-45) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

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

**Форма вызова [`extF80_to_ui64_r_minMag`](../number.lm2#L13838):**

```lm2
number\float\softfloat\extF80_to_ui64_r_minMag(input_arg1 input_arg2)
```

**Реализация C:** [extF80_to_ui64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui64_r_minMag.c&lang=ru#line-44)

Источник: [softfloat.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-257) · [Адаптер LMX: number.lm2:13831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13831) · [extF80_to_ui64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2FextF80_to_ui64_r_minMag.c&lang=ru#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_4a5d22ceae5fac7e"></a>
## `f128M_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `const: @float128_t` | Второй числовой операнд арифметической операции или сравнения. † |
| `arg3` | `@float128_t` | Место для полученного значения с плавающей точкой. † |

```c
void f128M_add ( const float128_t * , const float128_t * , float128_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`f128M_add`](../number.lm2#L14703):**

```lm2
number\float\softfloat\f128M_add(input_arg1 input_arg2 input_arg3)
```

**Реализация C — варианты исходников:** [f128M_add.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_add.c&lang=ru#line-46) · [f128M_add.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_add.c&lang=ru#line-84)

Источник: [softfloat.h:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-353) · [Адаптер LMX: number.lm2:14696](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14696) · [f128M_add.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_add.c&lang=ru#line-46)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_27187426189e1c3d"></a>
## `f128M_div`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `const: @float128_t` | Второй числовой операнд арифметической операции или сравнения. † |
| `arg3` | `@float128_t` | Место для полученного значения с плавающей точкой. † |

```c
void f128M_div ( const float128_t * , const float128_t * , float128_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`f128M_div`](../number.lm2#L14710):**

```lm2
number\float\softfloat\f128M_div(input_arg1 input_arg2 input_arg3)
```

**Реализация C — варианты исходников:** [f128M_div.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_div.c&lang=ru#line-47) · [f128M_div.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_div.c&lang=ru#line-57)

Источник: [softfloat.h:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-360) · [Адаптер LMX: number.lm2:14696](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14696) · [f128M_div.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_div.c&lang=ru#line-47)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_367e49654803618c"></a>
## `f128M_eq`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `const: @float128_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool f128M_eq ( const float128_t * , const float128_t * )
```

**Нативный результат:** `bool`.

**Форма вызова [`f128M_eq`](../number.lm2#L14953):**

```lm2
number\float\softfloat\f128M_eq(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [f128M_eq.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq.c&lang=ru#line-46) · [f128M_eq.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq.c&lang=ru#line-55)

Источник: [softfloat.h:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-363) · [Адаптер LMX: number.lm2:14947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14947) · [f128M_eq.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq.c&lang=ru#line-46)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_9ffe5a187fec92f8"></a>
## `f128M_eq_signaling`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `const: @float128_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool f128M_eq_signaling ( const float128_t * , const float128_t * )
```

**Нативный результат:** `bool`.

**Форма вызова [`f128M_eq_signaling`](../number.lm2#L14959):**

```lm2
number\float\softfloat\f128M_eq_signaling(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [f128M_eq_signaling.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq_signaling.c&lang=ru#line-46) · [f128M_eq_signaling.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq_signaling.c&lang=ru#line-55)

Источник: [softfloat.h:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-366) · [Адаптер LMX: number.lm2:14947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14947) · [f128M_eq_signaling.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_eq_signaling.c&lang=ru#line-46)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_5e30659d2e11738f"></a>
## `f128M_isSignalingNaN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @float128_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `native_bool`.

```c
bool f128M_isSignalingNaN ( const float128_t * )
```

**Нативный результат:** `bool`.

**Форма вызова [`f128M_isSignalingNaN`](../number.lm2#L15019):**

```lm2
number\float\softfloat\f128M_isSignalingNaN(input_arg1)
```

**Реализация C:** [f128M_isSignalingNaN.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2Ff128M_isSignalingNaN.c&lang=ru#line-45)

Источник: [softfloat.h:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-369) · [Адаптер LMX: number.lm2:15014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15014) · [f128M_isSignalingNaN.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2Ff128M_isSignalingNaN.c&lang=ru#line-45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_16e05efc015b3bbf"></a>
## `f128M_le`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `const: @float128_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool f128M_le ( const float128_t * , const float128_t * )
```

**Нативный результат:** `bool`.

**Форма вызова [`f128M_le`](../number.lm2#L14965):**

```lm2
number\float\softfloat\f128M_le(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [f128M_le.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le.c&lang=ru#line-45) · [f128M_le.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le.c&lang=ru#line-54)

Источник: [softfloat.h:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-364) · [Адаптер LMX: number.lm2:14947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14947) · [f128M_le.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le.c&lang=ru#line-45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_78b28f0b8494876f"></a>
## `f128M_le_quiet`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `const: @float128_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool f128M_le_quiet ( const float128_t * , const float128_t * )
```

**Нативный результат:** `bool`.

**Форма вызова [`f128M_le_quiet`](../number.lm2#L14971):**

```lm2
number\float\softfloat\f128M_le_quiet(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [f128M_le_quiet.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le_quiet.c&lang=ru#line-46) · [f128M_le_quiet.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le_quiet.c&lang=ru#line-55)

Источник: [softfloat.h:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-367) · [Адаптер LMX: number.lm2:14947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14947) · [f128M_le_quiet.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_le_quiet.c&lang=ru#line-46)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_75a53630764a7267"></a>
## `f128M_lt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `const: @float128_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool f128M_lt ( const float128_t * , const float128_t * )
```

**Нативный результат:** `bool`.

**Форма вызова [`f128M_lt`](../number.lm2#L14977):**

```lm2
number\float\softfloat\f128M_lt(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [f128M_lt.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt.c&lang=ru#line-45) · [f128M_lt.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt.c&lang=ru#line-54)

Источник: [softfloat.h:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-365) · [Адаптер LMX: number.lm2:14947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14947) · [f128M_lt.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt.c&lang=ru#line-45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_1165404494c28f93"></a>
## `f128M_lt_quiet`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `const: @float128_t` | Второй числовой операнд арифметической операции или сравнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool f128M_lt_quiet ( const float128_t * , const float128_t * )
```

**Нативный результат:** `bool`.

**Форма вызова [`f128M_lt_quiet`](../number.lm2#L14983):**

```lm2
number\float\softfloat\f128M_lt_quiet(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [f128M_lt_quiet.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt_quiet.c&lang=ru#line-46) · [f128M_lt_quiet.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt_quiet.c&lang=ru#line-55)

Источник: [softfloat.h:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-368) · [Адаптер LMX: number.lm2:14947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14947) · [f128M_lt_quiet.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_lt_quiet.c&lang=ru#line-46)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_388180e5480360b7"></a>
## `f128M_mul`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `const: @float128_t` | Второй числовой операнд арифметической операции или сравнения. † |
| `arg3` | `@float128_t` | Место для полученного значения с плавающей точкой. † |

```c
void f128M_mul ( const float128_t * , const float128_t * , float128_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`f128M_mul`](../number.lm2#L14717):**

```lm2
number\float\softfloat\f128M_mul(input_arg1 input_arg2 input_arg3)
```

**Реализация C — варианты исходников:** [f128M_mul.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mul.c&lang=ru#line-47) · [f128M_mul.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mul.c&lang=ru#line-57)

Источник: [softfloat.h:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-355) · [Адаптер LMX: number.lm2:14696](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14696) · [f128M_mul.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mul.c&lang=ru#line-47)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_64d66187fe2ef2b8"></a>
## `f128M_mulAdd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `const: @float128_t` | Второй числовой операнд арифметической операции или сравнения. † |
| `arg3` | `const: @float128_t` | Слагаемое объединённой операции умножения и сложения. † |
| `arg4` | `@float128_t` | Место для полученного значения с плавающей точкой. † |

```c
void f128M_mulAdd ( const float128_t * , const float128_t * , const float128_t * , float128_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`f128M_mulAdd`](../number.lm2#L14691):**

```lm2
number\float\softfloat\f128M_mulAdd(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C — варианты исходников:** [f128M_mulAdd.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mulAdd.c&lang=ru#line-45) · [f128M_mulAdd.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mulAdd.c&lang=ru#line-73)

Источник: [softfloat.h:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-357) · [Адаптер LMX: number.lm2:14683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14683) · [f128M_mulAdd.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_mulAdd.c&lang=ru#line-45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_cd5109b49ce58b90"></a>
## `f128M_rem`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `const: @float128_t` | Второй числовой операнд арифметической операции или сравнения. † |
| `arg3` | `@float128_t` | Место для полученного значения с плавающей точкой. † |

```c
void f128M_rem ( const float128_t * , const float128_t * , float128_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`f128M_rem`](../number.lm2#L14724):**

```lm2
number\float\softfloat\f128M_rem(input_arg1 input_arg2 input_arg3)
```

**Реализация C — варианты исходников:** [f128M_rem.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_rem.c&lang=ru#line-47) · [f128M_rem.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_rem.c&lang=ru#line-57)

Источник: [softfloat.h:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-361) · [Адаптер LMX: number.lm2:14696](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14696) · [f128M_rem.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_rem.c&lang=ru#line-47)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_cf3c9892d0592494"></a>
## `f128M_roundToInt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `uint_fast8_t` | Режим округления для преобразования или операции округления. † |
| `arg3` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |
| `arg4` | `@float128_t` | Место для полученного значения с плавающей точкой. † |

```c
void f128M_roundToInt ( const float128_t * , uint_fast8_t , bool , float128_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`f128M_roundToInt`](../number.lm2#L14821):**

```lm2
number\float\softfloat\f128M_roundToInt(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C — варианты исходников:** [f128M_roundToInt.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_roundToInt.c&lang=ru#line-47) · [f128M_roundToInt.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_roundToInt.c&lang=ru#line-62)

Источник: [softfloat.h:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-352) · [Адаптер LMX: number.lm2:14811](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14811) · [f128M_roundToInt.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_roundToInt.c&lang=ru#line-47) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

**По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_c9458016fc81db43"></a>
## `f128M_sqrt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `@float128_t` | Место для полученного значения с плавающей точкой. † |

```c
void f128M_sqrt ( const float128_t * , float128_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`f128M_sqrt`](../number.lm2#L14753):**

```lm2
number\float\softfloat\f128M_sqrt(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [f128M_sqrt.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sqrt.c&lang=ru#line-46) · [f128M_sqrt.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sqrt.c&lang=ru#line-55)

Источник: [softfloat.h:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-362) · [Адаптер LMX: number.lm2:14747](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14747) · [f128M_sqrt.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sqrt.c&lang=ru#line-46)

**По теме:** [DevDocs: sqrt (связанная операция C)](https://devdocs.io/c/numeric/math/sqrt) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_2e028c130dffa245"></a>
## `f128M_sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `const: @float128_t` | Второй числовой операнд арифметической операции или сравнения. † |
| `arg3` | `@float128_t` | Место для полученного значения с плавающей точкой. † |

```c
void f128M_sub ( const float128_t * , const float128_t * , float128_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`f128M_sub`](../number.lm2#L14731):**

```lm2
number\float\softfloat\f128M_sub(input_arg1 input_arg2 input_arg3)
```

**Реализация C — варианты исходников:** [f128M_sub.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sub.c&lang=ru#line-46) · [f128M_sub.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sub.c&lang=ru#line-84)

Источник: [softfloat.h:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-354) · [Адаптер LMX: number.lm2:14696](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14696) · [f128M_sub.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_sub.c&lang=ru#line-46)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_e4dce6287b99599c"></a>
## `f128M_to_extF80M`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `@extFloat80_t` | Место для полученного значения с плавающей точкой. † |

```c
void f128M_to_extF80M ( const float128_t * , extFloat80_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`f128M_to_extF80M`](../number.lm2#L14742):**

```lm2
number\float\softfloat\f128M_to_extF80M(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [f128M_to_extF80M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_extF80M.c&lang=ru#line-46) · [f128M_to_extF80M.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_extF80M.c&lang=ru#line-55)

Источник: [softfloat.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-351) · [Адаптер LMX: number.lm2:14736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14736) · [f128M_to_extF80M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_extF80M.c&lang=ru#line-46)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_fe112ec86e2f1854"></a>
## `f128M_to_f16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @float128_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `float16_t`.

```c
float16_t f128M_to_f16 ( const float128_t * )
```

**Нативный результат:** `float16_t`.

**Форма вызова [`f128M_to_f16`](../number.lm2#L14992):**

```lm2
number\float\softfloat\f128M_to_f16(input_arg1)
```

**Реализация C — варианты исходников:** [f128M_to_f16.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f16.c&lang=ru#line-46) · [f128M_to_f16.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f16.c&lang=ru#line-55)

Источник: [softfloat.h:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-348) · [Адаптер LMX: number.lm2:14987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14987) · [f128M_to_f16.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f16.c&lang=ru#line-46)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_63eb14305637199b"></a>
## `f128M_to_f32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @float128_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `float32_t`.

```c
float32_t f128M_to_f32 ( const float128_t * )
```

**Нативный результат:** `float32_t`.

**Форма вызова [`f128M_to_f32`](../number.lm2#L15001):**

```lm2
number\float\softfloat\f128M_to_f32(input_arg1)
```

**Реализация C — варианты исходников:** [f128M_to_f32.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f32.c&lang=ru#line-46) · [f128M_to_f32.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f32.c&lang=ru#line-55)

Источник: [softfloat.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-349) · [Адаптер LMX: number.lm2:14996](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14996) · [f128M_to_f32.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f32.c&lang=ru#line-46)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_615a7a184f1fcd3c"></a>
## `f128M_to_f64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @float128_t` | Первый числовой операнд или исходное значение преобразования. † |

**Тип результата LMX:** `float64_t`.

```c
float64_t f128M_to_f64 ( const float128_t * )
```

**Нативный результат:** `float64_t`.

**Форма вызова [`f128M_to_f64`](../number.lm2#L15010):**

```lm2
number\float\softfloat\f128M_to_f64(input_arg1)
```

**Реализация C — варианты исходников:** [f128M_to_f64.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f64.c&lang=ru#line-46) · [f128M_to_f64.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f64.c&lang=ru#line-55)

Источник: [softfloat.h:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-350) · [Адаптер LMX: number.lm2:15005](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15005) · [f128M_to_f64.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_f64.c&lang=ru#line-46)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_b40a4221f0c1f748"></a>
## `f128M_to_i32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `uint_fast8_t` | Режим округления для преобразования или операции округления. † |
| `arg3` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `int_fast32_t`.

```c
int_fast32_t f128M_to_i32 ( const float128_t * , uint_fast8_t , bool )
```

**Нативный результат:** `int_fast32_t`.

**Форма вызова [`f128M_to_i32`](../number.lm2#L14767):**

```lm2
number\float\softfloat\f128M_to_i32(input_arg1 input_arg2 input_arg3)
```

**Реализация C — варианты исходников:** [f128M_to_i32.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32.c&lang=ru#line-47) · [f128M_to_i32.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32.c&lang=ru#line-57)

Источник: [softfloat.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-342) · [Адаптер LMX: number.lm2:14758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14758) · [f128M_to_i32.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32.c&lang=ru#line-47) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_56869a0fb2313354"></a>
## `f128M_to_i32_r_minMag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `int_fast32_t`.

```c
int_fast32_t f128M_to_i32_r_minMag ( const float128_t * , bool )
```

**Нативный результат:** `int_fast32_t`.

**Форма вызова [`f128M_to_i32_r_minMag`](../number.lm2#L14645):**

```lm2
number\float\softfloat\f128M_to_i32_r_minMag(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [f128M_to_i32_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32_r_minMag.c&lang=ru#line-46) · [f128M_to_i32_r_minMag.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32_r_minMag.c&lang=ru#line-55)

Источник: [softfloat.h:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-346) · [Адаптер LMX: number.lm2:14638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14638) · [f128M_to_i32_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i32_r_minMag.c&lang=ru#line-46) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_ea172e43efc039f4"></a>
## `f128M_to_i64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `uint_fast8_t` | Режим округления для преобразования или операции округления. † |
| `arg3` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `int_fast64_t`.

```c
int_fast64_t f128M_to_i64 ( const float128_t * , uint_fast8_t , bool )
```

**Нативный результат:** `int_fast64_t`.

**Форма вызова [`f128M_to_i64`](../number.lm2#L14780):**

```lm2
number\float\softfloat\f128M_to_i64(input_arg1 input_arg2 input_arg3)
```

**Реализация C — варианты исходников:** [f128M_to_i64.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64.c&lang=ru#line-47) · [f128M_to_i64.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64.c&lang=ru#line-57)

Источник: [softfloat.h:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-343) · [Адаптер LMX: number.lm2:14771](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14771) · [f128M_to_i64.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64.c&lang=ru#line-47) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_eeadbaa9f5e38b21"></a>
## `f128M_to_i64_r_minMag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `int_fast64_t`.

```c
int_fast64_t f128M_to_i64_r_minMag ( const float128_t * , bool )
```

**Нативный результат:** `int_fast64_t`.

**Форма вызова [`f128M_to_i64_r_minMag`](../number.lm2#L14656):**

```lm2
number\float\softfloat\f128M_to_i64_r_minMag(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [f128M_to_i64_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64_r_minMag.c&lang=ru#line-46) · [f128M_to_i64_r_minMag.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64_r_minMag.c&lang=ru#line-55)

Источник: [softfloat.h:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-347) · [Адаптер LMX: number.lm2:14649](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14649) · [f128M_to_i64_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_i64_r_minMag.c&lang=ru#line-46) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_114faffd429aa6bd"></a>
## `f128M_to_ui32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `uint_fast8_t` | Режим округления для преобразования или операции округления. † |
| `arg3` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `uint_fast32_t`.

```c
uint_fast32_t f128M_to_ui32 ( const float128_t * , uint_fast8_t , bool )
```

**Нативный результат:** `uint_fast32_t`.

**Форма вызова [`f128M_to_ui32`](../number.lm2#L14793):**

```lm2
number\float\softfloat\f128M_to_ui32(input_arg1 input_arg2 input_arg3)
```

**Реализация C — варианты исходников:** [f128M_to_ui32.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32.c&lang=ru#line-47) · [f128M_to_ui32.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32.c&lang=ru#line-57)

Источник: [softfloat.h:340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-340) · [Адаптер LMX: number.lm2:14784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14784) · [f128M_to_ui32.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32.c&lang=ru#line-47) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_0de0a220ec2b84f8"></a>
## `f128M_to_ui32_r_minMag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `uint_fast32_t`.

```c
uint_fast32_t f128M_to_ui32_r_minMag ( const float128_t * , bool )
```

**Нативный результат:** `uint_fast32_t`.

**Форма вызова [`f128M_to_ui32_r_minMag`](../number.lm2#L14667):**

```lm2
number\float\softfloat\f128M_to_ui32_r_minMag(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [f128M_to_ui32_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32_r_minMag.c&lang=ru#line-46) · [f128M_to_ui32_r_minMag.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32_r_minMag.c&lang=ru#line-55)

Источник: [softfloat.h:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-344) · [Адаптер LMX: number.lm2:14660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14660) · [f128M_to_ui32_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui32_r_minMag.c&lang=ru#line-46) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_9db65facb3c89e48"></a>
## `f128M_to_ui64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `uint_fast8_t` | Режим округления для преобразования или операции округления. † |
| `arg3` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `uint_fast64_t`.

```c
uint_fast64_t f128M_to_ui64 ( const float128_t * , uint_fast8_t , bool )
```

**Нативный результат:** `uint_fast64_t`.

**Форма вызова [`f128M_to_ui64`](../number.lm2#L14806):**

```lm2
number\float\softfloat\f128M_to_ui64(input_arg1 input_arg2 input_arg3)
```

**Реализация C — варианты исходников:** [f128M_to_ui64.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64.c&lang=ru#line-47) · [f128M_to_ui64.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64.c&lang=ru#line-57)

Источник: [softfloat.h:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-341) · [Адаптер LMX: number.lm2:14797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14797) · [f128M_to_ui64.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64.c&lang=ru#line-47) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_9fda389957813416"></a>
## `f128M_to_ui64_r_minMag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @float128_t` | Первый числовой операнд или исходное значение преобразования. † |
| `arg2` | `native_bool` | Указывает, должен ли неточный результат устанавливать флаг исключения неточности. † |

**Тип результата LMX:** `uint_fast64_t`.

```c
uint_fast64_t f128M_to_ui64_r_minMag ( const float128_t * , bool )
```

**Нативный результат:** `uint_fast64_t`.

**Форма вызова [`f128M_to_ui64_r_minMag`](../number.lm2#L14678):**

```lm2
number\float\softfloat\f128M_to_ui64_r_minMag(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [f128M_to_ui64_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64_r_minMag.c&lang=ru#line-46) · [f128M_to_ui64_r_minMag.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64_r_minMag.c&lang=ru#line-55)

Источник: [softfloat.h:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-345) · [Адаптер LMX: number.lm2:14671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14671) · [f128M_to_ui64_r_minMag.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128M_to_ui64_r_minMag.c&lang=ru#line-46) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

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

**Форма вызова [`f128_add`](../number.lm2#L13161):**

```lm2
number\float\softfloat\f128_add(input_arg1 input_arg2)
```

<a id="worked-capi_e70e656bfc1fd2cc"></a>
**Пример на LMX · `f128_add`**

Соберём входные данные для `f128_add` в одном описании метода.

```lm2
ReadF128Add:
    inputFloat128T1 :number\float\softfloat\float128_t
    inputFloat128T2 :number\float\softfloat\float128_t
    return: number\float\softfloat\float128_t
    run:
        return: number\float\softfloat\f128_add(inputFloat128T1 inputFloat128T2)
```

При вызове `run` получим значение типа `float128_t`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [f128_add.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_add.c&lang=ru#line-43)

Источник: [softfloat.h:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-325) · [Адаптер LMX: number.lm2:13155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13155) · [f128_add.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_add.c&lang=ru#line-43)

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

**Форма вызова [`f128_div`](../number.lm2#L13167):**

```lm2
number\float\softfloat\f128_div(input_arg1 input_arg2)
```

**Реализация C:** [f128_div.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_div.c&lang=ru#line-44)

Источник: [softfloat.h:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-329) · [Адаптер LMX: number.lm2:13155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13155) · [f128_div.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_div.c&lang=ru#line-44)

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

**Форма вызова [`f128_eq`](../number.lm2#L13206):**

```lm2
number\float\softfloat\f128_eq(input_arg1 input_arg2)
```

**Реализация C:** [f128_eq.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_eq.c&lang=ru#line-44)

Источник: [softfloat.h:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-332) · [Адаптер LMX: number.lm2:13200](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13200) · [f128_eq.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_eq.c&lang=ru#line-44)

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

**Форма вызова [`f128_eq_signaling`](../number.lm2#L13212):**

```lm2
number\float\softfloat\f128_eq_signaling(input_arg1 input_arg2)
```

**Реализация C:** [f128_eq_signaling.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_eq_signaling.c&lang=ru#line-43)

Источник: [softfloat.h:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-335) · [Адаптер LMX: number.lm2:13200](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13200) · [f128_eq_signaling.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_eq_signaling.c&lang=ru#line-43)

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

**Форма вызова [`f128_isSignalingNaN`](../number.lm2#L13281):**

```lm2
number\float\softfloat\f128_isSignalingNaN(input_arg1)
```

<a id="worked-capi_28cd63699e3b2710"></a>
**Пример на LMX · `f128_isSignalingNaN`**

Сохраним ответ `f128_isSignalingNaN` и отметим его в счётчике истинных ответов.

```lm2
matches :int 0
flag :native_bool number\float\softfloat\f128_isSignalingNaN(inputFloat128T1)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

**Реализация C:** [f128_isSignalingNaN.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_isSignalingNaN.c&lang=ru#line-43)

Источник: [softfloat.h:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-338) · [Адаптер LMX: number.lm2:13276](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13276) · [f128_isSignalingNaN.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_isSignalingNaN.c&lang=ru#line-43)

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

**Форма вызова [`f128_le`](../number.lm2#L13218):**

```lm2
number\float\softfloat\f128_le(input_arg1 input_arg2)
```

**Реализация C:** [f128_le.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_le.c&lang=ru#line-43)

Источник: [softfloat.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-333) · [Адаптер LMX: number.lm2:13200](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13200) · [f128_le.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_le.c&lang=ru#line-43)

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

**Форма вызова [`f128_le_quiet`](../number.lm2#L13224):**

```lm2
number\float\softfloat\f128_le_quiet(input_arg1 input_arg2)
```

**Реализация C:** [f128_le_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_le_quiet.c&lang=ru#line-44)

Источник: [softfloat.h:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-336) · [Адаптер LMX: number.lm2:13200](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13200) · [f128_le_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_le_quiet.c&lang=ru#line-44)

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

**Форма вызова [`f128_lt`](../number.lm2#L13230):**

```lm2
number\float\softfloat\f128_lt(input_arg1 input_arg2)
```

**Реализация C:** [f128_lt.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_lt.c&lang=ru#line-43)

Источник: [softfloat.h:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-334) · [Адаптер LMX: number.lm2:13200](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13200) · [f128_lt.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_lt.c&lang=ru#line-43)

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

**Форма вызова [`f128_lt_quiet`](../number.lm2#L13236):**

```lm2
number\float\softfloat\f128_lt_quiet(input_arg1 input_arg2)
```

**Реализация C:** [f128_lt_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_lt_quiet.c&lang=ru#line-44)

Источник: [softfloat.h:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-337) · [Адаптер LMX: number.lm2:13200](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13200) · [f128_lt_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_lt_quiet.c&lang=ru#line-44)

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

**Форма вызова [`f128_mul`](../number.lm2#L13173):**

```lm2
number\float\softfloat\f128_mul(input_arg1 input_arg2)
```

**Реализация C:** [f128_mul.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_mul.c&lang=ru#line-44)

Источник: [softfloat.h:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-327) · [Адаптер LMX: number.lm2:13155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13155) · [f128_mul.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_mul.c&lang=ru#line-44)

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

**Форма вызова [`f128_mulAdd`](../number.lm2#L13196):**

```lm2
number\float\softfloat\f128_mulAdd(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [f128_mulAdd.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_mulAdd.c&lang=ru#line-42)

Источник: [softfloat.h:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-328) · [Адаптер LMX: number.lm2:13189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13189) · [f128_mulAdd.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_mulAdd.c&lang=ru#line-42)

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

**Форма вызова [`f128_rem`](../number.lm2#L13179):**

```lm2
number\float\softfloat\f128_rem(input_arg1 input_arg2)
```

**Реализация C:** [f128_rem.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_rem.c&lang=ru#line-44)

Источник: [softfloat.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-330) · [Адаптер LMX: number.lm2:13155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13155) · [f128_rem.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_rem.c&lang=ru#line-44)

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

**Форма вызова [`f128_roundToInt`](../number.lm2#L13963):**

```lm2
number\float\softfloat\f128_roundToInt(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [f128_roundToInt.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_roundToInt.c&lang=ru#line-45)

Источник: [softfloat.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-324) · [Адаптер LMX: number.lm2:13954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13954) · [f128_roundToInt.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_roundToInt.c&lang=ru#line-45) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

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

**Форма вызова [`f128_sqrt`](../number.lm2#L13151):**

```lm2
number\float\softfloat\f128_sqrt(input_arg1)
```

**Реализация C:** [f128_sqrt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_sqrt.c&lang=ru#line-44)

Источник: [softfloat.h:331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-331) · [Адаптер LMX: number.lm2:13146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13146) · [f128_sqrt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_sqrt.c&lang=ru#line-44)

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

**Форма вызова [`f128_sub`](../number.lm2#L13185):**

```lm2
number\float\softfloat\f128_sub(input_arg1 input_arg2)
```

**Реализация C:** [f128_sub.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_sub.c&lang=ru#line-43)

Источник: [softfloat.h:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-326) · [Адаптер LMX: number.lm2:13155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13155) · [f128_sub.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_sub.c&lang=ru#line-43)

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

**Форма вызова [`f128_to_extF80`](../number.lm2#L13245):**

```lm2
number\float\softfloat\f128_to_extF80(input_arg1)
```

**Реализация C:** [f128_to_extF80.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_extF80.c&lang=ru#line-44)

Источник: [softfloat.h:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-323) · [Адаптер LMX: number.lm2:13240](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13240) · [f128_to_extF80.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_extF80.c&lang=ru#line-44)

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

**Форма вызова [`f128_to_f16`](../number.lm2#L13254):**

```lm2
number\float\softfloat\f128_to_f16(input_arg1)
```

<a id="worked-capi_1cba2a4a0bb6c817"></a>
**Пример на LMX · `f128_to_f16`**

Соберём входные данные для `f128_to_f16` в одном описании метода.

```lm2
ReadF128ToF16:
    inputFloat128T1 :number\float\softfloat\float128_t
    return: number\float\softfloat\float16_t
    run:
        return: number\float\softfloat\f128_to_f16(inputFloat128T1)
```

При вызове `run` получим значение типа `float16_t`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [f128_to_f16.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_f16.c&lang=ru#line-44)

Источник: [softfloat.h:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-320) · [Адаптер LMX: number.lm2:13249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13249) · [f128_to_f16.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_f16.c&lang=ru#line-44)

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

**Форма вызова [`f128_to_f32`](../number.lm2#L13263):**

```lm2
number\float\softfloat\f128_to_f32(input_arg1)
```

**Реализация C:** [f128_to_f32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_f32.c&lang=ru#line-44)

Источник: [softfloat.h:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-321) · [Адаптер LMX: number.lm2:13258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13258) · [f128_to_f32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_f32.c&lang=ru#line-44)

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

**Форма вызова [`f128_to_f64`](../number.lm2#L13272):**

```lm2
number\float\softfloat\f128_to_f64(input_arg1)
```

**Реализация C:** [f128_to_f64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_f64.c&lang=ru#line-44)

Источник: [softfloat.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-322) · [Адаптер LMX: number.lm2:13267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13267) · [f128_to_f64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_f64.c&lang=ru#line-44)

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

**Форма вызова [`f128_to_i32`](../number.lm2#L13976):**

```lm2
number\float\softfloat\f128_to_i32(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [f128_to_i32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i32.c&lang=ru#line-44)

Источник: [softfloat.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-314) · [Адаптер LMX: number.lm2:13967](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13967) · [f128_to_i32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i32.c&lang=ru#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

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

**Форма вызова [`f128_to_i32_r_minMag`](../number.lm2#L13916):**

```lm2
number\float\softfloat\f128_to_i32_r_minMag(input_arg1 input_arg2)
```

**Реализация C:** [f128_to_i32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i32_r_minMag.c&lang=ru#line-44)

Источник: [softfloat.h:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-318) · [Адаптер LMX: number.lm2:13909](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13909) · [f128_to_i32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i32_r_minMag.c&lang=ru#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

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

**Форма вызова [`f128_to_i64`](../number.lm2#L13989):**

```lm2
number\float\softfloat\f128_to_i64(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [f128_to_i64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i64.c&lang=ru#line-44)

Источник: [softfloat.h:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-315) · [Адаптер LMX: number.lm2:13980](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13980) · [f128_to_i64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i64.c&lang=ru#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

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

**Форма вызова [`f128_to_i64_r_minMag`](../number.lm2#L13927):**

```lm2
number\float\softfloat\f128_to_i64_r_minMag(input_arg1 input_arg2)
```

**Реализация C:** [f128_to_i64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i64_r_minMag.c&lang=ru#line-44)

Источник: [softfloat.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-319) · [Адаптер LMX: number.lm2:13920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13920) · [f128_to_i64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_i64_r_minMag.c&lang=ru#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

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

**Форма вызова [`f128_to_ui32`](../number.lm2#L14002):**

```lm2
number\float\softfloat\f128_to_ui32(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [f128_to_ui32.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui32.c&lang=ru#line-45)

Источник: [softfloat.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-312) · [Адаптер LMX: number.lm2:13993](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13993) · [f128_to_ui32.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui32.c&lang=ru#line-45) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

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

**Форма вызова [`f128_to_ui32_r_minMag`](../number.lm2#L13938):**

```lm2
number\float\softfloat\f128_to_ui32_r_minMag(input_arg1 input_arg2)
```

**Реализация C:** [f128_to_ui32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui32_r_minMag.c&lang=ru#line-44)

Источник: [softfloat.h:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-316) · [Адаптер LMX: number.lm2:13931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13931) · [f128_to_ui32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui32_r_minMag.c&lang=ru#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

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

**Форма вызова [`f128_to_ui64`](../number.lm2#L14015):**

```lm2
number\float\softfloat\f128_to_ui64(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [f128_to_ui64.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui64.c&lang=ru#line-45)

Источник: [softfloat.h:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-313) · [Адаптер LMX: number.lm2:14006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14006) · [f128_to_ui64.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui64.c&lang=ru#line-45) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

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

**Форма вызова [`f128_to_ui64_r_minMag`](../number.lm2#L13949):**

```lm2
number\float\softfloat\f128_to_ui64_r_minMag(input_arg1 input_arg2)
```

**Реализация C:** [f128_to_ui64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui64_r_minMag.c&lang=ru#line-44)

Источник: [softfloat.h:317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-317) · [Адаптер LMX: number.lm2:13942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13942) · [f128_to_ui64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff128_to_ui64_r_minMag.c&lang=ru#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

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

**Форма вызова [`f16_add`](../number.lm2#L13301):**

```lm2
number\float\softfloat\f16_add(input_arg1 input_arg2)
```

<a id="worked-capi_5480714c999883ca"></a>
**Пример на LMX · `f16_add`**

Соберём входные данные для `f16_add` в одном описании метода.

```lm2
ReadF16Add:
    inputFloat16T1 :number\float\softfloat\float16_t
    inputFloat16T2 :number\float\softfloat\float16_t
    return: number\float\softfloat\float16_t
    run:
        return: number\float\softfloat\f16_add(inputFloat16T1 inputFloat16T2)
```

При вызове `run` получим значение типа `float16_t`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [f16_add.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_add.c&lang=ru#line-43)

Источник: [softfloat.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-157) · [Адаптер LMX: number.lm2:13295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13295) · [f16_add.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_add.c&lang=ru#line-43)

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

**Форма вызова [`f16_div`](../number.lm2#L13307):**

```lm2
number\float\softfloat\f16_div(input_arg1 input_arg2)
```

**Реализация C:** [f16_div.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_div.c&lang=ru#line-47)

Источник: [softfloat.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-161) · [Адаптер LMX: number.lm2:13295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13295) · [f16_div.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_div.c&lang=ru#line-47)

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

**Форма вызова [`f16_eq`](../number.lm2#L13346):**

```lm2
number\float\softfloat\f16_eq(input_arg1 input_arg2)
```

**Реализация C:** [f16_eq.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_eq.c&lang=ru#line-44)

Источник: [softfloat.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-164) · [Адаптер LMX: number.lm2:13340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13340) · [f16_eq.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_eq.c&lang=ru#line-44)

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

**Форма вызова [`f16_eq_signaling`](../number.lm2#L13352):**

```lm2
number\float\softfloat\f16_eq_signaling(input_arg1 input_arg2)
```

**Реализация C:** [f16_eq_signaling.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_eq_signaling.c&lang=ru#line-43)

Источник: [softfloat.h:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-167) · [Адаптер LMX: number.lm2:13340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13340) · [f16_eq_signaling.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_eq_signaling.c&lang=ru#line-43)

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

**Форма вызова [`f16_isSignalingNaN`](../number.lm2#L13421):**

```lm2
number\float\softfloat\f16_isSignalingNaN(input_arg1)
```

<a id="worked-capi_eeb4e8e65c25d83e"></a>
**Пример на LMX · `f16_isSignalingNaN`**

Сохраним ответ `f16_isSignalingNaN` и отметим его в счётчике истинных ответов.

```lm2
matches :int 0
flag :native_bool number\float\softfloat\f16_isSignalingNaN(inputFloat16T1)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

**Реализация C:** [f16_isSignalingNaN.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_isSignalingNaN.c&lang=ru#line-43)

Источник: [softfloat.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-170) · [Адаптер LMX: number.lm2:13416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13416) · [f16_isSignalingNaN.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_isSignalingNaN.c&lang=ru#line-43)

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

**Форма вызова [`f16_le`](../number.lm2#L13358):**

```lm2
number\float\softfloat\f16_le(input_arg1 input_arg2)
```

**Реализация C:** [f16_le.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_le.c&lang=ru#line-43)

Источник: [softfloat.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-165) · [Адаптер LMX: number.lm2:13340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13340) · [f16_le.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_le.c&lang=ru#line-43)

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

**Форма вызова [`f16_le_quiet`](../number.lm2#L13364):**

```lm2
number\float\softfloat\f16_le_quiet(input_arg1 input_arg2)
```

**Реализация C:** [f16_le_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_le_quiet.c&lang=ru#line-44)

Источник: [softfloat.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-168) · [Адаптер LMX: number.lm2:13340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13340) · [f16_le_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_le_quiet.c&lang=ru#line-44)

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

**Форма вызова [`f16_lt`](../number.lm2#L13370):**

```lm2
number\float\softfloat\f16_lt(input_arg1 input_arg2)
```

**Реализация C:** [f16_lt.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_lt.c&lang=ru#line-43)

Источник: [softfloat.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-166) · [Адаптер LMX: number.lm2:13340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13340) · [f16_lt.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_lt.c&lang=ru#line-43)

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

**Форма вызова [`f16_lt_quiet`](../number.lm2#L13376):**

```lm2
number\float\softfloat\f16_lt_quiet(input_arg1 input_arg2)
```

**Реализация C:** [f16_lt_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_lt_quiet.c&lang=ru#line-44)

Источник: [softfloat.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-169) · [Адаптер LMX: number.lm2:13340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13340) · [f16_lt_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_lt_quiet.c&lang=ru#line-44)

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

**Форма вызова [`f16_mul`](../number.lm2#L13313):**

```lm2
number\float\softfloat\f16_mul(input_arg1 input_arg2)
```

**Реализация C:** [f16_mul.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_mul.c&lang=ru#line-44)

Источник: [softfloat.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-159) · [Адаптер LMX: number.lm2:13295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13295) · [f16_mul.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_mul.c&lang=ru#line-44)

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

**Форма вызова [`f16_mulAdd`](../number.lm2#L13336):**

```lm2
number\float\softfloat\f16_mulAdd(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [f16_mulAdd.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_mulAdd.c&lang=ru#line-42)

Источник: [softfloat.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-160) · [Адаптер LMX: number.lm2:13329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13329) · [f16_mulAdd.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_mulAdd.c&lang=ru#line-42)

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

**Форма вызова [`f16_rem`](../number.lm2#L13319):**

```lm2
number\float\softfloat\f16_rem(input_arg1 input_arg2)
```

**Реализация C:** [f16_rem.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_rem.c&lang=ru#line-44)

Источник: [softfloat.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-162) · [Адаптер LMX: number.lm2:13295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13295) · [f16_rem.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_rem.c&lang=ru#line-44)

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

**Форма вызова [`f16_roundToInt`](../number.lm2#L14096):**

```lm2
number\float\softfloat\f16_roundToInt(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [f16_roundToInt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_roundToInt.c&lang=ru#line-44)

Источник: [softfloat.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-156) · [Адаптер LMX: number.lm2:14087](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14087) · [f16_roundToInt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_roundToInt.c&lang=ru#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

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

**Форма вызова [`f16_sqrt`](../number.lm2#L13291):**

```lm2
number\float\softfloat\f16_sqrt(input_arg1)
```

<a id="worked-capi_6c9d879d129b7849"></a>
**Пример на LMX · `f16_sqrt`**

Соберём входные данные для `f16_sqrt` в одном описании метода.

```lm2
ReadF16Sqrt:
    inputFloat16T1 :number\float\softfloat\float16_t
    return: number\float\softfloat\float16_t
    run:
        return: number\float\softfloat\f16_sqrt(inputFloat16T1)
```

При вызове `run` получим значение типа `float16_t`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [f16_sqrt.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_sqrt.c&lang=ru#line-47)

Источник: [softfloat.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-163) · [Адаптер LMX: number.lm2:13286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13286) · [f16_sqrt.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_sqrt.c&lang=ru#line-47)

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

**Форма вызова [`f16_sub`](../number.lm2#L13325):**

```lm2
number\float\softfloat\f16_sub(input_arg1 input_arg2)
```

**Реализация C:** [f16_sub.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_sub.c&lang=ru#line-43)

Источник: [softfloat.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-158) · [Адаптер LMX: number.lm2:13295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13295) · [f16_sub.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_sub.c&lang=ru#line-43)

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

**Форма вызова [`f16_to_extF80`](../number.lm2#L13385):**

```lm2
number\float\softfloat\f16_to_extF80(input_arg1)
```

**Реализация C:** [f16_to_extF80.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_extF80.c&lang=ru#line-44)

Источник: [softfloat.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-151) · [Адаптер LMX: number.lm2:13380](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13380) · [f16_to_extF80.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_extF80.c&lang=ru#line-44)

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

**Форма вызова [`f16_to_extF80M`](../number.lm2#L14071):**

```lm2
number\float\softfloat\f16_to_extF80M(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [f16_to_extF80M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_extF80M.c&lang=ru#line-46) · [f16_to_extF80M.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_extF80M.c&lang=ru#line-55)

Источник: [softfloat.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-154) · [Адаптер LMX: number.lm2:14065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14065) · [f16_to_extF80M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_extF80M.c&lang=ru#line-46)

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

**Форма вызова [`f16_to_f128`](../number.lm2#L13394):**

```lm2
number\float\softfloat\f16_to_f128(input_arg1)
```

**Реализация C:** [f16_to_f128.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f128.c&lang=ru#line-44)

Источник: [softfloat.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-152) · [Адаптер LMX: number.lm2:13389](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13389) · [f16_to_f128.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f128.c&lang=ru#line-44)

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

**Форма вызова [`f16_to_f128M`](../number.lm2#L14082):**

```lm2
number\float\softfloat\f16_to_f128M(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [f16_to_f128M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f128M.c&lang=ru#line-46) · [f16_to_f128M.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f128M.c&lang=ru#line-55)

Источник: [softfloat.h:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-155) · [Адаптер LMX: number.lm2:14076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14076) · [f16_to_f128M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f128M.c&lang=ru#line-46)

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

**Форма вызова [`f16_to_f32`](../number.lm2#L13403):**

```lm2
number\float\softfloat\f16_to_f32(input_arg1)
```

**Реализация C:** [f16_to_f32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f32.c&lang=ru#line-44)

Источник: [softfloat.h:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-148) · [Адаптер LMX: number.lm2:13398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13398) · [f16_to_f32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f32.c&lang=ru#line-44)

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

**Форма вызова [`f16_to_f64`](../number.lm2#L13412):**

```lm2
number\float\softfloat\f16_to_f64(input_arg1)
```

**Реализация C:** [f16_to_f64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f64.c&lang=ru#line-44)

Источник: [softfloat.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-149) · [Адаптер LMX: number.lm2:13407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13407) · [f16_to_f64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_f64.c&lang=ru#line-44)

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

**Форма вызова [`f16_to_i32`](../number.lm2#L14109):**

```lm2
number\float\softfloat\f16_to_i32(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [f16_to_i32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i32.c&lang=ru#line-44)

Источник: [softfloat.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-142) · [Адаптер LMX: number.lm2:14100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14100) · [f16_to_i32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i32.c&lang=ru#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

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

**Форма вызова [`f16_to_i32_r_minMag`](../number.lm2#L14027):**

```lm2
number\float\softfloat\f16_to_i32_r_minMag(input_arg1 input_arg2)
```

**Реализация C:** [f16_to_i32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i32_r_minMag.c&lang=ru#line-44)

Источник: [softfloat.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-146) · [Адаптер LMX: number.lm2:14020](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14020) · [f16_to_i32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i32_r_minMag.c&lang=ru#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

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

**Форма вызова [`f16_to_i64`](../number.lm2#L14122):**

```lm2
number\float\softfloat\f16_to_i64(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [f16_to_i64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i64.c&lang=ru#line-44)

Источник: [softfloat.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-143) · [Адаптер LMX: number.lm2:14113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14113) · [f16_to_i64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i64.c&lang=ru#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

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

**Форма вызова [`f16_to_i64_r_minMag`](../number.lm2#L14038):**

```lm2
number\float\softfloat\f16_to_i64_r_minMag(input_arg1 input_arg2)
```

**Реализация C:** [f16_to_i64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i64_r_minMag.c&lang=ru#line-44)

Источник: [softfloat.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-147) · [Адаптер LMX: number.lm2:14031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14031) · [f16_to_i64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_i64_r_minMag.c&lang=ru#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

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

**Форма вызова [`f16_to_ui32`](../number.lm2#L14135):**

```lm2
number\float\softfloat\f16_to_ui32(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [f16_to_ui32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui32.c&lang=ru#line-44)

Источник: [softfloat.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-140) · [Адаптер LMX: number.lm2:14126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14126) · [f16_to_ui32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui32.c&lang=ru#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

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

**Форма вызова [`f16_to_ui32_r_minMag`](../number.lm2#L14049):**

```lm2
number\float\softfloat\f16_to_ui32_r_minMag(input_arg1 input_arg2)
```

**Реализация C:** [f16_to_ui32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui32_r_minMag.c&lang=ru#line-44)

Источник: [softfloat.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-144) · [Адаптер LMX: number.lm2:14042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14042) · [f16_to_ui32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui32_r_minMag.c&lang=ru#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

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

**Форма вызова [`f16_to_ui64`](../number.lm2#L14148):**

```lm2
number\float\softfloat\f16_to_ui64(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [f16_to_ui64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui64.c&lang=ru#line-44)

Источник: [softfloat.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-141) · [Адаптер LMX: number.lm2:14139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14139) · [f16_to_ui64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui64.c&lang=ru#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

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

**Форма вызова [`f16_to_ui64_r_minMag`](../number.lm2#L14060):**

```lm2
number\float\softfloat\f16_to_ui64_r_minMag(input_arg1 input_arg2)
```

**Реализация C:** [f16_to_ui64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui64_r_minMag.c&lang=ru#line-44)

Источник: [softfloat.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-145) · [Адаптер LMX: number.lm2:14053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14053) · [f16_to_ui64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff16_to_ui64_r_minMag.c&lang=ru#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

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

**Форма вызова [`f32_add`](../number.lm2#L13441):**

```lm2
number\float\softfloat\f32_add(input_arg1 input_arg2)
```

<a id="worked-capi_1c243ee297004c7e"></a>
**Пример на LMX · `f32_add`**

Соберём входные данные для `f32_add` в одном описании метода.

```lm2
ReadF32Add:
    inputFloat32T1 :number\float\softfloat\float32_t
    inputFloat32T2 :number\float\softfloat\float32_t
    return: number\float\softfloat\float32_t
    run:
        return: number\float\softfloat\f32_add(inputFloat32T1 inputFloat32T2)
```

При вызове `run` получим значение типа `float32_t`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [f32_add.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_add.c&lang=ru#line-43)

Источник: [softfloat.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-192) · [Адаптер LMX: number.lm2:13435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13435) · [f32_add.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_add.c&lang=ru#line-43)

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

**Форма вызова [`f32_div`](../number.lm2#L13447):**

```lm2
number\float\softfloat\f32_div(input_arg1 input_arg2)
```

**Реализация C:** [f32_div.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_div.c&lang=ru#line-44)

Источник: [softfloat.h:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-196) · [Адаптер LMX: number.lm2:13435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13435) · [f32_div.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_div.c&lang=ru#line-44)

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

**Форма вызова [`f32_eq`](../number.lm2#L13486):**

```lm2
number\float\softfloat\f32_eq(input_arg1 input_arg2)
```

**Реализация C:** [f32_eq.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_eq.c&lang=ru#line-44)

Источник: [softfloat.h:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-199) · [Адаптер LMX: number.lm2:13480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13480) · [f32_eq.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_eq.c&lang=ru#line-44)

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

**Форма вызова [`f32_eq_signaling`](../number.lm2#L13492):**

```lm2
number\float\softfloat\f32_eq_signaling(input_arg1 input_arg2)
```

**Реализация C:** [f32_eq_signaling.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_eq_signaling.c&lang=ru#line-43)

Источник: [softfloat.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-202) · [Адаптер LMX: number.lm2:13480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13480) · [f32_eq_signaling.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_eq_signaling.c&lang=ru#line-43)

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

**Форма вызова [`f32_isSignalingNaN`](../number.lm2#L13561):**

```lm2
number\float\softfloat\f32_isSignalingNaN(input_arg1)
```

<a id="worked-capi_85f75ff6579b686d"></a>
**Пример на LMX · `f32_isSignalingNaN`**

Сохраним ответ `f32_isSignalingNaN` и отметим его в счётчике истинных ответов.

```lm2
matches :int 0
flag :native_bool number\float\softfloat\f32_isSignalingNaN(inputFloat32T1)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

**Реализация C:** [f32_isSignalingNaN.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_isSignalingNaN.c&lang=ru#line-43)

Источник: [softfloat.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-205) · [Адаптер LMX: number.lm2:13556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13556) · [f32_isSignalingNaN.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_isSignalingNaN.c&lang=ru#line-43)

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

**Форма вызова [`f32_le`](../number.lm2#L13498):**

```lm2
number\float\softfloat\f32_le(input_arg1 input_arg2)
```

**Реализация C:** [f32_le.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_le.c&lang=ru#line-43)

Источник: [softfloat.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-200) · [Адаптер LMX: number.lm2:13480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13480) · [f32_le.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_le.c&lang=ru#line-43)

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

**Форма вызова [`f32_le_quiet`](../number.lm2#L13504):**

```lm2
number\float\softfloat\f32_le_quiet(input_arg1 input_arg2)
```

**Реализация C:** [f32_le_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_le_quiet.c&lang=ru#line-44)

Источник: [softfloat.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-203) · [Адаптер LMX: number.lm2:13480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13480) · [f32_le_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_le_quiet.c&lang=ru#line-44)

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

**Форма вызова [`f32_lt`](../number.lm2#L13510):**

```lm2
number\float\softfloat\f32_lt(input_arg1 input_arg2)
```

**Реализация C:** [f32_lt.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_lt.c&lang=ru#line-43)

Источник: [softfloat.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-201) · [Адаптер LMX: number.lm2:13480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13480) · [f32_lt.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_lt.c&lang=ru#line-43)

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

**Форма вызова [`f32_lt_quiet`](../number.lm2#L13516):**

```lm2
number\float\softfloat\f32_lt_quiet(input_arg1 input_arg2)
```

**Реализация C:** [f32_lt_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_lt_quiet.c&lang=ru#line-44)

Источник: [softfloat.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-204) · [Адаптер LMX: number.lm2:13480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13480) · [f32_lt_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_lt_quiet.c&lang=ru#line-44)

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

**Форма вызова [`f32_mul`](../number.lm2#L13453):**

```lm2
number\float\softfloat\f32_mul(input_arg1 input_arg2)
```

**Реализация C:** [f32_mul.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_mul.c&lang=ru#line-44)

Источник: [softfloat.h:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-194) · [Адаптер LMX: number.lm2:13435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13435) · [f32_mul.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_mul.c&lang=ru#line-44)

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

**Форма вызова [`f32_mulAdd`](../number.lm2#L13476):**

```lm2
number\float\softfloat\f32_mulAdd(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [f32_mulAdd.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_mulAdd.c&lang=ru#line-42)

Источник: [softfloat.h:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-195) · [Адаптер LMX: number.lm2:13469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13469) · [f32_mulAdd.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_mulAdd.c&lang=ru#line-42)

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

**Форма вызова [`f32_rem`](../number.lm2#L13459):**

```lm2
number\float\softfloat\f32_rem(input_arg1 input_arg2)
```

**Реализация C:** [f32_rem.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_rem.c&lang=ru#line-44)

Источник: [softfloat.h:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-197) · [Адаптер LMX: number.lm2:13435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13435) · [f32_rem.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_rem.c&lang=ru#line-44)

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

**Форма вызова [`f32_roundToInt`](../number.lm2#L14229):**

```lm2
number\float\softfloat\f32_roundToInt(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [f32_roundToInt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_roundToInt.c&lang=ru#line-44)

Источник: [softfloat.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-191) · [Адаптер LMX: number.lm2:14220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14220) · [f32_roundToInt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_roundToInt.c&lang=ru#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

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

**Форма вызова [`f32_sqrt`](../number.lm2#L13431):**

```lm2
number\float\softfloat\f32_sqrt(input_arg1)
```

**Реализация C:** [f32_sqrt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_sqrt.c&lang=ru#line-44)

Источник: [softfloat.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-198) · [Адаптер LMX: number.lm2:13426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13426) · [f32_sqrt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_sqrt.c&lang=ru#line-44)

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

**Форма вызова [`f32_sub`](../number.lm2#L13465):**

```lm2
number\float\softfloat\f32_sub(input_arg1 input_arg2)
```

**Реализация C:** [f32_sub.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_sub.c&lang=ru#line-43)

Источник: [softfloat.h:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-193) · [Адаптер LMX: number.lm2:13435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13435) · [f32_sub.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_sub.c&lang=ru#line-43)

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

**Форма вызова [`f32_to_extF80`](../number.lm2#L13525):**

```lm2
number\float\softfloat\f32_to_extF80(input_arg1)
```

**Реализация C:** [f32_to_extF80.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_extF80.c&lang=ru#line-44)

Источник: [softfloat.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-186) · [Адаптер LMX: number.lm2:13520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13520) · [f32_to_extF80.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_extF80.c&lang=ru#line-44)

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

**Форма вызова [`f32_to_extF80M`](../number.lm2#L14204):**

```lm2
number\float\softfloat\f32_to_extF80M(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [f32_to_extF80M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_extF80M.c&lang=ru#line-46) · [f32_to_extF80M.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_extF80M.c&lang=ru#line-55)

Источник: [softfloat.h:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-189) · [Адаптер LMX: number.lm2:14198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14198) · [f32_to_extF80M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_extF80M.c&lang=ru#line-46)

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

**Форма вызова [`f32_to_f128`](../number.lm2#L13534):**

```lm2
number\float\softfloat\f32_to_f128(input_arg1)
```

**Реализация C:** [f32_to_f128.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f128.c&lang=ru#line-44)

Источник: [softfloat.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-187) · [Адаптер LMX: number.lm2:13529](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13529) · [f32_to_f128.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f128.c&lang=ru#line-44)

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

**Форма вызова [`f32_to_f128M`](../number.lm2#L14215):**

```lm2
number\float\softfloat\f32_to_f128M(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [f32_to_f128M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f128M.c&lang=ru#line-46) · [f32_to_f128M.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f128M.c&lang=ru#line-55)

Источник: [softfloat.h:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-190) · [Адаптер LMX: number.lm2:14209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14209) · [f32_to_f128M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f128M.c&lang=ru#line-46)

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

**Форма вызова [`f32_to_f16`](../number.lm2#L13543):**

```lm2
number\float\softfloat\f32_to_f16(input_arg1)
```

<a id="worked-capi_28aad585384401b0"></a>
**Пример на LMX · `f32_to_f16`**

Соберём входные данные для `f32_to_f16` в одном описании метода.

```lm2
ReadF32ToF16:
    inputFloat32T1 :number\float\softfloat\float32_t
    return: number\float\softfloat\float16_t
    run:
        return: number\float\softfloat\f32_to_f16(inputFloat32T1)
```

При вызове `run` получим значение типа `float16_t`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [f32_to_f16.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f16.c&lang=ru#line-44)

Источник: [softfloat.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-183) · [Адаптер LMX: number.lm2:13538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13538) · [f32_to_f16.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f16.c&lang=ru#line-44)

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

**Форма вызова [`f32_to_f64`](../number.lm2#L13552):**

```lm2
number\float\softfloat\f32_to_f64(input_arg1)
```

**Реализация C:** [f32_to_f64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f64.c&lang=ru#line-44)

Источник: [softfloat.h:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-184) · [Адаптер LMX: number.lm2:13547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13547) · [f32_to_f64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_f64.c&lang=ru#line-44)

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

**Форма вызова [`f32_to_i32`](../number.lm2#L14242):**

```lm2
number\float\softfloat\f32_to_i32(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [f32_to_i32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i32.c&lang=ru#line-44)

Источник: [softfloat.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-177) · [Адаптер LMX: number.lm2:14233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14233) · [f32_to_i32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i32.c&lang=ru#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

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

**Форма вызова [`f32_to_i32_r_minMag`](../number.lm2#L14160):**

```lm2
number\float\softfloat\f32_to_i32_r_minMag(input_arg1 input_arg2)
```

**Реализация C:** [f32_to_i32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i32_r_minMag.c&lang=ru#line-44)

Источник: [softfloat.h:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-181) · [Адаптер LMX: number.lm2:14153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14153) · [f32_to_i32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i32_r_minMag.c&lang=ru#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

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

**Форма вызова [`f32_to_i64`](../number.lm2#L14255):**

```lm2
number\float\softfloat\f32_to_i64(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [f32_to_i64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i64.c&lang=ru#line-44)

Источник: [softfloat.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-178) · [Адаптер LMX: number.lm2:14246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14246) · [f32_to_i64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i64.c&lang=ru#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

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

**Форма вызова [`f32_to_i64_r_minMag`](../number.lm2#L14171):**

```lm2
number\float\softfloat\f32_to_i64_r_minMag(input_arg1 input_arg2)
```

**Реализация C:** [f32_to_i64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i64_r_minMag.c&lang=ru#line-44)

Источник: [softfloat.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-182) · [Адаптер LMX: number.lm2:14164](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14164) · [f32_to_i64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_i64_r_minMag.c&lang=ru#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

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

**Форма вызова [`f32_to_ui32`](../number.lm2#L14268):**

```lm2
number\float\softfloat\f32_to_ui32(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [f32_to_ui32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui32.c&lang=ru#line-44)

Источник: [softfloat.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-175) · [Адаптер LMX: number.lm2:14259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14259) · [f32_to_ui32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui32.c&lang=ru#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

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

**Форма вызова [`f32_to_ui32_r_minMag`](../number.lm2#L14182):**

```lm2
number\float\softfloat\f32_to_ui32_r_minMag(input_arg1 input_arg2)
```

**Реализация C:** [f32_to_ui32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui32_r_minMag.c&lang=ru#line-44)

Источник: [softfloat.h:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-179) · [Адаптер LMX: number.lm2:14175](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14175) · [f32_to_ui32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui32_r_minMag.c&lang=ru#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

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

**Форма вызова [`f32_to_ui64`](../number.lm2#L14281):**

```lm2
number\float\softfloat\f32_to_ui64(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [f32_to_ui64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui64.c&lang=ru#line-44)

Источник: [softfloat.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-176) · [Адаптер LMX: number.lm2:14272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14272) · [f32_to_ui64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui64.c&lang=ru#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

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

**Форма вызова [`f32_to_ui64_r_minMag`](../number.lm2#L14193):**

```lm2
number\float\softfloat\f32_to_ui64_r_minMag(input_arg1 input_arg2)
```

**Реализация C:** [f32_to_ui64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui64_r_minMag.c&lang=ru#line-44)

Источник: [softfloat.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-180) · [Адаптер LMX: number.lm2:14186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14186) · [f32_to_ui64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff32_to_ui64_r_minMag.c&lang=ru#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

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

**Форма вызова [`f64_add`](../number.lm2#L13581):**

```lm2
number\float\softfloat\f64_add(input_arg1 input_arg2)
```

<a id="worked-capi_6be15be8fda95332"></a>
**Пример на LMX · `f64_add`**

Соберём входные данные для `f64_add` в одном описании метода.

```lm2
ReadF64Add:
    inputFloat64T1 :number\float\softfloat\float64_t
    inputFloat64T2 :number\float\softfloat\float64_t
    return: number\float\softfloat\float64_t
    run:
        return: number\float\softfloat\f64_add(inputFloat64T1 inputFloat64T2)
```

При вызове `run` получим значение типа `float64_t`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [f64_add.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_add.c&lang=ru#line-43)

Источник: [softfloat.h:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-227) · [Адаптер LMX: number.lm2:13575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13575) · [f64_add.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_add.c&lang=ru#line-43)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)

<a id="scenario-more_science_ieee_addition_flags"></a>
**Точное сложение и флаг округления IEEE 754**

Сложим 1.5 и 2.25 в программном формате binary64. Затем сложим 1 и 2⁻⁵³ при округлении к ближайшему чётному: это ровно середина между соседними числами.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/extensions/numeric_extra_softfloat.lm2"

IeeeAdditionFlags:
    return: int
    run:
        uint_fast8_t:
            old_mode := SoftFloatNative\roundingMode()
            old_flags := SoftFloatNative\exceptionFlags()
        SoftFloatNative\setRoundingMode(SoftFloatNative\roundToNearestEven())
        SoftFloatNative\setExceptionFlags(0)
        number\float\softfloat\float64_t: a b
        a\v := 0x3ff8000000000000
        b\v := 0x4002000000000000
        sum :number\float\softfloat\float64_t number\float\f64_add(a b)
        Standard\assert(sum\v = 0x400e000000000000 && SoftFloatNative\exceptionFlags() = 0)
        a\v := 0x3ff0000000000000
        b\v := 0x3ca0000000000000
        sum := number\float\f64_add(a b)
        Standard\assert(sum\v = a\v && SoftFloatNative\exceptionFlags() = SoftFloatNative\inexactFlag())
        SoftFloatNative\setRoundingMode(old_mode)
        SoftFloatNative\setExceptionFlags(old_flags)
        Standard\puts("binary64: 1.5 + 2.25 = 3.75; 1 + 2^-53 rounds to 1 with Inexact")
        return: 0
```

Первое сложение даёт 3.75 без исключений. Второе округляется к 1 и устанавливает флаг Inexact; прежние режим и флаги восстанавливаются.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_ieee_addition_flags.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_ieee_addition_flags.lm3&lang=ru&ref=main#line-1)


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

**Форма вызова [`f64_div`](../number.lm2#L13587):**

```lm2
number\float\softfloat\f64_div(input_arg1 input_arg2)
```

**Реализация C:** [f64_div.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_div.c&lang=ru#line-44)

Источник: [softfloat.h:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-231) · [Адаптер LMX: number.lm2:13575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13575) · [f64_div.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_div.c&lang=ru#line-44)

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

**Форма вызова [`f64_eq`](../number.lm2#L13626):**

```lm2
number\float\softfloat\f64_eq(input_arg1 input_arg2)
```

**Реализация C:** [f64_eq.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_eq.c&lang=ru#line-44)

Источник: [softfloat.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-234) · [Адаптер LMX: number.lm2:13620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13620) · [f64_eq.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_eq.c&lang=ru#line-44)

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

**Форма вызова [`f64_eq_signaling`](../number.lm2#L13632):**

```lm2
number\float\softfloat\f64_eq_signaling(input_arg1 input_arg2)
```

**Реализация C:** [f64_eq_signaling.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_eq_signaling.c&lang=ru#line-43)

Источник: [softfloat.h:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-237) · [Адаптер LMX: number.lm2:13620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13620) · [f64_eq_signaling.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_eq_signaling.c&lang=ru#line-43)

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

**Форма вызова [`f64_isSignalingNaN`](../number.lm2#L13701):**

```lm2
number\float\softfloat\f64_isSignalingNaN(input_arg1)
```

<a id="worked-capi_4e35b65da2f7a2ec"></a>
**Пример на LMX · `f64_isSignalingNaN`**

Сохраним ответ `f64_isSignalingNaN` и отметим его в счётчике истинных ответов.

```lm2
matches :int 0
flag :native_bool number\float\softfloat\f64_isSignalingNaN(inputFloat64T1)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

**Реализация C:** [f64_isSignalingNaN.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_isSignalingNaN.c&lang=ru#line-43)

Источник: [softfloat.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-240) · [Адаптер LMX: number.lm2:13696](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13696) · [f64_isSignalingNaN.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_isSignalingNaN.c&lang=ru#line-43)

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

**Форма вызова [`f64_le`](../number.lm2#L13638):**

```lm2
number\float\softfloat\f64_le(input_arg1 input_arg2)
```

**Реализация C:** [f64_le.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_le.c&lang=ru#line-43)

Источник: [softfloat.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-235) · [Адаптер LMX: number.lm2:13620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13620) · [f64_le.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_le.c&lang=ru#line-43)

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

**Форма вызова [`f64_le_quiet`](../number.lm2#L13644):**

```lm2
number\float\softfloat\f64_le_quiet(input_arg1 input_arg2)
```

**Реализация C:** [f64_le_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_le_quiet.c&lang=ru#line-44)

Источник: [softfloat.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-238) · [Адаптер LMX: number.lm2:13620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13620) · [f64_le_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_le_quiet.c&lang=ru#line-44)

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

**Форма вызова [`f64_lt`](../number.lm2#L13650):**

```lm2
number\float\softfloat\f64_lt(input_arg1 input_arg2)
```

**Реализация C:** [f64_lt.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_lt.c&lang=ru#line-43)

Источник: [softfloat.h:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-236) · [Адаптер LMX: number.lm2:13620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13620) · [f64_lt.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_lt.c&lang=ru#line-43)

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

**Форма вызова [`f64_lt_quiet`](../number.lm2#L13656):**

```lm2
number\float\softfloat\f64_lt_quiet(input_arg1 input_arg2)
```

**Реализация C:** [f64_lt_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_lt_quiet.c&lang=ru#line-44)

Источник: [softfloat.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-239) · [Адаптер LMX: number.lm2:13620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13620) · [f64_lt_quiet.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_lt_quiet.c&lang=ru#line-44)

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

**Форма вызова [`f64_mul`](../number.lm2#L13593):**

```lm2
number\float\softfloat\f64_mul(input_arg1 input_arg2)
```

**Реализация C:** [f64_mul.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_mul.c&lang=ru#line-44)

Источник: [softfloat.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-229) · [Адаптер LMX: number.lm2:13575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13575) · [f64_mul.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_mul.c&lang=ru#line-44)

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

**Форма вызова [`f64_mulAdd`](../number.lm2#L13616):**

```lm2
number\float\softfloat\f64_mulAdd(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [f64_mulAdd.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_mulAdd.c&lang=ru#line-42)

Источник: [softfloat.h:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-230) · [Адаптер LMX: number.lm2:13609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13609) · [f64_mulAdd.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_mulAdd.c&lang=ru#line-42)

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

**Форма вызова [`f64_rem`](../number.lm2#L13599):**

```lm2
number\float\softfloat\f64_rem(input_arg1 input_arg2)
```

**Реализация C:** [f64_rem.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_rem.c&lang=ru#line-44)

Источник: [softfloat.h:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-232) · [Адаптер LMX: number.lm2:13575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13575) · [f64_rem.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_rem.c&lang=ru#line-44)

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

**Форма вызова [`f64_roundToInt`](../number.lm2#L14362):**

```lm2
number\float\softfloat\f64_roundToInt(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [f64_roundToInt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_roundToInt.c&lang=ru#line-44)

Источник: [softfloat.h:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-226) · [Адаптер LMX: number.lm2:14353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14353) · [f64_roundToInt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_roundToInt.c&lang=ru#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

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

**Форма вызова [`f64_sqrt`](../number.lm2#L13571):**

```lm2
number\float\softfloat\f64_sqrt(input_arg1)
```

**Реализация C:** [f64_sqrt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_sqrt.c&lang=ru#line-44)

Источник: [softfloat.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-233) · [Адаптер LMX: number.lm2:13566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13566) · [f64_sqrt.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_sqrt.c&lang=ru#line-44)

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

**Форма вызова [`f64_sub`](../number.lm2#L13605):**

```lm2
number\float\softfloat\f64_sub(input_arg1 input_arg2)
```

**Реализация C:** [f64_sub.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_sub.c&lang=ru#line-43)

Источник: [softfloat.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-228) · [Адаптер LMX: number.lm2:13575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13575) · [f64_sub.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_sub.c&lang=ru#line-43)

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

**Форма вызова [`f64_to_extF80`](../number.lm2#L13665):**

```lm2
number\float\softfloat\f64_to_extF80(input_arg1)
```

**Реализация C:** [f64_to_extF80.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_extF80.c&lang=ru#line-44)

Источник: [softfloat.h:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-221) · [Адаптер LMX: number.lm2:13660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13660) · [f64_to_extF80.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_extF80.c&lang=ru#line-44)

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

**Форма вызова [`f64_to_extF80M`](../number.lm2#L14337):**

```lm2
number\float\softfloat\f64_to_extF80M(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [f64_to_extF80M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_extF80M.c&lang=ru#line-46) · [f64_to_extF80M.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_extF80M.c&lang=ru#line-55)

Источник: [softfloat.h:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-224) · [Адаптер LMX: number.lm2:14331](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14331) · [f64_to_extF80M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_extF80M.c&lang=ru#line-46)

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

**Форма вызова [`f64_to_f128`](../number.lm2#L13674):**

```lm2
number\float\softfloat\f64_to_f128(input_arg1)
```

**Реализация C:** [f64_to_f128.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f128.c&lang=ru#line-44)

Источник: [softfloat.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-222) · [Адаптер LMX: number.lm2:13669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13669) · [f64_to_f128.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f128.c&lang=ru#line-44)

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

**Форма вызова [`f64_to_f128M`](../number.lm2#L14348):**

```lm2
number\float\softfloat\f64_to_f128M(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [f64_to_f128M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f128M.c&lang=ru#line-46) · [f64_to_f128M.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f128M.c&lang=ru#line-55)

Источник: [softfloat.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-225) · [Адаптер LMX: number.lm2:14342](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14342) · [f64_to_f128M.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f128M.c&lang=ru#line-46)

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

**Форма вызова [`f64_to_f16`](../number.lm2#L13683):**

```lm2
number\float\softfloat\f64_to_f16(input_arg1)
```

<a id="worked-capi_daba76c8b437021a"></a>
**Пример на LMX · `f64_to_f16`**

Соберём входные данные для `f64_to_f16` в одном описании метода.

```lm2
ReadF64ToF16:
    inputFloat64T1 :number\float\softfloat\float64_t
    return: number\float\softfloat\float16_t
    run:
        return: number\float\softfloat\f64_to_f16(inputFloat64T1)
```

При вызове `run` получим значение типа `float16_t`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [f64_to_f16.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f16.c&lang=ru#line-44)

Источник: [softfloat.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-218) · [Адаптер LMX: number.lm2:13678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13678) · [f64_to_f16.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f16.c&lang=ru#line-44)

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

**Форма вызова [`f64_to_f32`](../number.lm2#L13692):**

```lm2
number\float\softfloat\f64_to_f32(input_arg1)
```

**Реализация C:** [f64_to_f32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f32.c&lang=ru#line-44)

Источник: [softfloat.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-219) · [Адаптер LMX: number.lm2:13687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13687) · [f64_to_f32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_f32.c&lang=ru#line-44)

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

**Форма вызова [`f64_to_i32`](../number.lm2#L14375):**

```lm2
number\float\softfloat\f64_to_i32(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [f64_to_i32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i32.c&lang=ru#line-44)

Источник: [softfloat.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-212) · [Адаптер LMX: number.lm2:14366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14366) · [f64_to_i32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i32.c&lang=ru#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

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

**Форма вызова [`f64_to_i32_r_minMag`](../number.lm2#L14293):**

```lm2
number\float\softfloat\f64_to_i32_r_minMag(input_arg1 input_arg2)
```

**Реализация C:** [f64_to_i32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i32_r_minMag.c&lang=ru#line-44)

Источник: [softfloat.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-216) · [Адаптер LMX: number.lm2:14286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14286) · [f64_to_i32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i32_r_minMag.c&lang=ru#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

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

**Форма вызова [`f64_to_i64`](../number.lm2#L14388):**

```lm2
number\float\softfloat\f64_to_i64(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [f64_to_i64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i64.c&lang=ru#line-44)

Источник: [softfloat.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-213) · [Адаптер LMX: number.lm2:14379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14379) · [f64_to_i64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i64.c&lang=ru#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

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

**Форма вызова [`f64_to_i64_r_minMag`](../number.lm2#L14304):**

```lm2
number\float\softfloat\f64_to_i64_r_minMag(input_arg1 input_arg2)
```

**Реализация C:** [f64_to_i64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i64_r_minMag.c&lang=ru#line-44)

Источник: [softfloat.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-217) · [Адаптер LMX: number.lm2:14297](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14297) · [f64_to_i64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_i64_r_minMag.c&lang=ru#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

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

**Форма вызова [`f64_to_ui32`](../number.lm2#L14401):**

```lm2
number\float\softfloat\f64_to_ui32(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [f64_to_ui32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui32.c&lang=ru#line-44)

Источник: [softfloat.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-210) · [Адаптер LMX: number.lm2:14392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14392) · [f64_to_ui32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui32.c&lang=ru#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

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

**Форма вызова [`f64_to_ui32_r_minMag`](../number.lm2#L14315):**

```lm2
number\float\softfloat\f64_to_ui32_r_minMag(input_arg1 input_arg2)
```

**Реализация C:** [f64_to_ui32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui32_r_minMag.c&lang=ru#line-44)

Источник: [softfloat.h:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-214) · [Адаптер LMX: number.lm2:14308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14308) · [f64_to_ui32_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui32_r_minMag.c&lang=ru#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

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

**Форма вызова [`f64_to_ui64`](../number.lm2#L14414):**

```lm2
number\float\softfloat\f64_to_ui64(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [f64_to_ui64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui64.c&lang=ru#line-44)

Источник: [softfloat.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-211) · [Адаптер LMX: number.lm2:14405](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14405) · [f64_to_ui64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui64.c&lang=ru#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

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

**Форма вызова [`f64_to_ui64_r_minMag`](../number.lm2#L14326):**

```lm2
number\float\softfloat\f64_to_ui64_r_minMag(input_arg1 input_arg2)
```

**Реализация C:** [f64_to_ui64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui64_r_minMag.c&lang=ru#line-44)

Источник: [softfloat.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-215) · [Адаптер LMX: number.lm2:14319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14319) · [f64_to_ui64_r_minMag.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Ff64_to_ui64_r_minMag.c&lang=ru#line-44) · [s_roundToI32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fs_roundToI32.c&lang=ru#line-88)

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

**Форма вызова [`i32_to_extF80`](../number.lm2#L13711):**

```lm2
number\float\softfloat\i32_to_extF80(input_arg1)
```

**Реализация C:** [i32_to_extF80.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_extF80.c&lang=ru#line-43)

Источник: [softfloat.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-122) · [Адаптер LMX: number.lm2:13706](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13706) · [i32_to_extF80.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_extF80.c&lang=ru#line-43)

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

**Форма вызова [`i32_to_extF80M`](../number.lm2#L14425):**

```lm2
number\float\softfloat\i32_to_extF80M(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [i32_to_extF80M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_extF80M.c&lang=ru#line-44) · [i32_to_extF80M.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_extF80M.c&lang=ru#line-53)

Источник: [softfloat.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-125) · [Адаптер LMX: number.lm2:14419](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14419) · [i32_to_extF80M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_extF80M.c&lang=ru#line-44)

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

**Форма вызова [`i32_to_f128`](../number.lm2#L13720):**

```lm2
number\float\softfloat\i32_to_f128(input_arg1)
```

**Реализация C:** [i32_to_f128.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f128.c&lang=ru#line-42)

Источник: [softfloat.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-123) · [Адаптер LMX: number.lm2:13715](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13715) · [i32_to_f128.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f128.c&lang=ru#line-42)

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

**Форма вызова [`i32_to_f128M`](../number.lm2#L14436):**

```lm2
number\float\softfloat\i32_to_f128M(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [i32_to_f128M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f128M.c&lang=ru#line-44) · [i32_to_f128M.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f128M.c&lang=ru#line-53)

Источник: [softfloat.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-126) · [Адаптер LMX: number.lm2:14430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14430) · [i32_to_f128M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f128M.c&lang=ru#line-44)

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

**Форма вызова [`i32_to_f16`](../number.lm2#L13729):**

```lm2
number\float\softfloat\i32_to_f16(input_arg1)
```

<a id="worked-capi_22bda176c9691dbc"></a>
**Пример на LMX · `i32_to_f16`**

Соберём входные данные для `i32_to_f16` в одном описании метода.

```lm2
ReadI32ToF16:
    inputInt32T1 :int32_t
    return: number\float\softfloat\float16_t
    run:
        return: number\float\softfloat\i32_to_f16(inputInt32T1)
```

При вызове `run` получим значение типа `float16_t`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [i32_to_f16.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f16.c&lang=ru#line-43)

Источник: [softfloat.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-118) · [Адаптер LMX: number.lm2:13724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13724) · [i32_to_f16.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f16.c&lang=ru#line-43)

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

**Форма вызова [`i32_to_f32`](../number.lm2#L13738):**

```lm2
number\float\softfloat\i32_to_f32(input_arg1)
```

**Реализация C:** [i32_to_f32.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f32.c&lang=ru#line-43)

Источник: [softfloat.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-119) · [Адаптер LMX: number.lm2:13733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13733) · [i32_to_f32.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f32.c&lang=ru#line-43)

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

**Форма вызова [`i32_to_f64`](../number.lm2#L13747):**

```lm2
number\float\softfloat\i32_to_f64(input_arg1)
```

**Реализация C:** [i32_to_f64.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f64.c&lang=ru#line-43)

Источник: [softfloat.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-120) · [Адаптер LMX: number.lm2:13742](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13742) · [i32_to_f64.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi32_to_f64.c&lang=ru#line-43)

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

**Форма вызова [`i64_to_extF80`](../number.lm2#L13757):**

```lm2
number\float\softfloat\i64_to_extF80(input_arg1)
```

**Реализация C:** [i64_to_extF80.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_extF80.c&lang=ru#line-43)

Источник: [softfloat.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-131) · [Адаптер LMX: number.lm2:13752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13752) · [i64_to_extF80.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_extF80.c&lang=ru#line-43)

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

**Форма вызова [`i64_to_extF80M`](../number.lm2#L14447):**

```lm2
number\float\softfloat\i64_to_extF80M(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [i64_to_extF80M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_extF80M.c&lang=ru#line-44) · [i64_to_extF80M.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_extF80M.c&lang=ru#line-53)

Источник: [softfloat.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-134) · [Адаптер LMX: number.lm2:14441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14441) · [i64_to_extF80M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_extF80M.c&lang=ru#line-44)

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

**Форма вызова [`i64_to_f128`](../number.lm2#L13766):**

```lm2
number\float\softfloat\i64_to_f128(input_arg1)
```

**Реализация C:** [i64_to_f128.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f128.c&lang=ru#line-42)

Источник: [softfloat.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-132) · [Адаптер LMX: number.lm2:13761](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13761) · [i64_to_f128.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f128.c&lang=ru#line-42)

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

**Форма вызова [`i64_to_f128M`](../number.lm2#L14458):**

```lm2
number\float\softfloat\i64_to_f128M(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [i64_to_f128M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f128M.c&lang=ru#line-44) · [i64_to_f128M.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f128M.c&lang=ru#line-53)

Источник: [softfloat.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-135) · [Адаптер LMX: number.lm2:14452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14452) · [i64_to_f128M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f128M.c&lang=ru#line-44)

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

**Форма вызова [`i64_to_f16`](../number.lm2#L13775):**

```lm2
number\float\softfloat\i64_to_f16(input_arg1)
```

**Реализация C:** [i64_to_f16.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f16.c&lang=ru#line-43)

Источник: [softfloat.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-127) · [Адаптер LMX: number.lm2:13770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13770) · [i64_to_f16.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f16.c&lang=ru#line-43)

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

**Форма вызова [`i64_to_f32`](../number.lm2#L13784):**

```lm2
number\float\softfloat\i64_to_f32(input_arg1)
```

**Реализация C:** [i64_to_f32.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f32.c&lang=ru#line-43)

Источник: [softfloat.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-128) · [Адаптер LMX: number.lm2:13779](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13779) · [i64_to_f32.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f32.c&lang=ru#line-43)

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

**Форма вызова [`i64_to_f64`](../number.lm2#L13793):**

```lm2
number\float\softfloat\i64_to_f64(input_arg1)
```

**Реализация C:** [i64_to_f64.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f64.c&lang=ru#line-43)

Источник: [softfloat.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-129) · [Адаптер LMX: number.lm2:13788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-13788) · [i64_to_f64.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fi64_to_f64.c&lang=ru#line-43)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)


<a id="method-capi_6c03e5dc42ae5b4e"></a>
## `softfloat_raiseFlags`

---------------------------------------------------------------------------- | Вызывает исключения, указанные `flags'. Floating-point traps can be | defined here if desired. It is currently not possible for such a trap | to substitute a result value. If traps are not implemented, this routine | should be simply `softfloat_exceptionFlags |= flags;'. ----------------------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `uint_fast8_t` | Флаги исключений арифметики с плавающей точкой, которые требуется установить. † |

```c
void softfloat_raiseFlags ( uint_fast8_t )
```

**Нативный результат:** `void`.

**Форма вызова [`softfloat_raiseFlags`](../number.lm2#L15123):**

```lm2
number\float\softfloat\softfloat_raiseFlags(input_arg1)
```

<a id="worked-capi_6c03e5dc42ae5b4e"></a>
**Пример на LMX · `softfloat_raiseFlags`**

Посчитаем вызовы `softfloat_raiseFlags` при обработке очередного элемента.

```lm2
if: hasItem
    number\float\softfloat\softfloat_raiseFlags(inputUintFast8T1)
    calls += 1
```

Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

**Реализация C:** [softfloat_raiseFlags.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2Fsoftfloat_raiseFlags.c&lang=ru#line-46)

Источник: [softfloat_raiseFlags.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2Fsoftfloat_raiseFlags.c&lang=ru#line-40) · [softfloat.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-95) · [Адаптер LMX: number.lm2:15116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15116) · [softfloat_raiseFlags.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2F8086-SSE%2Fsoftfloat_raiseFlags.c&lang=ru#line-46)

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

**Форма вызова [`ui32_to_extF80`](../number.lm2#L15029):**

```lm2
number\float\softfloat\ui32_to_extF80(input_arg1)
```

**Реализация C:** [ui32_to_extF80.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_extF80.c&lang=ru#line-42)

Источник: [softfloat.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-104) · [Адаптер LMX: number.lm2:15024](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15024) · [ui32_to_extF80.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_extF80.c&lang=ru#line-42)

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

**Форма вызова [`ui32_to_extF80M`](../number.lm2#L14832):**

```lm2
number\float\softfloat\ui32_to_extF80M(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [ui32_to_extF80M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_extF80M.c&lang=ru#line-44) · [ui32_to_extF80M.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_extF80M.c&lang=ru#line-53)

Источник: [softfloat.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-107) · [Адаптер LMX: number.lm2:14826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14826) · [ui32_to_extF80M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_extF80M.c&lang=ru#line-44)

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

**Форма вызова [`ui32_to_f128`](../number.lm2#L15038):**

```lm2
number\float\softfloat\ui32_to_f128(input_arg1)
```

**Реализация C:** [ui32_to_f128.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f128.c&lang=ru#line-42)

Источник: [softfloat.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-105) · [Адаптер LMX: number.lm2:15033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15033) · [ui32_to_f128.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f128.c&lang=ru#line-42)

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

**Форма вызова [`ui32_to_f128M`](../number.lm2#L14843):**

```lm2
number\float\softfloat\ui32_to_f128M(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [ui32_to_f128M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f128M.c&lang=ru#line-44) · [ui32_to_f128M.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f128M.c&lang=ru#line-53)

Источник: [softfloat.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-108) · [Адаптер LMX: number.lm2:14837](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14837) · [ui32_to_f128M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f128M.c&lang=ru#line-44)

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

**Форма вызова [`ui32_to_f16`](../number.lm2#L15047):**

```lm2
number\float\softfloat\ui32_to_f16(input_arg1)
```

**Реализация C:** [ui32_to_f16.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f16.c&lang=ru#line-42)

Источник: [softfloat.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-100) · [Адаптер LMX: number.lm2:15042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15042) · [ui32_to_f16.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f16.c&lang=ru#line-42)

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

**Форма вызова [`ui32_to_f32`](../number.lm2#L15056):**

```lm2
number\float\softfloat\ui32_to_f32(input_arg1)
```

**Реализация C:** [ui32_to_f32.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f32.c&lang=ru#line-42)

Источник: [softfloat.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-101) · [Адаптер LMX: number.lm2:15051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15051) · [ui32_to_f32.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f32.c&lang=ru#line-42)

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

**Форма вызова [`ui32_to_f64`](../number.lm2#L15065):**

```lm2
number\float\softfloat\ui32_to_f64(input_arg1)
```

**Реализация C:** [ui32_to_f64.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f64.c&lang=ru#line-42)

Источник: [softfloat.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-102) · [Адаптер LMX: number.lm2:15060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15060) · [ui32_to_f64.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui32_to_f64.c&lang=ru#line-42)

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

**Форма вызова [`ui64_to_extF80`](../number.lm2#L15075):**

```lm2
number\float\softfloat\ui64_to_extF80(input_arg1)
```

**Реализация C:** [ui64_to_extF80.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_extF80.c&lang=ru#line-42)

Источник: [softfloat.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-113) · [Адаптер LMX: number.lm2:15070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15070) · [ui64_to_extF80.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_extF80.c&lang=ru#line-42)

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

**Форма вызова [`ui64_to_extF80M`](../number.lm2#L14854):**

```lm2
number\float\softfloat\ui64_to_extF80M(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [ui64_to_extF80M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_extF80M.c&lang=ru#line-44) · [ui64_to_extF80M.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_extF80M.c&lang=ru#line-53)

Источник: [softfloat.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-116) · [Адаптер LMX: number.lm2:14848](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14848) · [ui64_to_extF80M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_extF80M.c&lang=ru#line-44)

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

**Форма вызова [`ui64_to_f128`](../number.lm2#L15084):**

```lm2
number\float\softfloat\ui64_to_f128(input_arg1)
```

**Реализация C:** [ui64_to_f128.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f128.c&lang=ru#line-42)

Источник: [softfloat.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-114) · [Адаптер LMX: number.lm2:15079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15079) · [ui64_to_f128.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f128.c&lang=ru#line-42)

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

**Форма вызова [`ui64_to_f128M`](../number.lm2#L14865):**

```lm2
number\float\softfloat\ui64_to_f128M(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [ui64_to_f128M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f128M.c&lang=ru#line-44) · [ui64_to_f128M.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f128M.c&lang=ru#line-53)

Источник: [softfloat.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-117) · [Адаптер LMX: number.lm2:14859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-14859) · [ui64_to_f128M.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f128M.c&lang=ru#line-44)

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

**Форма вызова [`ui64_to_f16`](../number.lm2#L15093):**

```lm2
number\float\softfloat\ui64_to_f16(input_arg1)
```

**Реализация C:** [ui64_to_f16.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f16.c&lang=ru#line-42)

Источник: [softfloat.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-109) · [Адаптер LMX: number.lm2:15088](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15088) · [ui64_to_f16.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f16.c&lang=ru#line-42)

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

**Форма вызова [`ui64_to_f32`](../number.lm2#L15102):**

```lm2
number\float\softfloat\ui64_to_f32(input_arg1)
```

**Реализация C:** [ui64_to_f32.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f32.c&lang=ru#line-42)

Источник: [softfloat.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-110) · [Адаптер LMX: number.lm2:15097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15097) · [ui64_to_f32.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f32.c&lang=ru#line-42)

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

**Форма вызова [`ui64_to_f64`](../number.lm2#L15111):**

```lm2
number\float\softfloat\ui64_to_f64(input_arg1)
```

**Реализация C:** [ui64_to_f64.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f64.c&lang=ru#line-42)

Источник: [softfloat.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Finclude%2Fsoftfloat.h&lang=ru#line-111) · [Адаптер LMX: number.lm2:15106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15106) · [ui64_to_f64.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsoftfloat%2Fsource%2Fui64_to_f64.c&lang=ru#line-42)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: IEEE 754](https://ru.wikipedia.org/wiki/IEEE_754) · [Исходники автора: softfloat](https://www.jhauser.us/arithmetic/SoftFloat.html)
