# base:decnumber — справка по методам

Закреплённая версия исходников: `3.68`. Лицензия: Лицензия ICU (ICU 1.8.1 и более поздние версии).

<a id="example"></a>
## Пример на LMX · `decContextTestSavedStatus`

В сохранённом состоянии десятичного вычисления выставлены биты 0 и 2. Их сумма равна 5. Маска 1 оставляет только младший бит.

```lm2
SavedFlag:
    return: uint32_t
    run:
        uint32_t: status := 5
        uint32_t: mask := 1
        return: number\decimal\decnumber\decContextTestSavedStatus(status mask)
```

Результат 1 подтверждает, что этот флаг установлен. Для проверки второго из установленных битов подойдёт маска 4.

[`decContextTestSavedStatus`](#method-capi_29b390a260c00729)

## Практические примеры

- [Точная сумма десятичных цен](#scenario-more_science_decimal_invoice)

## Примеры вызовов

[`decContextTestEndian`](#worked-capi_ccd6f7c45cce979e) · [`decContextTestStatus`](#worked-capi_fe75137035c1e9cb) · [`decDoubleCanonical`](#worked-capi_2eca16938b6c5ecc) · [`decDoubleClass`](#worked-capi_ac31d07fe619328e)

[`decDoubleOr`](#worked-capi_be3fc3537f6277f1) · [`decDoubleVersion`](#worked-capi_4f60a11ef1901a7d) · [`decDoubleZero`](#worked-capi_c75196c69b78055a) · [`decNumberClass`](#worked-capi_975d5892d3a7c2ba)

[`decNumberReduce`](#worked-capi_15cb34d884e11f88) · [`decNumberTrim`](#worked-capi_b489eb12714725c3) · [`decNumberZero`](#worked-capi_77e9bdf974669374) · [`decQuadCanonical`](#worked-capi_15e59e89f85bcd92)

[`decQuadClass`](#worked-capi_7c6b18ee2f4851bf) · [`decQuadOr`](#worked-capi_6c0bc4e5740f232e) · [`decQuadVersion`](#worked-capi_711a0c6df7239916) · [`decQuadZero`](#worked-capi_eff61ca56b0e4818)

[`decSingleVersion`](#worked-capi_d3220ab9fa421e28) · [`decSingleZero`](#worked-capi_db5a651b988da88e) · [`decimal128ToNumber`](#worked-capi_91a0d1217b142049) · [`decimal32Canonical`](#worked-capi_541414a139afa667)

[`decimal32IsCanonical`](#worked-capi_6a5b88abb3794986) · [`decimal32ToNumber`](#worked-capi_8efa091a8ee2e453) · [`decimal64ToNumber`](#worked-capi_2a15a16da9f5038a)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_e168a2c7676bcdcf"></a>
## `decContextClearStatus`

decContext подпрограммы

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decContext` | Контекст десятичной арифметики: точность, границы показателя, режим округления, маска trap и накопленные флаги состояний. † |
| `arg2` | `uint32_t` | Битовая маска состояний десятичной арифметики, которые сбрасываются. † |

**Тип результата LMX:** `@decContext`.

```c
extern decContext * decContextClearStatus ( decContext * , uint32_t )
```

**Нативный результат:** `decContext *`.

**Форма вызова [`decContextClearStatus`](../number.lm2#L4374):**

```lm2
number\decimal\decnumber\decContextClearStatus(input_arg1 input_arg2)
```

**Реализация C:** [decContext.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-54)

Источник: [decContext.h:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=ru#line-236) · [Адаптер LMX: number.lm2:4365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4365) · [decContext.h:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=ru#line-237) · [Адаптер LMX: number.lm2:4365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4365) · [decContext.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-54) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4365)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_b25d302a4f4d2d32"></a>
## `decContextDefault`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decContext` | Арифметический контекст для записи выбранного набора стандартных начальных настроек. † |
| `arg2` | `int32_t` | Набор настроек контекста: DEC_INIT_BASE либо DEC_INIT_DECIMAL32, DEC_INIT_DECIMAL64, DEC_INIT_DECIMAL128. † |

**Тип результата LMX:** `@decContext`.

```c
extern decContext * decContextDefault ( decContext * , int32_t )
```

**Нативный результат:** `decContext *`.

**Форма вызова [`decContextDefault`](../number.lm2#L4360):**

```lm2
number\decimal\decnumber\decContextDefault(input_arg1 input_arg2)
```

**Реализация C:** [decContext.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-72)

Источник: [decContext.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=ru#line-238) · [Адаптер LMX: number.lm2:4352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4352) · [decContext.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-72) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4352)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_d5e2cb9251bf7022"></a>
## `decContextGetRounding`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decContext` | Структура context, сведения о которой запрашиваются |

**Тип результата LMX:** `enum_rounding`.

```c
extern enum rounding decContextGetRounding ( decContext * )
```

**Нативный результат:** `enum rounding`.

**Форма вызова [`decContextGetRounding`](../number.lm2#L6461):**

```lm2
number\decimal\decnumber\decContextGetRounding(input_arg1)
```

**Реализация C:** [decContext.c:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-137)

Источник: [decContext.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=ru#line-239) · [Адаптер LMX: number.lm2:6456](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6456) · [decContext.c:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-132)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_674e4e21cf941e37"></a>
## `decContextGetStatus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decContext` | Структура context, сведения о которой запрашиваются |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t decContextGetStatus ( decContext * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`decContextGetStatus`](../number.lm2#L6470):**

```lm2
number\decimal\decnumber\decContextGetStatus(input_arg1)
```

**Реализация C:** [decContext.c:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-149)

Источник: [decContext.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=ru#line-240) · [Адаптер LMX: number.lm2:6465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6465) · [decContext.c:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-144)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_59fc33ed9502cdf6"></a>
## `decContextRestoreStatus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decContext` | Контекст десятичной арифметики: точность, границы показателя, режим округления, маска trap и накопленные флаги состояний. † |
| `arg2` | `uint32_t` | Сохранённые биты состояний, которыми заменяются позиции, выбранные mask. † |
| `arg3` | `uint32_t` | Битовая маска состояний десятичной арифметики, которые заменяются соответствующими битами newstatus. † |

**Тип результата LMX:** `@decContext`.

```c
extern decContext * decContextRestoreStatus ( decContext * , uint32_t , uint32_t )
```

**Нативный результат:** `decContext *`.

**Форма вызова [`decContextRestoreStatus`](../number.lm2#L4424):**

```lm2
number\decimal\decnumber\decContextRestoreStatus(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decContext.c:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-165)

Источник: [decContext.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=ru#line-241) · [Адаптер LMX: number.lm2:4414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4414) · [decContext.c:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-165) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4414)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_064ff5fc33edb5ac"></a>
## `decContextSaveStatus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decContext` | Контекст десятичной арифметики: точность, границы показателя, режим округления, маска trap и накопленные флаги состояний. † |
| `arg2` | `uint32_t` | Битовая маска состояний десятичной арифметики, которые сохраняются в возвращаемом слове. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t decContextSaveStatus ( decContext * , uint32_t )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`decContextSaveStatus`](../number.lm2#L4402):**

```lm2
number\decimal\decnumber\decContextSaveStatus(input_arg1 input_arg2)
```

**Реализация C:** [decContext.c:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-182)

Источник: [decContext.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=ru#line-242) · [Адаптер LMX: number.lm2:4394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4394) · [decContext.c:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-182) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4394)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_6fe45db96b355dd1"></a>
## `decContextSetRounding`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decContext` | Обновляемая структура context |
| `arg2` | `enum_rounding` | Значение, заменяющее текущий mode |

**Тип результата LMX:** `@decContext`.

```c
extern decContext * decContextSetRounding ( decContext * , enum rounding )
```

**Нативный результат:** `decContext *`.

**Форма вызова [`decContextSetRounding`](../number.lm2#L4347):**

```lm2
number\decimal\decnumber\decContextSetRounding(input_arg1 input_arg2)
```

**Реализация C:** [decContext.c:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-195)

Источник: [decContext.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=ru#line-243) · [Адаптер LMX: number.lm2:4340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4340) · [decContext.c:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-189) · [decContext.c:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-190)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_91c6a5d7ad010199"></a>
## `decContextSetStatus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decContext` | Контекст десятичной арифметики: точность, границы показателя, режим округления, маска trap и накопленные флаги состояний. † |
| `arg2` | `uint32_t` | Флаги состояний, добавляемые побитовым OR в status контекста; вариант без Quiet также вызывает включённые trap. † |

**Тип результата LMX:** `@decContext`.

```c
extern decContext * decContextSetStatus ( decContext * , uint32_t )
```

**Нативный результат:** `decContext *`.

**Форма вызова [`decContextSetStatus`](../number.lm2#L4382):**

```lm2
number\decimal\decnumber\decContextSetStatus(input_arg1 input_arg2)
```

**Реализация C:** [decContext.c:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-211)

Источник: [decContext.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=ru#line-244) · [Адаптер LMX: number.lm2:4365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4365) · [decContext.c:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-211) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4365)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_a5387950c4e0e44a"></a>
## `decContextSetStatusFromString`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decContext` | Обновляемая структура context |
| `arg2` | `const: @char` | String, точно совпадающая с одной из strings, возвращаемых decContextStatusToString |

**Тип результата LMX:** `@decContext`.

```c
extern decContext * decContextSetStatusFromString ( decContext * , const char * )
```

**Нативный результат:** `decContext *`.

**Форма вызова [`decContextSetStatusFromString`](../number.lm2#L4329):**

```lm2
number\decimal\decnumber\decContextSetStatusFromString(input_arg1 input_arg2)
```

**Реализация C:** [decContext.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-230)

Источник: [decContext.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=ru#line-245) · [Адаптер LMX: number.lm2:4322](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4322) · [decContext.c:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-219) · [decContext.c:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-220)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_d2bb62770d6c37c6"></a>
## `decContextSetStatusFromStringQuiet`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decContext` | Обновляемая структура context |
| `arg2` | `const: @char` | String, точно совпадающая с одной из strings, возвращаемых decContextStatusToString |

**Тип результата LMX:** `@decContext`.

```c
extern decContext * decContextSetStatusFromStringQuiet ( decContext * , const char * )
```

**Нативный результат:** `decContext *`.

**Форма вызова [`decContextSetStatusFromStringQuiet`](../number.lm2#L4335):**

```lm2
number\decimal\decnumber\decContextSetStatusFromStringQuiet(input_arg1 input_arg2)
```

**Реализация C:** [decContext.c:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-281)

Источник: [decContext.h:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=ru#line-246) · [Адаптер LMX: number.lm2:4322](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4322) · [decContext.c:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-270) · [decContext.c:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-271)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_1a94f002b7163f6e"></a>
## `decContextSetStatusQuiet`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decContext` | Контекст десятичной арифметики: точность, границы показателя, режим округления, маска trap и накопленные флаги состояний. † |
| `arg2` | `uint32_t` | Флаги состояний, добавляемые побитовым OR в status контекста; вариант без Quiet также вызывает включённые trap. † |

**Тип результата LMX:** `@decContext`.

```c
extern decContext * decContextSetStatusQuiet ( decContext * , uint32_t )
```

**Нативный результат:** `decContext *`.

**Форма вызова [`decContextSetStatusQuiet`](../number.lm2#L4390):**

```lm2
number\decimal\decnumber\decContextSetStatusQuiet(input_arg1 input_arg2)
```

**Реализация C:** [decContext.c:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-327)

Источник: [decContext.h:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=ru#line-247) · [Адаптер LMX: number.lm2:4365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4365) · [decContext.c:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-327) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4365)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_c71bc50fc8d7dca2"></a>
## `decContextStatusToString`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decContext` | Context с корректным полем status |

**Тип результата LMX:** `const: @char`.

```c
extern const char * decContextStatusToString ( const decContext * )
```

**Нативный результат:** `const char *`.

**Форма вызова [`decContextStatusToString`](../number.lm2#L6139):**

```lm2
number\decimal\decnumber\decContextStatusToString(input_arg1)
```

**Реализация C:** [decContext.c:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-339)

Источник: [decContext.h:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=ru#line-248) · [Адаптер LMX: number.lm2:6134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6134) · [decContext.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-334)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_ccd6f7c45cce979e"></a>
## `decContextTestEndian`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `uint8_t` | Значение 1 подавляет диагностику несовпадения порядка байтов; 0 разрешает её. † |

**Тип результата LMX:** `int32_t`.

```c
extern int32_t decContextTestEndian ( uint8_t )
```

**Нативный результат:** `int32_t`.

**Форма вызова [`decContextTestEndian`](../number.lm2#L6538):**

```lm2
number\decimal\decnumber\decContextTestEndian(input_arg1)
```

<a id="worked-capi_ccd6f7c45cce979e"></a>
**Пример на LMX · `decContextTestEndian`**

Сверим ответ `decContextTestEndian` с контрольным значением `expected` того же типа.

```lm2
int32_t: observed := number\decimal\decnumber\decContextTestEndian(inputUint8T1)
int: matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [decContext.c:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-377)

Источник: [decContext.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=ru#line-249) · [Адаптер LMX: number.lm2:6533](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6533) · [decContext.c:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-377) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6533](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6533)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_29b390a260c00729"></a>
## `decContextTestSavedStatus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `uint32_t` | Сохранённое слово состояний десятичной арифметики, выбранные биты которого проверяются. † |
| `arg2` | `uint32_t` | Битовая маска состояний десятичной арифметики, которые проверяются в oldstatus. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t decContextTestSavedStatus ( uint32_t , uint32_t )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`decContextTestSavedStatus`](../number.lm2#L6528):**

```lm2
number\decimal\decnumber\decContextTestSavedStatus(input_arg1 input_arg2)
```

**Реализация C:** [decContext.c:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-407)

Источник: [decContext.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=ru#line-250) · [Адаптер LMX: number.lm2:6521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6521) · [decContext.c:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-407) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6521)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_fe75137035c1e9cb"></a>
## `decContextTestStatus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decContext` | Контекст десятичной арифметики: точность, границы показателя, режим округления, маска trap и накопленные флаги состояний. † |
| `arg2` | `uint32_t` | Битовая маска состояний десятичной арифметики, которые проверяются. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t decContextTestStatus ( decContext * , uint32_t )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`decContextTestStatus`](../number.lm2#L4409):**

```lm2
number\decimal\decnumber\decContextTestStatus(input_arg1 input_arg2)
```

<a id="worked-capi_fe75137035c1e9cb"></a>
**Пример на LMX · `decContextTestStatus`**

Сверим ответ `decContextTestStatus` с контрольным значением `expected` того же типа.

```lm2
uint32_t: observed := number\decimal\decnumber\decContextTestStatus(inputDecContext1 inputUint32T2)
int: matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [decContext.c:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-421)

Источник: [decContext.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=ru#line-251) · [Адаптер LMX: number.lm2:4394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4394) · [decContext.c:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-421) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4394)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_8f521121c6d065f1"></a>
## `decContextZeroStatus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decContext` | Обновляемая структура context |

**Тип результата LMX:** `@decContext`.

```c
extern decContext * decContextZeroStatus ( decContext * )
```

**Нативный результат:** `decContext *`.

**Форма вызова [`decContextZeroStatus`](../number.lm2#L6452):**

```lm2
number\decimal\decnumber\decContextZeroStatus(input_arg1)
```

**Реализация C:** [decContext.c:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-433)

Источник: [decContext.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=ru#line-252) · [Адаптер LMX: number.lm2:6447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6447) · [decContext.c:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=ru#line-428)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_884790423f84e797"></a>
## `decDoubleAbs`

Вычислительный (результат — decDouble)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Получает canonicalized df со sign 0 |
| `arg2` | `const: @decDouble` | decFloat для операции abs |
| `arg3` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoubleAbs ( decDouble * , const decDouble * , decContext * )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoubleAbs`](../number.lm2#L4787):**

```lm2
number\decimal\decnumber\decDoubleAbs(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decBasic.c:1069 (decFloatAbs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1069)

Источник: [decDouble.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-82) · [Адаптер LMX: number.lm2:4777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4777) · [decDouble.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-83) · [Адаптер LMX: number.lm2:4777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4777) · [decBasic.c:1058](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1058) · [decDouble.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-69) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4777) · [decBasic.c:1059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1059) · [decBasic.c:1060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1060)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_36a4f31cea9c97bd"></a>
## `decDoubleAdd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Десятичный объект для записи округлённой суммы dfl и dfr. † |
| `arg2` | `const: @decDouble` | Левое (dfl) или правое (dfr) десятичное слагаемое. † |
| `arg3` | `const: @decDouble` | Левое (dfl) или правое (dfr) десятичное слагаемое. † |
| `arg4` | `@decContext` | Арифметический контекст с округлением и ограничениями формата, получающий флаги состояний операции. † |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoubleAdd ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoubleAdd`](../number.lm2#L4608):**

```lm2
number\decimal\decnumber\decDoubleAdd(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decBasic.c:1102 (decFloatAdd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1102)

Источник: [decDouble.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-84) · [Адаптер LMX: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:1102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1102) · [decDouble.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-72) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)

<a id="scenario-more_science_decimal_invoice"></a>
**Точная сумма десятичных цен**

Сложим цены 0,10 и 0,20 в десятичном формате decDouble. Контекст задаёт точность и правила округления.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/extensions/base_decnumber.lm2"

DecimalInvoice:
    return: int
    run:
        number\decimal\decnumber\decContext: ctx
        number\decimal\decnumber\decDouble: a
        number\decimal\decnumber\decDouble: b
        number\decimal\decnumber\decDouble: total
        [25]char: text
        number\decimal\decContextDefault(@ctx DecNumberNative\decimal64Context())
        number\decimal\decDoubleFromString(@a "0.10" @ctx)
        number\decimal\decDoubleFromString(@b "0.20" @ctx)
        number\decimal\decDoubleAdd(@total @a @b @ctx)
        number\decimal\decDoubleToString(@total @text[0])
        Standard\assert(Standard\strcmp(@text[0] "0.30") = 0)
        Standard\assert(ctx\status = 0)
        Standard\puts("decimal total = 0.30")
        return: 0
```

Получаем строку 0.30 без ошибки двоичного представления десятых; флаги контекста подтверждают точное вычисление.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_decimal_invoice.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_decimal_invoice.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_357b00c9585bd4e7"></a>
## `decDoubleAnd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Получает результат AND для dfl и dfr |
| `arg2` | `const: @decDouble` | Первый decFloat (lhs) |
| `arg3` | `const: @decDouble` | Второй decFloat (rhs) |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoubleAnd ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoubleAnd`](../number.lm2#L4616):**

```lm2
number\decimal\decnumber\decDoubleAnd(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decBasic.c:1582 (decFloatAnd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1582)

Источник: [decDouble.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-85) · [Адаптер LMX: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:1573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1573) · [decDouble.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-73) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:1574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1574) · [decBasic.c:1575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1575) · [decBasic.c:1576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1576)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_2eca16938b6c5ecc"></a>
## `decDoubleCanonical`

Копии

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Получает canonicalized df |
| `arg2` | `const: @decDouble` | decFloat для копирования и приведения к canonical form |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoubleCanonical ( decDouble * , const decDouble * )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoubleCanonical`](../number.lm2#L4527):**

```lm2
number\decimal\decnumber\decDoubleCanonical(input_arg1 input_arg2)
```

<a id="worked-capi_2eca16938b6c5ecc"></a>
**Пример на LMX · `decDoubleCanonical`**

Сохраним адрес, возвращённый `decDoubleCanonical`, и проверим его перед обращением к данным.

```lm2
@number\decimal\decnumber\decDouble: address := number\decimal\decnumber\decDoubleCanonical(inputDecDouble1 inputDecDouble2)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [decBasic.c:1611 (decFloatCanonical)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1611)

Источник: [decDouble.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-120) · [Адаптер LMX: number.lm2:4519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4519) · [decDouble.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-121) · [Адаптер LMX: number.lm2:4519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4519) · [decBasic.c:1605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1605) · [decDouble.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-107) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4519) · [decBasic.c:1606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1606)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_ac31d07fe619328e"></a>
## `decDoubleClass`

Невычислительный

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decDouble` | Проверяемый decFloat |

**Тип результата LMX:** `enum_decClass`.

```c
extern enum decClass decDoubleClass ( const decDouble * )
```

**Нативный результат:** `enum decClass`.

**Форма вызова [`decDoubleClass`](../number.lm2#L6170):**

```lm2
number\decimal\decnumber\decDoubleClass(input_arg1)
```

<a id="worked-capi_ac31d07fe619328e"></a>
**Пример на LMX · `decDoubleClass`**

Соберём входные данные для `decDoubleClass` в одном описании метода.

```lm2
ReadDecDoubleClass:
    const: @number\decimal\decnumber\decDouble: inputDecDouble1
    return: number\decimal\decnumber\enum_decClass
    run:
        return: number\decimal\decnumber\decDoubleClass(inputDecDouble1)
```

При вызове `run` получим значение типа `enum_decClass`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [decBasic.c:1621 (decFloatClass)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1621)

Источник: [decDouble.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-127) · [Адаптер LMX: number.lm2:6164](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6164) · [decDouble.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-128) · [Адаптер LMX: number.lm2:6164](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6164) · [decBasic.c:1618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1618) · [decDouble.c:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-114) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6164](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6164)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_58a8fdece990688d"></a>
## `decDoubleClassString`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decDouble` | Проверяемый decFloat |

**Тип результата LMX:** `const: @char`.

```c
extern const char * decDoubleClassString ( const decDouble * )
```

**Нативный результат:** `const char *`.

**Форма вызова [`decDoubleClassString`](../number.lm2#L6160):**

```lm2
number\decimal\decnumber\decDoubleClassString(input_arg1)
```

**Реализация C:** [decBasic.c:1653 (decFloatClassString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1653)

Источник: [decDouble.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-129) · [Адаптер LMX: number.lm2:6155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6155) · [decBasic.c:1650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1650) · [decDouble.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-117) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6155)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_e80856618a2dc53b"></a>
## `decDoubleCompare`

Сравнения

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Получает результат сравнения dfl и dfr |
| `arg2` | `const: @decDouble` | Первый decFloat (lhs) |
| `arg3` | `const: @decDouble` | Второй decFloat (rhs) |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoubleCompare ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoubleCompare`](../number.lm2#L4625):**

```lm2
number\decimal\decnumber\decDoubleCompare(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decBasic.c:1677 (decFloatCompare)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1677)

Источник: [decDouble.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-114) · [Адаптер LMX: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decDouble.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-115) · [Адаптер LMX: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:1671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1671) · [decDouble.c:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-101) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:1672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1672) · [decBasic.c:1673](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1673) · [decBasic.c:1674](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1674)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_e4a024fb58323a1a"></a>
## `decDoubleCompareSignal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Получает результат сравнения dfl и dfr |
| `arg2` | `const: @decDouble` | Первый decFloat (lhs) |
| `arg3` | `const: @decDouble` | Второй decFloat (rhs) |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoubleCompareSignal ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoubleCompareSignal`](../number.lm2#L4633):**

```lm2
number\decimal\decnumber\decDoubleCompareSignal(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decBasic.c:1701 (decFloatCompareSignal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1701)

Источник: [decDouble.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-116) · [Адаптер LMX: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:1695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1695) · [decDouble.c:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-104) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:1696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1696) · [decBasic.c:1697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1697) · [decBasic.c:1698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1698)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_df373fc79bf7b89b"></a>
## `decDoubleCompareTotal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Получает результат сравнения dfl и dfr |
| `arg2` | `const: @decDouble` | Первый decFloat (lhs) |
| `arg3` | `const: @decDouble` | Второй decFloat (rhs) |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoubleCompareTotal ( decDouble * , const decDouble * , const decDouble * )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoubleCompareTotal`](../number.lm2#L4559):**

```lm2
number\decimal\decnumber\decDoubleCompareTotal(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decBasic.c:1727 (decFloatCompareTotal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1727)

Источник: [decDouble.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-117) · [Адаптер LMX: number.lm2:4550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4550) · [decBasic.c:1722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1722) · [decDouble.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-105) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4550) · [decBasic.c:1723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1723) · [decBasic.c:1724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1724)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_43585de139fb4697"></a>
## `decDoubleCompareTotalMag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Получает результат сравнения abs(dfl) и abs(dfr) |
| `arg2` | `const: @decDouble` | Первый decFloat (lhs) |
| `arg3` | `const: @decDouble` | Второй decFloat (rhs) |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoubleCompareTotalMag ( decDouble * , const decDouble * , const decDouble * )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoubleCompareTotalMag`](../number.lm2#L4566):**

```lm2
number\decimal\decnumber\decDoubleCompareTotalMag(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decBasic.c:1793 (decFloatCompareTotalMag)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1793)

Источник: [decDouble.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-118) · [Адаптер LMX: number.lm2:4550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4550) · [decBasic.c:1788](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1788) · [decDouble.c:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-106) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4550) · [decBasic.c:1789](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1789) · [decBasic.c:1790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1790)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_62b186fcc3abcae4"></a>
## `decDoubleCopy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Получает копию dfl |
| `arg2` | `const: @decDouble` | Копируемый decFloat |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoubleCopy ( decDouble * , const decDouble * )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoubleCopy`](../number.lm2#L4533):**

```lm2
number\decimal\decnumber\decDoubleCopy(input_arg1 input_arg2)
```

**Реализация C:** [decBasic.c:1817 (decFloatCopy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1817)

Источник: [decDouble.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-122) · [Адаптер LMX: number.lm2:4519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4519) · [decBasic.c:1811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1811) · [decDouble.c:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-110) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4519) · [decBasic.c:1812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1812)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_29bc7fb87f8142ad"></a>
## `decDoubleCopyAbs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Получает копию dfl со sign bit 0 |
| `arg2` | `const: @decDouble` | Копируемый decFloat |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoubleCopyAbs ( decDouble * , const decDouble * )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoubleCopyAbs`](../number.lm2#L4539):**

```lm2
number\decimal\decnumber\decDoubleCopyAbs(input_arg1 input_arg2)
```

**Реализация C:** [decBasic.c:1831 (decFloatCopyAbs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1831)

Источник: [decDouble.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-123) · [Адаптер LMX: number.lm2:4519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4519) · [decBasic.c:1825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1825) · [decDouble.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-111) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4519) · [decBasic.c:1826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1826)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_7bf8ed02a46de527"></a>
## `decDoubleCopyNegate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Получает копию dfl с инвертированным sign bit |
| `arg2` | `const: @decDouble` | Копируемый decFloat |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoubleCopyNegate ( decDouble * , const decDouble * )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoubleCopyNegate`](../number.lm2#L4545):**

```lm2
number\decimal\decnumber\decDoubleCopyNegate(input_arg1 input_arg2)
```

**Реализация C:** [decBasic.c:1846 (decFloatCopyNegate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1846)

Источник: [decDouble.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-124) · [Адаптер LMX: number.lm2:4519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4519) · [decBasic.c:1840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1840) · [decDouble.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-112) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4519) · [decBasic.c:1841](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1841)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_0506323f97833766"></a>
## `decDoubleCopySign`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Получает результат копирования dfl со sign от dfr |
| `arg2` | `const: @decDouble` | Первый decFloat (lhs) |
| `arg3` | `const: @decDouble` | Второй decFloat (rhs) |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoubleCopySign ( decDouble * , const decDouble * , const decDouble * )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoubleCopySign`](../number.lm2#L4573):**

```lm2
number\decimal\decnumber\decDoubleCopySign(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decBasic.c:1862 (decFloatCopySign)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1862)

Источник: [decDouble.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-125) · [Адаптер LMX: number.lm2:4550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4550) · [decBasic.c:1855](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1855) · [decDouble.c:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-113) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4550) · [decBasic.c:1856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1856) · [decBasic.c:1857](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1857)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_7d69e9d849e87b9c"></a>
## `decDoubleDigits`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decDouble` | Десятичное число, количество цифр коэффициента которого возвращается. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t decDoubleDigits ( const decDouble * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`decDoubleDigits`](../number.lm2#L6188):**

```lm2
number\decimal\decnumber\decDoubleDigits(input_arg1)
```

**Реализация C:** [decBasic.c:1891 (decFloatDigits)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1891)

Источник: [decDouble.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-130) · [Адаптер LMX: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6183) · [decBasic.c:1891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1891)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_0f4ddd7d78ce7947"></a>
## `decDoubleDivide`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Получает результат деления dfl на dfr: |
| `arg2` | `const: @decDouble` | Первый decFloat (lhs) |
| `arg3` | `const: @decDouble` | Второй decFloat (rhs) |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoubleDivide ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoubleDivide`](../number.lm2#L4641):**

```lm2
number\decimal\decnumber\decDoubleDivide(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decBasic.c:1963 (decFloatDivide)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1963)

Источник: [decDouble.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-86) · [Адаптер LMX: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:1955](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1955) · [decDouble.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-74) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:1956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1956) · [decBasic.c:1957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1957) · [decBasic.c:1958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1958)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_5db588c0dbc6f3d9"></a>
## `decDoubleDivideInteger`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Получает результат деления dfl на dfr: |
| `arg2` | `const: @decDouble` | Первый decFloat (lhs) |
| `arg3` | `const: @decDouble` | Второй decFloat (rhs) |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoubleDivideInteger ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoubleDivideInteger`](../number.lm2#L4649):**

```lm2
number\decimal\decnumber\decDoubleDivideInteger(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decBasic.c:1979 (decFloatDivideInteger)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1979)

Источник: [decDouble.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-87) · [Адаптер LMX: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:1972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1972) · [decDouble.c:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-75) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:1973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1973) · [decBasic.c:1974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1974) · [decBasic.c:1975](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1975)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_12b474623e05e9f9"></a>
## `decDoubleFMA`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Получает результат (dfl*dfr)+dff с единственным rounding |
| `arg2` | `const: @decDouble` | Первый decFloat (lhs) |
| `arg3` | `const: @decDouble` | Второй decFloat (rhs) |
| `arg4` | `const: @decDouble` | Последний decFloat (fhs) |
| `arg5` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoubleFMA ( decDouble * , const decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoubleFMA`](../number.lm2#L4591):**

```lm2
number\decimal\decnumber\decDoubleFMA(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

**Реализация C:** [decBasic.c:1996 (decFloatFMA)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1996)

Источник: [decDouble.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-88) · [Адаптер LMX: number.lm2:4578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4578) · [decBasic.c:1988](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1988) · [decDouble.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-76) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4578) · [decBasic.c:1989](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1989) · [decBasic.c:1990](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1990) · [decBasic.c:1991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1991) · [decBasic.c:1992](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1992)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_524743201b16b06f"></a>
## `decDoubleFromBCD`

Утилиты и конвертации, экстракторы и т.д.)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Целевой decFloat |
| `arg2` | `int32_t` | Допустимый unbiased exponent q либо special value в форме, возвращаемой decFloatGetExponent |
| `arg3` | `const: @uint8_t` | Содержит DECPMAX digits для задания coefficient, по одной digit в каждом byte (BCD8 encoding); первая (MSD) игнорируется, если df является NaN; при бесконечном df игнорируются все digits. Все bytes должны быть в диапазоне 0-9, иначе results не определены. |
| `arg4` | `int32_t` | DECFLOAT_Sign для установки sign bit, иначе 0 |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoubleFromBCD ( decDouble * , int32_t , const uint8_t * , int32_t )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoubleFromBCD`](../number.lm2#L4514):**

```lm2
number\decimal\decnumber\decDoubleFromBCD(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decCommon.c:577 (decFloatFromBCD)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-577)

Источник: [decDouble.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-58) · [Адаптер LMX: number.lm2:4499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4499) · [decDouble.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-59) · [Адаптер LMX: number.lm2:4499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4499) · [decCommon.c:565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-565) · [decDouble.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-45) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4499) · [decCommon.c:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-566) · [decCommon.c:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-568) · [decCommon.c:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-572)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_36cf41fa25818e0f"></a>
## `decDoubleFromInt32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Десятичный объект для точной записи переданного нативного целого. † |
| `arg2` | `int32_t` | Знаковое или беззнаковое 32-битное целое для преобразования в десятичное число. † |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoubleFromInt32 ( decDouble * , int32_t )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoubleFromInt32`](../number.lm2#L4466):**

```lm2
number\decimal\decnumber\decDoubleFromInt32(input_arg1 input_arg2)
```

**Реализация C:** [decBasic.c:2274 (decFloatFromInt32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2274)

Источник: [decDouble.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-60) · [Адаптер LMX: number.lm2:4459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4459) · [decBasic.c:2274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2274) · [decDouble.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-48) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4459)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_af51c4a249ca3684"></a>
## `decDoubleFromPacked`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Целевой decFloat |
| `arg2` | `int32_t` | Допустимый unbiased exponent q либо special value в форме, возвращаемой decFloatGetExponent |
| `arg3` | `const: @uint8_t` | Содержит DECPMAX packed decimal digits и sign nibble (допустимы все 6 codes); первая digit (MSD) игнорируется, если df является NaN; при бесконечном df игнорируется всё, кроме sign. Для DOUBLE и QUAD первый (pad) nibble также всегда игнорируется. Все coefficient nibbles должны быть в диапазоне 0-9, sign — A-F; иначе results не определены. |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoubleFromPacked ( decDouble * , int32_t , const uint8_t * )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoubleFromPacked`](../number.lm2#L4484):**

```lm2
number\decimal\decnumber\decDoubleFromPacked(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decCommon.c:664 (decFloatFromPacked)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-664)

Источник: [decDouble.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-61) · [Адаптер LMX: number.lm2:4471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4471) · [decCommon.c:651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-651) · [decDouble.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-49) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4471) · [decCommon.c:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-652) · [decCommon.c:654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-654)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_26f5079771c4c267"></a>
## `decDoubleFromPackedChecked`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Целевой decFloat |
| `arg2` | `int32_t` | Допустимый unbiased exponent q либо special value в форме, возвращаемой decFloatGetExponent |
| `arg3` | `const: @uint8_t` | Содержит DECPMAX packed decimal digits и sign nibble (допустимы все 6 codes); первая digit (MSD) должна быть 0, если df является NaN; при бесконечном df все digits должны быть 0. Для DOUBLE и QUAD первый (pad) nibble должен быть 0. Все coefficient nibbles должны быть в диапазоне 0-9, sign — A-F. |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoubleFromPackedChecked ( decDouble * , int32_t , const uint8_t * )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoubleFromPackedChecked`](../number.lm2#L4494):**

```lm2
number\decimal\decnumber\decDoubleFromPackedChecked(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decCommon.c:708 (decFloatFromPackedChecked)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-708)

Источник: [decDouble.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-62) · [Адаптер LMX: number.lm2:4471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4471) · [decCommon.c:693](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-693) · [decDouble.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-50) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4471) · [decCommon.c:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-694) · [decCommon.c:696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-696)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_d435912bf867284d"></a>
## `decDoubleFromString`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Число в format decFloat, получающее результат преобразования |
| `arg2` | `const: @char` | Character string с завершением \0, которая должна содержать корректное число (возможно special value). Если в coefficient слишком много значащих digits, применяется rounding. |
| `arg3` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoubleFromString ( decDouble * , const char * , decContext * )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoubleFromString`](../number.lm2#L4439):**

```lm2
number\decimal\decnumber\decDoubleFromString(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decCommon.c:776 (decFloatFromString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-776)

Источник: [decDouble.h:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-63) · [Адаптер LMX: number.lm2:4429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4429) · [decCommon.c:757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-757) · [decDouble.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-51) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4429) · [decCommon.c:759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-759) · [decCommon.c:763](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-763)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_5119b9490698e524"></a>
## `decDoubleFromUInt32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Десятичный объект для точной записи переданного нативного целого. † |
| `arg2` | `uint32_t` | Знаковое или беззнаковое 32-битное целое для преобразования в десятичное число. † |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoubleFromUInt32 ( decDouble * , uint32_t )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoubleFromUInt32`](../number.lm2#L4902):**

```lm2
number\decimal\decnumber\decDoubleFromUInt32(input_arg1 input_arg2)
```

**Реализация C:** [decBasic.c:2309 (decFloatFromUInt32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2309)

Источник: [decDouble.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-64) · [Адаптер LMX: number.lm2:4895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4895) · [decBasic.c:2309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2309) · [decDouble.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-52) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4895)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_3616e30f80687432"></a>
## `decDoubleFromWider`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Число в format decFloat, получающее результат преобразования |
| `arg2` | `const: @decQuad` | Число в format decFloatWider, которое будет сужено |
| `arg3` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoubleFromWider ( decDouble * , const decQuad * , decContext * )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoubleFromWider`](../number.lm2#L4876):**

```lm2
number\decimal\decnumber\decDoubleFromWider(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decCommon.c:1018 (decFloatFromWider)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1018)

Источник: [decDouble.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-65) · [Адаптер LMX: number.lm2:4867](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4867) · [decCommon.c:1007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1007) · [decDouble.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-53) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4867](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4867) · [decCommon.c:1009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1009) · [decCommon.c:1010](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1010)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_8cc4a09f027a89d9"></a>
## `decDoubleGetCoefficient`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decDouble` | decFloat, из которого извлекается coefficient |
| `arg2` | `@uint8_t` | Место для записи DECPMAX bytes, по одной BCD digit в каждом byte (BCD8 encoding); если df является NaN, первый byte будет zero, а при бесконечном df все bytes будут zero |

**Тип результата LMX:** `int32_t`.

```c
extern int32_t decDoubleGetCoefficient ( const decDouble * , uint8_t * )
```

**Нативный результат:** `int32_t`.

**Форма вызова [`decDoubleGetCoefficient`](../number.lm2#L3950):**

```lm2
number\decimal\decnumber\decDoubleGetCoefficient(input_arg1 input_arg2)
```

**Реализация C:** [decCommon.c:1058 (decFloatGetCoefficient)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1058)

Источник: [decDouble.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-66) · [Адаптер LMX: number.lm2:3942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3942) · [decCommon.c:1047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1047) · [decDouble.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-54) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:3942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3942) · [decCommon.c:1048](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1048)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_4e3e66e0357ed90f"></a>
## `decDoubleGetExponent`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decDouble` | decFloat, из которого извлекается exponent |

**Тип результата LMX:** `int32_t`.

```c
extern int32_t decDoubleGetExponent ( const decDouble * )
```

**Нативный результат:** `int32_t`.

**Форма вызова [`decDoubleGetExponent`](../number.lm2#L6179):**

```lm2
number\decimal\decnumber\decDoubleGetExponent(input_arg1)
```

**Реализация C:** [decCommon.c:1078 (decFloatGetExponent)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1078)

Источник: [decDouble.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-67) · [Адаптер LMX: number.lm2:6174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6174) · [decCommon.c:1070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1070) · [decDouble.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-55) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6174)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_89b6ac35ada267f0"></a>
## `decDoubleInvert`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Получает результат INVERT для df |
| `arg2` | `const: @decDouble` | decFloat для операции invert |
| `arg3` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoubleInvert ( decDouble * , const decDouble * , decContext * )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoubleInvert`](../number.lm2#L4794):**

```lm2
number\decimal\decnumber\decDoubleInvert(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decBasic.c:2339 (decFloatInvert)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2339)

Источник: [decDouble.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-89) · [Адаптер LMX: number.lm2:4777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4777) · [decBasic.c:2331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2331) · [decDouble.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-77) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4777) · [decBasic.c:2332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2332) · [decBasic.c:2333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2333)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_4a7f56397e24ee6d"></a>
## `decDoubleIsCanonical`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decDouble` | Десятичный операнд; проверяется каноничность кодировки. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t decDoubleIsCanonical ( const decDouble * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`decDoubleIsCanonical`](../number.lm2#L6193):**

```lm2
number\decimal\decnumber\decDoubleIsCanonical(input_arg1)
```

**Реализация C:** [decBasic.c:2367 (decFloatIsCanonical)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2367)

Источник: [decDouble.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-131) · [Адаптер LMX: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6183) · [decBasic.c:2367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2367) · [decDouble.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-119) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6183)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_398a2b6688534158"></a>
## `decDoubleIsFinite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decDouble` | Десятичный операнд; проверяется конечность. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t decDoubleIsFinite ( const decDouble * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`decDoubleIsFinite`](../number.lm2#L6198):**

```lm2
number\decimal\decnumber\decDoubleIsFinite(input_arg1)
```

**Реализация C:** [decBasic.c:2409 (decFloatIsFinite)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2409)

Источник: [decDouble.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-132) · [Адаптер LMX: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6183) · [decBasic.c:2409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2409) · [decDouble.c:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-120) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6183)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_1ca5b3ed73203a21"></a>
## `decDoubleIsInfinite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decDouble` | Десятичный операнд; проверяется бесконечность. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t decDoubleIsInfinite ( const decDouble * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`decDoubleIsInfinite`](../number.lm2#L6203):**

```lm2
number\decimal\decnumber\decDoubleIsInfinite(input_arg1)
```

**Реализация C:** [decBasic.c:2412 (decFloatIsInfinite)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2412)

Источник: [decDouble.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-133) · [Адаптер LMX: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6183) · [decBasic.c:2412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2412) · [decDouble.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-121) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6183)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_5cc161ad10837f8b"></a>
## `decDoubleIsInteger`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decDouble` | Десятичный операнд; проверяется целочисленность значения. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t decDoubleIsInteger ( const decDouble * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`decDoubleIsInteger`](../number.lm2#L6208):**

```lm2
number\decimal\decnumber\decDoubleIsInteger(input_arg1)
```

**Реализация C:** [decBasic.c:2415 (decFloatIsInteger)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2415)

Источник: [decDouble.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-134) · [Адаптер LMX: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6183) · [decBasic.c:2415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2415) · [decDouble.c:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-122) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6183)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_12a28dbd936a32bc"></a>
## `decDoubleIsLogical`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decDouble` | Десятичный операнд; проверяется неотрицательное значение с нулевым показателем и цифрами коэффициента только 0 и 1. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t decDoubleIsLogical ( const decDouble * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`decDoubleIsLogical`](../number.lm2#L6214):**

```lm2
number\decimal\decnumber\decDoubleIsLogical(input_arg1)
```

**Реализация C:** [decBasic.c:2418 (decFloatIsLogical)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2418)

Источник: [decDouble.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-135) · [Адаптер LMX: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6183) · [decBasic.c:2418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2418) · [decDouble.c:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-123) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6183)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_44a72f80968ce10c"></a>
## `decDoubleIsNaN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decDouble` | Десятичный операнд; проверяется принадлежность к NaN. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t decDoubleIsNaN ( const decDouble * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`decDoubleIsNaN`](../number.lm2#L6219):**

```lm2
number\decimal\decnumber\decDoubleIsNaN(input_arg1)
```

**Реализация C:** [decBasic.c:2421 (decFloatIsNaN)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2421)

Источник: [decDouble.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-136) · [Адаптер LMX: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6183) · [decBasic.c:2421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2421) · [decDouble.c:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-124) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6183)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_daa6dc5e7999144d"></a>
## `decDoubleIsNegative`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decDouble` | Десятичный операнд; проверяется отрицательность значения. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t decDoubleIsNegative ( const decDouble * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`decDoubleIsNegative`](../number.lm2#L6224):**

```lm2
number\decimal\decnumber\decDoubleIsNegative(input_arg1)
```

**Реализация C:** [decBasic.c:2424 (decFloatIsNegative)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2424)

Источник: [decDouble.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-137) · [Адаптер LMX: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6183) · [decBasic.c:2424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2424) · [decDouble.c:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-125) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6183)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_cc33c931d917a987"></a>
## `decDoubleIsNormal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decDouble` | Десятичный операнд; проверяется нормальность конечного числа. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t decDoubleIsNormal ( const decDouble * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`decDoubleIsNormal`](../number.lm2#L6229):**

```lm2
number\decimal\decnumber\decDoubleIsNormal(input_arg1)
```

**Реализация C:** [decBasic.c:2427 (decFloatIsNormal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2427)

Источник: [decDouble.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-138) · [Адаптер LMX: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6183) · [decBasic.c:2427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2427) · [decDouble.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-126) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6183)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_5a56cc3076209d46"></a>
## `decDoubleIsPositive`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decDouble` | Десятичный операнд; проверяется положительность значения. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t decDoubleIsPositive ( const decDouble * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`decDoubleIsPositive`](../number.lm2#L6234):**

```lm2
number\decimal\decnumber\decDoubleIsPositive(input_arg1)
```

**Реализация C:** [decBasic.c:2436 (decFloatIsPositive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2436)

Источник: [decDouble.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-139) · [Адаптер LMX: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6183) · [decBasic.c:2436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2436) · [decDouble.c:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-127) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6183)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_8eaa789ff815b49e"></a>
## `decDoubleIsSignaling`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decDouble` | Десятичный операнд; проверяется принадлежность к сигнализирующим NaN. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t decDoubleIsSignaling ( const decDouble * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`decDoubleIsSignaling`](../number.lm2#L6239):**

```lm2
number\decimal\decnumber\decDoubleIsSignaling(input_arg1)
```

**Реализация C:** [decBasic.c:2439 (decFloatIsSignaling)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2439)

Источник: [decDouble.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-140) · [Адаптер LMX: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6183) · [decBasic.c:2439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2439) · [decDouble.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-128) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6183)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_bc4730646dcaa3da"></a>
## `decDoubleIsSignalling`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decDouble` | Десятичный операнд; проверяется принадлежность к сигнализирующим NaN. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t decDoubleIsSignalling ( const decDouble * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`decDoubleIsSignalling`](../number.lm2#L6244):**

```lm2
number\decimal\decnumber\decDoubleIsSignalling(input_arg1)
```

**Реализация C:** [decBasic.c:2442 (decFloatIsSignalling)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2442)

Источник: [decDouble.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-141) · [Адаптер LMX: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6183) · [decBasic.c:2442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2442) · [decDouble.c:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-129) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6183)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_df97131449046316"></a>
## `decDoubleIsSigned`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decDouble` | Десятичный операнд; проверяется установленный знаковый бит, в том числе у нуля и NaN. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t decDoubleIsSigned ( const decDouble * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`decDoubleIsSigned`](../number.lm2#L6249):**

```lm2
number\decimal\decnumber\decDoubleIsSigned(input_arg1)
```

**Реализация C:** [decBasic.c:2445 (decFloatIsSigned)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2445)

Источник: [decDouble.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-142) · [Адаптер LMX: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6183) · [decBasic.c:2445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2445) · [decDouble.c:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-130) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6183)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_7d1b531edc0266d5"></a>
## `decDoubleIsSubnormal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decDouble` | Десятичный операнд; проверяется субнормальность. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t decDoubleIsSubnormal ( const decDouble * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`decDoubleIsSubnormal`](../number.lm2#L6254):**

```lm2
number\decimal\decnumber\decDoubleIsSubnormal(input_arg1)
```

**Реализация C:** [decBasic.c:2448 (decFloatIsSubnormal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2448)

Источник: [decDouble.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-143) · [Адаптер LMX: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6183) · [decBasic.c:2448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2448) · [decDouble.c:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-131) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6183)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_7546796e9f90586a"></a>
## `decDoubleIsZero`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decDouble` | Десятичный операнд; проверяется нулевое значение. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t decDoubleIsZero ( const decDouble * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`decDoubleIsZero`](../number.lm2#L6259):**

```lm2
number\decimal\decnumber\decDoubleIsZero(input_arg1)
```

**Реализация C:** [decBasic.c:2456 (decFloatIsZero)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2456)

Источник: [decDouble.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-144) · [Адаптер LMX: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6183) · [decBasic.c:2456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2456) · [decDouble.c:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-132) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6183)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_73e65a55969413d8"></a>
## `decDoubleLogB`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Получает adjusted exponent как integer либо NaN и т. п. |
| `arg2` | `const: @decDouble` | Исследуемый decFloat |
| `arg3` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoubleLogB ( decDouble * , const decDouble * , decContext * )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoubleLogB`](../number.lm2#L4801):**

```lm2
number\decimal\decnumber\decDoubleLogB(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decBasic.c:2475 (decFloatLogB)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2475)

Источник: [decDouble.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-90) · [Адаптер LMX: number.lm2:4777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4777) · [decBasic.c:2463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2463) · [decDouble.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-78) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4777) · [decBasic.c:2464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2464) · [decBasic.c:2465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2465)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_2ce065a21db61d3a"></a>
## `decDoubleMax`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Получает выбранный decFloat |
| `arg2` | `const: @decDouble` | Первый decFloat (lhs) |
| `arg3` | `const: @decDouble` | Второй decFloat (rhs) |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoubleMax ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoubleMax`](../number.lm2#L4657):**

```lm2
number\decimal\decnumber\decDoubleMax(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decBasic.c:2519 (decFloatMax)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2519)

Источник: [decDouble.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-91) · [Адаптер LMX: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:2511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2511) · [decDouble.c:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-79) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:2512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2512) · [decBasic.c:2513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2513) · [decBasic.c:2514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2514)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_fa1213c6f40e529e"></a>
## `decDoubleMaxMag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Получает выбранный decFloat |
| `arg2` | `const: @decDouble` | Первый decFloat (lhs) |
| `arg3` | `const: @decDouble` | Второй decFloat (rhs) |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoubleMaxMag ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoubleMaxMag`](../number.lm2#L4665):**

```lm2
number\decimal\decnumber\decDoubleMaxMag(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decBasic.c:2552 (decFloatMaxMag)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2552)

Источник: [decDouble.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-92) · [Адаптер LMX: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:2543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2543) · [decDouble.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-80) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:2544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2544) · [decBasic.c:2545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2545) · [decBasic.c:2546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2546)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_10439ad64401696e"></a>
## `decDoubleMin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Получает выбранный decFloat |
| `arg2` | `const: @decDouble` | Первый decFloat (lhs) |
| `arg3` | `const: @decDouble` | Второй decFloat (rhs) |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoubleMin ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoubleMin`](../number.lm2#L4673):**

```lm2
number\decimal\decnumber\decDoubleMin(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decBasic.c:2578 (decFloatMin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2578)

Источник: [decDouble.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-93) · [Адаптер LMX: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:2570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2570) · [decDouble.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-81) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:2571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2571) · [decBasic.c:2572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2572) · [decBasic.c:2573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2573)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_6b6bfe87e5664498"></a>
## `decDoubleMinMag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Получает выбранный decFloat |
| `arg2` | `const: @decDouble` | Первый decFloat (lhs) |
| `arg3` | `const: @decDouble` | Второй decFloat (rhs) |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoubleMinMag ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoubleMinMag`](../number.lm2#L4681):**

```lm2
number\decimal\decnumber\decDoubleMinMag(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decBasic.c:2611 (decFloatMinMag)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2611)

Источник: [decDouble.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-94) · [Адаптер LMX: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:2602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2602) · [decDouble.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-82) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:2603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2603) · [decBasic.c:2604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2604) · [decBasic.c:2605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2605)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_b6b96432816e3d0a"></a>
## `decDoubleMinus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Получает canonicalized 0-df |
| `arg2` | `const: @decDouble` | decFloat для операции minus |
| `arg3` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoubleMinus ( decDouble * , const decDouble * , decContext * )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoubleMinus`](../number.lm2#L4808):**

```lm2
number\decimal\decnumber\decDoubleMinus(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decBasic.c:2640 (decFloatMinus)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2640)

Источник: [decDouble.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-95) · [Адаптер LMX: number.lm2:4777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4777) · [decBasic.c:2629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2629) · [decDouble.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-83) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4777) · [decBasic.c:2630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2630) · [decBasic.c:2631](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2631)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_6a4ee95e031186d8"></a>
## `decDoubleMultiply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Получает результат умножения dfl и dfr: |
| `arg2` | `const: @decDouble` | Первый decFloat (lhs) |
| `arg3` | `const: @decDouble` | Второй decFloat (rhs) |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoubleMultiply ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoubleMultiply`](../number.lm2#L4689):**

```lm2
number\decimal\decnumber\decDoubleMultiply(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decBasic.c:2659 (decFloatMultiply)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2659)

Источник: [decDouble.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-96) · [Адаптер LMX: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:2652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2652) · [decDouble.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-84) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:2653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2653) · [decBasic.c:2654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2654) · [decBasic.c:2655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2655)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_6824f6a902c4f1c3"></a>
## `decDoubleNextMinus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Получает следующий меньший decFloat |
| `arg2` | `const: @decDouble` | Начальный decFloat |
| `arg3` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoubleNextMinus ( decDouble * , const decDouble * , decContext * )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoubleNextMinus`](../number.lm2#L4815):**

```lm2
number\decimal\decnumber\decDoubleNextMinus(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decBasic.c:2692 (decFloatNextMinus)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2692)

Источник: [decDouble.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-97) · [Адаптер LMX: number.lm2:4777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4777) · [decBasic.c:2684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2684) · [decDouble.c:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-85) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4777) · [decBasic.c:2685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2685) · [decBasic.c:2686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2686)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_1e0dd0d195ca26cc"></a>
## `decDoubleNextPlus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Получает следующий больший decFloat |
| `arg2` | `const: @decDouble` | Начальный decFloat |
| `arg3` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoubleNextPlus ( decDouble * , const decDouble * , decContext * )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoubleNextPlus`](../number.lm2#L4822):**

```lm2
number\decimal\decnumber\decDoubleNextPlus(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decBasic.c:2735 (decFloatNextPlus)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2735)

Источник: [decDouble.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-98) · [Адаптер LMX: number.lm2:4777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4777) · [decBasic.c:2727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2727) · [decDouble.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-86) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4777) · [decBasic.c:2728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2728) · [decBasic.c:2729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2729)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_d9fbfde0fb537516"></a>
## `decDoubleNextToward`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Получает следующий decFloat |
| `arg2` | `const: @decDouble` | Начальный decFloat |
| `arg3` | `const: @decDouble` | decFloat, в направлении которого выполняется переход |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoubleNextToward ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoubleNextToward`](../number.lm2#L4697):**

```lm2
number\decimal\decnumber\decDoubleNextToward(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decBasic.c:2781 (decFloatNextToward)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2781)

Источник: [decDouble.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-99) · [Адаптер LMX: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:2771](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2771) · [decDouble.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-87) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:2772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2772) · [decBasic.c:2773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2773) · [decBasic.c:2774](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2774)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_be3fc3537f6277f1"></a>
## `decDoubleOr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Получает результат OR для dfl и dfr |
| `arg2` | `const: @decDouble` | Первый decFloat (lhs) |
| `arg3` | `const: @decDouble` | Второй decFloat (rhs) |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoubleOr ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoubleOr`](../number.lm2#L4705):**

```lm2
number\decimal\decnumber\decDoubleOr(input_arg1 input_arg2 input_arg3 input_arg4)
```

<a id="worked-capi_be3fc3537f6277f1"></a>
**Пример на LMX · `decDoubleOr`**

Сохраним адрес, возвращённый `decDoubleOr`, и проверим его перед обращением к данным.

```lm2
@number\decimal\decnumber\decDouble: address := number\decimal\decnumber\decDoubleOr(inputDecDouble1 inputDecDouble2 inputDecDouble3 inputDecContext4)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [decBasic.c:2845 (decFloatOr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2845)

Источник: [decDouble.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-100) · [Адаптер LMX: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:2836](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2836) · [decDouble.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-88) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:2837](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2837) · [decBasic.c:2838](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2838) · [decBasic.c:2839](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2839)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_738b98cc0c1c4be7"></a>
## `decDoublePlus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Получает canonicalized 0+df |
| `arg2` | `const: @decDouble` | decFloat для операции plus |
| `arg3` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoublePlus ( decDouble * , const decDouble * , decContext * )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoublePlus`](../number.lm2#L4829):**

```lm2
number\decimal\decnumber\decDoublePlus(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decBasic.c:2879 (decFloatPlus)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2879)

Источник: [decDouble.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-101) · [Адаптер LMX: number.lm2:4777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4777) · [decBasic.c:2868](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2868) · [decDouble.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-89) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4777) · [decBasic.c:2869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2869) · [decBasic.c:2870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2870)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_22f2977754e1214a"></a>
## `decDoubleQuantize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Получает результат quantizing dfl в соответствии с dfr |
| `arg2` | `const: @decDouble` | Первый decFloat (lhs) |
| `arg3` | `const: @decDouble` | Второй decFloat (rhs), задающий exponent |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoubleQuantize ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoubleQuantize`](../number.lm2#L4713):**

```lm2
number\decimal\decnumber\decDoubleQuantize(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decBasic.c:2899 (decFloatQuantize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2899)

Источник: [decDouble.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-102) · [Адаптер LMX: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:2890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2890) · [decDouble.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-90) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:2891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2891) · [decBasic.c:2892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2892) · [decBasic.c:2893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2893)

**По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_20fbfc867f74baea"></a>
## `decDoubleRadix`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decDouble` | Любой decFloat этого format |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t decDoubleRadix ( const decDouble * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`decDoubleRadix`](../number.lm2#L6264):**

```lm2
number\decimal\decnumber\decDoubleRadix(input_arg1)
```

**Реализация C:** [decCommon.c:1142 (decFloatRadix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1142)

Источник: [decDouble.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-145) · [Адаптер LMX: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6183) · [decCommon.c:1140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1140) · [decDouble.c:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-133) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6183)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_5a934efc247633d3"></a>
## `decDoubleReduce`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Получает reduced decFloat |
| `arg2` | `const: @decDouble` | Исходный decFloat |
| `arg3` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoubleReduce ( decDouble * , const decDouble * , decContext * )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoubleReduce`](../number.lm2#L4836):**

```lm2
number\decimal\decnumber\decDoubleReduce(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decBasic.c:3189 (decFloatReduce)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3189)

Источник: [decDouble.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-103) · [Адаптер LMX: number.lm2:4777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4777) · [decBasic.c:3179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3179) · [decDouble.c:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-91) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4777) · [decBasic.c:3180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3180) · [decBasic.c:3181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3181)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_378253727df59869"></a>
## `decDoubleRemainder`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Получает remainder деления dfl на dfr: |
| `arg2` | `const: @decDouble` | Первый decFloat (lhs) |
| `arg3` | `const: @decDouble` | Второй decFloat (rhs) |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoubleRemainder ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoubleRemainder`](../number.lm2#L4721):**

```lm2
number\decimal\decnumber\decDoubleRemainder(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decBasic.c:3226 (decFloatRemainder)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3226)

Источник: [decDouble.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-104) · [Адаптер LMX: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:3219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3219) · [decDouble.c:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-92) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:3220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3220) · [decBasic.c:3221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3221) · [decBasic.c:3222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3222)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_e086ad74fbd2ba29"></a>
## `decDoubleRemainderNear`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Получает remainder деления dfl на dfr: |
| `arg2` | `const: @decDouble` | Первый decFloat (lhs) |
| `arg3` | `const: @decDouble` | Второй decFloat (rhs) |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoubleRemainderNear ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoubleRemainderNear`](../number.lm2#L4729):**

```lm2
number\decimal\decnumber\decDoubleRemainderNear(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decBasic.c:3243 (decFloatRemainderNear)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3243)

Источник: [decDouble.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-105) · [Адаптер LMX: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:3235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3235) · [decDouble.c:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-93) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:3236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3236) · [decBasic.c:3237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3237) · [decBasic.c:3238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3238)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_09d907b2cee53d4b"></a>
## `decDoubleRotate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Место для записи десятичного числа после циклического сдвига коэффициента. † |
| `arg2` | `const: @decDouble` | Десятичное число, цифры коэффициента которого циклически сдвигаются с сохранением знака и показателя. † |
| `arg3` | `const: @decDouble` | Целое десятичное число цифр сдвига: положительное — влево, отрицательное — вправо. † |
| `arg4` | `@decContext` | Арифметический контекст с округлением и ограничениями формата, получающий флаги состояний операции. † |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoubleRotate ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoubleRotate`](../number.lm2#L4739):**

```lm2
number\decimal\decnumber\decDoubleRotate(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decBasic.c:3268 (decFloatRotate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3268)

Источник: [decDouble.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-106) · [Адаптер LMX: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:3268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3268) · [decDouble.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-94) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_de9c8b8a5f57a236"></a>
## `decDoubleSameQuantum`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decDouble` | Первый decFloat (lhs) |
| `arg2` | `const: @decDouble` | Второй decFloat (rhs) |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t decDoubleSameQuantum ( const decDouble * , const decDouble * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`decDoubleSameQuantum`](../number.lm2#L6151):**

```lm2
number\decimal\decnumber\decDoubleSameQuantum(input_arg1 input_arg2)
```

**Реализация C:** [decBasic.c:3328 (decFloatSameQuantum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3328)

Источник: [decDouble.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-146) · [Адаптер LMX: number.lm2:6144](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6144) · [decBasic.c:3322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3322) · [decDouble.c:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-134) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6144](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6144) · [decBasic.c:3323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3323)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_df6405f224787ee0"></a>
## `decDoubleScaleB`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Десятичный объект для записи dfl, умноженного на десять в степени dfr. † |
| `arg2` | `const: @decDouble` | Десятичное число, умножаемое на степень десяти. † |
| `arg3` | `const: @decDouble` | Целый десятичный показатель степени десяти, на которую умножается dfl. † |
| `arg4` | `@decContext` | Арифметический контекст с округлением и ограничениями формата, получающий флаги состояний операции. † |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoubleScaleB ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoubleScaleB`](../number.lm2#L4748):**

```lm2
number\decimal\decnumber\decDoubleScaleB(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decBasic.c:3353 (decFloatScaleB)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3353)

Источник: [decDouble.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-107) · [Адаптер LMX: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:3353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3353) · [decDouble.c:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-95) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_021b94c1761dfde4"></a>
## `decDoubleSetCoefficient`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Целевой decFloat, также источник exponent/special value |
| `arg2` | `const: @uint8_t` | Содержит DECPMAX digits для задания coefficient, по одной digit в каждом byte (BCD8 encoding); первая (MSD) игнорируется, если df является NaN; при бесконечном df игнорируются все digits. |
| `arg3` | `int32_t` | DECFLOAT_Sign для установки sign bit, иначе 0 |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoubleSetCoefficient ( decDouble * , const uint8_t * , int32_t )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoubleSetCoefficient`](../number.lm2#L4454):**

```lm2
number\decimal\decnumber\decDoubleSetCoefficient(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decCommon.c:1095 (decFloatSetCoefficient)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1095)

Источник: [decDouble.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-68) · [Адаптер LMX: number.lm2:4444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4444) · [decCommon.c:1086](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1086) · [decDouble.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-56) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4444) · [decCommon.c:1087](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1087) · [decCommon.c:1090](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1090)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_e40b02f1737c3cf6"></a>
## `decDoubleSetExponent`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Целевой decFloat, также источник coefficient/payload |
| `arg2` | `@decContext` | Context для сообщения о status |
| `arg3` | `int32_t` | Unbiased exponent q либо special value в форме, возвращаемой decFloatGetExponent |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoubleSetExponent ( decDouble * , decContext * , int32_t )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoubleSetExponent`](../number.lm2#L4890):**

```lm2
number\decimal\decnumber\decDoubleSetExponent(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decCommon.c:1123 (decFloatSetExponent)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1123)

Источник: [decDouble.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-69) · [Адаптер LMX: number.lm2:4881](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4881) · [decCommon.c:1115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1115) · [decDouble.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-57) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4881](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4881) · [decCommon.c:1116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1116) · [decCommon.c:1117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1117)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_cf71b2fc203e3324"></a>
## `decDoubleShift`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Получает результат shift для dfl |
| `arg2` | `const: @decDouble` | Исходный decFloat для shift |
| `arg3` | `const: @decDouble` | Число digits для shift: integer (с q=0) |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoubleShift ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoubleShift`](../number.lm2#L4756):**

```lm2
number\decimal\decnumber\decDoubleShift(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decBasic.c:3398 (decFloatShift)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3398)

Источник: [decDouble.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-108) · [Адаптер LMX: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:3383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3383) · [decDouble.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-96) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:3384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3384) · [decBasic.c:3385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3385) · [decBasic.c:3386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3386)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_109c66eb999af4c4"></a>
## `decDoubleShow`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decDouble` | Отображаемый decFloat |
| `arg2` | `const: @char` | Tag string, отображаемая вместе с числом |

```c
extern void decDoubleShow ( const decDouble * , const char * )
```

**Нативный результат:** `void`.

**Форма вызова [`decDoubleShow`](../number.lm2#L3832):**

```lm2
number\decimal\decnumber\decDoubleShow(input_arg1 input_arg2)
```

**Реализация C:** [decCommon.c:1156 (decFloatShow)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1156)

Источник: [decDouble.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-70) · [Адаптер LMX: number.lm2:3826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3826) · [decCommon.c:1151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1151) · [decDouble.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-58) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:3826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3826) · [decCommon.c:1152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1152)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_f2a555bf957fcad1"></a>
## `decDoubleSubtract`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Получает результат вычитания dfr из dfl: |
| `arg2` | `const: @decDouble` | Первый decFloat (lhs) |
| `arg3` | `const: @decDouble` | Второй decFloat (rhs) |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoubleSubtract ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoubleSubtract`](../number.lm2#L4764):**

```lm2
number\decimal\decnumber\decDoubleSubtract(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decBasic.c:3457 (decFloatSubtract)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3457)

Источник: [decDouble.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-109) · [Адаптер LMX: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:3450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3450) · [decDouble.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-97) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:3451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3451) · [decBasic.c:3452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3452) · [decBasic.c:3453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3453)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_290e0a6c1e585755"></a>
## `decDoubleToBCD`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decDouble` | Исходный decFloat |
| `arg2` | `@int32_t` | Получит unbiased exponent q либо special value в форме, возвращаемой decFloatGetExponent |
| `arg3` | `@uint8_t` | Место для записи DECPMAX bytes, по одной BCD digit в каждом byte (BCD8 encoding); если df является NaN, первый byte будет zero, а при бесконечном df все bytes будут zero |

**Тип результата LMX:** `int32_t`.

```c
extern int32_t decDoubleToBCD ( const decDouble * , int32_t * , uint8_t * )
```

**Нативный результат:** `int32_t`.

**Форма вызова [`decDoubleToBCD`](../number.lm2#L3927):**

```lm2
number\decimal\decnumber\decDoubleToBCD(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decCommon.c:1191 (decFloatToBCD)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1191)

Источник: [decDouble.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-71) · [Адаптер LMX: number.lm2:3916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3916) · [decCommon.c:1180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1180) · [decDouble.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-59) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:3916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3916) · [decCommon.c:1181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1181) · [decCommon.c:1183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1183)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_6a82adc9ec62aa01"></a>
## `decDoubleToEngString`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decDouble` | Преобразуемое число в format decFloat |
| `arg2` | `@char` | String, в которой будет размещён результат |

**Тип результата LMX:** `@char`.

```c
extern char * decDoubleToEngString ( const decDouble * , char * )
```

**Нативный результат:** `char *`.

**Форма вызова [`decDoubleToEngString`](../number.lm2#L3844):**

```lm2
number\decimal\decnumber\decDoubleToEngString(input_arg1 input_arg2)
```

**Реализация C:** [decCommon.c:1221 (decFloatToEngString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1221)

Источник: [decDouble.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-72) · [Адаптер LMX: number.lm2:3837](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3837) · [decCommon.c:1212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1212) · [decDouble.c:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-60) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:3837](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3837) · [decCommon.c:1213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1213)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_2fb30dd9fa691868"></a>
## `decDoubleToInt32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decDouble` | Десятичный операнд для преобразования в возвращаемое 32-битное целое. † |
| `arg2` | `@decContext` | Арифметический контекст с округлением и ограничениями формата, получающий флаги состояний операции. † |
| `arg3` | `enum_rounding` | Явно заданный режим округления этого преобразования, используемый вместо режима из контекста. † |

**Тип результата LMX:** `int32_t`.

```c
extern int32_t decDoubleToInt32 ( const decDouble * , decContext * , enum rounding )
```

**Нативный результат:** `int32_t`.

**Форма вызова [`decDoubleToInt32`](../number.lm2#L3866):**

```lm2
number\decimal\decnumber\decDoubleToInt32(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decBasic.c:3488 (decFloatToInt32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3488)

Источник: [decDouble.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-73) · [Адаптер LMX: number.lm2:3855](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3855) · [decBasic.c:3488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3488) · [decDouble.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-61) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:3855](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3855)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_cde5c427736c1c1b"></a>
## `decDoubleToInt32Exact`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decDouble` | Десятичный операнд для преобразования в возвращаемое 32-битное целое. † |
| `arg2` | `@decContext` | Арифметический контекст с округлением и ограничениями формата, получающий флаги состояний операции. † |
| `arg3` | `enum_rounding` | Явно заданный режим округления этого преобразования, используемый вместо режима из контекста. † |

**Тип результата LMX:** `int32_t`.

```c
extern int32_t decDoubleToInt32Exact ( const decDouble * , decContext * , enum rounding )
```

**Нативный результат:** `int32_t`.

**Форма вызова [`decDoubleToInt32Exact`](../number.lm2#L3875):**

```lm2
number\decimal\decnumber\decDoubleToInt32Exact(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decBasic.c:3492 (decFloatToInt32Exact)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3492)

Источник: [decDouble.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-74) · [Адаптер LMX: number.lm2:3855](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3855) · [decBasic.c:3492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3492) · [decDouble.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-62) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:3855](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3855)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_cfc16077f99843a7"></a>
## `decDoubleToIntegralExact`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Десятичный объект для записи округлённого целого значения. † |
| `arg2` | `const: @decDouble` | Десятичное число, округляемое до целого десятичного значения. † |
| `arg3` | `@decContext` | Арифметический контекст с округлением и ограничениями формата, получающий флаги состояний операции. † |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoubleToIntegralExact ( decDouble * , const decDouble * , decContext * )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoubleToIntegralExact`](../number.lm2#L4844):**

```lm2
number\decimal\decnumber\decDoubleToIntegralExact(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decBasic.c:3512 (decFloatToIntegralExact)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3512)

Источник: [decDouble.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-111) · [Адаптер LMX: number.lm2:4777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4777) · [decBasic.c:3512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3512) · [decDouble.c:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-99) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4777)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_233eabadce4a6f8e"></a>
## `decDoubleToIntegralValue`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Десятичный объект для записи округлённого целого значения. † |
| `arg2` | `const: @decDouble` | Десятичное число, округляемое до целого десятичного значения. † |
| `arg3` | `@decContext` | Арифметический контекст с округлением и ограничениями формата, получающий флаги состояний операции. † |
| `arg4` | `enum_rounding` | Явно заданный режим округления этого преобразования, используемый вместо режима из контекста. † |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoubleToIntegralValue ( decDouble * , const decDouble * , decContext * , enum rounding )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoubleToIntegralValue`](../number.lm2#L4862):**

```lm2
number\decimal\decnumber\decDoubleToIntegralValue(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decBasic.c:3508 (decFloatToIntegralValue)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3508)

Источник: [decDouble.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-110) · [Адаптер LMX: number.lm2:4849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4849) · [decBasic.c:3508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3508) · [decDouble.c:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-98) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4849)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_61af29be22baee9a"></a>
## `decDoubleToPacked`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decDouble` | Исходный decFloat |
| `arg2` | `@int32_t` | Получит unbiased exponent q либо special value в форме, возвращаемой decFloatGetExponent |
| `arg3` | `@uint8_t` | Место для записи DECPMAX nibbles с sign в последнем nibble (0x0c для +, 0x0d для -); у NaN первый nibble равен zero, infinity представляется всеми zero. decDouble и decQuad имеют дополнительный начальный zero nibble, поэтому длины результата равны 4, 9 и 18 bytes. |

**Тип результата LMX:** `int32_t`.

```c
extern int32_t decDoubleToPacked ( const decDouble * , int32_t * , uint8_t * )
```

**Нативный результат:** `int32_t`.

**Форма вызова [`decDoubleToPacked`](../number.lm2#L3937):**

```lm2
number\decimal\decnumber\decDoubleToPacked(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decCommon.c:1456 (decFloatToPacked)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1456)

Источник: [decDouble.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-75) · [Адаптер LMX: number.lm2:3916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3916) · [decCommon.c:1443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1443) · [decDouble.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-63) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:3916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3916) · [decCommon.c:1444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1444) · [decCommon.c:1446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1446)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_4e935c1108fb259f"></a>
## `decDoubleToString`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decDouble` | Преобразуемое число в format decFloat |
| `arg2` | `@char` | String, в которой будет размещён результат |

**Тип результата LMX:** `@char`.

```c
extern char * decDoubleToString ( const decDouble * , char * )
```

**Нативный результат:** `char *`.

**Форма вызова [`decDoubleToString`](../number.lm2#L3850):**

```lm2
number\decimal\decnumber\decDoubleToString(input_arg1 input_arg2)
```

**Реализация C:** [decCommon.c:1500 (decFloatToString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1500)

Источник: [decDouble.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-76) · [Адаптер LMX: number.lm2:3837](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3837) · [decCommon.c:1491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1491) · [decDouble.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-64) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:3837](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3837) · [decCommon.c:1492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1492)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_b4240de2602d6544"></a>
## `decDoubleToUInt32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decDouble` | Десятичный операнд для преобразования в возвращаемое 32-битное целое. † |
| `arg2` | `@decContext` | Арифметический контекст с округлением и ограничениями формата, получающий флаги состояний операции. † |
| `arg3` | `enum_rounding` | Явно заданный режим округления этого преобразования, используемый вместо режима из контекста. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t decDoubleToUInt32 ( const decDouble * , decContext * , enum rounding )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`decDoubleToUInt32`](../number.lm2#L3890):**

```lm2
number\decimal\decnumber\decDoubleToUInt32(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decBasic.c:3480 (decFloatToUInt32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3480)

Источник: [decDouble.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-77) · [Адаптер LMX: number.lm2:3879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3879) · [decBasic.c:3480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3480) · [decDouble.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-65) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:3879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3879)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_c92702c116dc820c"></a>
## `decDoubleToUInt32Exact`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decDouble` | Десятичный операнд для преобразования в возвращаемое 32-битное целое. † |
| `arg2` | `@decContext` | Арифметический контекст с округлением и ограничениями формата, получающий флаги состояний операции. † |
| `arg3` | `enum_rounding` | Явно заданный режим округления этого преобразования, используемый вместо режима из контекста. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t decDoubleToUInt32Exact ( const decDouble * , decContext * , enum rounding )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`decDoubleToUInt32Exact`](../number.lm2#L3899):**

```lm2
number\decimal\decnumber\decDoubleToUInt32Exact(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decBasic.c:3484 (decFloatToUInt32Exact)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3484)

Источник: [decDouble.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-78) · [Адаптер LMX: number.lm2:3879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3879) · [decBasic.c:3484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3484) · [decDouble.c:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-66) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:3879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3879)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_91b2d0614845c9f9"></a>
## `decDoubleToWider`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decDouble` | Число в format decFloat, получающее результат преобразования |
| `arg2` | `@decQuad` | Число в format decFloatWider, которое будет сужено |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decDoubleToWider ( const decDouble * , decQuad * )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decDoubleToWider`](../number.lm2#L3911):**

```lm2
number\decimal\decnumber\decDoubleToWider(input_arg1 input_arg2)
```

**Реализация C:** [decCommon.c:1714 (decFloatToWider)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1714)

Источник: [decDouble.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-79) · [Адаптер LMX: number.lm2:3904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3904) · [decCommon.c:1703](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1703) · [decDouble.c:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-67) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:3904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3904) · [decCommon.c:1705](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1705)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_4f60a11ef1901a7d"></a>
## `decDoubleVersion`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @char`.

```c
extern const char * decDoubleVersion ( void )
```

**Нативный результат:** `const char *`.

**Форма вызова [`decDoubleVersion`](../number.lm2#L6114):**

```lm2
number\decimal\decnumber\decDoubleVersion()
```

<a id="worked-capi_4f60a11ef1901a7d"></a>
**Пример на LMX · `decDoubleVersion`**

Сохраним адрес, возвращённый `decDoubleVersion`, и проверим его перед обращением к данным.

```lm2
const: @char: address := number\decimal\decnumber\decDoubleVersion()
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [decCommon.c:1748 (decFloatVersion)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1748)

Источник: [decDouble.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-147) · [Адаптер LMX: number.lm2:6109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6109)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_999abc65b468d894"></a>
## `decDoubleXor`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Получает результат XOR для dfl и dfr |
| `arg2` | `const: @decDouble` | Первый decFloat (lhs) |
| `arg3` | `const: @decDouble` | Второй decFloat (rhs) |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoubleXor ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoubleXor`](../number.lm2#L4772):**

```lm2
number\decimal\decnumber\decDoubleXor(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decBasic.c:3528 (decFloatXor)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3528)

Источник: [decDouble.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-112) · [Адаптер LMX: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:3519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3519) · [decDouble.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-100) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4596) · [decBasic.c:3520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3520) · [decBasic.c:3521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3521) · [decBasic.c:3522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3522)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_c75196c69b78055a"></a>
## `decDoubleZero`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decDouble` | Число в format decFloat для integer +0 (q=0, c=+0) |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decDoubleZero ( decDouble * )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decDoubleZero`](../number.lm2#L6480):**

```lm2
number\decimal\decnumber\decDoubleZero(input_arg1)
```

<a id="worked-capi_c75196c69b78055a"></a>
**Пример на LMX · `decDoubleZero`**

Сохраним адрес, возвращённый `decDoubleZero`, и проверим его перед обращением к данным.

```lm2
@number\decimal\decnumber\decDouble: address := number\decimal\decnumber\decDoubleZero(inputDecDouble1)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [decCommon.c:1760 (decFloatZero)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1760)

Источник: [decDouble.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=ru#line-80) · [Адаптер LMX: number.lm2:6475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6475) · [decCommon.c:1755](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1755) · [decDouble.c:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=ru#line-68) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6475)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_e79e3cdf0f5aa609"></a>
## `decNumberAbs`

operator и элементарные function

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Результат C. C может совпадать с A. Вычисляется C = abs(A). |
| `arg2` | `const: @decNumber` | Операнд A. Вычисляется C = abs(A). |
| `arg3` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberAbs ( decNumber * , const decNumber * , decContext * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberAbs`](../number.lm2#L5264):**

```lm2
number\decimal\decnumber\decNumberAbs(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decNumber.c:727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-727)

Источник: [decNumber.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-109) · [Адаптер LMX: number.lm2:5254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5254) · [decNumber.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-110) · [Адаптер LMX: number.lm2:5254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5254) · [decNumber.c:717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-717) · [decNumber.c:718](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-718) · [decNumber.c:719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-719)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_2e1fc3233e6498ba"></a>
## `decNumberAdd`

Это просто вызывает процедуру, общую с Subtract.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Результат C. C может совпадать с A и/или B (например, X=X+X). Вычисляется C = A + B. |
| `arg2` | `const: @decNumber` | Операнд A. Вычисляется C = A + B. |
| `arg3` | `const: @decNumber` | Операнд B. Вычисляется C = A + B. |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberAdd ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberAdd`](../number.lm2#L5026):**

```lm2
number\decimal\decnumber\decNumberAdd(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decNumber.c:759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-759)

Источник: [decNumber.c:758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-758) · [decNumber.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-111) · [Адаптер LMX: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5014) · [decNumber.c:751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-751) · [decNumber.c:752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-752) · [decNumber.c:753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-753) · [decNumber.c:754](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-754)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_2e6cb7f0575570e1"></a>
## `decNumberAnd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Результат C. C может совпадать с A и/или B (например, X=X&X). Вычисляется C = A & B. |
| `arg2` | `const: @decNumber` | Операнд A. Вычисляется C = A & B. |
| `arg3` | `const: @decNumber` | Операнд B. Вычисляется C = A & B. |
| `arg4` | `@decContext` | Context для длины результата и error report |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberAnd ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberAnd`](../number.lm2#L5034):**

```lm2
number\decimal\decnumber\decNumberAnd(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decNumber.c:785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-785)

Источник: [decNumber.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-112) · [Адаптер LMX: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5014) · [decNumber.c:775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-775) · [decNumber.c:776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-776) · [decNumber.c:777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-777) · [decNumber.c:778](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-778)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_975d5892d3a7c2ba"></a>
## `decNumberClass`

Утилиты

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decNumber` | Проверяемый decNumber |
| `arg2` | `@decContext` | Context, используемый для Emin |

**Тип результата LMX:** `enum_decClass`.

```c
enum decClass decNumberClass ( const decNumber * , decContext * )
```

**Нативный результат:** `enum decClass`.

**Форма вызова [`decNumberClass`](../number.lm2#L3981):**

```lm2
number\decimal\decnumber\decNumberClass(input_arg1 input_arg2)
```

<a id="worked-capi_975d5892d3a7c2ba"></a>
**Пример на LMX · `decNumberClass`**

Соберём входные данные для `decNumberClass` в одном описании метода.

```lm2
ReadDecNumberClass:
    const: @number\decimal\decnumber\decNumber: inputDecNumber1
    @number\decimal\decnumber\decContext: inputDecContext2
    return: number\decimal\decnumber\enum_decClass
    run:
        return: number\decimal\decnumber\decNumberClass(inputDecNumber1 inputDecContext2)
```

При вызове `run` получим значение типа `enum_decClass`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [decNumber.c:3297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3297)

Источник: [decNumber.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-150) · [Адаптер LMX: number.lm2:3973](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3973) · [decNumber.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-151) · [Адаптер LMX: number.lm2:3973](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3973) · [decNumber.c:3293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3293) · [decNumber.c:3294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3294)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_2bd038f274daf88e"></a>
## `decNumberClassToString`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `enum_decClass` | Корректный decClass |

**Тип результата LMX:** `const: @char`.

```c
const char * decNumberClassToString ( enum decClass )
```

**Нативный результат:** `const char *`.

**Форма вызова [`decNumberClassToString`](../number.lm2#L3782):**

```lm2
number\decimal\decnumber\decNumberClassToString(input_arg1)
```

**Реализация C:** [decNumber.c:3325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3325)

Источник: [decNumber.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-152) · [Адаптер LMX: number.lm2:3777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3777) · [decNumber.c:3322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3322)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_48a8fb30259da612"></a>
## `decNumberCompare`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Результат C. C может совпадать с A и/или B (например, X=X?X). Вычисляется C = A ? B. |
| `arg2` | `const: @decNumber` | Операнд A. Вычисляется C = A ? B. |
| `arg3` | `const: @decNumber` | Операнд B. Вычисляется C = A ? B. |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberCompare ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberCompare`](../number.lm2#L5042):**

```lm2
number\decimal\decnumber\decNumberCompare(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decNumber.c:853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-853)

Источник: [decNumber.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-113) · [Адаптер LMX: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5014) · [decNumber.c:846](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-846) · [decNumber.c:847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-847) · [decNumber.c:848](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-848) · [decNumber.c:849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-849)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_dcc5568685397e91"></a>
## `decNumberCompareSignal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Результат C. C может совпадать с A и/или B (например, X=X?X). Вычисляется C = A ? B. |
| `arg2` | `const: @decNumber` | Операнд A. Вычисляется C = A ? B. |
| `arg3` | `const: @decNumber` | Операнд B. Вычисляется C = A ? B. |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberCompareSignal ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberCompareSignal`](../number.lm2#L5050):**

```lm2
number\decimal\decnumber\decNumberCompareSignal(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decNumber.c:873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-873)

Источник: [decNumber.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-114) · [Адаптер LMX: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5014) · [decNumber.c:866](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-866) · [decNumber.c:867](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-867) · [decNumber.c:868](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-868) · [decNumber.c:869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-869)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_9d9d1561aa80c83d"></a>
## `decNumberCompareTotal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Результат C. C может совпадать с A и/или B (например, X=X?X). Вычисляется C = A ? B, с total ordering. |
| `arg2` | `const: @decNumber` | Операнд A. Вычисляется C = A ? B, с total ordering. |
| `arg3` | `const: @decNumber` | Операнд B. Вычисляется C = A ? B, с total ordering. |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberCompareTotal ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberCompareTotal`](../number.lm2#L5059):**

```lm2
number\decimal\decnumber\decNumberCompareTotal(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decNumber.c:894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-894)

Источник: [decNumber.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-115) · [Адаптер LMX: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5014) · [decNumber.c:886](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-886) · [decNumber.c:887](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-887) · [decNumber.c:888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-888) · [decNumber.c:889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-889)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_295b071c8af3b68f"></a>
## `decNumberCompareTotalMag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Результат C. C может совпадать с A и/или B (например, X=X?X). Вычисляется C = \|A\| ? \|B\|, с total ordering. |
| `arg2` | `const: @decNumber` | Операнд A. Вычисляется C = \|A\| ? \|B\|, с total ordering. |
| `arg3` | `const: @decNumber` | Операнд B. Вычисляется C = \|A\| ? \|B\|, с total ordering. |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberCompareTotalMag ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberCompareTotalMag`](../number.lm2#L5068):**

```lm2
number\decimal\decnumber\decNumberCompareTotalMag(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decNumber.c:915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-915)

Источник: [decNumber.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-116) · [Адаптер LMX: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5014) · [decNumber.c:907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-907) · [decNumber.c:908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-908) · [decNumber.c:909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-909) · [decNumber.c:910](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-910)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_567ad1de010d57de"></a>
## `decNumberCopy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Целевой decNumber |
| `arg2` | `const: @decNumber` | Исходный decNumber |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberCopy ( decNumber * , const decNumber * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberCopy`](../number.lm2#L4957):**

```lm2
number\decimal\decnumber\decNumberCopy(input_arg1 input_arg2)
```

**Реализация C:** [decNumber.c:3350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3350)

Источник: [decNumber.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-153) · [Адаптер LMX: number.lm2:4950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4950) · [decNumber.c:3342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3342) · [decNumber.c:3343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3343)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_5a86896751c0e88c"></a>
## `decNumberCopyAbs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Результат C. C может совпадать с A |
| `arg2` | `const: @decNumber` | Операнд A |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberCopyAbs ( decNumber * , const decNumber * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberCopyAbs`](../number.lm2#L4963):**

```lm2
number\decimal\decnumber\decNumberCopyAbs(input_arg1 input_arg2)
```

**Реализация C:** [decNumber.c:3390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3390)

Источник: [decNumber.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-154) · [Адаптер LMX: number.lm2:4950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4950) · [decNumber.c:3383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3383) · [decNumber.c:3384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3384)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_3b45f7cde7459643"></a>
## `decNumberCopyNegate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Результат C. C может совпадать с A |
| `arg2` | `const: @decNumber` | Операнд A |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberCopyNegate ( decNumber * , const decNumber * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberCopyNegate`](../number.lm2#L4969):**

```lm2
number\decimal\decnumber\decNumberCopyNegate(input_arg1 input_arg2)
```

**Реализация C:** [decNumber.c:3411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3411)

Источник: [decNumber.h:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-155) · [Адаптер LMX: number.lm2:4950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4950) · [decNumber.c:3404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3404) · [decNumber.c:3405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3405)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_240244022eaff9d4"></a>
## `decNumberCopySign`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Результат C. C может совпадать с A |
| `arg2` | `const: @decNumber` | Операнд A |
| `arg3` | `const: @decNumber` | Операнд B |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberCopySign ( decNumber * , const decNumber * , const decNumber * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberCopySign`](../number.lm2#L4983):**

```lm2
number\decimal\decnumber\decNumberCopySign(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decNumber.c:3432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3432)

Источник: [decNumber.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-156) · [Адаптер LMX: number.lm2:4974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4974) · [decNumber.c:3425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3425) · [decNumber.c:3426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3426) · [decNumber.c:3427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3427)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_0f48797d23663d75"></a>
## `decNumberDivide`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Результат C. C может совпадать с A и/или B (например, X=X/X). Вычисляется C = A / B. |
| `arg2` | `const: @decNumber` | Операнд A. Вычисляется C = A / B. |
| `arg3` | `const: @decNumber` | Операнд B. Вычисляется C = A / B. |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberDivide ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberDivide`](../number.lm2#L5076):**

```lm2
number\decimal\decnumber\decNumberDivide(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decNumber.c:980](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-980)

Источник: [decNumber.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-117) · [Адаптер LMX: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5014) · [decNumber.c:973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-973) · [decNumber.c:974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-974) · [decNumber.c:975](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-975) · [decNumber.c:976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-976)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_52429a8c0d43bf1f"></a>
## `decNumberDivideInteger`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Результат C. C может совпадать с A и/или B (например, X=X#X). Вычисляется C = A # B, где # — integer divide operator. |
| `arg2` | `const: @decNumber` | Операнд A. Вычисляется C = A # B, где # — integer divide operator. |
| `arg3` | `const: @decNumber` | Операнд B. Вычисляется C = A # B, где # — integer divide operator. |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberDivideInteger ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberDivideInteger`](../number.lm2#L5085):**

```lm2
number\decimal\decnumber\decNumberDivideInteger(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decNumber.c:1003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1003)

Источник: [decNumber.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-118) · [Адаптер LMX: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5014) · [decNumber.c:996](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-996) · [decNumber.c:997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-997) · [decNumber.c:998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-998) · [decNumber.c:999](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-999)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_05d2a931888bce6a"></a>
## `decNumberExp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Результат C. C может совпадать с A. Вычисляется C = exp(A). |
| `arg2` | `const: @decNumber` | Операнд A. Вычисляется C = exp(A). |
| `arg3` | `@decContext` | Используемый context; rounding mode не влияет на результат |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberExp ( decNumber * , const decNumber * , decContext * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberExp`](../number.lm2#L5271):**

```lm2
number\decimal\decnumber\decNumberExp(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decNumber.c:1036](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1036)

Источник: [decNumber.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-119) · [Адаптер LMX: number.lm2:5254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5254) · [decNumber.c:1016](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1016) · [decNumber.c:1017](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1017) · [decNumber.c:1018](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1018)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_a640bd3db377046c"></a>
## `decNumberFMA`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Результат D. D может совпадать с A, B или C (например, X=FMA(X,X,X)). Вычисляется D = (A * B) + C с единственным rounding. |
| `arg2` | `const: @decNumber` | Операнд A. Вычисляется D = (A * B) + C с единственным rounding. |
| `arg3` | `const: @decNumber` | Операнд B. Вычисляется D = (A * B) + C с единственным rounding. |
| `arg4` | `const: @decNumber` | Операнд C [far hand side]. Вычисляется D = (A * B) + C с единственным rounding. |
| `arg5` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberFMA ( decNumber * , const decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberFMA`](../number.lm2#L5009):**

```lm2
number\decimal\decnumber\decNumberFMA(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

**Реализация C:** [decNumber.c:1092](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1092)

Источник: [decNumber.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-120) · [Адаптер LMX: number.lm2:4995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4995) · [decNumber.c:1081](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1081) · [decNumber.c:1082](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1082) · [decNumber.c:1083](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1083) · [decNumber.c:1084](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1084) · [decNumber.c:1085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1085)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_a11de71ff6110661"></a>
## `decNumberFromInt32`

Конверсии

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Десятичный объект для точной записи переданного нативного целого. † |
| `arg2` | `int32_t` | Знаковое или беззнаковое 32-битное целое для преобразования в десятичное число. † |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberFromInt32 ( decNumber * , int32_t )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberFromInt32`](../number.lm2#L4945):**

```lm2
number\decimal\decnumber\decNumberFromInt32(input_arg1 input_arg2)
```

**Реализация C:** [decNumber.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-334)

Источник: [decNumber.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-98) · [Адаптер LMX: number.lm2:4937](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4937) · [decNumber.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-99) · [Адаптер LMX: number.lm2:4937](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4937) · [decNumber.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-334) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4937](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4937)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_cd925b4b9fb536c1"></a>
## `decNumberFromString`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Структура числа для заполнения |
| `arg2` | `const: @char` | Преобразуемая string с завершением '\0' |
| `arg3` | `@decContext` | Context для обработки ошибок, определения максимальной доступной precision (set.digits), максимального и минимального exponent (set.emax и set.emin), допустимости extended values и проверки rounding mode при overflow или необходимости rounding. |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberFromString ( decNumber * , const char * , decContext * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberFromString`](../number.lm2#L4918):**

```lm2
number\decimal\decnumber\decNumberFromString(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decNumber.c:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-478)

Источник: [decNumber.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-101) · [Адаптер LMX: number.lm2:4907](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4907) · [decNumber.c:462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-462) · [decNumber.c:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-463) · [decNumber.c:464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-464)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_085f6cd256db992e"></a>
## `decNumberFromUInt32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Десятичный объект для точной записи переданного нативного целого. † |
| `arg2` | `uint32_t` | Знаковое или беззнаковое 32-битное целое для преобразования в десятичное число. † |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberFromUInt32 ( decNumber * , uint32_t )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberFromUInt32`](../number.lm2#L5383):**

```lm2
number\decimal\decnumber\decNumberFromUInt32(input_arg1 input_arg2)
```

**Реализация C:** [decNumber.c:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-347)

Источник: [decNumber.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-100) · [Адаптер LMX: number.lm2:5376](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5376) · [decNumber.c:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-347) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5376](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5376)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_59ebd4d203e4d590"></a>
## `decNumberGetBCD`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decNumber` | Десятичное число, коэффициент которого выводится по одной цифре на байт. † |
| `arg2` | `@uint8_t` | Выходной массив для dn->digits десятичных цифр: от старшей к младшей, по одной на байт. † |

**Тип результата LMX:** `@uint8_t`.

```c
uint8_t * decNumberGetBCD ( const decNumber * , uint8_t * )
```

**Нативный результат:** `uint8_t *`.

**Форма вызова [`decNumberGetBCD`](../number.lm2#L4030):**

```lm2
number\decimal\decnumber\decNumberGetBCD(input_arg1 input_arg2)
```

**Реализация C:** [decNumber.c:3455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3455)

Источник: [decNumber.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-106) · [Адаптер LMX: number.lm2:4023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4023) · [decNumber.c:3455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3455) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4023)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_6326a713faa602d5"></a>
## `decNumberInvert`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Результат C. C может совпадать с A (например, X=~X). Вычисляется C = ~A. |
| `arg2` | `const: @decNumber` | Операнд A. Вычисляется C = ~A. |
| `arg3` | `@decContext` | Context для длины результата и error report |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberInvert ( decNumber * , const decNumber * , decContext * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberInvert`](../number.lm2#L5278):**

```lm2
number\decimal\decnumber\decNumberInvert(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decNumber.c:1183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1183)

Источник: [decNumber.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-121) · [Адаптер LMX: number.lm2:5254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5254) · [decNumber.c:1174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1174) · [decNumber.c:1175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1175) · [decNumber.c:1176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1176)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_406b3dd40005bc77"></a>
## `decNumberIsNormal`

function для тестирования decNumbers (нормальность зависит от context)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decNumber` | Проверяемый decNumber |
| `arg2` | `@decContext` | Context, используемый для Emin |

**Тип результата LMX:** `int32_t`.

```c
int32_t decNumberIsNormal ( const decNumber * , decContext * )
```

**Нативный результат:** `int32_t`.

**Форма вызова [`decNumberIsNormal`](../number.lm2#L3993):**

```lm2
number\decimal\decnumber\decNumberIsNormal(input_arg1 input_arg2)
```

**Реализация C:** [decNumber.c:3514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3514)

Источник: [decNumber.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-164) · [Адаптер LMX: number.lm2:3985](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3985) · [decNumber.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-165) · [Адаптер LMX: number.lm2:3985](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3985) · [decNumber.c:3510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3510) · [decNumber.c:3511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3511)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_64b5c74b6749fbcd"></a>
## `decNumberIsSubnormal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decNumber` | Проверяемый decNumber |
| `arg2` | `@decContext` | Context, используемый для Emin |

**Тип результата LMX:** `int32_t`.

```c
int32_t decNumberIsSubnormal ( const decNumber * , decContext * )
```

**Нативный результат:** `int32_t`.

**Форма вызова [`decNumberIsSubnormal`](../number.lm2#L3999):**

```lm2
number\decimal\decnumber\decNumberIsSubnormal(input_arg1 input_arg2)
```

**Реализация C:** [decNumber.c:3534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3534)

Источник: [decNumber.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-166) · [Адаптер LMX: number.lm2:3985](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3985) · [decNumber.c:3530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3530) · [decNumber.c:3531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3531)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_60bfa78e4ccbcbfe"></a>
## `decNumberLn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Результат C. C может совпадать с A. Вычисляется C = ln(A). |
| `arg2` | `const: @decNumber` | Операнд A. Вычисляется C = ln(A). |
| `arg3` | `@decContext` | Используемый context; rounding mode не влияет на результат |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberLn ( decNumber * , const decNumber * , decContext * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberLn`](../number.lm2#L5285):**

```lm2
number\decimal\decnumber\decNumberLn(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decNumber.c:1256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1256)

Источник: [decNumber.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-122) · [Адаптер LMX: number.lm2:5254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5254) · [decNumber.c:1233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1233) · [decNumber.c:1234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1234) · [decNumber.c:1235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1235)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_97204599a58ce902"></a>
## `decNumberLog10`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Результат C. C может совпадать с A. Вычисляется C = log10(A). |
| `arg2` | `const: @decNumber` | Операнд A. Вычисляется C = log10(A). |
| `arg3` | `@decContext` | Используемый context; rounding mode не влияет на результат |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberLog10 ( decNumber * , const decNumber * , decContext * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberLog10`](../number.lm2#L5292):**

```lm2
number\decimal\decnumber\decNumberLog10(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decNumber.c:1384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1384)

Источник: [decNumber.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-124) · [Адаптер LMX: number.lm2:5254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5254) · [decNumber.c:1358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1358) · [decNumber.c:1359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1359) · [decNumber.c:1360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1360)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_35f30280f8353aee"></a>
## `decNumberLogB`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Десятичный объект для записи скорректированного десятичного показателя rhs. † |
| `arg2` | `const: @decNumber` | Исходное десятичное число для операции над показателем или нормализации. † |
| `arg3` | `@decContext` | Арифметический контекст с округлением и ограничениями формата, получающий флаги состояний операции. † |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberLogB ( decNumber * , const decNumber * , decContext * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberLogB`](../number.lm2#L5300):**

```lm2
number\decimal\decnumber\decNumberLogB(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decNumber.c:1322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1322)

Источник: [decNumber.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-123) · [Адаптер LMX: number.lm2:5254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5254) · [decNumber.c:1322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1322) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5254)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_99f1effb978a4964"></a>
## `decNumberMax`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Результат C. C может совпадать с A и/или B (например, X=X?X). Вычисляется C = A ? B, возвращая максимум по правилам 754. |
| `arg2` | `const: @decNumber` | Операнд A. Вычисляется C = A ? B, возвращая максимум по правилам 754. |
| `arg3` | `const: @decNumber` | Операнд B. Вычисляется C = A ? B, возвращая максимум по правилам 754. |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberMax ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberMax`](../number.lm2#L5094):**

```lm2
number\decimal\decnumber\decNumberMax(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decNumber.c:1532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1532)

Источник: [decNumber.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-125) · [Адаптер LMX: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5014) · [decNumber.c:1525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1525) · [decNumber.c:1526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1526) · [decNumber.c:1527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1527) · [decNumber.c:1528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1528)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_f3d8c1a3fb1c5518"></a>
## `decNumberMaxMag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Результат C. C может совпадать с A и/или B (например, X=X?X). Вычисляется C = A ? B, возвращая максимум по правилам 754. |
| `arg2` | `const: @decNumber` | Операнд A. Вычисляется C = A ? B, возвращая максимум по правилам 754. |
| `arg3` | `const: @decNumber` | Операнд B. Вычисляется C = A ? B, возвращая максимум по правилам 754. |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberMaxMag ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberMaxMag`](../number.lm2#L5103):**

```lm2
number\decimal\decnumber\decNumberMaxMag(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decNumber.c:1555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1555)

Источник: [decNumber.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-126) · [Адаптер LMX: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5014) · [decNumber.c:1548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1548) · [decNumber.c:1549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1549) · [decNumber.c:1550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1550) · [decNumber.c:1551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1551)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_064f0f7cdf65754d"></a>
## `decNumberMin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Результат C. C может совпадать с A и/или B (например, X=X?X). Вычисляется C = A ? B, возвращая минимум по правилам 754. |
| `arg2` | `const: @decNumber` | Операнд A. Вычисляется C = A ? B, возвращая минимум по правилам 754. |
| `arg3` | `const: @decNumber` | Операнд B. Вычисляется C = A ? B, возвращая минимум по правилам 754. |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberMin ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberMin`](../number.lm2#L5112):**

```lm2
number\decimal\decnumber\decNumberMin(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decNumber.c:1578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1578)

Источник: [decNumber.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-127) · [Адаптер LMX: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5014) · [decNumber.c:1571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1571) · [decNumber.c:1572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1572) · [decNumber.c:1573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1573) · [decNumber.c:1574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1574)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_6b36e0c0f89b2ffe"></a>
## `decNumberMinMag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Результат C. C может совпадать с A и/или B (например, X=X?X). Вычисляется C = A ? B, возвращая минимум по правилам 754. |
| `arg2` | `const: @decNumber` | Операнд A. Вычисляется C = A ? B, возвращая минимум по правилам 754. |
| `arg3` | `const: @decNumber` | Операнд B. Вычисляется C = A ? B, возвращая минимум по правилам 754. |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberMinMag ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberMinMag`](../number.lm2#L5121):**

```lm2
number\decimal\decnumber\decNumberMinMag(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decNumber.c:1601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1601)

Источник: [decNumber.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-128) · [Адаптер LMX: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5014) · [decNumber.c:1594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1594) · [decNumber.c:1595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1595) · [decNumber.c:1596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1596) · [decNumber.c:1597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1597)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_e1df28337a7e007f"></a>
## `decNumberMinus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Результат C. C может совпадать с A. Вычисляется C = 0 - A. |
| `arg2` | `const: @decNumber` | Операнд A. Вычисляется C = 0 - A. |
| `arg3` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberMinus ( decNumber * , const decNumber * , decContext * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberMinus`](../number.lm2#L5307):**

```lm2
number\decimal\decnumber\decNumberMinus(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decNumber.c:1626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1626)

Источник: [decNumber.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-129) · [Адаптер LMX: number.lm2:5254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5254) · [decNumber.c:1617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1617) · [decNumber.c:1618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1618) · [decNumber.c:1619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1619)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_3a8588dcde5585a0"></a>
## `decNumberMultiply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Результат C. C может совпадать с A и/или B (например, X=X+X). Вычисляется C = A x B. |
| `arg2` | `const: @decNumber` | Операнд A. Вычисляется C = A x B. |
| `arg3` | `const: @decNumber` | Операнд B. Вычисляется C = A x B. |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberMultiply ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberMultiply`](../number.lm2#L5129):**

```lm2
number\decimal\decnumber\decNumberMultiply(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decNumber.c:1900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1900)

Источник: [decNumber.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-130) · [Адаптер LMX: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5014) · [decNumber.c:1893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1893) · [decNumber.c:1894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1894) · [decNumber.c:1895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1895) · [decNumber.c:1896](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1896)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_082948a9eee0edb2"></a>
## `decNumberNextMinus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Результат C. C может совпадать с A. Вычисляется C = A - infinitesimal, с rounding к -Infinity. |
| `arg2` | `const: @decNumber` | Операнд A. Вычисляется C = A - infinitesimal, с rounding к -Infinity. |
| `arg3` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberNextMinus ( decNumber * , const decNumber * , decContext * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberNextMinus`](../number.lm2#L5315):**

```lm2
number\decimal\decnumber\decNumberNextMinus(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decNumber.c:1656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1656)

Источник: [decNumber.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-157) · [Адаптер LMX: number.lm2:5254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5254) · [decNumber.c:1650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1650) · [decNumber.c:1651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1651) · [decNumber.c:1652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1652)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_c1ee9b1ddce4b60e"></a>
## `decNumberNextPlus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Результат C. C может совпадать с A. Вычисляется C = A + infinitesimal, с rounding к +Infinity. |
| `arg2` | `const: @decNumber` | Операнд A. Вычисляется C = A + infinitesimal, с rounding к +Infinity. |
| `arg3` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberNextPlus ( decNumber * , const decNumber * , decContext * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberNextPlus`](../number.lm2#L5323):**

```lm2
number\decimal\decnumber\decNumberNextPlus(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decNumber.c:1692](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1692)

Источник: [decNumber.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-158) · [Адаптер LMX: number.lm2:5254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5254) · [decNumber.c:1686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1686) · [decNumber.c:1687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1687) · [decNumber.c:1688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1688)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_1ba5712361e6082b"></a>
## `decNumberNextToward`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Результат C. C может совпадать с A или B. Вычисляется C = A +/- infinitesimal с rounding к +/-Infinity в направлении B, согласно nextafter из 754-1985, изменённому при пересмотре, но исключённому из 754-2008. |
| `arg2` | `const: @decNumber` | Операнд A. Вычисляется C = A +/- infinitesimal с rounding к +/-Infinity в направлении B, согласно nextafter из 754-1985, изменённому при пересмотре, но исключённому из 754-2008. |
| `arg3` | `const: @decNumber` | Операнд B. Вычисляется C = A +/- infinitesimal с rounding к +/-Infinity в направлении B, согласно nextafter из 754-1985, изменённому при пересмотре, но исключённому из 754-2008. |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberNextToward ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberNextToward`](../number.lm2#L5141):**

```lm2
number\decimal\decnumber\decNumberNextToward(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decNumber.c:1732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1732)

Источник: [decNumber.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-159) · [Адаптер LMX: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5014) · [decNumber.c:1725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1725) · [decNumber.c:1726](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1726) · [decNumber.c:1727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1727) · [decNumber.c:1728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1728)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_54acd2e1c82beea8"></a>
## `decNumberNormalize`

Ранее известный как Нормализовать

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Десятичный объект для записи rhs после округления по контексту и удаления конечных нулей коэффициента. † |
| `arg2` | `const: @decNumber` | Исходное десятичное число для операции над показателем или нормализации. † |
| `arg3` | `@decContext` | Арифметический контекст с округлением и ограничениями формата, получающий флаги состояний операции. † |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberNormalize ( decNumber * , const decNumber * , decContext * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberNormalize`](../number.lm2#L5333):**

```lm2
number\decimal\decnumber\decNumberNormalize(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decNumber.c:2302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2302)

Источник: [decNumber.c:2301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2301) · [decNumber.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-131) · [Адаптер LMX: number.lm2:5254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5254) · [decNumber.c:2302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2302) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5254)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_2bfb4210f117dca8"></a>
## `decNumberOr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Результат C. C может совпадать с A и/или B (например, X=X\|X). Вычисляется C = A \| B. |
| `arg2` | `const: @decNumber` | Операнд A. Вычисляется C = A \| B. |
| `arg3` | `const: @decNumber` | Операнд B. Вычисляется C = A \| B. |
| `arg4` | `@decContext` | Context для длины результата и error report |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberOr ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberOr`](../number.lm2#L5149):**

```lm2
number\decimal\decnumber\decNumberOr(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decNumber.c:1800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1800)

Источник: [decNumber.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-132) · [Адаптер LMX: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5014) · [decNumber.c:1790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1790) · [decNumber.c:1791](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1791) · [decNumber.c:1792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1792) · [decNumber.c:1793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1793)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_9f7849a6b5e5aafa"></a>
## `decNumberPlus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Результат C. C может совпадать с A. Вычисляется C = 0 + A. |
| `arg2` | `const: @decNumber` | Операнд A. Вычисляется C = 0 + A. |
| `arg3` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberPlus ( decNumber * , const decNumber * , decContext * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberPlus`](../number.lm2#L5340):**

```lm2
number\decimal\decnumber\decNumberPlus(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decNumber.c:1870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1870)

Источник: [decNumber.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-133) · [Адаптер LMX: number.lm2:5254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5254) · [decNumber.c:1859](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1859) · [decNumber.c:1860](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1860) · [decNumber.c:1861](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1861)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_22b499bf6aa46b1b"></a>
## `decNumberPower`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Результат C. C может совпадать с A и/или B (например, X=X**X). Вычисляется C = A ** B. |
| `arg2` | `const: @decNumber` | Операнд A. Вычисляется C = A ** B. |
| `arg3` | `const: @decNumber` | Операнд B. Вычисляется C = A ** B. |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberPower ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberPower`](../number.lm2#L5157):**

```lm2
number\decimal\decnumber\decNumberPower(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decNumber.c:1937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1937)

Источник: [decNumber.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-134) · [Адаптер LMX: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5014) · [decNumber.c:1916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1916) · [decNumber.c:1917](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1917) · [decNumber.c:1918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1918) · [decNumber.c:1919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-1919)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Возведение в степень](https://ru.wikipedia.org/wiki/%D0%92%D0%BE%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5_%D0%B2_%D1%81%D1%82%D0%B5%D0%BF%D0%B5%D0%BD%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_2cbc4fecf54d0ce8"></a>
## `decNumberQuantize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Результат C. C может совпадать с A или B. Вычисляется C = op(A, B), где op изменяет coefficient числа C через rounding или shift так, чтобы exponent (-scale) числа C совпал с exponent числа B. Численное значение C равно A с учётом возможного rounding. |
| `arg2` | `const: @decNumber` | Операнд A, изменяемое число. Вычисляется C = op(A, B), где op изменяет coefficient числа C через rounding или shift так, чтобы exponent (-scale) числа C совпал с exponent числа B. Численное значение C равно A с учётом возможного rounding. |
| `arg3` | `const: @decNumber` | Операнд B: число, с exponent которого требуется совпадение. Вычисляется C = op(A, B), где op изменяет coefficient числа C через rounding или shift так, чтобы exponent (-scale) числа C совпал с exponent числа B. Численное значение C равно A с учётом возможного rounding. |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberQuantize ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberQuantize`](../number.lm2#L5171):**

```lm2
number\decimal\decnumber\decNumberQuantize(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decNumber.c:2282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2282)

Источник: [decNumber.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-135) · [Адаптер LMX: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5014) · [decNumber.c:2272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2272) · [decNumber.c:2273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2273) · [decNumber.c:2274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2274) · [decNumber.c:2275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2275)

**По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_15cb34d884e11f88"></a>
## `decNumberReduce`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Десятичный объект для записи rhs после округления по контексту и удаления конечных нулей коэффициента. † |
| `arg2` | `const: @decNumber` | Исходное десятичное число для операции над показателем или нормализации. † |
| `arg3` | `@decContext` | Арифметический контекст с округлением и ограничениями формата, получающий флаги состояний операции. † |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberReduce ( decNumber * , const decNumber * , decContext * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberReduce`](../number.lm2#L5349):**

```lm2
number\decimal\decnumber\decNumberReduce(input_arg1 input_arg2 input_arg3)
```

<a id="worked-capi_15cb34d884e11f88"></a>
**Пример на LMX · `decNumberReduce`**

Сохраним адрес, возвращённый `decNumberReduce`, и проверим его перед обращением к данным.

```lm2
@number\decimal\decnumber\decNumber: address := number\decimal\decnumber\decNumberReduce(inputDecNumber1 inputDecNumber2 inputDecContext3)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [decNumber.c:2307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2307)

Источник: [decNumber.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-136) · [Адаптер LMX: number.lm2:5254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5254) · [decNumber.c:2307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2307) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5254)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_3a84f88b7919600b"></a>
## `decNumberRemainder`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Результат C. C может совпадать с A и/или B (например, X=X%X). Вычисляется C = A % B. |
| `arg2` | `const: @decNumber` | Операнд A. Вычисляется C = A % B. |
| `arg3` | `const: @decNumber` | Операнд B. Вычисляется C = A % B. |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberRemainder ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberRemainder`](../number.lm2#L5179):**

```lm2
number\decimal\decnumber\decNumberRemainder(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decNumber.c:2391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2391)

Источник: [decNumber.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-137) · [Адаптер LMX: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5014) · [decNumber.c:2384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2384) · [decNumber.c:2385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2385) · [decNumber.c:2386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2386) · [decNumber.c:2387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2387)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_e94fca15ee372726"></a>
## `decNumberRemainderNear`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Результат C. C может совпадать с A и/или B (например, X=X%X). Вычисляется C = A % B, где % — IEEE remainder operator. |
| `arg2` | `const: @decNumber` | Операнд A. Вычисляется C = A % B, где % — IEEE remainder operator. |
| `arg3` | `const: @decNumber` | Операнд B. Вычисляется C = A % B, где % — IEEE remainder operator. |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberRemainderNear ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberRemainderNear`](../number.lm2#L5188):**

```lm2
number\decimal\decnumber\decNumberRemainderNear(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decNumber.c:2414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2414)

Источник: [decNumber.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-138) · [Адаптер LMX: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5014) · [decNumber.c:2407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2407) · [decNumber.c:2408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2408) · [decNumber.c:2409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2409) · [decNumber.c:2410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2410)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_676b03d3dc53c651"></a>
## `decNumberRescale`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Результат C. C может совпадать с A или B. Вычисляется C = op(A, B), где op изменяет coefficient числа C через rounding или shift так, чтобы exponent (-scale) числа C получил значение B. Численное значение C равно A с учётом возможного rounding. |
| `arg2` | `const: @decNumber` | Операнд A, изменяемое число. Вычисляется C = op(A, B), где op изменяет coefficient числа C через rounding или shift так, чтобы exponent (-scale) числа C получил значение B. Численное значение C равно A с учётом возможного rounding. |
| `arg3` | `const: @decNumber` | Операнд B: требуемый exponent. Вычисляется C = op(A, B), где op изменяет coefficient числа C через rounding или shift так, чтобы exponent (-scale) числа C получил значение B. Численное значение C равно A с учётом возможного rounding. |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberRescale ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberRescale`](../number.lm2#L5202):**

```lm2
number\decimal\decnumber\decNumberRescale(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decNumber.c:2371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2371)

Источник: [decNumber.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-139) · [Адаптер LMX: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5014) · [decNumber.c:2361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2361) · [decNumber.c:2362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2362) · [decNumber.c:2363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2363) · [decNumber.c:2364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2364)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_cc5de99d11fa0720"></a>
## `decNumberRotate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Результат C. C может совпадать с A и/или B (например, X=XrotX). Вычисляется C = A rot B по основанию ten с rotate set->digits digits. |
| `arg2` | `const: @decNumber` | Операнд A. Вычисляется C = A rot B по основанию ten с rotate set->digits digits. |
| `arg3` | `const: @decNumber` | Операнд B: число digits для rotate (при -ve вправо). Вычисляется C = A rot B по основанию ten с rotate set->digits digits. |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberRotate ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberRotate`](../number.lm2#L5212):**

```lm2
number\decimal\decnumber\decNumberRotate(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decNumber.c:2450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2450)

Источник: [decNumber.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-140) · [Адаптер LMX: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5014) · [decNumber.c:2431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2431) · [decNumber.c:2432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2432) · [decNumber.c:2433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2433) · [decNumber.c:2434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2434)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_e19b2e669755bdc0"></a>
## `decNumberSameQuantum`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Результирующее число, которое будет содержать 0 или 1 |
| `arg2` | `const: @decNumber` | Проверяемое число |
| `arg3` | `const: @decNumber` | Второй операнд (обычно pattern) |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberSameQuantum ( decNumber * , const decNumber * , const decNumber * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberSameQuantum`](../number.lm2#L4990):**

```lm2
number\decimal\decnumber\decNumberSameQuantum(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decNumber.c:2571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2571)

Источник: [decNumber.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-141) · [Адаптер LMX: number.lm2:4974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4974) · [decNumber.c:2565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2565) · [decNumber.c:2566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2566) · [decNumber.c:2567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2567)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_3243e96508d10282"></a>
## `decNumberScaleB`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Результат C. C может совпадать с A или B. Вычисляется C = A x 10**B, где B — integer (q=0) с максимальным модулем 2*(emax+digits). |
| `arg2` | `const: @decNumber` | Операнд A, изменяемое число. Вычисляется C = A x 10**B, где B — integer (q=0) с максимальным модулем 2*(emax+digits). |
| `arg3` | `const: @decNumber` | Операнд B: требуемая степень ten. Вычисляется C = A x 10**B, где B — integer (q=0) с максимальным модулем 2*(emax+digits). |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberScaleB ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberScaleB`](../number.lm2#L5223):**

```lm2
number\decimal\decnumber\decNumberScaleB(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decNumber.c:2606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2606)

Источник: [decNumber.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-142) · [Адаптер LMX: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5014) · [decNumber.c:2597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2597) · [decNumber.c:2598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2598) · [decNumber.c:2599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2599) · [decNumber.c:2600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2600)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_7618bd67b05fd75a"></a>
## `decNumberSetBCD`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Десятичный объект, коэффициент которого заменяется переданными неупакованными цифрами. † |
| `arg2` | `const: @uint8_t` | Входные десятичные цифры от старшей к младшей, по одной цифре на байт. † |
| `arg3` | `uint32_t` | Количество десятичных цифр во входном массиве bcd. † |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberSetBCD ( decNumber * , const uint8_t * , uint32_t )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberSetBCD`](../number.lm2#L4932):**

```lm2
number\decimal\decnumber\decNumberSetBCD(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decNumber.c:3489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3489)

Источник: [decNumber.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-107) · [Адаптер LMX: number.lm2:4923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4923) · [decNumber.c:3489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3489) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4923)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_739abe9e8a50b74a"></a>
## `decNumberShift`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Результат C. C может совпадать с A и/или B (например, X=X<<X). Вычисляется C = A << B или C = A >> -B (по основанию ten). |
| `arg2` | `const: @decNumber` | Операнд A. Вычисляется C = A << B или C = A >> -B (по основанию ten). |
| `arg3` | `const: @decNumber` | Операнд B: число digits для shift (при -ve вправо). Вычисляется C = A << B или C = A >> -B (по основанию ten). |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberShift ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberShift`](../number.lm2#L5233):**

```lm2
number\decimal\decnumber\decNumberShift(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decNumber.c:2672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2672)

Источник: [decNumber.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-143) · [Адаптер LMX: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5014) · [decNumber.c:2656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2656) · [decNumber.c:2657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2657) · [decNumber.c:2658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2658) · [decNumber.c:2659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2659)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_82e239f1c8b7471b"></a>
## `decNumberSquareRoot`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Результат C. C может совпадать с A. Вычисляется C = squareroot(A). |
| `arg2` | `const: @decNumber` | Операнд A. Вычисляется C = squareroot(A). |
| `arg3` | `@decContext` | Используемый context; rounding mode не влияет на результат |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberSquareRoot ( decNumber * , const decNumber * , decContext * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberSquareRoot`](../number.lm2#L5356):**

```lm2
number\decimal\decnumber\decNumberSquareRoot(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decNumber.c:2801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2801)

Источник: [decNumber.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-144) · [Адаптер LMX: number.lm2:5254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5254) · [decNumber.c:2734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2734) · [decNumber.c:2735](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2735) · [decNumber.c:2736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-2736)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_174a33509817b343"></a>
## `decNumberSubtract`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Результат C. C может совпадать с A и/или B (например, X=X-X). Вычисляется C = A - B. |
| `arg2` | `const: @decNumber` | Операнд A. Вычисляется C = A - B. |
| `arg3` | `const: @decNumber` | Операнд B. Вычисляется C = A - B. |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberSubtract ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberSubtract`](../number.lm2#L5241):**

```lm2
number\decimal\decnumber\decNumberSubtract(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decNumber.c:3143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3143)

Источник: [decNumber.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-145) · [Адаптер LMX: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5014) · [decNumber.c:3136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3136) · [decNumber.c:3137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3137) · [decNumber.c:3138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3138) · [decNumber.c:3139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3139)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_808fa7a4ed45747b"></a>
## `decNumberToEngString`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decNumber` | Десятичное число для представления завершённой нулём десятичной строкой. † |
| `arg2` | `@char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `@char`.

```c
char * decNumberToEngString ( const decNumber * , char * )
```

**Нативный результат:** `char *`.

**Форма вызова [`decNumberToEngString`](../number.lm2#L3962):**

```lm2
number\decimal\decnumber\decNumberToEngString(input_arg1 input_arg2)
```

**Реализация C:** [decNumber.c:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-453)

Источник: [decNumber.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-103) · [Адаптер LMX: number.lm2:3955](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3955) · [decNumber.c:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-453) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:3955](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3955)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_950d09c9247538d6"></a>
## `decNumberToInt32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decNumber` | Десятичный операнд для преобразования в возвращаемое 32-битное целое. † |
| `arg2` | `@decContext` | Арифметический контекст с округлением и ограничениями формата, получающий флаги состояний операции. † |

**Тип результата LMX:** `int32_t`.

```c
int32_t decNumberToInt32 ( const decNumber * , decContext * )
```

**Нативный результат:** `int32_t`.

**Форма вызова [`decNumberToInt32`](../number.lm2#L4006):**

```lm2
number\decimal\decnumber\decNumberToInt32(input_arg1 input_arg2)
```

**Реализация C:** [decNumber.c:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-369)

Источник: [decNumber.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-105) · [Адаптер LMX: number.lm2:3985](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3985) · [decNumber.c:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-369) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:3985](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3985)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_7b2f0ce86c8ecfa2"></a>
## `decNumberToIntegralExact`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Результат |
| `arg2` | `const: @decNumber` | Входное число |
| `arg3` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberToIntegralExact ( decNumber * , const decNumber * , decContext * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberToIntegralExact`](../number.lm2#L5363):**

```lm2
number\decimal\decnumber\decNumberToIntegralExact(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decNumber.c:3176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3176)

Источник: [decNumber.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-146) · [Адаптер LMX: number.lm2:5254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5254) · [decNumber.c:3159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3159) · [decNumber.c:3160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3160) · [decNumber.c:3161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3161)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_7baff53195532044"></a>
## `decNumberToIntegralValue`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Десятичный объект для записи округлённого целого значения. † |
| `arg2` | `const: @decNumber` | Десятичное число, округляемое до целого десятичного значения. † |
| `arg3` | `@decContext` | Арифметический контекст с округлением и ограничениями формата, получающий флаги состояний операции. † |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberToIntegralValue ( decNumber * , const decNumber * , decContext * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberToIntegralValue`](../number.lm2#L5371):**

```lm2
number\decimal\decnumber\decNumberToIntegralValue(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decNumber.c:3206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3206)

Источник: [decNumber.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-147) · [Адаптер LMX: number.lm2:5254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5254) · [decNumber.c:3206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3206) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5254)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_e6d2118bf042bb2e"></a>
## `decNumberToString`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decNumber` | Десятичное число для представления завершённой нулём десятичной строкой. † |
| `arg2` | `@char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `@char`.

```c
char * decNumberToString ( const decNumber * , char * )
```

**Нативный результат:** `char *`.

**Форма вызова [`decNumberToString`](../number.lm2#L3968):**

```lm2
number\decimal\decnumber\decNumberToString(input_arg1 input_arg2)
```

**Реализация C:** [decNumber.c:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-448)

Источник: [decNumber.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-102) · [Адаптер LMX: number.lm2:3955](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3955) · [decNumber.c:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-448) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:3955](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3955)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_b25980f4583e47c0"></a>
## `decNumberToUInt32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decNumber` | Десятичный операнд для преобразования в возвращаемое 32-битное целое. † |
| `arg2` | `@decContext` | Арифметический контекст с округлением и ограничениями формата, получающий флаги состояний операции. † |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t decNumberToUInt32 ( const decNumber * , decContext * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`decNumberToUInt32`](../number.lm2#L4018):**

```lm2
number\decimal\decnumber\decNumberToUInt32(input_arg1 input_arg2)
```

**Реализация C:** [decNumber.c:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-405)

Источник: [decNumber.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-104) · [Адаптер LMX: number.lm2:4010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4010) · [decNumber.c:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-405) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4010)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_b489eb12714725c3"></a>
## `decNumberTrim`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Число для операции trim |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberTrim ( decNumber * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberTrim`](../number.lm2#L6490):**

```lm2
number\decimal\decnumber\decNumberTrim(input_arg1)
```

<a id="worked-capi_b489eb12714725c3"></a>
**Пример на LMX · `decNumberTrim`**

Сохраним адрес, возвращённый `decNumberTrim`, и проверим его перед обращением к данным.

```lm2
@number\decimal\decnumber\decNumber: address := number\decimal\decnumber\decNumberTrim(inputDecNumber1)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [decNumber.c:3558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3558)

Источник: [decNumber.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-160) · [Адаптер LMX: number.lm2:6485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6485) · [decNumber.c:3551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3551)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_3ce24317240c3f25"></a>
## `decNumberVersion`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @char`.

```c
const char * decNumberVersion ( void )
```

**Нативный результат:** `const char *`.

**Форма вызова [`decNumberVersion`](../number.lm2#L6119):**

```lm2
number\decimal\decnumber\decNumberVersion()
```

**Реализация C:** [decNumber.c:3573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3573)

Источник: [decNumber.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-161) · [Адаптер LMX: number.lm2:6109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6109)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_acf919a920a6d31c"></a>
## `decNumberXor`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Результат C. C может совпадать с A и/или B (например, X=X^X). Вычисляется C = A ^ B. |
| `arg2` | `const: @decNumber` | Операнд A. Вычисляется C = A ^ B. |
| `arg3` | `const: @decNumber` | Операнд B. Вычисляется C = A ^ B. |
| `arg4` | `@decContext` | Context для длины результата и error report |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberXor ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberXor`](../number.lm2#L5249):**

```lm2
number\decimal\decnumber\decNumberXor(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decNumber.c:3232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3232)

Источник: [decNumber.h:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-148) · [Адаптер LMX: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5014) · [decNumber.c:3222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3222) · [decNumber.c:3223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3223) · [decNumber.c:3224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3224) · [decNumber.c:3225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3225)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_77e9bdf974669374"></a>
## `decNumberZero`

Memset не используется, поскольку в некоторых средах он работает намного медленнее.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decNumber` | Устанавливаемое число с местом для одной digit |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decNumberZero ( decNumber * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decNumberZero`](../number.lm2#L6496):**

```lm2
number\decimal\decnumber\decNumberZero(input_arg1)
```

<a id="worked-capi_77e9bdf974669374"></a>
**Пример на LMX · `decNumberZero`**

Сохраним адрес, возвращённый `decNumberZero`, и проверим его перед обращением к данным.

```lm2
@number\decimal\decnumber\decNumber: address := number\decimal\decnumber\decNumberZero(inputDecNumber1)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [decNumber.c:3586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3586)

Источник: [decNumber.c:3585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3585) · [decNumber.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=ru#line-162) · [Адаптер LMX: number.lm2:6485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6485) · [decNumber.c:3580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=ru#line-3580)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_695c0b8d0368871a"></a>
## `decPackedFromNumber`

Конверсии

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@uint8_t` | Выходной массив упакованного десятичного числа, выровненного вправо, с конечным полубайтом знака. † |
| `arg2` | `int32_t` | Длина массива упакованного десятичного числа bcd в байтах. † |
| `arg3` | `@int32_t` | Выходной масштаб, равный десятичному показателю dn с обратным знаком. † |
| `arg4` | `const: @decNumber` | Исходное десятичное число для записи упакованными цифрами с полубайтом знака. † |

**Тип результата LMX:** `@uint8_t`.

```c
uint8_t * decPackedFromNumber ( uint8_t * , int32_t , int32_t * , const decNumber * )
```

**Нативный результат:** `uint8_t *`.

**Форма вызова [`decPackedFromNumber`](../number.lm2#L6105):**

```lm2
number\decimal\decnumber\decPackedFromNumber(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decPacked.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecPacked.c&lang=ru#line-59)

Источник: [decPacked.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecPacked.h&lang=ru#line-46) · [Адаптер LMX: number.lm2:6093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6093) · [decPacked.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecPacked.h&lang=ru#line-47) · [Адаптер LMX: number.lm2:6093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6093) · [decPacked.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecPacked.c&lang=ru#line-59) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6093)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_f60686a060749105"></a>
## `decPackedToNumber`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @uint8_t` | Входные упакованные десятичные байты: по две цифры на байт, кроме конечного полубайта знака. † |
| `arg2` | `int32_t` | Длина массива упакованного десятичного числа bcd в байтах. † |
| `arg3` | `const: @int32_t` | Входной масштаб; значение с обратным знаком становится десятичным показателем. † |
| `arg4` | `@decNumber` | Десятичный объект для записи числа, декодированного из упакованных байтов и масштаба. † |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decPackedToNumber ( const uint8_t * , int32_t , const int32_t * , decNumber * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decPackedToNumber`](../number.lm2#L3809):**

```lm2
number\decimal\decnumber\decPackedToNumber(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decPacked.c:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecPacked.c&lang=ru#line-147)

Источник: [decPacked.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecPacked.h&lang=ru#line-49) · [Адаптер LMX: number.lm2:3797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3797) · [decPacked.c:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecPacked.c&lang=ru#line-147) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:3797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3797)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_5262ae8b8c671a1c"></a>
## `decQuadAbs`

Вычислительный (результат — decQuad)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decQuad` | Получает canonicalized df со sign 0 |
| `arg2` | `const: @decQuad` | decFloat для операции abs |
| `arg3` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decQuadAbs ( decQuad * , const decQuad * , decContext * )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decQuadAbs`](../number.lm2#L5746):**

```lm2
number\decimal\decnumber\decQuadAbs(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decBasic.c:1069 (decFloatAbs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1069)

Источник: [decQuad.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-104) · [Адаптер LMX: number.lm2:5736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5736) · [decQuad.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-105) · [Адаптер LMX: number.lm2:5736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5736) · [decBasic.c:1058](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1058) · [decQuad.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-61) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5736) · [decBasic.c:1059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1059) · [decBasic.c:1060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1060)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_379eb11a7e629a62"></a>
## `decQuadAdd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decQuad` | Десятичный объект для записи округлённой суммы dfl и dfr. † |
| `arg2` | `const: @decQuad` | Левое (dfl) или правое (dfr) десятичное слагаемое. † |
| `arg3` | `const: @decQuad` | Левое (dfl) или правое (dfr) десятичное слагаемое. † |
| `arg4` | `@decContext` | Арифметический контекст с округлением и ограничениями формата, получающий флаги состояний операции. † |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decQuadAdd ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decQuadAdd`](../number.lm2#L5567):**

```lm2
number\decimal\decnumber\decQuadAdd(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decBasic.c:1102 (decFloatAdd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1102)

Источник: [decQuad.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-106) · [Адаптер LMX: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:1102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1102) · [decQuad.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-64) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_fa5d03c11c12a315"></a>
## `decQuadAnd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decQuad` | Получает результат AND для dfl и dfr |
| `arg2` | `const: @decQuad` | Первый decFloat (lhs) |
| `arg3` | `const: @decQuad` | Второй decFloat (rhs) |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decQuadAnd ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decQuadAnd`](../number.lm2#L5575):**

```lm2
number\decimal\decnumber\decQuadAnd(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decBasic.c:1582 (decFloatAnd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1582)

Источник: [decQuad.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-107) · [Адаптер LMX: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:1573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1573) · [decQuad.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-65) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:1574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1574) · [decBasic.c:1575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1575) · [decBasic.c:1576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1576)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_15e59e89f85bcd92"></a>
## `decQuadCanonical`

Копии

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decQuad` | Получает canonicalized df |
| `arg2` | `const: @decQuad` | decFloat для копирования и приведения к canonical form |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decQuadCanonical ( decQuad * , const decQuad * )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decQuadCanonical`](../number.lm2#L5486):**

```lm2
number\decimal\decnumber\decQuadCanonical(input_arg1 input_arg2)
```

<a id="worked-capi_15e59e89f85bcd92"></a>
**Пример на LMX · `decQuadCanonical`**

Сохраним адрес, возвращённый `decQuadCanonical`, и проверим его перед обращением к данным.

```lm2
@number\decimal\decnumber\decQuad: address := number\decimal\decnumber\decQuadCanonical(inputDecQuad1 inputDecQuad2)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [decBasic.c:1611 (decFloatCanonical)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1611)

Источник: [decQuad.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-142) · [Адаптер LMX: number.lm2:5478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5478) · [decQuad.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-143) · [Адаптер LMX: number.lm2:5478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5478) · [decBasic.c:1605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1605) · [decQuad.c:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-99) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5478) · [decBasic.c:1606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1606)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_7c6b18ee2f4851bf"></a>
## `decQuadClass`

Невычислительный

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decQuad` | Проверяемый decFloat |

**Тип результата LMX:** `enum_decClass`.

```c
extern enum decClass decQuadClass ( const decQuad * )
```

**Нативный результат:** `enum decClass`.

**Форма вызова [`decQuadClass`](../number.lm2#L6295):**

```lm2
number\decimal\decnumber\decQuadClass(input_arg1)
```

<a id="worked-capi_7c6b18ee2f4851bf"></a>
**Пример на LMX · `decQuadClass`**

Соберём входные данные для `decQuadClass` в одном описании метода.

```lm2
ReadDecQuadClass:
    const: @number\decimal\decnumber\decQuad: inputDecQuad1
    return: number\decimal\decnumber\enum_decClass
    run:
        return: number\decimal\decnumber\decQuadClass(inputDecQuad1)
```

При вызове `run` получим значение типа `enum_decClass`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [decBasic.c:1621 (decFloatClass)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1621)

Источник: [decQuad.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-149) · [Адаптер LMX: number.lm2:6289](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6289) · [decQuad.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-150) · [Адаптер LMX: number.lm2:6289](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6289) · [decBasic.c:1618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1618) · [decQuad.c:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-106) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6289](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6289)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_922396eebd770d02"></a>
## `decQuadClassString`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decQuad` | Проверяемый decFloat |

**Тип результата LMX:** `const: @char`.

```c
extern const char * decQuadClassString ( const decQuad * )
```

**Нативный результат:** `const char *`.

**Форма вызова [`decQuadClassString`](../number.lm2#L6285):**

```lm2
number\decimal\decnumber\decQuadClassString(input_arg1)
```

**Реализация C:** [decBasic.c:1653 (decFloatClassString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1653)

Источник: [decQuad.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-151) · [Адаптер LMX: number.lm2:6280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6280) · [decBasic.c:1650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1650) · [decQuad.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-109) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6280)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_bfa83fae26e60a31"></a>
## `decQuadCompare`

Сравнения

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decQuad` | Получает результат сравнения dfl и dfr |
| `arg2` | `const: @decQuad` | Первый decFloat (lhs) |
| `arg3` | `const: @decQuad` | Второй decFloat (rhs) |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decQuadCompare ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decQuadCompare`](../number.lm2#L5584):**

```lm2
number\decimal\decnumber\decQuadCompare(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decBasic.c:1677 (decFloatCompare)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1677)

Источник: [decQuad.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-136) · [Адаптер LMX: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decQuad.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-137) · [Адаптер LMX: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:1671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1671) · [decQuad.c:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-93) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:1672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1672) · [decBasic.c:1673](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1673) · [decBasic.c:1674](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1674)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_6a6707d8706aa3ac"></a>
## `decQuadCompareSignal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decQuad` | Получает результат сравнения dfl и dfr |
| `arg2` | `const: @decQuad` | Первый decFloat (lhs) |
| `arg3` | `const: @decQuad` | Второй decFloat (rhs) |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decQuadCompareSignal ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decQuadCompareSignal`](../number.lm2#L5592):**

```lm2
number\decimal\decnumber\decQuadCompareSignal(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decBasic.c:1701 (decFloatCompareSignal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1701)

Источник: [decQuad.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-138) · [Адаптер LMX: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:1695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1695) · [decQuad.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-96) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:1696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1696) · [decBasic.c:1697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1697) · [decBasic.c:1698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1698)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_53fcd9b15eaddb46"></a>
## `decQuadCompareTotal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decQuad` | Получает результат сравнения dfl и dfr |
| `arg2` | `const: @decQuad` | Первый decFloat (lhs) |
| `arg3` | `const: @decQuad` | Второй decFloat (rhs) |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decQuadCompareTotal ( decQuad * , const decQuad * , const decQuad * )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decQuadCompareTotal`](../number.lm2#L5518):**

```lm2
number\decimal\decnumber\decQuadCompareTotal(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decBasic.c:1727 (decFloatCompareTotal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1727)

Источник: [decQuad.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-139) · [Адаптер LMX: number.lm2:5509](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5509) · [decBasic.c:1722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1722) · [decQuad.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-97) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5509](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5509) · [decBasic.c:1723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1723) · [decBasic.c:1724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1724)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_5171d1b1856921dc"></a>
## `decQuadCompareTotalMag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decQuad` | Получает результат сравнения abs(dfl) и abs(dfr) |
| `arg2` | `const: @decQuad` | Первый decFloat (lhs) |
| `arg3` | `const: @decQuad` | Второй decFloat (rhs) |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decQuadCompareTotalMag ( decQuad * , const decQuad * , const decQuad * )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decQuadCompareTotalMag`](../number.lm2#L5525):**

```lm2
number\decimal\decnumber\decQuadCompareTotalMag(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decBasic.c:1793 (decFloatCompareTotalMag)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1793)

Источник: [decQuad.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-140) · [Адаптер LMX: number.lm2:5509](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5509) · [decBasic.c:1788](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1788) · [decQuad.c:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-98) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5509](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5509) · [decBasic.c:1789](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1789) · [decBasic.c:1790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1790)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_311a1f9e2d2060e7"></a>
## `decQuadCopy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decQuad` | Получает копию dfl |
| `arg2` | `const: @decQuad` | Копируемый decFloat |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decQuadCopy ( decQuad * , const decQuad * )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decQuadCopy`](../number.lm2#L5492):**

```lm2
number\decimal\decnumber\decQuadCopy(input_arg1 input_arg2)
```

**Реализация C:** [decBasic.c:1817 (decFloatCopy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1817)

Источник: [decQuad.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-144) · [Адаптер LMX: number.lm2:5478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5478) · [decBasic.c:1811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1811) · [decQuad.c:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-102) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5478) · [decBasic.c:1812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1812)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_43990465891fc55e"></a>
## `decQuadCopyAbs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decQuad` | Получает копию dfl со sign bit 0 |
| `arg2` | `const: @decQuad` | Копируемый decFloat |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decQuadCopyAbs ( decQuad * , const decQuad * )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decQuadCopyAbs`](../number.lm2#L5498):**

```lm2
number\decimal\decnumber\decQuadCopyAbs(input_arg1 input_arg2)
```

**Реализация C:** [decBasic.c:1831 (decFloatCopyAbs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1831)

Источник: [decQuad.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-145) · [Адаптер LMX: number.lm2:5478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5478) · [decBasic.c:1825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1825) · [decQuad.c:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-103) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5478) · [decBasic.c:1826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1826)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_c4d90fb21ebffe82"></a>
## `decQuadCopyNegate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decQuad` | Получает копию dfl с инвертированным sign bit |
| `arg2` | `const: @decQuad` | Копируемый decFloat |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decQuadCopyNegate ( decQuad * , const decQuad * )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decQuadCopyNegate`](../number.lm2#L5504):**

```lm2
number\decimal\decnumber\decQuadCopyNegate(input_arg1 input_arg2)
```

**Реализация C:** [decBasic.c:1846 (decFloatCopyNegate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1846)

Источник: [decQuad.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-146) · [Адаптер LMX: number.lm2:5478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5478) · [decBasic.c:1840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1840) · [decQuad.c:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-104) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5478) · [decBasic.c:1841](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1841)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_15f94310d8d06b44"></a>
## `decQuadCopySign`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decQuad` | Получает результат копирования dfl со sign от dfr |
| `arg2` | `const: @decQuad` | Первый decFloat (lhs) |
| `arg3` | `const: @decQuad` | Второй decFloat (rhs) |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decQuadCopySign ( decQuad * , const decQuad * , const decQuad * )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decQuadCopySign`](../number.lm2#L5532):**

```lm2
number\decimal\decnumber\decQuadCopySign(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decBasic.c:1862 (decFloatCopySign)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1862)

Источник: [decQuad.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-147) · [Адаптер LMX: number.lm2:5509](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5509) · [decBasic.c:1855](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1855) · [decQuad.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-105) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5509](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5509) · [decBasic.c:1856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1856) · [decBasic.c:1857](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1857)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_1614b84cbfc18272"></a>
## `decQuadDigits`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decQuad` | Десятичное число, количество цифр коэффициента которого возвращается. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t decQuadDigits ( const decQuad * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`decQuadDigits`](../number.lm2#L6313):**

```lm2
number\decimal\decnumber\decQuadDigits(input_arg1)
```

**Реализация C:** [decBasic.c:1891 (decFloatDigits)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1891)

Источник: [decQuad.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-152) · [Адаптер LMX: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6308) · [decBasic.c:1891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1891)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_16bd22f7721edda2"></a>
## `decQuadDivide`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decQuad` | Получает результат деления dfl на dfr: |
| `arg2` | `const: @decQuad` | Первый decFloat (lhs) |
| `arg3` | `const: @decQuad` | Второй decFloat (rhs) |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decQuadDivide ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decQuadDivide`](../number.lm2#L5600):**

```lm2
number\decimal\decnumber\decQuadDivide(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decBasic.c:1963 (decFloatDivide)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1963)

Источник: [decQuad.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-108) · [Адаптер LMX: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:1955](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1955) · [decQuad.c:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-66) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:1956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1956) · [decBasic.c:1957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1957) · [decBasic.c:1958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1958)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_dd0e1c78b59106cb"></a>
## `decQuadDivideInteger`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decQuad` | Получает результат деления dfl на dfr: |
| `arg2` | `const: @decQuad` | Первый decFloat (lhs) |
| `arg3` | `const: @decQuad` | Второй decFloat (rhs) |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decQuadDivideInteger ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decQuadDivideInteger`](../number.lm2#L5608):**

```lm2
number\decimal\decnumber\decQuadDivideInteger(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decBasic.c:1979 (decFloatDivideInteger)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1979)

Источник: [decQuad.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-109) · [Адаптер LMX: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:1972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1972) · [decQuad.c:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-67) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:1973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1973) · [decBasic.c:1974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1974) · [decBasic.c:1975](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1975)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_c15c8f260089248b"></a>
## `decQuadFMA`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decQuad` | Получает результат (dfl*dfr)+dff с единственным rounding |
| `arg2` | `const: @decQuad` | Первый decFloat (lhs) |
| `arg3` | `const: @decQuad` | Второй decFloat (rhs) |
| `arg4` | `const: @decQuad` | Последний decFloat (fhs) |
| `arg5` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decQuadFMA ( decQuad * , const decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decQuadFMA`](../number.lm2#L5550):**

```lm2
number\decimal\decnumber\decQuadFMA(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

**Реализация C:** [decBasic.c:1996 (decFloatFMA)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1996)

Источник: [decQuad.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-110) · [Адаптер LMX: number.lm2:5537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5537) · [decBasic.c:1988](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1988) · [decQuad.c:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-68) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5537) · [decBasic.c:1989](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1989) · [decBasic.c:1990](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1990) · [decBasic.c:1991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1991) · [decBasic.c:1992](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-1992)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_72816b36f55f256d"></a>
## `decQuadFromBCD`

Утилиты и конвертации, экстракторы и т.д.)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decQuad` | Целевой decFloat |
| `arg2` | `int32_t` | Допустимый unbiased exponent q либо special value в форме, возвращаемой decFloatGetExponent |
| `arg3` | `const: @uint8_t` | Содержит DECPMAX digits для задания coefficient, по одной digit в каждом byte (BCD8 encoding); первая (MSD) игнорируется, если df является NaN; при бесконечном df игнорируются все digits. Все bytes должны быть в диапазоне 0-9, иначе results не определены. |
| `arg4` | `int32_t` | DECFLOAT_Sign для установки sign bit, иначе 0 |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decQuadFromBCD ( decQuad * , int32_t , const uint8_t * , int32_t )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decQuadFromBCD`](../number.lm2#L5473):**

```lm2
number\decimal\decnumber\decQuadFromBCD(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decCommon.c:577 (decFloatFromBCD)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-577)

Источник: [decQuad.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-82) · [Адаптер LMX: number.lm2:5458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5458) · [decQuad.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-83) · [Адаптер LMX: number.lm2:5458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5458) · [decCommon.c:565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-565) · [decQuad.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-37) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5458) · [decCommon.c:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-566) · [decCommon.c:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-568) · [decCommon.c:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-572)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_d384c570acc8ebe3"></a>
## `decQuadFromInt32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decQuad` | Десятичный объект для точной записи переданного нативного целого. † |
| `arg2` | `int32_t` | Знаковое или беззнаковое 32-битное целое для преобразования в десятичное число. † |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decQuadFromInt32 ( decQuad * , int32_t )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decQuadFromInt32`](../number.lm2#L5425):**

```lm2
number\decimal\decnumber\decQuadFromInt32(input_arg1 input_arg2)
```

**Реализация C:** [decBasic.c:2274 (decFloatFromInt32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2274)

Источник: [decQuad.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-84) · [Адаптер LMX: number.lm2:5418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5418) · [decBasic.c:2274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2274) · [decQuad.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-40) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5418)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_dc732c1322a4da4c"></a>
## `decQuadFromPacked`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decQuad` | Целевой decFloat |
| `arg2` | `int32_t` | Допустимый unbiased exponent q либо special value в форме, возвращаемой decFloatGetExponent |
| `arg3` | `const: @uint8_t` | Содержит DECPMAX packed decimal digits и sign nibble (допустимы все 6 codes); первая digit (MSD) игнорируется, если df является NaN; при бесконечном df игнорируется всё, кроме sign. Для DOUBLE и QUAD первый (pad) nibble также всегда игнорируется. Все coefficient nibbles должны быть в диапазоне 0-9, sign — A-F; иначе results не определены. |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decQuadFromPacked ( decQuad * , int32_t , const uint8_t * )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decQuadFromPacked`](../number.lm2#L5443):**

```lm2
number\decimal\decnumber\decQuadFromPacked(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decCommon.c:664 (decFloatFromPacked)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-664)

Источник: [decQuad.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-85) · [Адаптер LMX: number.lm2:5430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5430) · [decCommon.c:651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-651) · [decQuad.c:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-41) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5430) · [decCommon.c:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-652) · [decCommon.c:654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-654)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_49daef7eacc123c6"></a>
## `decQuadFromPackedChecked`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decQuad` | Целевой decFloat |
| `arg2` | `int32_t` | Допустимый unbiased exponent q либо special value в форме, возвращаемой decFloatGetExponent |
| `arg3` | `const: @uint8_t` | Содержит DECPMAX packed decimal digits и sign nibble (допустимы все 6 codes); первая digit (MSD) должна быть 0, если df является NaN; при бесконечном df все digits должны быть 0. Для DOUBLE и QUAD первый (pad) nibble должен быть 0. Все coefficient nibbles должны быть в диапазоне 0-9, sign — A-F. |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decQuadFromPackedChecked ( decQuad * , int32_t , const uint8_t * )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decQuadFromPackedChecked`](../number.lm2#L5453):**

```lm2
number\decimal\decnumber\decQuadFromPackedChecked(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decCommon.c:708 (decFloatFromPackedChecked)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-708)

Источник: [decQuad.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-86) · [Адаптер LMX: number.lm2:5430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5430) · [decCommon.c:693](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-693) · [decQuad.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-42) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5430) · [decCommon.c:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-694) · [decCommon.c:696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-696)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_05207857cfaa479e"></a>
## `decQuadFromString`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decQuad` | Число в format decFloat, получающее результат преобразования |
| `arg2` | `const: @char` | Character string с завершением \0, которая должна содержать корректное число (возможно special value). Если в coefficient слишком много значащих digits, применяется rounding. |
| `arg3` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decQuadFromString ( decQuad * , const char * , decContext * )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decQuadFromString`](../number.lm2#L5398):**

```lm2
number\decimal\decnumber\decQuadFromString(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decCommon.c:776 (decFloatFromString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-776)

Источник: [decQuad.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-87) · [Адаптер LMX: number.lm2:5388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5388) · [decCommon.c:757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-757) · [decQuad.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-43) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5388) · [decCommon.c:759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-759) · [decCommon.c:763](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-763)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_a1c7d2bb66cd75c5"></a>
## `decQuadFromUInt32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decQuad` | Десятичный объект для точной записи переданного нативного целого. † |
| `arg2` | `uint32_t` | Знаковое или беззнаковое 32-битное целое для преобразования в десятичное число. † |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decQuadFromUInt32 ( decQuad * , uint32_t )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decQuadFromUInt32`](../number.lm2#L5847):**

```lm2
number\decimal\decnumber\decQuadFromUInt32(input_arg1 input_arg2)
```

**Реализация C:** [decBasic.c:2309 (decFloatFromUInt32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2309)

Источник: [decQuad.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-88) · [Адаптер LMX: number.lm2:5840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5840) · [decBasic.c:2309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2309) · [decQuad.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-44) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5840)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_6832a3cedc6ae7c0"></a>
## `decQuadGetCoefficient`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decQuad` | decFloat, из которого извлекается coefficient |
| `arg2` | `@uint8_t` | Место для записи DECPMAX bytes, по одной BCD digit в каждом byte (BCD8 encoding); если df является NaN, первый byte будет zero, а при бесконечном df все bytes будут zero |

**Тип результата LMX:** `int32_t`.

```c
extern int32_t decQuadGetCoefficient ( const decQuad * , uint8_t * )
```

**Нативный результат:** `int32_t`.

**Форма вызова [`decQuadGetCoefficient`](../number.lm2#L4147):**

```lm2
number\decimal\decnumber\decQuadGetCoefficient(input_arg1 input_arg2)
```

**Реализация C:** [decCommon.c:1058 (decFloatGetCoefficient)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1058)

Источник: [decQuad.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-89) · [Адаптер LMX: number.lm2:4139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4139) · [decCommon.c:1047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1047) · [decQuad.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-46) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4139) · [decCommon.c:1048](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1048)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_3d485108e85aacfe"></a>
## `decQuadGetExponent`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decQuad` | decFloat, из которого извлекается exponent |

**Тип результата LMX:** `int32_t`.

```c
extern int32_t decQuadGetExponent ( const decQuad * )
```

**Нативный результат:** `int32_t`.

**Форма вызова [`decQuadGetExponent`](../number.lm2#L6304):**

```lm2
number\decimal\decnumber\decQuadGetExponent(input_arg1)
```

**Реализация C:** [decCommon.c:1078 (decFloatGetExponent)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1078)

Источник: [decQuad.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-90) · [Адаптер LMX: number.lm2:6299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6299) · [decCommon.c:1070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1070) · [decQuad.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-47) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6299)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_a57cd15b133a59f5"></a>
## `decQuadInvert`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decQuad` | Получает результат INVERT для df |
| `arg2` | `const: @decQuad` | decFloat для операции invert |
| `arg3` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decQuadInvert ( decQuad * , const decQuad * , decContext * )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decQuadInvert`](../number.lm2#L5753):**

```lm2
number\decimal\decnumber\decQuadInvert(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decBasic.c:2339 (decFloatInvert)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2339)

Источник: [decQuad.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-111) · [Адаптер LMX: number.lm2:5736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5736) · [decBasic.c:2331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2331) · [decQuad.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-69) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5736) · [decBasic.c:2332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2332) · [decBasic.c:2333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2333)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_19c15d4329b203dc"></a>
## `decQuadIsCanonical`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decQuad` | Десятичный операнд; проверяется каноничность кодировки. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t decQuadIsCanonical ( const decQuad * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`decQuadIsCanonical`](../number.lm2#L6318):**

```lm2
number\decimal\decnumber\decQuadIsCanonical(input_arg1)
```

**Реализация C:** [decBasic.c:2367 (decFloatIsCanonical)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2367)

Источник: [decQuad.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-153) · [Адаптер LMX: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6308) · [decBasic.c:2367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2367) · [decQuad.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-111) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6308)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_9b6a6db9be4c643b"></a>
## `decQuadIsFinite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decQuad` | Десятичный операнд; проверяется конечность. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t decQuadIsFinite ( const decQuad * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`decQuadIsFinite`](../number.lm2#L6323):**

```lm2
number\decimal\decnumber\decQuadIsFinite(input_arg1)
```

**Реализация C:** [decBasic.c:2409 (decFloatIsFinite)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2409)

Источник: [decQuad.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-154) · [Адаптер LMX: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6308) · [decBasic.c:2409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2409) · [decQuad.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-112) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6308)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_374ed0348890e16a"></a>
## `decQuadIsInfinite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decQuad` | Десятичный операнд; проверяется бесконечность. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t decQuadIsInfinite ( const decQuad * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`decQuadIsInfinite`](../number.lm2#L6328):**

```lm2
number\decimal\decnumber\decQuadIsInfinite(input_arg1)
```

**Реализация C:** [decBasic.c:2412 (decFloatIsInfinite)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2412)

Источник: [decQuad.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-157) · [Адаптер LMX: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6308) · [decBasic.c:2412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2412) · [decQuad.c:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-113) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6308)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_2b75e21bd76bca36"></a>
## `decQuadIsInteger`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decQuad` | Десятичный операнд; проверяется целочисленность значения. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t decQuadIsInteger ( const decQuad * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`decQuadIsInteger`](../number.lm2#L6333):**

```lm2
number\decimal\decnumber\decQuadIsInteger(input_arg1)
```

**Реализация C:** [decBasic.c:2415 (decFloatIsInteger)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2415)

Источник: [decQuad.h:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-155) · [Адаптер LMX: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6308) · [decBasic.c:2415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2415) · [decQuad.c:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-114) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6308)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_9aa9d19ac65da2bd"></a>
## `decQuadIsLogical`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decQuad` | Десятичный операнд; проверяется неотрицательное значение с нулевым показателем и цифрами коэффициента только 0 и 1. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t decQuadIsLogical ( const decQuad * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`decQuadIsLogical`](../number.lm2#L6339):**

```lm2
number\decimal\decnumber\decQuadIsLogical(input_arg1)
```

**Реализация C:** [decBasic.c:2418 (decFloatIsLogical)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2418)

Источник: [decQuad.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-156) · [Адаптер LMX: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6308) · [decBasic.c:2418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2418) · [decQuad.c:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-115) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6308)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_0a5680cbcf8b3601"></a>
## `decQuadIsNaN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decQuad` | Десятичный операнд; проверяется принадлежность к NaN. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t decQuadIsNaN ( const decQuad * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`decQuadIsNaN`](../number.lm2#L6344):**

```lm2
number\decimal\decnumber\decQuadIsNaN(input_arg1)
```

**Реализация C:** [decBasic.c:2421 (decFloatIsNaN)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2421)

Источник: [decQuad.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-158) · [Адаптер LMX: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6308) · [decBasic.c:2421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2421) · [decQuad.c:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-116) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6308)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_c0cd1e990ad4996c"></a>
## `decQuadIsNegative`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decQuad` | Десятичный операнд; проверяется отрицательность значения. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t decQuadIsNegative ( const decQuad * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`decQuadIsNegative`](../number.lm2#L6349):**

```lm2
number\decimal\decnumber\decQuadIsNegative(input_arg1)
```

**Реализация C:** [decBasic.c:2424 (decFloatIsNegative)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2424)

Источник: [decQuad.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-159) · [Адаптер LMX: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6308) · [decBasic.c:2424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2424) · [decQuad.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-117) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6308)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_545ff471fdaa6145"></a>
## `decQuadIsNormal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decQuad` | Десятичный операнд; проверяется нормальность конечного числа. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t decQuadIsNormal ( const decQuad * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`decQuadIsNormal`](../number.lm2#L6354):**

```lm2
number\decimal\decnumber\decQuadIsNormal(input_arg1)
```

**Реализация C:** [decBasic.c:2427 (decFloatIsNormal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2427)

Источник: [decQuad.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-160) · [Адаптер LMX: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6308) · [decBasic.c:2427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2427) · [decQuad.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-118) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6308)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_e619483da43eae93"></a>
## `decQuadIsPositive`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decQuad` | Десятичный операнд; проверяется положительность значения. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t decQuadIsPositive ( const decQuad * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`decQuadIsPositive`](../number.lm2#L6359):**

```lm2
number\decimal\decnumber\decQuadIsPositive(input_arg1)
```

**Реализация C:** [decBasic.c:2436 (decFloatIsPositive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2436)

Источник: [decQuad.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-161) · [Адаптер LMX: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6308) · [decBasic.c:2436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2436) · [decQuad.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-119) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6308)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_7f62b4e285bd603f"></a>
## `decQuadIsSignaling`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decQuad` | Десятичный операнд; проверяется принадлежность к сигнализирующим NaN. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t decQuadIsSignaling ( const decQuad * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`decQuadIsSignaling`](../number.lm2#L6364):**

```lm2
number\decimal\decnumber\decQuadIsSignaling(input_arg1)
```

**Реализация C:** [decBasic.c:2439 (decFloatIsSignaling)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2439)

Источник: [decQuad.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-162) · [Адаптер LMX: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6308) · [decBasic.c:2439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2439) · [decQuad.c:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-120) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6308)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_b2e8103fca5dfb4a"></a>
## `decQuadIsSignalling`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decQuad` | Десятичный операнд; проверяется принадлежность к сигнализирующим NaN. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t decQuadIsSignalling ( const decQuad * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`decQuadIsSignalling`](../number.lm2#L6369):**

```lm2
number\decimal\decnumber\decQuadIsSignalling(input_arg1)
```

**Реализация C:** [decBasic.c:2442 (decFloatIsSignalling)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2442)

Источник: [decQuad.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-163) · [Адаптер LMX: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6308) · [decBasic.c:2442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2442) · [decQuad.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-121) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6308)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_478e792455e47f00"></a>
## `decQuadIsSigned`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decQuad` | Десятичный операнд; проверяется установленный знаковый бит, в том числе у нуля и NaN. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t decQuadIsSigned ( const decQuad * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`decQuadIsSigned`](../number.lm2#L6374):**

```lm2
number\decimal\decnumber\decQuadIsSigned(input_arg1)
```

**Реализация C:** [decBasic.c:2445 (decFloatIsSigned)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2445)

Источник: [decQuad.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-164) · [Адаптер LMX: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6308) · [decBasic.c:2445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2445) · [decQuad.c:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-122) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6308)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_46b4d449801064a2"></a>
## `decQuadIsSubnormal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decQuad` | Десятичный операнд; проверяется субнормальность. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t decQuadIsSubnormal ( const decQuad * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`decQuadIsSubnormal`](../number.lm2#L6379):**

```lm2
number\decimal\decnumber\decQuadIsSubnormal(input_arg1)
```

**Реализация C:** [decBasic.c:2448 (decFloatIsSubnormal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2448)

Источник: [decQuad.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-165) · [Адаптер LMX: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6308) · [decBasic.c:2448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2448) · [decQuad.c:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-123) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6308)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_482b7ae5b6eb98b4"></a>
## `decQuadIsZero`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decQuad` | Десятичный операнд; проверяется нулевое значение. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t decQuadIsZero ( const decQuad * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`decQuadIsZero`](../number.lm2#L6384):**

```lm2
number\decimal\decnumber\decQuadIsZero(input_arg1)
```

**Реализация C:** [decBasic.c:2456 (decFloatIsZero)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2456)

Источник: [decQuad.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-166) · [Адаптер LMX: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6308) · [decBasic.c:2456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2456) · [decQuad.c:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-124) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6308)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_3fcdfeb0e19a5415"></a>
## `decQuadLogB`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decQuad` | Получает adjusted exponent как integer либо NaN и т. п. |
| `arg2` | `const: @decQuad` | Исследуемый decFloat |
| `arg3` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decQuadLogB ( decQuad * , const decQuad * , decContext * )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decQuadLogB`](../number.lm2#L5760):**

```lm2
number\decimal\decnumber\decQuadLogB(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decBasic.c:2475 (decFloatLogB)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2475)

Источник: [decQuad.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-112) · [Адаптер LMX: number.lm2:5736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5736) · [decBasic.c:2463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2463) · [decQuad.c:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-70) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5736) · [decBasic.c:2464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2464) · [decBasic.c:2465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2465)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_d9f1bf633cf763ce"></a>
## `decQuadMax`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decQuad` | Получает выбранный decFloat |
| `arg2` | `const: @decQuad` | Первый decFloat (lhs) |
| `arg3` | `const: @decQuad` | Второй decFloat (rhs) |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decQuadMax ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decQuadMax`](../number.lm2#L5616):**

```lm2
number\decimal\decnumber\decQuadMax(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decBasic.c:2519 (decFloatMax)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2519)

Источник: [decQuad.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-113) · [Адаптер LMX: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:2511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2511) · [decQuad.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-71) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:2512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2512) · [decBasic.c:2513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2513) · [decBasic.c:2514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2514)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_f87f10d2dd7114db"></a>
## `decQuadMaxMag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decQuad` | Получает выбранный decFloat |
| `arg2` | `const: @decQuad` | Первый decFloat (lhs) |
| `arg3` | `const: @decQuad` | Второй decFloat (rhs) |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decQuadMaxMag ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decQuadMaxMag`](../number.lm2#L5624):**

```lm2
number\decimal\decnumber\decQuadMaxMag(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decBasic.c:2552 (decFloatMaxMag)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2552)

Источник: [decQuad.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-114) · [Адаптер LMX: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:2543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2543) · [decQuad.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-72) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:2544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2544) · [decBasic.c:2545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2545) · [decBasic.c:2546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2546)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_06fe49c682046e35"></a>
## `decQuadMin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decQuad` | Получает выбранный decFloat |
| `arg2` | `const: @decQuad` | Первый decFloat (lhs) |
| `arg3` | `const: @decQuad` | Второй decFloat (rhs) |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decQuadMin ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decQuadMin`](../number.lm2#L5632):**

```lm2
number\decimal\decnumber\decQuadMin(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decBasic.c:2578 (decFloatMin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2578)

Источник: [decQuad.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-115) · [Адаптер LMX: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:2570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2570) · [decQuad.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-73) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:2571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2571) · [decBasic.c:2572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2572) · [decBasic.c:2573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2573)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_4da224abc3359f56"></a>
## `decQuadMinMag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decQuad` | Получает выбранный decFloat |
| `arg2` | `const: @decQuad` | Первый decFloat (lhs) |
| `arg3` | `const: @decQuad` | Второй decFloat (rhs) |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decQuadMinMag ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decQuadMinMag`](../number.lm2#L5640):**

```lm2
number\decimal\decnumber\decQuadMinMag(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decBasic.c:2611 (decFloatMinMag)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2611)

Источник: [decQuad.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-116) · [Адаптер LMX: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:2602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2602) · [decQuad.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-74) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:2603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2603) · [decBasic.c:2604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2604) · [decBasic.c:2605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2605)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_18fe58ef3ee48548"></a>
## `decQuadMinus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decQuad` | Получает canonicalized 0-df |
| `arg2` | `const: @decQuad` | decFloat для операции minus |
| `arg3` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decQuadMinus ( decQuad * , const decQuad * , decContext * )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decQuadMinus`](../number.lm2#L5767):**

```lm2
number\decimal\decnumber\decQuadMinus(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decBasic.c:2640 (decFloatMinus)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2640)

Источник: [decQuad.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-117) · [Адаптер LMX: number.lm2:5736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5736) · [decBasic.c:2629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2629) · [decQuad.c:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-75) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5736) · [decBasic.c:2630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2630) · [decBasic.c:2631](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2631)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_ff474e1d2976eccc"></a>
## `decQuadMultiply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decQuad` | Получает результат умножения dfl и dfr: |
| `arg2` | `const: @decQuad` | Первый decFloat (lhs) |
| `arg3` | `const: @decQuad` | Второй decFloat (rhs) |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decQuadMultiply ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decQuadMultiply`](../number.lm2#L5648):**

```lm2
number\decimal\decnumber\decQuadMultiply(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decBasic.c:2659 (decFloatMultiply)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2659)

Источник: [decQuad.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-118) · [Адаптер LMX: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:2652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2652) · [decQuad.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-76) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:2653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2653) · [decBasic.c:2654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2654) · [decBasic.c:2655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2655)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_a7f79c395216d5bf"></a>
## `decQuadNextMinus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decQuad` | Получает следующий меньший decFloat |
| `arg2` | `const: @decQuad` | Начальный decFloat |
| `arg3` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decQuadNextMinus ( decQuad * , const decQuad * , decContext * )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decQuadNextMinus`](../number.lm2#L5774):**

```lm2
number\decimal\decnumber\decQuadNextMinus(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decBasic.c:2692 (decFloatNextMinus)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2692)

Источник: [decQuad.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-119) · [Адаптер LMX: number.lm2:5736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5736) · [decBasic.c:2684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2684) · [decQuad.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-77) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5736) · [decBasic.c:2685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2685) · [decBasic.c:2686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2686)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_4187075ba1cd819e"></a>
## `decQuadNextPlus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decQuad` | Получает следующий больший decFloat |
| `arg2` | `const: @decQuad` | Начальный decFloat |
| `arg3` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decQuadNextPlus ( decQuad * , const decQuad * , decContext * )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decQuadNextPlus`](../number.lm2#L5781):**

```lm2
number\decimal\decnumber\decQuadNextPlus(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decBasic.c:2735 (decFloatNextPlus)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2735)

Источник: [decQuad.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-120) · [Адаптер LMX: number.lm2:5736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5736) · [decBasic.c:2727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2727) · [decQuad.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-78) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5736) · [decBasic.c:2728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2728) · [decBasic.c:2729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2729)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_6b2ff677e0805733"></a>
## `decQuadNextToward`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decQuad` | Получает следующий decFloat |
| `arg2` | `const: @decQuad` | Начальный decFloat |
| `arg3` | `const: @decQuad` | decFloat, в направлении которого выполняется переход |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decQuadNextToward ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decQuadNextToward`](../number.lm2#L5656):**

```lm2
number\decimal\decnumber\decQuadNextToward(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decBasic.c:2781 (decFloatNextToward)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2781)

Источник: [decQuad.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-121) · [Адаптер LMX: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:2771](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2771) · [decQuad.c:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-79) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:2772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2772) · [decBasic.c:2773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2773) · [decBasic.c:2774](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2774)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_6c0bc4e5740f232e"></a>
## `decQuadOr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decQuad` | Получает результат OR для dfl и dfr |
| `arg2` | `const: @decQuad` | Первый decFloat (lhs) |
| `arg3` | `const: @decQuad` | Второй decFloat (rhs) |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decQuadOr ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decQuadOr`](../number.lm2#L5664):**

```lm2
number\decimal\decnumber\decQuadOr(input_arg1 input_arg2 input_arg3 input_arg4)
```

<a id="worked-capi_6c0bc4e5740f232e"></a>
**Пример на LMX · `decQuadOr`**

Сохраним адрес, возвращённый `decQuadOr`, и проверим его перед обращением к данным.

```lm2
@number\decimal\decnumber\decQuad: address := number\decimal\decnumber\decQuadOr(inputDecQuad1 inputDecQuad2 inputDecQuad3 inputDecContext4)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [decBasic.c:2845 (decFloatOr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2845)

Источник: [decQuad.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-122) · [Адаптер LMX: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:2836](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2836) · [decQuad.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-80) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:2837](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2837) · [decBasic.c:2838](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2838) · [decBasic.c:2839](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2839)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_11128a84c094657f"></a>
## `decQuadPlus`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decQuad` | Получает canonicalized 0+df |
| `arg2` | `const: @decQuad` | decFloat для операции plus |
| `arg3` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decQuadPlus ( decQuad * , const decQuad * , decContext * )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decQuadPlus`](../number.lm2#L5788):**

```lm2
number\decimal\decnumber\decQuadPlus(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decBasic.c:2879 (decFloatPlus)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2879)

Источник: [decQuad.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-123) · [Адаптер LMX: number.lm2:5736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5736) · [decBasic.c:2868](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2868) · [decQuad.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-81) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5736) · [decBasic.c:2869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2869) · [decBasic.c:2870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2870)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_a844711870e55c8d"></a>
## `decQuadQuantize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decQuad` | Получает результат quantizing dfl в соответствии с dfr |
| `arg2` | `const: @decQuad` | Первый decFloat (lhs) |
| `arg3` | `const: @decQuad` | Второй decFloat (rhs), задающий exponent |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decQuadQuantize ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decQuadQuantize`](../number.lm2#L5672):**

```lm2
number\decimal\decnumber\decQuadQuantize(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decBasic.c:2899 (decFloatQuantize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2899)

Источник: [decQuad.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-124) · [Адаптер LMX: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:2890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2890) · [decQuad.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-82) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:2891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2891) · [decBasic.c:2892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2892) · [decBasic.c:2893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-2893)

**По теме:** [DevDocs: Числовые преобразования в C: по теме](https://devdocs.io/c/language/conversion) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_588137a24a5c4945"></a>
## `decQuadRadix`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decQuad` | Любой decFloat этого format |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t decQuadRadix ( const decQuad * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`decQuadRadix`](../number.lm2#L6389):**

```lm2
number\decimal\decnumber\decQuadRadix(input_arg1)
```

**Реализация C:** [decCommon.c:1142 (decFloatRadix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1142)

Источник: [decQuad.h:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-167) · [Адаптер LMX: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6308) · [decCommon.c:1140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1140) · [decQuad.c:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-125) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6308)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_78bfe599f8e24bd5"></a>
## `decQuadReduce`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decQuad` | Получает reduced decFloat |
| `arg2` | `const: @decQuad` | Исходный decFloat |
| `arg3` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decQuadReduce ( decQuad * , const decQuad * , decContext * )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decQuadReduce`](../number.lm2#L5795):**

```lm2
number\decimal\decnumber\decQuadReduce(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decBasic.c:3189 (decFloatReduce)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3189)

Источник: [decQuad.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-125) · [Адаптер LMX: number.lm2:5736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5736) · [decBasic.c:3179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3179) · [decQuad.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-83) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5736) · [decBasic.c:3180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3180) · [decBasic.c:3181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3181)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_41aed78c9356a4bf"></a>
## `decQuadRemainder`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decQuad` | Получает remainder деления dfl на dfr: |
| `arg2` | `const: @decQuad` | Первый decFloat (lhs) |
| `arg3` | `const: @decQuad` | Второй decFloat (rhs) |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decQuadRemainder ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decQuadRemainder`](../number.lm2#L5680):**

```lm2
number\decimal\decnumber\decQuadRemainder(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decBasic.c:3226 (decFloatRemainder)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3226)

Источник: [decQuad.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-126) · [Адаптер LMX: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:3219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3219) · [decQuad.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-84) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:3220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3220) · [decBasic.c:3221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3221) · [decBasic.c:3222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3222)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_38902307f5ef3adf"></a>
## `decQuadRemainderNear`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decQuad` | Получает remainder деления dfl на dfr: |
| `arg2` | `const: @decQuad` | Первый decFloat (lhs) |
| `arg3` | `const: @decQuad` | Второй decFloat (rhs) |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decQuadRemainderNear ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decQuadRemainderNear`](../number.lm2#L5688):**

```lm2
number\decimal\decnumber\decQuadRemainderNear(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decBasic.c:3243 (decFloatRemainderNear)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3243)

Источник: [decQuad.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-127) · [Адаптер LMX: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:3235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3235) · [decQuad.c:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-85) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:3236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3236) · [decBasic.c:3237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3237) · [decBasic.c:3238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3238)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_37b0235df8bc1f0f"></a>
## `decQuadRotate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decQuad` | Место для записи десятичного числа после циклического сдвига коэффициента. † |
| `arg2` | `const: @decQuad` | Десятичное число, цифры коэффициента которого циклически сдвигаются с сохранением знака и показателя. † |
| `arg3` | `const: @decQuad` | Целое десятичное число цифр сдвига: положительное — влево, отрицательное — вправо. † |
| `arg4` | `@decContext` | Арифметический контекст с округлением и ограничениями формата, получающий флаги состояний операции. † |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decQuadRotate ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decQuadRotate`](../number.lm2#L5698):**

```lm2
number\decimal\decnumber\decQuadRotate(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decBasic.c:3268 (decFloatRotate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3268)

Источник: [decQuad.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-128) · [Адаптер LMX: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:3268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3268) · [decQuad.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-86) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_7cb9e2645af1a6b7"></a>
## `decQuadSameQuantum`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decQuad` | Первый decFloat (lhs) |
| `arg2` | `const: @decQuad` | Второй decFloat (rhs) |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t decQuadSameQuantum ( const decQuad * , const decQuad * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`decQuadSameQuantum`](../number.lm2#L6276):**

```lm2
number\decimal\decnumber\decQuadSameQuantum(input_arg1 input_arg2)
```

**Реализация C:** [decBasic.c:3328 (decFloatSameQuantum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3328)

Источник: [decQuad.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-168) · [Адаптер LMX: number.lm2:6269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6269) · [decBasic.c:3322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3322) · [decQuad.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-126) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6269) · [decBasic.c:3323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3323)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_acf6f8a4e3440f72"></a>
## `decQuadScaleB`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decQuad` | Десятичный объект для записи dfl, умноженного на десять в степени dfr. † |
| `arg2` | `const: @decQuad` | Десятичное число, умножаемое на степень десяти. † |
| `arg3` | `const: @decQuad` | Целый десятичный показатель степени десяти, на которую умножается dfl. † |
| `arg4` | `@decContext` | Арифметический контекст с округлением и ограничениями формата, получающий флаги состояний операции. † |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decQuadScaleB ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decQuadScaleB`](../number.lm2#L5707):**

```lm2
number\decimal\decnumber\decQuadScaleB(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decBasic.c:3353 (decFloatScaleB)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3353)

Источник: [decQuad.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-129) · [Адаптер LMX: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:3353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3353) · [decQuad.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-87) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_e873aac6e620efdd"></a>
## `decQuadSetCoefficient`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decQuad` | Целевой decFloat, также источник exponent/special value |
| `arg2` | `const: @uint8_t` | Содержит DECPMAX digits для задания coefficient, по одной digit в каждом byte (BCD8 encoding); первая (MSD) игнорируется, если df является NaN; при бесконечном df игнорируются все digits. |
| `arg3` | `int32_t` | DECFLOAT_Sign для установки sign bit, иначе 0 |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decQuadSetCoefficient ( decQuad * , const uint8_t * , int32_t )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decQuadSetCoefficient`](../number.lm2#L5413):**

```lm2
number\decimal\decnumber\decQuadSetCoefficient(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decCommon.c:1095 (decFloatSetCoefficient)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1095)

Источник: [decQuad.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-91) · [Адаптер LMX: number.lm2:5403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5403) · [decCommon.c:1086](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1086) · [decQuad.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-48) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5403) · [decCommon.c:1087](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1087) · [decCommon.c:1090](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1090)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_4d4ee9961f2b3304"></a>
## `decQuadSetExponent`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decQuad` | Целевой decFloat, также источник coefficient/payload |
| `arg2` | `@decContext` | Context для сообщения о status |
| `arg3` | `int32_t` | Unbiased exponent q либо special value в форме, возвращаемой decFloatGetExponent |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decQuadSetExponent ( decQuad * , decContext * , int32_t )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decQuadSetExponent`](../number.lm2#L5835):**

```lm2
number\decimal\decnumber\decQuadSetExponent(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decCommon.c:1123 (decFloatSetExponent)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1123)

Источник: [decQuad.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-92) · [Адаптер LMX: number.lm2:5826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5826) · [decCommon.c:1115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1115) · [decQuad.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-49) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5826) · [decCommon.c:1116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1116) · [decCommon.c:1117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1117)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_ae02991fab6799dc"></a>
## `decQuadShift`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decQuad` | Получает результат shift для dfl |
| `arg2` | `const: @decQuad` | Исходный decFloat для shift |
| `arg3` | `const: @decQuad` | Число digits для shift: integer (с q=0) |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decQuadShift ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decQuadShift`](../number.lm2#L5715):**

```lm2
number\decimal\decnumber\decQuadShift(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decBasic.c:3398 (decFloatShift)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3398)

Источник: [decQuad.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-130) · [Адаптер LMX: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:3383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3383) · [decQuad.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-88) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:3384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3384) · [decBasic.c:3385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3385) · [decBasic.c:3386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3386)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_33473a4a5ecaf158"></a>
## `decQuadShow`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decQuad` | Отображаемый decFloat |
| `arg2` | `const: @char` | Tag string, отображаемая вместе с числом |

```c
extern void decQuadShow ( const decQuad * , const char * )
```

**Нативный результат:** `void`.

**Форма вызова [`decQuadShow`](../number.lm2#L4041):**

```lm2
number\decimal\decnumber\decQuadShow(input_arg1 input_arg2)
```

**Реализация C:** [decCommon.c:1156 (decFloatShow)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1156)

Источник: [decQuad.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-93) · [Адаптер LMX: number.lm2:4035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4035) · [decCommon.c:1151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1151) · [decQuad.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-50) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4035) · [decCommon.c:1152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1152)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_8ce9940bce1ae040"></a>
## `decQuadSubtract`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decQuad` | Получает результат вычитания dfr из dfl: |
| `arg2` | `const: @decQuad` | Первый decFloat (lhs) |
| `arg3` | `const: @decQuad` | Второй decFloat (rhs) |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decQuadSubtract ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decQuadSubtract`](../number.lm2#L5723):**

```lm2
number\decimal\decnumber\decQuadSubtract(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decBasic.c:3457 (decFloatSubtract)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3457)

Источник: [decQuad.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-131) · [Адаптер LMX: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:3450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3450) · [decQuad.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-89) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:3451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3451) · [decBasic.c:3452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3452) · [decBasic.c:3453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3453)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичная система счисления](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%B0%D1%8F_%D1%81%D0%B8%D1%81%D1%82%D0%B5%D0%BC%D0%B0_%D1%81%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_d4aabec026564d22"></a>
## `decQuadToBCD`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decQuad` | Исходный decFloat |
| `arg2` | `@int32_t` | Получит unbiased exponent q либо special value в форме, возвращаемой decFloatGetExponent |
| `arg3` | `@uint8_t` | Место для записи DECPMAX bytes, по одной BCD digit в каждом byte (BCD8 encoding); если df является NaN, первый byte будет zero, а при бесконечном df все bytes будут zero |

**Тип результата LMX:** `int32_t`.

```c
extern int32_t decQuadToBCD ( const decQuad * , int32_t * , uint8_t * )
```

**Нативный результат:** `int32_t`.

**Форма вызова [`decQuadToBCD`](../number.lm2#L4124):**

```lm2
number\decimal\decnumber\decQuadToBCD(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decCommon.c:1191 (decFloatToBCD)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1191)

Источник: [decQuad.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-94) · [Адаптер LMX: number.lm2:4113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4113) · [decCommon.c:1180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1180) · [decQuad.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-51) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4113) · [decCommon.c:1181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1181) · [decCommon.c:1183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1183)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_37dde2db560afc79"></a>
## `decQuadToEngString`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decQuad` | Преобразуемое число в format decFloat |
| `arg2` | `@char` | String, в которой будет размещён результат |

**Тип результата LMX:** `@char`.

```c
extern char * decQuadToEngString ( const decQuad * , char * )
```

**Нативный результат:** `char *`.

**Форма вызова [`decQuadToEngString`](../number.lm2#L4053):**

```lm2
number\decimal\decnumber\decQuadToEngString(input_arg1 input_arg2)
```

**Реализация C:** [decCommon.c:1221 (decFloatToEngString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1221)

Источник: [decQuad.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-95) · [Адаптер LMX: number.lm2:4046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4046) · [decCommon.c:1212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1212) · [decQuad.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-52) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4046) · [decCommon.c:1213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1213)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_7b5dc7f8c8dc8a87"></a>
## `decQuadToInt32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decQuad` | Десятичный операнд для преобразования в возвращаемое 32-битное целое. † |
| `arg2` | `@decContext` | Арифметический контекст с округлением и ограничениями формата, получающий флаги состояний операции. † |
| `arg3` | `enum_rounding` | Явно заданный режим округления этого преобразования, используемый вместо режима из контекста. † |

**Тип результата LMX:** `int32_t`.

```c
extern int32_t decQuadToInt32 ( const decQuad * , decContext * , enum rounding )
```

**Нативный результат:** `int32_t`.

**Форма вызова [`decQuadToInt32`](../number.lm2#L4075):**

```lm2
number\decimal\decnumber\decQuadToInt32(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decBasic.c:3488 (decFloatToInt32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3488)

Источник: [decQuad.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-96) · [Адаптер LMX: number.lm2:4064](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4064) · [decBasic.c:3488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3488) · [decQuad.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-53) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4064](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4064)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_ac8274b712698ae7"></a>
## `decQuadToInt32Exact`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decQuad` | Десятичный операнд для преобразования в возвращаемое 32-битное целое. † |
| `arg2` | `@decContext` | Арифметический контекст с округлением и ограничениями формата, получающий флаги состояний операции. † |
| `arg3` | `enum_rounding` | Явно заданный режим округления этого преобразования, используемый вместо режима из контекста. † |

**Тип результата LMX:** `int32_t`.

```c
extern int32_t decQuadToInt32Exact ( const decQuad * , decContext * , enum rounding )
```

**Нативный результат:** `int32_t`.

**Форма вызова [`decQuadToInt32Exact`](../number.lm2#L4084):**

```lm2
number\decimal\decnumber\decQuadToInt32Exact(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decBasic.c:3492 (decFloatToInt32Exact)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3492)

Источник: [decQuad.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-97) · [Адаптер LMX: number.lm2:4064](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4064) · [decBasic.c:3492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3492) · [decQuad.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-54) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4064](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4064)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_bba5e66210bf5b1c"></a>
## `decQuadToIntegralExact`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decQuad` | Десятичный объект для записи округлённого целого значения. † |
| `arg2` | `const: @decQuad` | Десятичное число, округляемое до целого десятичного значения. † |
| `arg3` | `@decContext` | Арифметический контекст с округлением и ограничениями формата, получающий флаги состояний операции. † |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decQuadToIntegralExact ( decQuad * , const decQuad * , decContext * )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decQuadToIntegralExact`](../number.lm2#L5803):**

```lm2
number\decimal\decnumber\decQuadToIntegralExact(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decBasic.c:3512 (decFloatToIntegralExact)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3512)

Источник: [decQuad.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-133) · [Адаптер LMX: number.lm2:5736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5736) · [decBasic.c:3512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3512) · [decQuad.c:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-91) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5736)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_7a3af058ae375a9d"></a>
## `decQuadToIntegralValue`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decQuad` | Десятичный объект для записи округлённого целого значения. † |
| `arg2` | `const: @decQuad` | Десятичное число, округляемое до целого десятичного значения. † |
| `arg3` | `@decContext` | Арифметический контекст с округлением и ограничениями формата, получающий флаги состояний операции. † |
| `arg4` | `enum_rounding` | Явно заданный режим округления этого преобразования, используемый вместо режима из контекста. † |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decQuadToIntegralValue ( decQuad * , const decQuad * , decContext * , enum rounding )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decQuadToIntegralValue`](../number.lm2#L5821):**

```lm2
number\decimal\decnumber\decQuadToIntegralValue(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decBasic.c:3508 (decFloatToIntegralValue)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3508)

Источник: [decQuad.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-132) · [Адаптер LMX: number.lm2:5808](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5808) · [decBasic.c:3508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3508) · [decQuad.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-90) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5808](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5808)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_575d78feb4daf59f"></a>
## `decQuadToPacked`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decQuad` | Исходный decFloat |
| `arg2` | `@int32_t` | Получит unbiased exponent q либо special value в форме, возвращаемой decFloatGetExponent |
| `arg3` | `@uint8_t` | Место для записи DECPMAX nibbles с sign в последнем nibble (0x0c для +, 0x0d для -); у NaN первый nibble равен zero, infinity представляется всеми zero. decDouble и decQuad имеют дополнительный начальный zero nibble, поэтому длины результата равны 4, 9 и 18 bytes. |

**Тип результата LMX:** `int32_t`.

```c
extern int32_t decQuadToPacked ( const decQuad * , int32_t * , uint8_t * )
```

**Нативный результат:** `int32_t`.

**Форма вызова [`decQuadToPacked`](../number.lm2#L4134):**

```lm2
number\decimal\decnumber\decQuadToPacked(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decCommon.c:1456 (decFloatToPacked)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1456)

Источник: [decQuad.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-98) · [Адаптер LMX: number.lm2:4113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4113) · [decCommon.c:1443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1443) · [decQuad.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-55) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4113) · [decCommon.c:1444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1444) · [decCommon.c:1446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1446)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_418ecba25574ac32"></a>
## `decQuadToString`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decQuad` | Преобразуемое число в format decFloat |
| `arg2` | `@char` | String, в которой будет размещён результат |

**Тип результата LMX:** `@char`.

```c
extern char * decQuadToString ( const decQuad * , char * )
```

**Нативный результат:** `char *`.

**Форма вызова [`decQuadToString`](../number.lm2#L4059):**

```lm2
number\decimal\decnumber\decQuadToString(input_arg1 input_arg2)
```

**Реализация C:** [decCommon.c:1500 (decFloatToString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1500)

Источник: [decQuad.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-99) · [Адаптер LMX: number.lm2:4046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4046) · [decCommon.c:1491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1491) · [decQuad.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-56) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4046) · [decCommon.c:1492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1492)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_82b8da62336bfa72"></a>
## `decQuadToUInt32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decQuad` | Десятичный операнд для преобразования в возвращаемое 32-битное целое. † |
| `arg2` | `@decContext` | Арифметический контекст с округлением и ограничениями формата, получающий флаги состояний операции. † |
| `arg3` | `enum_rounding` | Явно заданный режим округления этого преобразования, используемый вместо режима из контекста. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t decQuadToUInt32 ( const decQuad * , decContext * , enum rounding )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`decQuadToUInt32`](../number.lm2#L4099):**

```lm2
number\decimal\decnumber\decQuadToUInt32(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decBasic.c:3480 (decFloatToUInt32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3480)

Источник: [decQuad.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-100) · [Адаптер LMX: number.lm2:4088](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4088) · [decBasic.c:3480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3480) · [decQuad.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-57) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4088](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4088)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_b7a12e2de3a5afd1"></a>
## `decQuadToUInt32Exact`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decQuad` | Десятичный операнд для преобразования в возвращаемое 32-битное целое. † |
| `arg2` | `@decContext` | Арифметический контекст с округлением и ограничениями формата, получающий флаги состояний операции. † |
| `arg3` | `enum_rounding` | Явно заданный режим округления этого преобразования, используемый вместо режима из контекста. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t decQuadToUInt32Exact ( const decQuad * , decContext * , enum rounding )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`decQuadToUInt32Exact`](../number.lm2#L4108):**

```lm2
number\decimal\decnumber\decQuadToUInt32Exact(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decBasic.c:3484 (decFloatToUInt32Exact)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3484)

Источник: [decQuad.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-101) · [Адаптер LMX: number.lm2:4088](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4088) · [decBasic.c:3484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3484) · [decQuad.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-58) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4088](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4088)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_711a0c6df7239916"></a>
## `decQuadVersion`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @char`.

```c
extern const char * decQuadVersion ( void )
```

**Нативный результат:** `const char *`.

**Форма вызова [`decQuadVersion`](../number.lm2#L6124):**

```lm2
number\decimal\decnumber\decQuadVersion()
```

<a id="worked-capi_711a0c6df7239916"></a>
**Пример на LMX · `decQuadVersion`**

Сохраним адрес, возвращённый `decQuadVersion`, и проверим его перед обращением к данным.

```lm2
const: @char: address := number\decimal\decnumber\decQuadVersion()
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [decCommon.c:1748 (decFloatVersion)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1748)

Источник: [decQuad.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-169) · [Адаптер LMX: number.lm2:6109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6109)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_461056df52e78387"></a>
## `decQuadXor`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decQuad` | Получает результат XOR для dfl и dfr |
| `arg2` | `const: @decQuad` | Первый decFloat (lhs) |
| `arg3` | `const: @decQuad` | Второй decFloat (rhs) |
| `arg4` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decQuadXor ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decQuadXor`](../number.lm2#L5731):**

```lm2
number\decimal\decnumber\decQuadXor(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decBasic.c:3528 (decFloatXor)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3528)

Источник: [decQuad.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-134) · [Адаптер LMX: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:3519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3519) · [decQuad.c:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-92) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5555) · [decBasic.c:3520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3520) · [decBasic.c:3521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3521) · [decBasic.c:3522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=ru#line-3522)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_eff61ca56b0e4818"></a>
## `decQuadZero`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decQuad` | Число в format decFloat для integer +0 (q=0, c=+0) |

**Тип результата LMX:** `@decQuad`.

```c
extern decQuad * decQuadZero ( decQuad * )
```

**Нативный результат:** `decQuad *`.

**Форма вызова [`decQuadZero`](../number.lm2#L6506):**

```lm2
number\decimal\decnumber\decQuadZero(input_arg1)
```

<a id="worked-capi_eff61ca56b0e4818"></a>
**Пример на LMX · `decQuadZero`**

Сохраним адрес, возвращённый `decQuadZero`, и проверим его перед обращением к данным.

```lm2
@number\decimal\decnumber\decQuad: address := number\decimal\decnumber\decQuadZero(inputDecQuad1)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [decCommon.c:1760 (decFloatZero)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1760)

Источник: [decQuad.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=ru#line-102) · [Адаптер LMX: number.lm2:6501](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6501) · [decCommon.c:1755](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1755) · [decQuad.c:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=ru#line-60) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6501](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6501)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_39c38906bbbe35dd"></a>
## `decShowNum`

Частная универсальная (служебная) процедура

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @bcdnum` | Отображаемый bcdnum |
| `arg2` | `const: @char` | String для подписи вывода |

```c
extern void decShowNum ( const bcdnum * , const char * )
```

**Нативный результат:** `void`.

**Форма вызова [`decShowNum`](../number.lm2#L3821):**

```lm2
number\decimal\decnumber\decShowNum(input_arg1 input_arg2)
```

**Реализация C:** [decCommon.c:1784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1784)

Источник: [decNumberLocal.h:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-352) · [Адаптер LMX: number.lm2:3814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3814) · [decNumberLocal.h:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-354) · [Адаптер LMX: number.lm2:3814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3814) · [decCommon.c:1781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1781) · [decCommon.c:1782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1782)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_cf976dca26a472ef"></a>
## `decSingleFromBCD`

Утилиты (двоичные argument или результат, экстракторы и т. д.)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decSingle` | Целевой decFloat |
| `arg2` | `int32_t` | Допустимый unbiased exponent q либо special value в форме, возвращаемой decFloatGetExponent |
| `arg3` | `const: @uint8_t` | Содержит DECPMAX digits для задания coefficient, по одной digit в каждом byte (BCD8 encoding); первая (MSD) игнорируется, если df является NaN; при бесконечном df игнорируются все digits. Все bytes должны быть в диапазоне 0-9, иначе results не определены. |
| `arg4` | `int32_t` | DECFLOAT_Sign для установки sign bit, иначе 0 |

**Тип результата LMX:** `@decSingle`.

```c
extern decSingle * decSingleFromBCD ( decSingle * , int32_t , const uint8_t * , int32_t )
```

**Нативный результат:** `decSingle *`.

**Форма вызова [`decSingleFromBCD`](../number.lm2#L5925):**

```lm2
number\decimal\decnumber\decSingleFromBCD(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [decCommon.c:577 (decFloatFromBCD)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-577)

Источник: [decSingle.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-56) · [Адаптер LMX: number.lm2:5910](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5910) · [decSingle.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-57) · [Адаптер LMX: number.lm2:5910](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5910) · [decCommon.c:565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-565) · [decSingle.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.c&lang=ru#line-45) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5910](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5910) · [decCommon.c:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-566) · [decCommon.c:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-568) · [decCommon.c:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-572)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_2bcdf1cfccd7c656"></a>
## `decSingleFromPacked`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decSingle` | Целевой decFloat |
| `arg2` | `int32_t` | Допустимый unbiased exponent q либо special value в форме, возвращаемой decFloatGetExponent |
| `arg3` | `const: @uint8_t` | Содержит DECPMAX packed decimal digits и sign nibble (допустимы все 6 codes); первая digit (MSD) игнорируется, если df является NaN; при бесконечном df игнорируется всё, кроме sign. Для DOUBLE и QUAD первый (pad) nibble также всегда игнорируется. Все coefficient nibbles должны быть в диапазоне 0-9, sign — A-F; иначе results не определены. |

**Тип результата LMX:** `@decSingle`.

```c
extern decSingle * decSingleFromPacked ( decSingle * , int32_t , const uint8_t * )
```

**Нативный результат:** `decSingle *`.

**Форма вызова [`decSingleFromPacked`](../number.lm2#L5895):**

```lm2
number\decimal\decnumber\decSingleFromPacked(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decCommon.c:664 (decFloatFromPacked)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-664)

Источник: [decSingle.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-58) · [Адаптер LMX: number.lm2:5882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5882) · [decCommon.c:651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-651) · [decSingle.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.c&lang=ru#line-48) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5882) · [decCommon.c:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-652) · [decCommon.c:654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-654)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_602b65b8b50cf3a9"></a>
## `decSingleFromPackedChecked`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decSingle` | Целевой decFloat |
| `arg2` | `int32_t` | Допустимый unbiased exponent q либо special value в форме, возвращаемой decFloatGetExponent |
| `arg3` | `const: @uint8_t` | Содержит DECPMAX packed decimal digits и sign nibble (допустимы все 6 codes); первая digit (MSD) должна быть 0, если df является NaN; при бесконечном df все digits должны быть 0. Для DOUBLE и QUAD первый (pad) nibble должен быть 0. Все coefficient nibbles должны быть в диапазоне 0-9, sign — A-F. |

**Тип результата LMX:** `@decSingle`.

```c
extern decSingle * decSingleFromPackedChecked ( decSingle * , int32_t , const uint8_t * )
```

**Нативный результат:** `decSingle *`.

**Форма вызова [`decSingleFromPackedChecked`](../number.lm2#L5905):**

```lm2
number\decimal\decnumber\decSingleFromPackedChecked(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decCommon.c:708 (decFloatFromPackedChecked)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-708)

Источник: [decSingle.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-59) · [Адаптер LMX: number.lm2:5882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5882) · [decCommon.c:693](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-693) · [decSingle.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.c&lang=ru#line-49) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5882) · [decCommon.c:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-694) · [decCommon.c:696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-696)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_ad0fd95341f5dd91"></a>
## `decSingleFromString`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decSingle` | Число в format decFloat, получающее результат преобразования |
| `arg2` | `const: @char` | Character string с завершением \0, которая должна содержать корректное число (возможно special value). Если в coefficient слишком много значащих digits, применяется rounding. |
| `arg3` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decSingle`.

```c
extern decSingle * decSingleFromString ( decSingle * , const char * , decContext * )
```

**Нативный результат:** `decSingle *`.

**Форма вызова [`decSingleFromString`](../number.lm2#L5862):**

```lm2
number\decimal\decnumber\decSingleFromString(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decCommon.c:776 (decFloatFromString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-776)

Источник: [decSingle.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-60) · [Адаптер LMX: number.lm2:5852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5852) · [decCommon.c:757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-757) · [decSingle.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.c&lang=ru#line-50) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5852) · [decCommon.c:759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-759) · [decCommon.c:763](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-763)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_03a60060eb3b26b2"></a>
## `decSingleFromWider`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decSingle` | Число в format decFloat, получающее результат преобразования |
| `arg2` | `const: @decDouble` | Число в format decFloatWider, которое будет сужено |
| `arg3` | `@decContext` | Используемый context |

**Тип результата LMX:** `@decSingle`.

```c
extern decSingle * decSingleFromWider ( decSingle * , const decDouble * , decContext * )
```

**Нативный результат:** `decSingle *`.

**Форма вызова [`decSingleFromWider`](../number.lm2#L5939):**

```lm2
number\decimal\decnumber\decSingleFromWider(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decCommon.c:1018 (decFloatFromWider)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1018)

Источник: [decSingle.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-61) · [Адаптер LMX: number.lm2:5930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5930) · [decCommon.c:1007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1007) · [decSingle.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.c&lang=ru#line-51) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5930) · [decCommon.c:1009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1009) · [decCommon.c:1010](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1010)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_f93ff981eb41c900"></a>
## `decSingleGetCoefficient`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decSingle` | decFloat, из которого извлекается coefficient |
| `arg2` | `@uint8_t` | Место для записи DECPMAX bytes, по одной BCD digit в каждом byte (BCD8 encoding); если df является NaN, первый byte будет zero, а при бесконечном df все bytes будут zero |

**Тип результата LMX:** `int32_t`.

```c
extern int32_t decSingleGetCoefficient ( const decSingle * , uint8_t * )
```

**Нативный результат:** `int32_t`.

**Форма вызова [`decSingleGetCoefficient`](../number.lm2#L4227):**

```lm2
number\decimal\decnumber\decSingleGetCoefficient(input_arg1 input_arg2)
```

**Реализация C:** [decCommon.c:1058 (decFloatGetCoefficient)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1058)

Источник: [decSingle.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-62) · [Адаптер LMX: number.lm2:4219](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4219) · [decCommon.c:1047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1047) · [decSingle.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.c&lang=ru#line-52) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4219](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4219) · [decCommon.c:1048](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1048)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_8520f675cf5f8b55"></a>
## `decSingleGetExponent`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decSingle` | decFloat, из которого извлекается exponent |

**Тип результата LMX:** `int32_t`.

```c
extern int32_t decSingleGetExponent ( const decSingle * )
```

**Нативный результат:** `int32_t`.

**Форма вызова [`decSingleGetExponent`](../number.lm2#L6399):**

```lm2
number\decimal\decnumber\decSingleGetExponent(input_arg1)
```

**Реализация C:** [decCommon.c:1078 (decFloatGetExponent)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1078)

Источник: [decSingle.h:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-63) · [Адаптер LMX: number.lm2:6394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6394) · [decCommon.c:1070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1070) · [decSingle.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.c&lang=ru#line-53) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6394)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_795af580c465a8b8"></a>
## `decSingleRadix`

Невычислительный

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decSingle` | Любой decFloat этого format |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t decSingleRadix ( const decSingle * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`decSingleRadix`](../number.lm2#L6409):**

```lm2
number\decimal\decnumber\decSingleRadix(input_arg1)
```

**Реализация C:** [decCommon.c:1142 (decFloatRadix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1142)

Источник: [decSingle.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-76) · [Адаптер LMX: number.lm2:6403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6403) · [decSingle.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-77) · [Адаптер LMX: number.lm2:6403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6403) · [decCommon.c:1140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1140) · [decSingle.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.c&lang=ru#line-63) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6403)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_bc20bf1a11dcc32e"></a>
## `decSingleSetCoefficient`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decSingle` | Целевой decFloat, также источник exponent/special value |
| `arg2` | `const: @uint8_t` | Содержит DECPMAX digits для задания coefficient, по одной digit в каждом byte (BCD8 encoding); первая (MSD) игнорируется, если df является NaN; при бесконечном df игнорируются все digits. |
| `arg3` | `int32_t` | DECFLOAT_Sign для установки sign bit, иначе 0 |

**Тип результата LMX:** `@decSingle`.

```c
extern decSingle * decSingleSetCoefficient ( decSingle * , const uint8_t * , int32_t )
```

**Нативный результат:** `decSingle *`.

**Форма вызова [`decSingleSetCoefficient`](../number.lm2#L5877):**

```lm2
number\decimal\decnumber\decSingleSetCoefficient(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decCommon.c:1095 (decFloatSetCoefficient)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1095)

Источник: [decSingle.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-64) · [Адаптер LMX: number.lm2:5867](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5867) · [decCommon.c:1086](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1086) · [decSingle.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.c&lang=ru#line-54) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5867](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5867) · [decCommon.c:1087](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1087) · [decCommon.c:1090](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1090)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_19b6ab2c1f7a875d"></a>
## `decSingleSetExponent`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decSingle` | Целевой decFloat, также источник coefficient/payload |
| `arg2` | `@decContext` | Context для сообщения о status |
| `arg3` | `int32_t` | Unbiased exponent q либо special value в форме, возвращаемой decFloatGetExponent |

**Тип результата LMX:** `@decSingle`.

```c
extern decSingle * decSingleSetExponent ( decSingle * , decContext * , int32_t )
```

**Нативный результат:** `decSingle *`.

**Форма вызова [`decSingleSetExponent`](../number.lm2#L5953):**

```lm2
number\decimal\decnumber\decSingleSetExponent(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decCommon.c:1123 (decFloatSetExponent)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1123)

Источник: [decSingle.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-65) · [Адаптер LMX: number.lm2:5944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5944) · [decCommon.c:1115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1115) · [decSingle.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.c&lang=ru#line-55) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5944) · [decCommon.c:1116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1116) · [decCommon.c:1117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1117)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_0eb08595f8565dbe"></a>
## `decSingleShow`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decSingle` | Отображаемый decFloat |
| `arg2` | `const: @char` | Tag string, отображаемая вместе с числом |

```c
extern void decSingleShow ( const decSingle * , const char * )
```

**Нативный результат:** `void`.

**Форма вызова [`decSingleShow`](../number.lm2#L4158):**

```lm2
number\decimal\decnumber\decSingleShow(input_arg1 input_arg2)
```

**Реализация C:** [decCommon.c:1156 (decFloatShow)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1156)

Источник: [decSingle.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-66) · [Адаптер LMX: number.lm2:4152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4152) · [decCommon.c:1151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1151) · [decSingle.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.c&lang=ru#line-56) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4152) · [decCommon.c:1152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1152)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_0113dadab6370ce3"></a>
## `decSingleToBCD`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decSingle` | Исходный decFloat |
| `arg2` | `@int32_t` | Получит unbiased exponent q либо special value в форме, возвращаемой decFloatGetExponent |
| `arg3` | `@uint8_t` | Место для записи DECPMAX bytes, по одной BCD digit в каждом byte (BCD8 encoding); если df является NaN, первый byte будет zero, а при бесконечном df все bytes будут zero |

**Тип результата LMX:** `int32_t`.

```c
extern int32_t decSingleToBCD ( const decSingle * , int32_t * , uint8_t * )
```

**Нативный результат:** `int32_t`.

**Форма вызова [`decSingleToBCD`](../number.lm2#L4204):**

```lm2
number\decimal\decnumber\decSingleToBCD(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decCommon.c:1191 (decFloatToBCD)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1191)

Источник: [decSingle.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-67) · [Адаптер LMX: number.lm2:4193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4193) · [decCommon.c:1180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1180) · [decSingle.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.c&lang=ru#line-57) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4193) · [decCommon.c:1181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1181) · [decCommon.c:1183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1183)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_9559c02dfa211e84"></a>
## `decSingleToEngString`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decSingle` | Преобразуемое число в format decFloat |
| `arg2` | `@char` | String, в которой будет размещён результат |

**Тип результата LMX:** `@char`.

```c
extern char * decSingleToEngString ( const decSingle * , char * )
```

**Нативный результат:** `char *`.

**Форма вызова [`decSingleToEngString`](../number.lm2#L4170):**

```lm2
number\decimal\decnumber\decSingleToEngString(input_arg1 input_arg2)
```

**Реализация C:** [decCommon.c:1221 (decFloatToEngString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1221)

Источник: [decSingle.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-68) · [Адаптер LMX: number.lm2:4163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4163) · [decCommon.c:1212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1212) · [decSingle.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.c&lang=ru#line-58) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4163) · [decCommon.c:1213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1213)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_079be26c5df97cb1"></a>
## `decSingleToPacked`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decSingle` | Исходный decFloat |
| `arg2` | `@int32_t` | Получит unbiased exponent q либо special value в форме, возвращаемой decFloatGetExponent |
| `arg3` | `@uint8_t` | Место для записи DECPMAX nibbles с sign в последнем nibble (0x0c для +, 0x0d для -); у NaN первый nibble равен zero, infinity представляется всеми zero. decDouble и decQuad имеют дополнительный начальный zero nibble, поэтому длины результата равны 4, 9 и 18 bytes. |

**Тип результата LMX:** `int32_t`.

```c
extern int32_t decSingleToPacked ( const decSingle * , int32_t * , uint8_t * )
```

**Нативный результат:** `int32_t`.

**Форма вызова [`decSingleToPacked`](../number.lm2#L4214):**

```lm2
number\decimal\decnumber\decSingleToPacked(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decCommon.c:1456 (decFloatToPacked)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1456)

Источник: [decSingle.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-69) · [Адаптер LMX: number.lm2:4193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4193) · [decCommon.c:1443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1443) · [decSingle.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.c&lang=ru#line-59) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4193) · [decCommon.c:1444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1444) · [decCommon.c:1446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1446)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_2263f3ddd7255a59"></a>
## `decSingleToString`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decSingle` | Преобразуемое число в format decFloat |
| `arg2` | `@char` | String, в которой будет размещён результат |

**Тип результата LMX:** `@char`.

```c
extern char * decSingleToString ( const decSingle * , char * )
```

**Нативный результат:** `char *`.

**Форма вызова [`decSingleToString`](../number.lm2#L4176):**

```lm2
number\decimal\decnumber\decSingleToString(input_arg1 input_arg2)
```

**Реализация C:** [decCommon.c:1500 (decFloatToString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1500)

Источник: [decSingle.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-70) · [Адаптер LMX: number.lm2:4163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4163) · [decCommon.c:1491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1491) · [decSingle.c:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.c&lang=ru#line-60) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4163) · [decCommon.c:1492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1492)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_a112334e94791ebc"></a>
## `decSingleToWider`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decSingle` | Число в format decFloat, получающее результат преобразования |
| `arg2` | `@decDouble` | Число в format decFloatWider, которое будет сужено |

**Тип результата LMX:** `@decDouble`.

```c
extern decDouble * decSingleToWider ( const decSingle * , decDouble * )
```

**Нативный результат:** `decDouble *`.

**Форма вызова [`decSingleToWider`](../number.lm2#L4188):**

```lm2
number\decimal\decnumber\decSingleToWider(input_arg1 input_arg2)
```

**Реализация C:** [decCommon.c:1714 (decFloatToWider)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1714)

Источник: [decSingle.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-71) · [Адаптер LMX: number.lm2:4181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4181) · [decCommon.c:1703](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1703) · [decSingle.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.c&lang=ru#line-61) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4181) · [decCommon.c:1705](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1705)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_d3220ab9fa421e28"></a>
## `decSingleVersion`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @char`.

```c
extern const char * decSingleVersion ( void )
```

**Нативный результат:** `const char *`.

**Форма вызова [`decSingleVersion`](../number.lm2#L6129):**

```lm2
number\decimal\decnumber\decSingleVersion()
```

<a id="worked-capi_d3220ab9fa421e28"></a>
**Пример на LMX · `decSingleVersion`**

Сохраним адрес, возвращённый `decSingleVersion`, и проверим его перед обращением к данным.

```lm2
const: @char: address := number\decimal\decnumber\decSingleVersion()
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [decCommon.c:1748 (decFloatVersion)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1748)

Источник: [decSingle.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-78) · [Адаптер LMX: number.lm2:6109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6109)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_db5a651b988da88e"></a>
## `decSingleZero`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decSingle` | Число в format decFloat для integer +0 (q=0, c=+0) |

**Тип результата LMX:** `@decSingle`.

```c
extern decSingle * decSingleZero ( decSingle * )
```

**Нативный результат:** `decSingle *`.

**Форма вызова [`decSingleZero`](../number.lm2#L6516):**

```lm2
number\decimal\decnumber\decSingleZero(input_arg1)
```

<a id="worked-capi_db5a651b988da88e"></a>
**Пример на LMX · `decSingleZero`**

Сохраним адрес, возвращённый `decSingleZero`, и проверим его перед обращением к данным.

```lm2
@number\decimal\decnumber\decSingle: address := number\decimal\decnumber\decSingleZero(inputDecSingle1)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [decCommon.c:1760 (decFloatZero)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1760)

Источник: [decSingle.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=ru#line-72) · [Адаптер LMX: number.lm2:6511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6511) · [decCommon.c:1755](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=ru#line-1755) · [decSingle.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.c&lang=ru#line-62) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6511)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_9b334bb507d58e49"></a>
## `decimal128Canonical`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decimal128` | Цель преобразования (может быть тем же decimal128) |
| `arg2` | `const: @decimal128` | Исходный decimal128 |

**Тип результата LMX:** `@decimal128`.

```c
decimal128 * decimal128Canonical ( decimal128 * , const decimal128 * )
```

**Нативный результат:** `decimal128 *`.

**Форма вызова [`decimal128Canonical`](../number.lm2#L5998):**

```lm2
number\decimal\decnumber\decimal128Canonical(input_arg1 input_arg2)
```

**Реализация C:** [decimal128.c:490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=ru#line-490)

Источник: [decimal128.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=ru#line-79) · [Адаптер LMX: number.lm2:5991](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5991) · [decimal128.c:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=ru#line-486) · [decimal128.c:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=ru#line-485)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_95431fe9de508da7"></a>
## `decimal128FromNumber`

Преобразования decNumber

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decimal128` | Объект для записи представления преобразованного числа в формате обмена IEEE decimal. † |
| `arg2` | `const: @decNumber` | Исходное число, считающееся корректным |
| `arg3` | `@decContext` | Context, используемый только для сообщения об ошибках |

**Тип результата LMX:** `@decimal128`.

```c
decimal128 * decimal128FromNumber ( decimal128 * , const decNumber * , decContext * )
```

**Нативный результат:** `decimal128 *`.

**Форма вызова [`decimal128FromNumber`](../number.lm2#L5986):**

```lm2
number\decimal\decnumber\decimal128FromNumber(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decimal128.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=ru#line-74)

Источник: [decimal128.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=ru#line-72) · [Адаптер LMX: number.lm2:5975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5975) · [decimal128.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=ru#line-73) · [Адаптер LMX: number.lm2:5975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5975) · [decimal128.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=ru#line-74) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5975) · [decimal128.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=ru#line-61) · [decimal128.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=ru#line-62)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_c38a5d3b10539a7b"></a>
## `decimal128FromString`

Преобразования string

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decimal128` | Объект для записи представления преобразованного числа в формате обмена IEEE decimal. † |
| `arg2` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `arg3` | `@decContext` | Арифметический контекст с округлением и ограничениями формата, получающий флаги состояний операции. † |

**Тип результата LMX:** `@decimal128`.

```c
decimal128 * decimal128FromString ( decimal128 * , const char * , decContext * )
```

**Нативный результат:** `decimal128 *`.

**Форма вызова [`decimal128FromString`](../number.lm2#L5970):**

```lm2
number\decimal\decnumber\decimal128FromString(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decimal128.c:451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=ru#line-451)

Источник: [decimal128.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=ru#line-67) · [Адаптер LMX: number.lm2:5958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5958) · [decimal128.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=ru#line-68) · [Адаптер LMX: number.lm2:5958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5958) · [decimal128.c:451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=ru#line-451) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:5958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-5958)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_adc44cfb9b739ddd"></a>
## `decimal128IsCanonical`

Утилиты, зависящие от format

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decimal128` | Исходный decimal128 |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t decimal128IsCanonical ( const decimal128 * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`decimal128IsCanonical`](../number.lm2#L6420):**

```lm2
number\decimal\decnumber\decimal128IsCanonical(input_arg1)
```

**Реализация C:** [decimal128.c:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=ru#line-473)

Источник: [decimal128.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=ru#line-77) · [Адаптер LMX: number.lm2:6414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6414) · [decimal128.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=ru#line-78) · [Адаптер LMX: number.lm2:6414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6414) · [decimal128.c:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=ru#line-469)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_b9586f949d78839a"></a>
## `decimal128ToEngString`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decimal128` | Десятичное число для представления завершённой нулём десятичной строкой. † |
| `arg2` | `@char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `@char`.

```c
char * decimal128ToEngString ( const decimal128 * , char * )
```

**Нативный результат:** `char *`.

**Форма вызова [`decimal128ToEngString`](../number.lm2#L4239):**

```lm2
number\decimal\decnumber\decimal128ToEngString(input_arg1 input_arg2)
```

**Реализация C:** [decimal128.c:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=ru#line-269)

Источник: [decimal128.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=ru#line-70) · [Адаптер LMX: number.lm2:4232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4232) · [decimal128.c:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=ru#line-269) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4232)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_91a0d1217b142049"></a>
## `decimal128ToNumber`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decimal128` | Исходный decimal128 |
| `arg2` | `@decNumber` | Целевое число с достаточным местом. Ошибка невозможна. |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decimal128ToNumber ( const decimal128 * , decNumber * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decimal128ToNumber`](../number.lm2#L4257):**

```lm2
number\decimal\decnumber\decimal128ToNumber(input_arg1 input_arg2)
```

<a id="worked-capi_91a0d1217b142049"></a>
**Пример на LMX · `decimal128ToNumber`**

Сохраним адрес, возвращённый `decimal128ToNumber`, и проверим его перед обращением к данным.

```lm2
@number\decimal\decnumber\decNumber: address := number\decimal\decnumber\decimal128ToNumber(inputDecimal1281 inputDecNumber2)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [decimal128.c:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=ru#line-189)

Источник: [decimal128.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=ru#line-75) · [Адаптер LMX: number.lm2:4250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4250) · [decimal128.c:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=ru#line-185) · [decimal128.c:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=ru#line-186)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_e2f2e264928b8e15"></a>
## `decimal128ToString`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decimal128` | Десятичное число для представления завершённой нулём десятичной строкой. † |
| `arg2` | `@char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `@char`.

```c
char * decimal128ToString ( const decimal128 * , char * )
```

**Нативный результат:** `char *`.

**Форма вызова [`decimal128ToString`](../number.lm2#L4245):**

```lm2
number\decimal\decnumber\decimal128ToString(input_arg1 input_arg2)
```

**Реализация C:** [decimal128.c:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=ru#line-276)

Источник: [decimal128.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=ru#line-69) · [Адаптер LMX: number.lm2:4232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4232) · [decimal128.c:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=ru#line-276) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4232)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_541414a139afa667"></a>
## `decimal32Canonical`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decimal32` | Цель преобразования (может быть тем же decimal32) |
| `arg2` | `const: @decimal32` | Исходный decimal32 |

**Тип результата LMX:** `@decimal32`.

```c
decimal32 * decimal32Canonical ( decimal32 * , const decimal32 * )
```

**Нативный результат:** `decimal32 *`.

**Форма вызова [`decimal32Canonical`](../number.lm2#L6043):**

```lm2
number\decimal\decnumber\decimal32Canonical(input_arg1 input_arg2)
```

<a id="worked-capi_541414a139afa667"></a>
**Пример на LMX · `decimal32Canonical`**

Сохраним адрес, возвращённый `decimal32Canonical`, и проверим его перед обращением к данным.

```lm2
@number\decimal\decnumber\decimal32: address := number\decimal\decnumber\decimal32Canonical(inputDecimal321 inputDecimal322)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [decimal32.c:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=ru#line-417)

Источник: [decimal32.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=ru#line-79) · [Адаптер LMX: number.lm2:6036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6036) · [decimal32.c:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=ru#line-413) · [decimal32.c:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=ru#line-412)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_0efa4c72367f9cdb"></a>
## `decimal32FromNumber`

Преобразования decNumber

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decimal32` | Объект для записи представления преобразованного числа в формате обмена IEEE decimal. † |
| `arg2` | `const: @decNumber` | Исходное число, считающееся корректным |
| `arg3` | `@decContext` | Context, используемый только для сообщения об ошибках |

**Тип результата LMX:** `@decimal32`.

```c
decimal32 * decimal32FromNumber ( decimal32 * , const decNumber * , decContext * )
```

**Нативный результат:** `decimal32 *`.

**Форма вызова [`decimal32FromNumber`](../number.lm2#L6031):**

```lm2
number\decimal\decnumber\decimal32FromNumber(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decimal32.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=ru#line-74)

Источник: [decimal32.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=ru#line-72) · [Адаптер LMX: number.lm2:6020](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6020) · [decimal32.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=ru#line-73) · [Адаптер LMX: number.lm2:6020](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6020) · [decimal32.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=ru#line-74) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6020](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6020) · [decimal32.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=ru#line-61) · [decimal32.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=ru#line-62)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_d5a7e94343a976f3"></a>
## `decimal32FromString`

Преобразования string

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decimal32` | Объект для записи представления преобразованного числа в формате обмена IEEE decimal. † |
| `arg2` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `arg3` | `@decContext` | Арифметический контекст с округлением и ограничениями формата, получающий флаги состояний операции. † |

**Тип результата LMX:** `@decimal32`.

```c
decimal32 * decimal32FromString ( decimal32 * , const char * , decContext * )
```

**Нативный результат:** `decimal32 *`.

**Форма вызова [`decimal32FromString`](../number.lm2#L6015):**

```lm2
number\decimal\decnumber\decimal32FromString(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decimal32.c:378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=ru#line-378)

Источник: [decimal32.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=ru#line-67) · [Адаптер LMX: number.lm2:6003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6003) · [decimal32.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=ru#line-68) · [Адаптер LMX: number.lm2:6003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6003) · [decimal32.c:378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=ru#line-378) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6003)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_6a5b88abb3794986"></a>
## `decimal32IsCanonical`

Утилиты, зависящие от format

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decimal32` | Исходный decimal32 |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t decimal32IsCanonical ( const decimal32 * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`decimal32IsCanonical`](../number.lm2#L6431):**

```lm2
number\decimal\decnumber\decimal32IsCanonical(input_arg1)
```

<a id="worked-capi_6a5b88abb3794986"></a>
**Пример на LMX · `decimal32IsCanonical`**

Сохраним ответ `decimal32IsCanonical` и отметим его в счётчике истинных ответов.

```lm2
int: matches := 0
uint32_t: flag := number\decimal\decnumber\decimal32IsCanonical(inputDecimal321)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

**Реализация C:** [decimal32.c:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=ru#line-400)

Источник: [decimal32.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=ru#line-77) · [Адаптер LMX: number.lm2:6425](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6425) · [decimal32.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=ru#line-78) · [Адаптер LMX: number.lm2:6425](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6425) · [decimal32.c:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=ru#line-396)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_1a14a53fe85953cb"></a>
## `decimal32ToEngString`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decimal32` | Десятичное число для представления завершённой нулём десятичной строкой. † |
| `arg2` | `@char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `@char`.

```c
char * decimal32ToEngString ( const decimal32 * , char * )
```

**Нативный результат:** `char *`.

**Форма вызова [`decimal32ToEngString`](../number.lm2#L4269):**

```lm2
number\decimal\decnumber\decimal32ToEngString(input_arg1 input_arg2)
```

**Реализация C:** [decimal32.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=ru#line-240)

Источник: [decimal32.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=ru#line-70) · [Адаптер LMX: number.lm2:4262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4262) · [decimal32.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=ru#line-240) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4262)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_8efa091a8ee2e453"></a>
## `decimal32ToNumber`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decimal32` | Исходный decimal32 |
| `arg2` | `@decNumber` | Целевое число с достаточным местом. Ошибка невозможна. |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decimal32ToNumber ( const decimal32 * , decNumber * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decimal32ToNumber`](../number.lm2#L4287):**

```lm2
number\decimal\decnumber\decimal32ToNumber(input_arg1 input_arg2)
```

<a id="worked-capi_8efa091a8ee2e453"></a>
**Пример на LMX · `decimal32ToNumber`**

Сохраним адрес, возвращённый `decimal32ToNumber`, и проверим его перед обращением к данным.

```lm2
@number\decimal\decnumber\decNumber: address := number\decimal\decnumber\decimal32ToNumber(inputDecimal321 inputDecNumber2)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [decimal32.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=ru#line-179)

Источник: [decimal32.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=ru#line-75) · [Адаптер LMX: number.lm2:4280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4280) · [decimal32.c:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=ru#line-175) · [decimal32.c:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=ru#line-176)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_c2831c7d932e9b11"></a>
## `decimal32ToString`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decimal32` | Десятичное число для представления завершённой нулём десятичной строкой. † |
| `arg2` | `@char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `@char`.

```c
char * decimal32ToString ( const decimal32 * , char * )
```

**Нативный результат:** `char *`.

**Форма вызова [`decimal32ToString`](../number.lm2#L4275):**

```lm2
number\decimal\decnumber\decimal32ToString(input_arg1 input_arg2)
```

**Реализация C:** [decimal32.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=ru#line-247)

Источник: [decimal32.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=ru#line-69) · [Адаптер LMX: number.lm2:4262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4262) · [decimal32.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=ru#line-247) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4262)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_f744584c0028e24c"></a>
## `decimal64Canonical`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decimal64` | Цель преобразования (может быть тем же decimal64) |
| `arg2` | `const: @decimal64` | Исходный decimal64 |

**Тип результата LMX:** `@decimal64`.

```c
decimal64 * decimal64Canonical ( decimal64 * , const decimal64 * )
```

**Нативный результат:** `decimal64 *`.

**Форма вызова [`decimal64Canonical`](../number.lm2#L6088):**

```lm2
number\decimal\decnumber\decimal64Canonical(input_arg1 input_arg2)
```

**Реализация C:** [decimal64.c:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=ru#line-479)

Источник: [decimal64.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=ru#line-81) · [Адаптер LMX: number.lm2:6081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6081) · [decimal64.c:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=ru#line-475) · [decimal64.c:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=ru#line-474)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_4aafd1953b532f3b"></a>
## `decimal64FromNumber`

Преобразования decNumber

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decimal64` | Объект для записи представления преобразованного числа в формате обмена IEEE decimal. † |
| `arg2` | `const: @decNumber` | Исходное число, считающееся корректным |
| `arg3` | `@decContext` | Context, используемый только для сообщения об ошибках |

**Тип результата LMX:** `@decimal64`.

```c
decimal64 * decimal64FromNumber ( decimal64 * , const decNumber * , decContext * )
```

**Нативный результат:** `decimal64 *`.

**Форма вызова [`decimal64FromNumber`](../number.lm2#L6076):**

```lm2
number\decimal\decnumber\decimal64FromNumber(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decimal64.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=ru#line-80)

Источник: [decimal64.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=ru#line-74) · [Адаптер LMX: number.lm2:6065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6065) · [decimal64.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=ru#line-75) · [Адаптер LMX: number.lm2:6065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6065) · [decimal64.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=ru#line-80) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6065) · [decimal64.c:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=ru#line-67) · [decimal64.c:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=ru#line-68)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_9dbe4699655c028c"></a>
## `decimal64FromString`

Преобразования string

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@decimal64` | Объект для записи представления преобразованного числа в формате обмена IEEE decimal. † |
| `arg2` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `arg3` | `@decContext` | Арифметический контекст с округлением и ограничениями формата, получающий флаги состояний операции. † |

**Тип результата LMX:** `@decimal64`.

```c
decimal64 * decimal64FromString ( decimal64 * , const char * , decContext * )
```

**Нативный результат:** `decimal64 *`.

**Форма вызова [`decimal64FromString`](../number.lm2#L6060):**

```lm2
number\decimal\decnumber\decimal64FromString(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [decimal64.c:439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=ru#line-439)

Источник: [decimal64.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=ru#line-69) · [Адаптер LMX: number.lm2:6048](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6048) · [decimal64.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=ru#line-70) · [Адаптер LMX: number.lm2:6048](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6048) · [decimal64.c:439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=ru#line-439) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:6048](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6048)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_9c772766a00cc46f"></a>
## `decimal64IsCanonical`

Утилиты, зависящие от format

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decimal64` | Исходный decimal64 |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t decimal64IsCanonical ( const decimal64 * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`decimal64IsCanonical`](../number.lm2#L6442):**

```lm2
number\decimal\decnumber\decimal64IsCanonical(input_arg1)
```

**Реализация C:** [decimal64.c:462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=ru#line-462)

Источник: [decimal64.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=ru#line-79) · [Адаптер LMX: number.lm2:6436](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6436) · [decimal64.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=ru#line-80) · [Адаптер LMX: number.lm2:6436](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-6436) · [decimal64.c:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=ru#line-458)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_bcceacd8f4e689f9"></a>
## `decimal64ToEngString`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decimal64` | Десятичное число для представления завершённой нулём десятичной строкой. † |
| `arg2` | `@char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `@char`.

```c
char * decimal64ToEngString ( const decimal64 * , char * )
```

**Нативный результат:** `char *`.

**Форма вызова [`decimal64ToEngString`](../number.lm2#L4299):**

```lm2
number\decimal\decnumber\decimal64ToEngString(input_arg1 input_arg2)
```

**Реализация C:** [decimal64.c:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=ru#line-285)

Источник: [decimal64.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=ru#line-72) · [Адаптер LMX: number.lm2:4292](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4292) · [decimal64.c:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=ru#line-285) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4292](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4292)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_2a15a16da9f5038a"></a>
## `decimal64ToNumber`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decimal64` | Исходный decimal64 |
| `arg2` | `@decNumber` | Целевое число с достаточным местом. Ошибка невозможна. |

**Тип результата LMX:** `@decNumber`.

```c
decNumber * decimal64ToNumber ( const decimal64 * , decNumber * )
```

**Нативный результат:** `decNumber *`.

**Форма вызова [`decimal64ToNumber`](../number.lm2#L4317):**

```lm2
number\decimal\decnumber\decimal64ToNumber(input_arg1 input_arg2)
```

<a id="worked-capi_2a15a16da9f5038a"></a>
**Пример на LMX · `decimal64ToNumber`**

Сохраним адрес, возвращённый `decimal64ToNumber`, и проверим его перед обращением к данным.

```lm2
@number\decimal\decnumber\decNumber: address := number\decimal\decnumber\decimal64ToNumber(inputDecimal641 inputDecNumber2)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [decimal64.c:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=ru#line-206)

Источник: [decimal64.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=ru#line-77) · [Адаптер LMX: number.lm2:4310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4310) · [decimal64.c:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=ru#line-202) · [decimal64.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=ru#line-203)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_f18520962ce3fbbc"></a>
## `decimal64ToString`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @decimal64` | Десятичное число для представления завершённой нулём десятичной строкой. † |
| `arg2` | `@char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `@char`.

```c
char * decimal64ToString ( const decimal64 * , char * )
```

**Нативный результат:** `char *`.

**Форма вызова [`decimal64ToString`](../number.lm2#L4305):**

```lm2
number\decimal\decnumber\decimal64ToString(input_arg1 input_arg2)
```

**Реализация C:** [decimal64.c:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=ru#line-292)

Источник: [decimal64.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=ru#line-71) · [Адаптер LMX: number.lm2:4292](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4292) · [decimal64.c:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=ru#line-292) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=ru#line-1) · [Адаптер LMX: number.lm2:4292](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-4292)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Экспоненциальная запись](https://ru.wikipedia.org/wiki/%D0%AD%D0%BA%D1%81%D0%BF%D0%BE%D0%BD%D0%B5%D0%BD%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D0%B7%D0%B0%D0%BF%D0%B8%D1%81%D1%8C) · [Википедия: Десятичное число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%94%D0%B5%D1%81%D1%8F%D1%82%D0%B8%D1%87%D0%BD%D0%BE%D0%B5_%D1%87%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходники автора: decnumber](https://speleotrove.com/decimal/decnumber.html)
