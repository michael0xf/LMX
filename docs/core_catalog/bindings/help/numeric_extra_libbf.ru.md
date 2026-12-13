# numeric_extra:libbf — справка по методам

Закреплённая версия исходников: `2025-06-03`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `bf_cmp`

В одном контексте LibBF создадим два числа и присвоим им 2 и 3. Проверим, расположены ли они по возрастанию.

```lm2
AscendingPair:
    const: @number\real\libbf\bf_t: first
    const: @number\real\libbf\bf_t: second
    return: int
    run:
        int: order := number\real\libbf\cmp(first second)
        return: order < 0
```

Сравнение даёт −1, поэтому первое число меньше второго.

[`bf_cmp`](#method-capi_da0b7b16007e4fd2)

## Практические примеры

- [Сохранение малого приращения](#scenario-more_science_retain_tiny_increment)

## Примеры вызовов

[`bf_get_fft_size`](#worked-capi_191ddf7f12270312) · [`bf_is_nan`](#worked-capi_b7b6b7def5381422) · [`bf_resize`](#worked-capi_0817dbcfc406c738) · [`bfdec_get_int32`](#worked-capi_bbefd6dc01cb1250)

[`bfdec_neg`](#worked-capi_ec0d3338f87c168e) · [`clz32`](#worked-capi_a78e57fb2a55e230)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_d2d973366e726240"></a>
## `bf_acos`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `a` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `prec` | `limb_t` | Требуемая арифметическая точность операции. † |
| `flags` | `bf_flags_t` | Режим округления и ограничения показателя или представления, кодированные в bf_flags_t. † |

**Тип результата LMX:** `int`.

```c
int bf_acos ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_acos`](../number.lm2#L16654):**

```lm2
number\real\libbf\acos(input_r input_a input_prec input_flags)
```

**Реализация C:** [libbf.c:5298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-5298)

Источник: [libbf.h:414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-414) · [Адаптер LMX: number.lm2:16643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16643)

**По теме:** [DevDocs: acos (связанная операция C)](https://devdocs.io/c/numeric/math/acos) · [Википедия: Обратные тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D1%8B%D0%B5_%D1%82%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_40fbf3b4bdad0bea"></a>
## `bf_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `a` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `b` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `prec` | `limb_t` | Требуемая арифметическая точность операции. † |
| `flags` | `bf_flags_t` | Режим округления и ограничения показателя или представления, кодированные в bf_flags_t. † |

**Тип результата LMX:** `int`.

```c
int bf_add ( bf_t * r , const bf_t * a , const bf_t * b , limb_t prec , bf_flags_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_add`](../number.lm2#L16788):**

```lm2
number\real\libbf\add(input_r input_a input_b input_prec input_flags)
```

**Реализация C:** [libbf.c:2225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2225)

Источник: [libbf.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-282) · [Адаптер LMX: number.lm2:16775](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16775)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)

<a id="scenario-more_science_retain_tiny_increment"></a>
**Сохранение малого приращения**

При точности 256 бит вычислим (1+2⁻¹⁰⁰)−1. Приращение слишком мало, чтобы сохраняться при сложении с 1 в обычном binary64.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/extensions/numeric_extra_libbf.lm2"

RetainTinyIncrement:
    return: int
    run:
        number\real\libbf\bf_context_t: context
        number\real\libbf\bf_t: one
        number\real\libbf\bf_t: epsilon
        number\real\libbf\bf_t: sum
        number\real\libbf\bf_t: difference
        number\real\context_init(@context LibBfNative\reallocator() 0)
        number\real\init(@context @one)
        number\real\init(@context @epsilon)
        number\real\init(@context @sum)
        number\real\init(@context @difference)
        Standard\assert(number\real\set_ui(@one 1) = 0 && number\real\set_ui(@epsilon 1) = 0)
        Standard\assert(number\real\mul_2exp(@epsilon, -100, 256, LibBfNative\roundToNearest()) = 0)
        Standard\assert(number\real\add(@sum @one @epsilon 256 LibBfNative\roundToNearest()) = 0)
        Standard\assert(number\real\sub(@difference @sum @one 256 LibBfNative\roundToNearest()) = 0)
        Standard\assert(! number\real\is_zero(@difference) && number\real\cmp_eq(@difference @epsilon))
        number\real\delete(@difference)
        number\real\delete(@sum)
        number\real\delete(@epsilon)
        number\real\delete(@one)
        number\real\context_end(@context)
        Standard\puts("256-bit real: (1 + 2^-100) - 1 = 2^-100")
        return: 0
```

LibBF возвращает ненулевое значение, точно равное 2⁻¹⁰⁰. Проверим статусы операций, затем удалим числа и контекст выделения памяти.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_retain_tiny_increment.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_retain_tiny_increment.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_11151dd089183532"></a>
## `bf_add_si`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `a` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `b1` | `int64_t` | Нативное целое слагаемое либо множитель операнда произвольной точности. † |
| `prec` | `limb_t` | Требуемая арифметическая точность операции. † |
| `flags` | `bf_flags_t` | Режим округления и ограничения показателя или представления, кодированные в bf_flags_t. † |

**Тип результата LMX:** `int`.

```c
int bf_add_si ( bf_t * r , const bf_t * a , int64_t b1 , limb_t prec , bf_flags_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_add_si`](../number.lm2#L16629):**

```lm2
number\real\libbf\add_si(input_r input_a input_b1 input_prec input_flags)
```

**Реализация C:** [libbf.c:2267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2267)

Источник: [libbf.h:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-284) · [Адаптер LMX: number.lm2:16616](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16616)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_4f5d4530d6164277"></a>
## `bf_asin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `a` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `prec` | `limb_t` | Требуемая арифметическая точность операции. † |
| `flags` | `bf_flags_t` | Режим округления и ограничения показателя или представления, кодированные в bf_flags_t. † |

**Тип результата LMX:** `int`.

```c
int bf_asin ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_asin`](../number.lm2#L16662):**

```lm2
number\real\libbf\asin(input_r input_a input_prec input_flags)
```

**Реализация C:** [libbf.c:5257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-5257)

Источник: [libbf.h:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-413) · [Адаптер LMX: number.lm2:16643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16643)

**По теме:** [DevDocs: asin (связанная операция C)](https://devdocs.io/c/numeric/math/asin) · [Википедия: Обратные тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D1%8B%D0%B5_%D1%82%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_222a546fd2c86a66"></a>
## `bf_atan`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `a` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `prec` | `limb_t` | Требуемая арифметическая точность операции. † |
| `flags` | `bf_flags_t` | Режим округления и ограничения показателя или представления, кодированные в bf_flags_t. † |

**Тип результата LMX:** `int`.

```c
int bf_atan ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_atan`](../number.lm2#L16670):**

```lm2
number\real\libbf\atan(input_r input_a input_prec input_flags)
```

**Реализация C:** [libbf.c:5136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-5136)

Источник: [libbf.h:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-410) · [Адаптер LMX: number.lm2:16643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16643)

**По теме:** [DevDocs: atan (связанная операция C)](https://devdocs.io/c/numeric/math/atan) · [Википедия: Обратные тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D1%8B%D0%B5_%D1%82%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_c922f0bed533db98"></a>
## `bf_atan2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `y` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `x` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `prec` | `limb_t` | Требуемая арифметическая точность операции. † |
| `flags` | `bf_flags_t` | Режим округления и ограничения показателя или представления, кодированные в bf_flags_t. † |

**Тип результата LMX:** `int`.

```c
int bf_atan2 ( bf_t * r , const bf_t * y , const bf_t * x , limb_t prec , bf_flags_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_atan2`](../number.lm2#L16850):**

```lm2
number\real\libbf\atan2(input_r input_y input_x input_prec input_flags)
```

**Реализация C:** [libbf.c:5220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-5220)

Источник: [libbf.h:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-411) · [Адаптер LMX: number.lm2:16837](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16837)

**По теме:** [DevDocs: atan2 (связанная операция C)](https://devdocs.io/c/numeric/math/atan2) · [Википедия: Обратные тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D1%8B%D0%B5_%D1%82%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_9f888009c89e55f5"></a>
## `bf_atof`

вернуть показатель степени отдельно

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `pnext` | `const: @@char` | Место для указателя на первый символ после разобранной части числа. † |
| `radix` | `int` | Основание системы счисления для преобразования числа. † |
| `prec` | `limb_t` | Требуемая арифметическая точность операции. † |
| `flags` | `bf_flags_t` | Параметры разбора вместе с округлением и границами показателя; BF_ATOF управляют префиксами и специальными значениями. † |

**Тип результата LMX:** `int`.

```c
int bf_atof ( bf_t * a , const char * str , const char * * pnext , int radix , limb_t prec , bf_flags_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_atof`](../number.lm2#L16432):**

```lm2
number\real\libbf\atof(input_a input_str input_pnext input_radix input_prec input_flags)
```

**Реализация C:** [libbf.c:3164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-3164)

Источник: [libbf.h:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-315) · [Адаптер LMX: number.lm2:16415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16415) · [libbf.h:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-318) · [Адаптер LMX: number.lm2:16415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16415)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_9b76c8a8c91e5e13"></a>
## `bf_atof2`

эта версия принимает prec = BF_PREC_INF и возвращает показатель системы счисления

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `pexponent` | `@slimb_t` | Место для показателя заданного основания, возвращаемого отдельно от мантиссы. † |
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `pnext` | `const: @@char` | Место для указателя на первый символ после разобранной части числа. † |
| `radix` | `int` | Основание системы счисления для преобразования числа. † |
| `prec` | `limb_t` | Требуемая арифметическая точность операции. † |
| `flags` | `bf_flags_t` | Параметры разбора вместе с округлением и границами показателя; BF_ATOF управляют префиксами и специальными значениями. † |

**Тип результата LMX:** `int`.

```c
int bf_atof2 ( bf_t * r , slimb_t * pexponent , const char * str , const char * * pnext , int radix , limb_t prec , bf_flags_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_atof2`](../number.lm2#L16929):**

```lm2
number\real\libbf\atof2(input_r input_pexponent input_str input_pnext input_radix input_prec input_flags)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возврат (статус, n, опыт). 'status' — статус с плавающей запятой. 'n' — это проанализированный номер.

Если (flags & BF_ATOF_EXPONENT) и если основание системы счисления не является степенью двойки, анализируемое число равно r * (*pexComponent)^radix. В противном случае *pexComponent = 0.

</details>

**Реализация C:** [libbf.c:3156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-3156)

Источник: [libbf.c:3148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-3148) · [libbf.h:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-320) · [Адаптер LMX: number.lm2:16910](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16910) · [libbf.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-322) · [Адаптер LMX: number.lm2:16910](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16910)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_1f94194f44ff425d"></a>
## `bf_can_round`

XXX: проверьте случай, когда показатель степени будет увеличиваться за счет округления.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `prec` | `slimb_t` | Требуемая арифметическая точность операции. † |
| `rnd_mode` | `bf_rnd_t` | Режим округления числового результата. † |
| `k` | `slimb_t` | Показатель точности, задающий границу неизвестного точного значения: \|точное − a\| ≤ 2^(EXP(a) − k). † |

**Тип результата LMX:** `int`.

```c
int bf_can_round ( const bf_t * a , slimb_t prec , bf_rnd_t rnd_mode , slimb_t k )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_can_round`](../number.lm2#L17315):**

```lm2
number\real\libbf\can_round(input_a input_prec input_rnd_mode input_k)
```

**Реализация C:** [libbf.c:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-649)

Источник: [libbf.c:647](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-647) · [libbf.h:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-387) · [Адаптер LMX: number.lm2:17303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17303)

**По теме:** [DevDocs: round (связанная операция C)](https://devdocs.io/c/numeric/math/round) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_47bbd9dc90a56774"></a>
## `bf_clear_cache`

свободная memory, выделенная для данных cache bf

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@bf_context_t` | Контекст арифметики LibBF с выделением памяти и общим состоянием вычислений. † |

```c
void bf_clear_cache ( bf_context_t * s )
```

**Нативный результат:** `void`.

**Форма вызова [`bf_clear_cache`](../number.lm2#L17563):**

```lm2
number\real\libbf\clear_cache(input_s)
```

**Реализация C:** [libbf.c:4203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-4203)

Источник: [libbf.h:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-197) · [Адаптер LMX: number.lm2:17558](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17558) · [libbf.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-198) · [Адаптер LMX: number.lm2:17558](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17558)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_da0b7b16007e4fd2"></a>
## `bf_cmp`

Стандартное сравнение с плавающей запятой: возвращает 2, если один из операндов имеет значение NaN (неупорядоченный) или -1, 0, 1 , в зависимости от порядка, предполагающего -0 == +0.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `b` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |

**Тип результата LMX:** `int`.

```c
int bf_cmp ( const bf_t * a , const bf_t * b )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_cmp`](../number.lm2#L17670):**

```lm2
number\real\libbf\cmp(input_a input_b)
```

**Реализация C:** [libbf.c:806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-806)

Источник: [libbf.c:803](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-803) · [libbf.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-266) · [Адаптер LMX: number.lm2:17661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17661)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_72d483ccc0f6925a"></a>
## `bf_cmp_eq`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `b` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |

**Тип результата LMX:** `int`.

```c
static inline int bf_cmp_eq ( const bf_t * a , const bf_t * b )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_cmp_eq`](../number.lm2#L17676):**

```lm2
number\real\libbf\cmp_eq(input_a input_b)
```

**Реализация в заголовке:** [libbf.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-267) · [Адаптер LMX: number.lm2:17661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17661)

Источник: [libbf.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-267) · [Адаптер LMX: number.lm2:17661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17661)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_6e56743d98b2dc2f"></a>
## `bf_cmp_full`

Полный порядок: -0 < 0, NaN == NaN и NaN больше всех остальных чисел.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `b` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |

**Тип результата LMX:** `int`.

```c
int bf_cmp_full ( const bf_t * a , const bf_t * b )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_cmp_full`](../number.lm2#L17683):**

```lm2
number\real\libbf\cmp_full(input_a input_b)
```

**Реализация C:** [libbf.c:782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-782)

Источник: [libbf.c:781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-781) · [libbf.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-265) · [Адаптер LMX: number.lm2:17661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17661)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_e0ed8d93d89cac66"></a>
## `bf_cmp_le`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `b` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |

**Тип результата LMX:** `int`.

```c
static inline int bf_cmp_le ( const bf_t * a , const bf_t * b )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_cmp_le`](../number.lm2#L17689):**

```lm2
number\real\libbf\cmp_le(input_a input_b)
```

**Реализация в заголовке:** [libbf.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-272) · [Адаптер LMX: number.lm2:17661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17661)

Источник: [libbf.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-272) · [Адаптер LMX: number.lm2:17661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17661)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_18388a5dd92e3c90"></a>
## `bf_cmp_lt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `b` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |

**Тип результата LMX:** `int`.

```c
static inline int bf_cmp_lt ( const bf_t * a , const bf_t * b )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_cmp_lt`](../number.lm2#L17695):**

```lm2
number\real\libbf\cmp_lt(input_a input_b)
```

**Реализация в заголовке:** [libbf.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-277) · [Адаптер LMX: number.lm2:17661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17661)

Источник: [libbf.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-277) · [Адаптер LMX: number.lm2:17661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17661)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_d932f4d8cc7c673e"></a>
## `bf_cmpu`

сравните абсолютное значение 'a' и 'b'. Верните < 0, если a < b, 0, если a = b, и > 0 в противном случае.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `b` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |

**Тип результата LMX:** `int`.

```c
int bf_cmpu ( const bf_t * a , const bf_t * b )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_cmpu`](../number.lm2#L17702):**

```lm2
number\real\libbf\cmpu(input_a input_b)
```

**Реализация C:** [libbf.c:756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-756)

Источник: [libbf.c:754](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-754) · [libbf.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-264) · [Адаптер LMX: number.lm2:17661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17661)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_276b1f570ec2f057"></a>
## `bf_const_log2`

трансцендентные function

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `T` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `prec` | `limb_t` | Требуемая арифметическая точность операции. † |
| `flags` | `bf_flags_t` | Режим округления и ограничения показателя или представления, кодированные в bf_flags_t. † |

**Тип результата LMX:** `int`.

```c
int bf_const_log2 ( bf_t * T , limb_t prec , bf_flags_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_const_log2`](../number.lm2#L16514):**

```lm2
number\real\libbf\const_log2(input_T input_prec input_flags)
```

**Реализация C:** [libbf.c:4184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-4184)

Источник: [libbf.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-400) · [Адаптер LMX: number.lm2:16504](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16504) · [libbf.h:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-401) · [Адаптер LMX: number.lm2:16504](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16504)

**По теме:** [DevDocs: log2 (связанная операция C)](https://devdocs.io/c/numeric/math/log2) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_2b78612ef40998b3"></a>
## `bf_const_pi`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `T` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `prec` | `limb_t` | Требуемая арифметическая точность операции. † |
| `flags` | `bf_flags_t` | Режим округления и ограничения показателя или представления, кодированные в bf_flags_t. † |

**Тип результата LMX:** `int`.

```c
int bf_const_pi ( bf_t * T , limb_t prec , bf_flags_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_const_pi`](../number.lm2#L16521):**

```lm2
number\real\libbf\const_pi(input_T input_prec input_flags)
```

**Реализация C:** [libbf.c:4198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-4198)

Источник: [libbf.h:402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-402) · [Адаптер LMX: number.lm2:16504](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16504)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_4ed51b1f7bfdc6a8"></a>
## `bf_context_end`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@bf_context_t` | Контекст арифметики LibBF с выделением памяти и общим состоянием вычислений. † |

```c
void bf_context_end ( bf_context_t * s )
```

**Нативный результат:** `void`.

**Форма вызова [`bf_context_end`](../number.lm2#L17568):**

```lm2
number\real\libbf\context_end(input_s)
```

**Реализация C:** [libbf.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-197)

Источник: [libbf.h:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-196) · [Адаптер LMX: number.lm2:17558](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17558)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_6ff60e60e0353b1c"></a>
## `bf_context_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@bf_context_t` | Контекст арифметики LibBF с выделением памяти и общим состоянием вычислений. † |
| `realloc_func` | `@bf_realloc_func_t` | Callback выделения и перевыделения памяти арифметического контекста. † |
| `realloc_opaque` | `@` | Непрозрачное прикладное состояние, передаваемое callback выделения памяти. † |

```c
void bf_context_init ( bf_context_t * s , bf_realloc_func_t * realloc_func , void * realloc_opaque )
```

**Нативный результат:** `void`.

**Форма вызова [`bf_context_init`](../number.lm2#L16314):**

```lm2
number\real\libbf\context_init(input_s input_realloc_func input_realloc_opaque)
```

**Реализация C:** [libbf.c:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-189)

Источник: [libbf.h:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-194) · [Адаптер LMX: number.lm2:16305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16305)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_2c50a2d45866896e"></a>
## `bf_cos`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `a` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `prec` | `limb_t` | Требуемая арифметическая точность операции. † |
| `flags` | `bf_flags_t` | Режим округления и ограничения показателя или представления, кодированные в bf_flags_t. † |

**Тип результата LMX:** `int`.

```c
int bf_cos ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_cos`](../number.lm2#L16678):**

```lm2
number\real\libbf\cos(input_r input_a input_prec input_flags)
```

**Реализация C:** [libbf.c:4940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-4940)

Источник: [libbf.h:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-407) · [Адаптер LMX: number.lm2:16643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16643)

**По теме:** [DevDocs: cos (связанная операция C)](https://devdocs.io/c/numeric/math/cos) · [Википедия: Тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_487d280ed8a51e14"></a>
## `bf_delete`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |

```c
static inline void bf_delete ( bf_t * r )
```

**Нативный результат:** `void`.

**Форма вызова [`bf_delete`](../number.lm2#L17577):**

```lm2
number\real\libbf\delete(input_r)
```

**Реализация в заголовке:** [libbf.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-220) · [Адаптер LMX: number.lm2:17573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17573)

Источник: [libbf.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-220) · [Адаптер LMX: number.lm2:17573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17573)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_b8f10be2d77b158a"></a>
## `bf_div`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `a` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `b` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `prec` | `limb_t` | Требуемая арифметическая точность операции. † |
| `flags` | `bf_flags_t` | Режим округления и ограничения показателя или представления, кодированные в bf_flags_t. † |

**Тип результата LMX:** `int`.

```c
int bf_div ( bf_t * r , const bf_t * a , const bf_t * b , limb_t prec , bf_flags_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_div`](../number.lm2#L16797):**

```lm2
number\real\libbf\div(input_r input_a input_b input_prec input_flags)
```

**Реализация C:** [libbf.c:2237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2237)

Источник: [libbf.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-290) · [Адаптер LMX: number.lm2:16775](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16775)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_1035c68376448cbb"></a>
## `bf_divrem`

деление и остаток.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `r` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `a` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `b` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `prec` | `limb_t` | Требуемая арифметическая точность операции. † |
| `flags` | `bf_flags_t` | Режим округления и ограничения показателя или представления, кодированные в bf_flags_t. † |
| `rnd_mode` | `int` | Режим округления числового результата. † |

**Тип результата LMX:** `int`.

```c
int bf_divrem ( bf_t * q , bf_t * r , const bf_t * a , const bf_t * b , limb_t prec , bf_flags_t flags , int rnd_mode )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_divrem`](../number.lm2#L16588):**

```lm2
number\real\libbf\divrem(input_q input_r input_a input_b input_prec input_flags input_rnd_mode)
```

<details>
<summary>Подробности из документации библиотеки</summary>

rnd_mode — режим округления частного. Поддерживается дополнительный режим округления BF_RND_EUCLIDIAN.

'q' — integer. 'r' округляется с помощью prec и flag (prec может быть BF_PREC_INF).

</details>

**Реализация C:** [libbf.c:1751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-1751)

Источник: [libbf.c:1743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-1743) · [libbf.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-292) · [Адаптер LMX: number.lm2:16570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16570)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_9bf952830b155e9c"></a>
## `bf_exp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `a` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `prec` | `limb_t` | Требуемая арифметическая точность операции. † |
| `flags` | `bf_flags_t` | Режим округления и ограничения показателя или представления, кодированные в bf_flags_t. † |

**Тип результата LMX:** `int`.

```c
int bf_exp ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_exp`](../number.lm2#L16686):**

```lm2
number\real\libbf\exp(input_r input_a input_prec input_flags)
```

**Реализация C:** [libbf.c:4397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-4397)

Источник: [libbf.h:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-403) · [Адаптер LMX: number.lm2:16643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16643)

**По теме:** [DevDocs: exp (связанная операция C)](https://devdocs.io/c/numeric/math/exp) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_a915f313b72729a0"></a>
## `bf_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@bf_context_t` | Контекст арифметики LibBF с выделением памяти и общим состоянием вычислений. † |
| `ptr` | `@` | Ранее выделенная контекстом память для изменения размера либо освобождения. † |

```c
static inline void bf_free ( bf_context_t * s , void * ptr )
```

**Нативный результат:** `void`.

**Форма вызова [`bf_free`](../number.lm2#L16286):**

```lm2
number\real\libbf\free(input_s input_ptr)
```

**Реализация в заголовке:** [libbf.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-211) · [Адаптер LMX: number.lm2:16280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16280)

Источник: [libbf.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-211) · [Адаптер LMX: number.lm2:16280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16280)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_0572138ef2b679cb"></a>
## `bf_ftoa`

верните "Infinity" вместо "Inf" и добавьте "+" для положительных показателей

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `plen` | `@size_t` | Место для длины сформированного числового текста. † |
| `a` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `radix` | `int` | Основание системы счисления для преобразования числа. † |
| `prec` | `limb_t` | Требуемая арифметическая точность операции. † |
| `flags` | `bf_flags_t` | Режим и параметры форматирования: округление, фиксированная/дробная/свободная запись, экспоненциальная форма и префиксы. † |

**Тип результата LMX:** `@char`.

```c
char * bf_ftoa ( size_t * plen , const bf_t * a , int radix , limb_t prec , bf_flags_t flags )
```

**Нативный результат:** `char *`.

**Форма вызова [`bf_ftoa`](../number.lm2#L17425):**

```lm2
number\real\libbf\ftoa(input_plen input_a input_radix input_prec input_flags)
```

**Реализация C:** [libbf.c:3991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-3991)

Источник: [libbf.h:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-368) · [Адаптер LMX: number.lm2:17410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17410) · [libbf.h:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-372) · [Адаптер LMX: number.lm2:17410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17410)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_c6f7119684b5d039"></a>
## `bf_get_exp_bits`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `flags` | `bf_flags_t` | Режим округления и ограничения показателя или представления, кодированные в bf_flags_t. † |

**Тип результата LMX:** `int`.

```c
static inline int bf_get_exp_bits ( bf_flags_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_get_exp_bits`](../number.lm2#L15988):**

```lm2
number\real\libbf\get_exp_bits(input_flags)
```

**Реализация в заголовке:** [libbf.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-152) · [Адаптер LMX: number.lm2:15983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15983)

Источник: [libbf.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-152) · [Адаптер LMX: number.lm2:15983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-15983)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_db382467ffe60684"></a>
## `bf_get_exp_min`

Возвращает e, например a=m*2^e с m нечетным integer. верните 0, если a равно нулю, бесконечно или Nan.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |

**Тип результата LMX:** `slimb_t`.

```c
slimb_t bf_get_exp_min ( const bf_t * a )
```

**Нативный результат:** `slimb_t`.

**Форма вызова [`bf_get_exp_min`](../number.lm2#L17657):**

```lm2
number\real\libbf\get_exp_min(input_a)
```

**Реализация C:** [libbf.c:1639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-1639)

Источник: [libbf.c:1637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-1637) · [libbf.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-303) · [Адаптер LMX: number.lm2:17651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17651)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_191ddf7f12270312"></a>
## `bf_get_fft_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pdpl` | `@int` | Получает выбранное число битов операнда, упаковываемых в один разряд преобразования. † |
| `pnb_mods` | `@int` | Получает выбранное число модулей NTT для точной свёртки. † |
| `len` | `limb_t` | Суммарная длина в машинных разрядах для выбора размера преобразования умножения. † |

**Тип результата LMX:** `int`.

```c
int bf_get_fft_size ( int * pdpl , int * pnb_mods , limb_t len )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_get_fft_size`](../number.lm2#L17373):**

```lm2
number\real\libbf\get_fft_size(input_pdpl input_pnb_mods input_len)
```

<a id="worked-capi_191ddf7f12270312"></a>
**Пример на LMX · `bf_get_fft_size`**

Сравним результат `get_fft_size` с порогом 16, включая саму границу.

```lm2
int: measured := number\real\libbf\get_fft_size(pdpl pnb_mods len)
int: atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация C — варианты исходников:** [libbf.c:8362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-8362) · [libbf.c:8515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-8515)

Источник: [libbf.h:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-385) · [Адаптер LMX: number.lm2:17364](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17364)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_89460ca5a3853585"></a>
## `bf_get_float64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `pres` | `@double` | Место для преобразованного нативного числового значения. † |
| `rnd_mode` | `bf_rnd_t` | Режим округления числового результата. † |

**Тип результата LMX:** `int`.

```c
int bf_get_float64 ( const bf_t * a , double * pres , bf_rnd_t rnd_mode )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_get_float64`](../number.lm2#L17298):**

```lm2
number\real\libbf\get_float64(input_a input_pres input_rnd_mode)
```

**Реализация C:** [libbf.c:2452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2452)

Источник: [libbf.h:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-261) · [Адаптер LMX: number.lm2:17289](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17289)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_b9755024318ed55b"></a>
## `bf_get_int32`

по модулю 2^n вместо насыщения. NaN и возврат бесконечности 0

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pres` | `@int` | Место для преобразованного нативного числового значения. † |
| `a` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `flags` | `int` | Режим преобразования в целое; BF_GET_INT_MOD выбирает модульную редукцию вместо насыщения. † |

**Тип результата LMX:** `int`.

```c
int bf_get_int32 ( int * pres , const bf_t * a , int flags )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_get_int32`](../number.lm2#L17345):**

```lm2
number\real\libbf\get_int32(input_pres input_a input_flags)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Режим округления всегда BF_RNDZ. Верните BF_ST_INVALID_OP, если произошло переполнение, и 0 в противном случае.

</details>

**Реализация C:** [libbf.c:2552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2552)

Источник: [libbf.c:2550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2550) · [libbf.h:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-375) · [Адаптер LMX: number.lm2:17335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17335) · [libbf.h:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-377) · [Адаптер LMX: number.lm2:17335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17335)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_26de958ce1107171"></a>
## `bf_get_int64`

Режим округления всегда BF_RNDZ. Верните BF_ST_OVERFLOW, если произошло переполнение, и 0 в противном случае.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pres` | `@int64_t` | Место для преобразованного нативного числового значения. † |
| `a` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `flags` | `int` | Режим преобразования в целое; BF_GET_INT_MOD выбирает модульную редукцию вместо насыщения. † |

**Тип результата LMX:** `int`.

```c
int bf_get_int64 ( int64_t * pres , const bf_t * a , int flags )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_get_int64`](../number.lm2#L17330):**

```lm2
number\real\libbf\get_int64(input_pres input_a input_flags)
```

**Реализация C:** [libbf.c:2596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2596)

Источник: [libbf.c:2594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2594) · [libbf.h:378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-378) · [Адаптер LMX: number.lm2:17320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17320)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_b8dfab4e78b286c6"></a>
## `bf_get_uint64`

Режим округления всегда BF_RNDZ. Верните BF_ST_INVALID_OP, если произошло переполнение, и 0 в противном случае.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pres` | `@uint64_t` | Место для преобразованного нативного числового значения. † |
| `a` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |

**Тип результата LMX:** `int`.

```c
int bf_get_uint64 ( uint64_t * pres , const bf_t * a )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_get_uint64`](../number.lm2#L17477):**

```lm2
number\real\libbf\get_uint64(input_pres input_a)
```

**Реализация C:** [libbf.c:2657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2657)

Источник: [libbf.c:2655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2655) · [libbf.h:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-379) · [Адаптер LMX: number.lm2:17469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17469)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_7f930b09ea096b4e"></a>
## `bf_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@bf_context_t` | Контекст арифметики LibBF с выделением памяти и общим состоянием вычислений. † |
| `r` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |

```c
void bf_init ( bf_context_t * s , bf_t * r )
```

**Нативный результат:** `void`.

**Форма вызова [`bf_init`](../number.lm2#L16325):**

```lm2
number\real\libbf\init(input_s input_r)
```

**Реализация C:** [libbf.c:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-202)

Источник: [libbf.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-218) · [Адаптер LMX: number.lm2:16319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16319)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_858e9215d96658f9"></a>
## `bf_is_finite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |

**Тип результата LMX:** `int`.

```c
static inline int bf_is_finite ( const bf_t * a )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_is_finite`](../number.lm2#L17637):**

```lm2
number\real\libbf\is_finite(input_a)
```

**Реализация в заголовке:** [libbf.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-234) · [Адаптер LMX: number.lm2:17632](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17632)

Источник: [libbf.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-234) · [Адаптер LMX: number.lm2:17632](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17632)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_b7b6b7def5381422"></a>
## `bf_is_nan`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |

**Тип результата LMX:** `int`.

```c
static inline int bf_is_nan ( const bf_t * a )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_is_nan`](../number.lm2#L17642):**

```lm2
number\real\libbf\is_nan(input_a)
```

<a id="worked-capi_b7b6b7def5381422"></a>
**Пример на LMX · `bf_is_nan`**

Сверим ответ `is_nan` с контрольным значением `expected` того же типа.

```lm2
int: observed := number\real\libbf\is_nan(a)
int: matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация в заголовке:** [libbf.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-239) · [Адаптер LMX: number.lm2:17632](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17632)

Источник: [libbf.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-239) · [Адаптер LMX: number.lm2:17632](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17632)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_68347bd44ec60f0b"></a>
## `bf_is_zero`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |

**Тип результата LMX:** `int`.

```c
static inline int bf_is_zero ( const bf_t * a )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_is_zero`](../number.lm2#L17647):**

```lm2
number\real\libbf\is_zero(input_a)
```

**Реализация в заголовке:** [libbf.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-244) · [Адаптер LMX: number.lm2:17632](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17632)

Источник: [libbf.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-244) · [Адаптер LMX: number.lm2:17632](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17632)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_345ed07460974413"></a>
## `bf_isqrt`

возвратный этаж(кв.(а))

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `limb_t` | Беззнаковое слово, целочисленный квадратный корень которого вычисляется. † |

**Тип результата LMX:** `limb_t`.

```c
limb_t bf_isqrt ( limb_t a )
```

**Нативный результат:** `limb_t`.

**Форма вызова [`bf_isqrt`](../number.lm2#L16104):**

```lm2
number\real\libbf\isqrt(input_a)
```

**Реализация C:** [libbf.c:1950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-1950)

Источник: [libbf.c:1949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-1949) · [libbf.h:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-398) · [Адаптер LMX: number.lm2:16098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16098)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_4d061f477eb79022"></a>
## `bf_log`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `a` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `prec` | `limb_t` | Требуемая арифметическая точность операции. † |
| `flags` | `bf_flags_t` | Режим округления и ограничения показателя или представления, кодированные в bf_flags_t. † |

**Тип результата LMX:** `int`.

```c
int bf_log ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_log`](../number.lm2#L16694):**

```lm2
number\real\libbf\log(input_r input_a input_prec input_flags)
```

**Реализация C:** [libbf.c:4527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-4527)

Источник: [libbf.h:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-404) · [Адаптер LMX: number.lm2:16643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16643)

**По теме:** [DevDocs: log (связанная операция C)](https://devdocs.io/c/numeric/math/log) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_6cba8d131c3a6d77"></a>
## `bf_logic_and`

'a' и 'b' должны быть integer. Верните 0 или BF_ST_MEM_ERROR.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `a` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `b` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |

**Тип результата LMX:** `int`.

```c
int bf_logic_and ( bf_t * r , const bf_t * a , const bf_t * b )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_logic_and`](../number.lm2#L16754):**

```lm2
number\real\libbf\logic_and(input_r input_a input_b)
```

**Реализация C:** [libbf.c:2440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2440)

Источник: [libbf.c:2439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2439) · [libbf.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-306) · [Адаптер LMX: number.lm2:16744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16744)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_bb593c1ff96d9cfd"></a>
## `bf_logic_or`

'a' и 'b' должны быть integer. Верните 0 или BF_ST_MEM_ERROR.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `a` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `b` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |

**Тип результата LMX:** `int`.

```c
int bf_logic_or ( bf_t * r , const bf_t * a , const bf_t * b )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_logic_or`](../number.lm2#L16762):**

```lm2
number\real\libbf\logic_or(input_r input_a input_b)
```

**Реализация C:** [libbf.c:2428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2428)

Источник: [libbf.c:2427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2427) · [libbf.h:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-304) · [Адаптер LMX: number.lm2:16744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16744)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_a4d27fb2ccb12955"></a>
## `bf_logic_xor`

'a' и 'b' должны быть integer. Верните 0 или BF_ST_MEM_ERROR.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `a` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `b` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |

**Тип результата LMX:** `int`.

```c
int bf_logic_xor ( bf_t * r , const bf_t * a , const bf_t * b )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_logic_xor`](../number.lm2#L16770):**

```lm2
number\real\libbf\logic_xor(input_r input_a input_b)
```

**Реализация C:** [libbf.c:2434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2434)

Источник: [libbf.c:2433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2433) · [libbf.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-305) · [Адаптер LMX: number.lm2:16744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16744)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_a9cb5a4804cd5372"></a>
## `bf_malloc`

'size' должно быть != 0

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@bf_context_t` | Контекст арифметики LibBF с выделением памяти и общим состоянием вычислений. † |
| `size` | `size_t` | Требуемый размер выделенной памяти в байтах. † |

**Тип результата LMX:** `@`.

```c
static inline void * bf_malloc ( bf_context_t * s , size_t size )
```

**Нативный результат:** `void *`.

**Форма вызова [`bf_malloc`](../number.lm2#L16410):**

```lm2
number\real\libbf\malloc(input_s input_size)
```

**Реализация в заголовке:** [libbf.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-206) · [Адаптер LMX: number.lm2:16402](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16402)

Источник: [libbf.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-205) · [Адаптер LMX: number.lm2:16402](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16402) · [libbf.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-206) · [Адаптер LMX: number.lm2:16402](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16402)

**По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_5f942455c6375ec8"></a>
## `bf_max`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `slimb_t` | Целый операнд для выбора максимума либо минимума. † |
| `b` | `slimb_t` | Целый операнд для выбора максимума либо минимума. † |

**Тип результата LMX:** `slimb_t`.

```c
static inline slimb_t bf_max ( slimb_t a , slimb_t b )
```

**Нативный результат:** `slimb_t`.

**Форма вызова [`bf_max`](../number.lm2#L17785):**

```lm2
number\real\libbf\max(input_a input_b)
```

**Реализация в заголовке:** [libbf.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-178) · [Адаптер LMX: number.lm2:17778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17778)

Источник: [libbf.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-178) · [Адаптер LMX: number.lm2:17778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17778)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_016aac46c700d1ac"></a>
## `bf_memcpy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `a` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |

```c
static inline void bf_memcpy ( bf_t * r , const bf_t * a )
```

**Нативный результат:** `void`.

**Форма вызова [`bf_memcpy`](../number.lm2#L16611):**

```lm2
number\real\libbf\memcpy(input_r input_a)
```

**Реализация в заголовке:** [libbf.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-249) · [Адаптер LMX: number.lm2:16605](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16605)

Источник: [libbf.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-249) · [Адаптер LMX: number.lm2:16605](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16605)

**По теме:** [DevDocs: memcpy (связанная операция C)](https://devdocs.io/c/string/byte/memcpy) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_ceea2093a7c26836"></a>
## `bf_min`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `slimb_t` | Целый операнд для выбора максимума либо минимума. † |
| `b` | `slimb_t` | Целый операнд для выбора максимума либо минимума. † |

**Тип результата LMX:** `slimb_t`.

```c
static inline slimb_t bf_min ( slimb_t a , slimb_t b )
```

**Нативный результат:** `slimb_t`.

**Форма вызова [`bf_min`](../number.lm2#L17791):**

```lm2
number\real\libbf\min(input_a input_b)
```

**Реализация в заголовке:** [libbf.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-186) · [Адаптер LMX: number.lm2:17778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17778)

Источник: [libbf.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-186) · [Адаптер LMX: number.lm2:17778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17778)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_adc5f17dcd68908d"></a>
## `bf_move`

эквивалент bf_set(r, a); bf_delete(а)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `a` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |

```c
void bf_move ( bf_t * r , bf_t * a )
```

**Нативный результат:** `void`.

**Форма вызова [`bf_move`](../number.lm2#L17598):**

```lm2
number\real\libbf\move(input_r input_a)
```

**Реализация C:** [libbf.c:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-318)

Источник: [libbf.c:317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-317) · [libbf.h:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-260) · [Адаптер LMX: number.lm2:17591](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17591)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_b8b79c72bfa05c6e"></a>
## `bf_mul`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `a` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `b` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `prec` | `limb_t` | Требуемая арифметическая точность операции. † |
| `flags` | `bf_flags_t` | Режим округления и ограничения показателя или представления, кодированные в bf_flags_t. † |

**Тип результата LMX:** `int`.

```c
int bf_mul ( bf_t * r , const bf_t * a , const bf_t * b , limb_t prec , bf_flags_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_mul`](../number.lm2#L16806):**

```lm2
number\real\libbf\mul(input_r input_a input_b input_prec input_flags)
```

**Реализация C:** [libbf.c:1541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-1541)

Источник: [libbf.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-285) · [Адаптер LMX: number.lm2:16775](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16775)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_30083e3c852a611f"></a>
## `bf_mul_2exp`

умножьте 'r' на 2^e

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `e` | `slimb_t` | Знаковый двоичный показатель для масштабирования значения на 2^e. † |
| `prec` | `limb_t` | Требуемая арифметическая точность операции. † |
| `flags` | `bf_flags_t` | Режим округления и ограничения показателя или представления, кодированные в bf_flags_t. † |

**Тип результата LMX:** `int`.

```c
int bf_mul_2exp ( bf_t * r , slimb_t e , limb_t prec , bf_flags_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_mul_2exp`](../number.lm2#L16946):**

```lm2
number\real\libbf\mul_2exp(input_r input_e input_prec input_flags)
```

**Реализация C:** [libbf.c:1625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-1625)

Источник: [libbf.c:1624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-1624) · [libbf.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-289) · [Адаптер LMX: number.lm2:16934](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16934)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_20ae7197e6d55e04"></a>
## `bf_mul_log2_radix`

вычислить пол(a*b) или потолок(a*b) с b = log2(основание) или b=1/log2(основание). Для is_inv = 0, строгая точность не гарантируется, если основание системы счисления не является степенью двойки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a1` | `slimb_t` | Знаковый целочисленный множитель log2(radix), либо обратной величины при установленном is_inv. † |
| `radix` | `uint` | Основание системы счисления для преобразования числа. † |
| `is_inv` | `int` | Выбирает умножение на 1/log2(radix) вместо log2(radix). † |
| `is_ceil1` | `int` | Выбирает округление масштабированного целого вверх; ноль означает округление вниз. † |

**Тип результата LMX:** `slimb_t`.

```c
slimb_t bf_mul_log2_radix ( slimb_t a1 , unsigned int radix , int is_inv , int is_ceil1 )
```

**Нативный результат:** `slimb_t`.

**Форма вызова [`bf_mul_log2_radix`](../number.lm2#L17530):**

```lm2
number\real\libbf\mul_log2_radix(input_a1 input_radix input_is_inv input_is_ceil1)
```

**Реализация C:** [libbf.c:3334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-3334)

Источник: [libbf.c:3331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-3331) · [libbf.h:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-388) · [Адаптер LMX: number.lm2:17517](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17517)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_f8d9dbe3a5deb830"></a>
## `bf_mul_pow_radix`

вычислить и округлить T * radix^expn.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `T` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `radix` | `limb_t` | Основание системы счисления для преобразования числа. † |
| `expn` | `slimb_t` | Знаковый показатель степени множителя в заданном основании. † |
| `prec` | `limb_t` | Требуемая арифметическая точность операции. † |
| `flags` | `bf_flags_t` | Режим округления и ограничения показателя или представления, кодированные в bf_flags_t. † |

**Тип результата LMX:** `int`.

```c
int bf_mul_pow_radix ( bf_t * r , const bf_t * T , limb_t radix , slimb_t expn , limb_t prec , bf_flags_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_mul_pow_radix`](../number.lm2#L16739):**

```lm2
number\real\libbf\mul_pow_radix(input_r input_T input_radix input_expn input_prec input_flags)
```

**Реализация C:** [libbf.c:2775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2775)

Источник: [libbf.c:2774](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2774) · [libbf.h:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-325) · [Адаптер LMX: number.lm2:16723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16723)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Возведение в степень](https://ru.wikipedia.org/wiki/%D0%92%D0%BE%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5_%D0%B2_%D1%81%D1%82%D0%B5%D0%BF%D0%B5%D0%BD%D1%8C) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_1c0a505e70244aa1"></a>
## `bf_mul_si`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `a` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `b1` | `int64_t` | Нативное целое слагаемое либо множитель операнда произвольной точности. † |
| `prec` | `limb_t` | Требуемая арифметическая точность операции. † |
| `flags` | `bf_flags_t` | Режим округления и ограничения показателя или представления, кодированные в bf_flags_t. † |

**Тип результата LMX:** `int`.

```c
int bf_mul_si ( bf_t * r , const bf_t * a , int64_t b1 , limb_t prec , bf_flags_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_mul_si`](../number.lm2#L16638):**

```lm2
number\real\libbf\mul_si(input_r input_a input_b1 input_prec input_flags)
```

**Реализация C:** [libbf.c:2255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2255)

Источник: [libbf.h:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-287) · [Адаптер LMX: number.lm2:16616](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16616)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_692e7d836ebc10c9"></a>
## `bf_mul_ui`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `a` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `b1` | `uint64_t` | Нативное целое слагаемое либо множитель операнда произвольной точности. † |
| `prec` | `limb_t` | Требуемая арифметическая точность операции. † |
| `flags` | `bf_flags_t` | Режим округления и ограничения показателя или представления, кодированные в bf_flags_t. † |

**Тип результата LMX:** `int`.

```c
int bf_mul_ui ( bf_t * r , const bf_t * a , uint64_t b1 , limb_t prec , bf_flags_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_mul_ui`](../number.lm2#L16888):**

```lm2
number\real\libbf\mul_ui(input_r input_a input_b1 input_prec input_flags)
```

**Реализация C:** [libbf.c:2243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2243)

Источник: [libbf.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-286) · [Адаптер LMX: number.lm2:16875](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16875)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_3757aac35f030522"></a>
## `bf_neg`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |

```c
static inline void bf_neg ( bf_t * r )
```

**Нативный результат:** `void`.

**Форма вызова [`bf_neg`](../number.lm2#L17582):**

```lm2
number\real\libbf\neg(input_r)
```

**Реализация в заголовке:** [libbf.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-229) · [Адаптер LMX: number.lm2:17573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17573)

Источник: [libbf.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-229) · [Адаптер LMX: number.lm2:17573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17573)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_af2ec6c129d47d06"></a>
## `bf_normalize_and_round`

'r' должно быть конечным числом.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `prec1` | `limb_t` | Требуемая точность мантиссы для нормализации и округления. † |
| `flags` | `bf_flags_t` | Режим округления и ограничения показателя или представления, кодированные в bf_flags_t. † |

**Тип результата LMX:** `int`.

```c
int bf_normalize_and_round ( bf_t * r , limb_t prec1 , bf_flags_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_normalize_and_round`](../number.lm2#L16535):**

```lm2
number\real\libbf\normalize_and_round(input_r input_prec1 input_flags)
```

**Реализация C:** [libbf.c:610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-610)

Источник: [libbf.c:609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-609) · [libbf.h:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-386) · [Адаптер LMX: number.lm2:16525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16525)

**По теме:** [DevDocs: round (связанная операция C)](https://devdocs.io/c/numeric/math/round) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_0182f6ab12e9f336"></a>
## `bf_pow`

prec = BF_PREC_INF принимается для целых чисел x и y и y >= 0

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `x` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `y` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `prec` | `limb_t` | Требуемая арифметическая точность операции. † |
| `flags` | `bf_flags_t` | Режим округления и ограничения показателя или представления, кодированные в bf_flags_t. † |

**Тип результата LMX:** `int`.

```c
int bf_pow ( bf_t * r , const bf_t * x , const bf_t * y , limb_t prec , bf_flags_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_pow`](../number.lm2#L16833):**

```lm2
number\real\libbf\pow(input_r input_x input_y input_prec input_flags)
```

**Реализация C:** [libbf.c:4653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-4653)

Источник: [libbf.c:4652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-4652) · [libbf.h:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-406) · [Адаптер LMX: number.lm2:16819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16819)

**По теме:** [DevDocs: pow (связанная операция C)](https://devdocs.io/c/numeric/math/pow) · [Википедия: Возведение в степень](https://ru.wikipedia.org/wiki/%D0%92%D0%BE%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5_%D0%B2_%D1%81%D1%82%D0%B5%D0%BF%D0%B5%D0%BD%D1%8C) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_e0f2b0069ed0f28b"></a>
## `bf_print_str`

для отладки

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `a` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |

```c
void bf_print_str ( const char * str , const bf_t * a )
```

**Нативный результат:** `void`.

**Форма вызова [`bf_print_str`](../number.lm2#L16130):**

```lm2
number\real\libbf\print_str(input_str input_a)
```

**Реализация C:** [libbf.c:730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-730)

Источник: [libbf.c:729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-729) · [libbf.h:383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-383) · [Адаптер LMX: number.lm2:16123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16123)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_de97c4bb9a40f8dc"></a>
## `bf_realloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@bf_context_t` | Контекст арифметики LibBF с выделением памяти и общим состоянием вычислений. † |
| `ptr` | `@` | Ранее выделенная контекстом память для изменения размера либо освобождения. † |
| `size` | `size_t` | Требуемый размер выделенной памяти в байтах. † |

**Тип результата LMX:** `@`.

```c
static inline void * bf_realloc ( bf_context_t * s , void * ptr , size_t size )
```

**Нативный результат:** `void *`.

**Форма вызова [`bf_realloc`](../number.lm2#L16300):**

```lm2
number\real\libbf\realloc(input_s input_ptr input_size)
```

**Реализация в заголовке:** [libbf.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-200) · [Адаптер LMX: number.lm2:16291](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16291)

Источник: [libbf.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-200) · [Адаптер LMX: number.lm2:16291](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16291)

**По теме:** [DevDocs: realloc (связанная операция C)](https://devdocs.io/c/memory/realloc) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_2f8afe2a7c6198aa"></a>
## `bf_rem`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `a` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `b` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `prec` | `limb_t` | Требуемая арифметическая точность операции. † |
| `flags` | `bf_flags_t` | Режим округления и ограничения показателя или представления, кодированные в bf_flags_t. † |
| `rnd_mode` | `int` | Режим округления числового результата. † |

**Тип результата LMX:** `int`.

```c
int bf_rem ( bf_t * r , const bf_t * a , const bf_t * b , limb_t prec , bf_flags_t flags , int rnd_mode )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_rem`](../number.lm2#L16870):**

```lm2
number\real\libbf\rem(input_r input_a input_b input_prec input_flags input_rnd_mode)
```

**Реализация C:** [libbf.c:1845](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-1845)

Источник: [libbf.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-294) · [Адаптер LMX: number.lm2:16855](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16855)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_8a660ec350654cc7"></a>
## `bf_remquo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pq` | `@slimb_t` | Место для целочисленной информации о частном, возвращаемой вместе с остатком. † |
| `r` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `a` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `b` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `prec` | `limb_t` | Требуемая арифметическая точность операции. † |
| `flags` | `bf_flags_t` | Режим округления и ограничения показателя или представления, кодированные в bf_flags_t. † |
| `rnd_mode` | `int` | Режим округления числового результата. † |

**Тип результата LMX:** `int`.

```c
int bf_remquo ( slimb_t * pq , bf_t * r , const bf_t * a , const bf_t * b , limb_t prec , bf_flags_t flags , int rnd_mode )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_remquo`](../number.lm2#L17464):**

```lm2
number\real\libbf\remquo(input_pq input_r input_a input_b input_prec input_flags input_rnd_mode)
```

**Реализация C:** [libbf.c:1866](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-1866)

Источник: [libbf.h:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-296) · [Адаптер LMX: number.lm2:17447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17447)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_0817dbcfc406c738"></a>
## `bf_resize`

верните 0, если OK, -1 если ошибка распределения

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `len` | `limb_t` | Требуемая длина хранения мантиссы во внутренних словах limb_t. † |

**Тип результата LMX:** `int`.

```c
int bf_resize ( bf_t * r , limb_t len )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_resize`](../number.lm2#L16499):**

```lm2
number\real\libbf\resize(input_r input_len)
```

<a id="worked-capi_0817dbcfc406c738"></a>
**Пример на LMX · `bf_resize`**

Сверим ответ `resize` с контрольным значением `expected` того же типа.

```lm2
int: observed := number\real\libbf\resize(r len)
int: matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [libbf.c:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-212)

Источник: [libbf.c:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-211) · [libbf.h:384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-384) · [Адаптер LMX: number.lm2:16491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16491)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_75fbac45f1fa7937"></a>
## `bf_rint`

округление до integer с бесконечной точностью

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `rnd_mode` | `int` | Режим округления числового результата. † |

**Тип результата LMX:** `int`.

```c
int bf_rint ( bf_t * r , int rnd_mode )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_rint`](../number.lm2#L16473):**

```lm2
number\real\libbf\rint(input_r input_rnd_mode)
```

<details>
<summary>Подробности из документации библиотеки</summary>

преобразовать в integer (бесконечная точность)

</details>

**Реализация C:** [libbf.c:2318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2318)

Источник: [libbf.c:2317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2317) · [libbf.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-298) · [Адаптер LMX: number.lm2:16465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16465) · [libbf.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-299) · [Адаптер LMX: number.lm2:16465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16465)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_91408160fff3fef6"></a>
## `bf_round`

Невозможно выполнить ошибку с BF_ST_MEM_ERROR.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `prec` | `limb_t` | Требуемая арифметическая точность операции. † |
| `flags` | `bf_flags_t` | Режим округления и ограничения показателя или представления, кодированные в bf_flags_t. † |

**Тип результата LMX:** `int`.

```c
int bf_round ( bf_t * r , limb_t prec , bf_flags_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_round`](../number.lm2#L16549):**

```lm2
number\real\libbf\round(input_r input_prec input_flags)
```

**Реализация C:** [libbf.c:685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-685)

Источник: [libbf.c:684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-684) · [libbf.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-300) · [Адаптер LMX: number.lm2:16539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16539)

**По теме:** [DevDocs: round (связанная операция C)](https://devdocs.io/c/numeric/math/round) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_543d821aaf9341eb"></a>
## `bf_set`

вернуть 0 или BF_ST_MEM_ERROR

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `a` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |

**Тип результата LMX:** `int`.

```c
int bf_set ( bf_t * r , const bf_t * a )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_set`](../number.lm2#L16601):**

```lm2
number\real\libbf\set(input_r input_a)
```

**Реализация C:** [libbf.c:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-303)

Источник: [libbf.c:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-302) · [libbf.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-259) · [Адаптер LMX: number.lm2:16593](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16593)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_0ea20f78ba9de14b"></a>
## `bf_set_exp_bits`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `int` | Число битов показателя для кодирования в bf_flags_t. † |

**Тип результата LMX:** `bf_flags_t`.

```c
static inline bf_flags_t bf_set_exp_bits ( int n )
```

**Нативный результат:** `bf_flags_t`.

**Форма вызова [`bf_set_exp_bits`](../number.lm2#L16070):**

```lm2
number\real\libbf\set_exp_bits(input_n)
```

**Реализация в заголовке:** [libbf.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-162) · [Адаптер LMX: number.lm2:16065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16065)

Источник: [libbf.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-162) · [Адаптер LMX: number.lm2:16065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16065)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_0542aec3f2a72265"></a>
## `bf_set_float64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `d` | `double` | Нативное целое или binary64 для записи в объект произвольной точности. † |

**Тип результата LMX:** `int`.

```c
int bf_set_float64 ( bf_t * a , double d )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_set_float64`](../number.lm2#L16444):**

```lm2
number\real\libbf\set_float64(input_a input_d)
```

**Реализация C:** [libbf.c:2501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2501)

Источник: [libbf.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-262) · [Адаптер LMX: number.lm2:16437](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16437)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_81af920de0f98e69"></a>
## `bf_set_inf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `is_neg` | `int` | Ненулевое значение задаёт отрицательный знак бесконечности или нуля. † |

```c
void bf_set_inf ( bf_t * r , int is_neg )
```

**Нативный результат:** `void`.

**Форма вызова [`bf_set_inf`](../number.lm2#L16455):**

```lm2
number\real\libbf\set_inf(input_r input_is_neg)
```

**Реализация C:** [libbf.c:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-295)

Источник: [libbf.h:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-258) · [Адаптер LMX: number.lm2:16449](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16449)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_5dc00a71ef0d0230"></a>
## `bf_set_nan`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |

```c
void bf_set_nan ( bf_t * r )
```

**Нативный результат:** `void`.

**Форма вызова [`bf_set_nan`](../number.lm2#L17587):**

```lm2
number\real\libbf\set_nan(input_r)
```

**Реализация C:** [libbf.c:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-281)

Источник: [libbf.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-256) · [Адаптер LMX: number.lm2:17573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17573)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_ebccf2b4e5b03801"></a>
## `bf_set_si`

вернуть 0 или BF_ST_MEM_ERROR

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `a` | `int64_t` | Нативное целое или binary64 для записи в объект произвольной точности. † |

**Тип результата LMX:** `int`.

```c
int bf_set_si ( bf_t * r , int64_t a )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_set_si`](../number.lm2#L16486):**

```lm2
number\real\libbf\set_si(input_r input_a)
```

**Реализация C:** [libbf.c:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-268)

Источник: [libbf.c:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-267) · [libbf.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-255) · [Адаптер LMX: number.lm2:16478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16478)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_e05ec20c7410f2ac"></a>
## `bf_set_ui`

вернуть 0 или BF_ST_MEM_ERROR

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `a` | `uint64_t` | Нативное целое или binary64 для записи в объект произвольной точности. † |

**Тип результата LMX:** `int`.

```c
int bf_set_ui ( bf_t * r , uint64_t a )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_set_ui`](../number.lm2#L16959):**

```lm2
number\real\libbf\set_ui(input_r input_a)
```

**Реализация C:** [libbf.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-227)

Источник: [libbf.c:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-226) · [libbf.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-254) · [Адаптер LMX: number.lm2:16951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16951)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_efc90be011d59ffa"></a>
## `bf_set_zero`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `is_neg` | `int` | Ненулевое значение задаёт отрицательный знак бесконечности или нуля. † |

```c
void bf_set_zero ( bf_t * r , int is_neg )
```

**Нативный результат:** `void`.

**Форма вызова [`bf_set_zero`](../number.lm2#L16461):**

```lm2
number\real\libbf\set_zero(input_r input_is_neg)
```

**Реализация C:** [libbf.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-288)

Источник: [libbf.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-257) · [Адаптер LMX: number.lm2:16449](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16449)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_9bb0678881715dc8"></a>
## `bf_sin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `a` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `prec` | `limb_t` | Требуемая арифметическая точность операции. † |
| `flags` | `bf_flags_t` | Режим округления и ограничения показателя или представления, кодированные в bf_flags_t. † |

**Тип результата LMX:** `int`.

```c
int bf_sin ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_sin`](../number.lm2#L16702):**

```lm2
number\real\libbf\sin(input_r input_a input_prec input_flags)
```

**Реализация C:** [libbf.c:4974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-4974)

Источник: [libbf.h:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-408) · [Адаптер LMX: number.lm2:16643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16643)

**По теме:** [DevDocs: sin (связанная операция C)](https://devdocs.io/c/numeric/math/sin) · [Википедия: Тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_44c211ab62339d27"></a>
## `bf_sqrt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `a` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `prec` | `limb_t` | Требуемая арифметическая точность операции. † |
| `flags` | `bf_flags_t` | Режим округления и ограничения показателя или представления, кодированные в bf_flags_t. † |

**Тип результата LMX:** `int`.

```c
int bf_sqrt ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_sqrt`](../number.lm2#L16710):**

```lm2
number\real\libbf\sqrt(input_r input_a input_prec input_flags)
```

**Реализация C:** [libbf.c:2145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2145)

Источник: [libbf.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-302) · [Адаптер LMX: number.lm2:16643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16643)

**По теме:** [DevDocs: sqrt (связанная операция C)](https://devdocs.io/c/numeric/math/sqrt) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_959def0550091688"></a>
## `bf_sqrtrem`

Целый квадратный корень с остатком. 'a' должно быть integer. r = Floor(sqrt(a)) и rem = a - r^2. BF_ST_INEXACT  устанавливается, если результат неточный. 'rem' может быть NULL, если остаток не нужен.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `rem1` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `a` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |

**Тип результата LMX:** `int`.

```c
int bf_sqrtrem ( bf_t * r , bf_t * rem1 , const bf_t * a )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_sqrtrem`](../number.lm2#L16565):**

```lm2
number\real\libbf\sqrtrem(input_r input_rem1 input_a)
```

**Реализация C:** [libbf.c:2092](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2092)

Источник: [libbf.c:2089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2089) · [libbf.h:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-301) · [Адаптер LMX: number.lm2:16554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16554)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_a57b85c5788a183e"></a>
## `bf_sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `a` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `b` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `prec` | `limb_t` | Требуемая арифметическая точность операции. † |
| `flags` | `bf_flags_t` | Режим округления и ограничения показателя или представления, кодированные в bf_flags_t. † |

**Тип результата LMX:** `int`.

```c
int bf_sub ( bf_t * r , const bf_t * a , const bf_t * b , limb_t prec , bf_flags_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_sub`](../number.lm2#L16815):**

```lm2
number\real\libbf\sub(input_r input_a input_b input_prec input_flags)
```

**Реализация C:** [libbf.c:2231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2231)

Источник: [libbf.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-283) · [Адаптер LMX: number.lm2:16775](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16775)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_09b1affb58faf55d"></a>
## `bf_tan`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `a` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `prec` | `limb_t` | Требуемая арифметическая точность операции. † |
| `flags` | `bf_flags_t` | Режим округления и ограничения показателя или представления, кодированные в bf_flags_t. † |

**Тип результата LMX:** `int`.

```c
int bf_tan ( bf_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`bf_tan`](../number.lm2#L16718):**

```lm2
number\real\libbf\tan(input_r input_a input_prec input_flags)
```

**Реализация C:** [libbf.c:5018](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-5018)

Источник: [libbf.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-409) · [Адаптер LMX: number.lm2:16643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16643)

**По теме:** [DevDocs: tan (связанная операция C)](https://devdocs.io/c/numeric/math/tan) · [Википедия: Тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_b935cc3e8bb22c57"></a>
## `bfdec_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |
| `a` | `const: @bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |
| `b` | `const: @bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |
| `prec` | `limb_t` | Требуемая арифметическая точность операции. † |
| `flags` | `bf_flags_t` | Режим округления и ограничения показателя или представления, кодированные в bf_flags_t. † |

**Тип результата LMX:** `int`.

```c
int bfdec_add ( bfdec_t * r , const bfdec_t * a , const bfdec_t * b , limb_t prec , bf_flags_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`bfdec_add`](../number.lm2#L17198):**

```lm2
number\real\libbf\bfdec_add(input_r input_a input_b input_prec input_flags)
```

**Реализация C:** [libbf.c:6709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-6709)

Источник: [libbf.h:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-500) · [Адаптер LMX: number.lm2:17185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17185)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_4f2f6e001edf7d6d"></a>
## `bfdec_add_si`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |
| `a` | `const: @bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |
| `b1` | `int64_t` | Нативное целое слагаемое либо множитель операнда произвольной точности. † |
| `prec` | `limb_t` | Требуемая арифметическая точность операции. † |
| `flags` | `bf_flags_t` | Режим округления и ограничения показателя или представления, кодированные в bf_flags_t. † |

**Тип результата LMX:** `int`.

```c
int bfdec_add_si ( bfdec_t * r , const bfdec_t * a , int64_t b1 , limb_t prec , bf_flags_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`bfdec_add_si`](../number.lm2#L17140):**

```lm2
number\real\libbf\bfdec_add_si(input_r input_a input_b1 input_prec input_flags)
```

**Реализация C:** [libbf.c:6795](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-6795)

Источник: [libbf.h:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-504) · [Адаптер LMX: number.lm2:17127](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17127)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_0a9fc8a04ca610a5"></a>
## `bfdec_atof`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `pnext` | `const: @@char` | Место для указателя на первый символ после разобранной части числа. † |
| `prec` | `limb_t` | Требуемая арифметическая точность операции. † |
| `flags` | `bf_flags_t` | Параметры разбора вместе с округлением и границами показателя; BF_ATOF управляют префиксами и специальными значениями. † |

**Тип результата LMX:** `int`.

```c
int bfdec_atof ( bfdec_t * r , const char * str , const char * * pnext , limb_t prec , bf_flags_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`bfdec_atof`](../number.lm2#L16978):**

```lm2
number\real\libbf\bfdec_atof(input_r input_str input_pnext input_prec input_flags)
```

**Реализация C:** [libbf.c:7208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-7208)

Источник: [libbf.h:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-523) · [Адаптер LMX: number.lm2:16964](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16964)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_68748a2e4fed1df8"></a>
## `bfdec_cmp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |
| `b` | `const: @bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |

**Тип результата LMX:** `int`.

```c
static inline int bfdec_cmp ( const bfdec_t * a , const bfdec_t * b )
```

**Нативный результат:** `int`.

**Форма вызова [`bfdec_cmp`](../number.lm2#L17733):**

```lm2
number\real\libbf\bfdec_cmp(input_a input_b)
```

**Реализация в заголовке:** [libbf.h:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-483) · [Адаптер LMX: number.lm2:17726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17726)

Источник: [libbf.h:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-483) · [Адаптер LMX: number.lm2:17726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17726)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_daef5b9c45617055"></a>
## `bfdec_cmp_eq`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |
| `b` | `const: @bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |

**Тип результата LMX:** `int`.

```c
static inline int bfdec_cmp_eq ( const bfdec_t * a , const bfdec_t * b )
```

**Нативный результат:** `int`.

**Форма вызова [`bfdec_cmp_eq`](../number.lm2#L17739):**

```lm2
number\real\libbf\bfdec_cmp_eq(input_a input_b)
```

**Реализация в заголовке:** [libbf.h:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-487) · [Адаптер LMX: number.lm2:17726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17726)

Источник: [libbf.h:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-487) · [Адаптер LMX: number.lm2:17726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17726)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_c96fa220e2ed13c5"></a>
## `bfdec_cmp_full`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |
| `b` | `const: @bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |

**Тип результата LMX:** `int`.

```c
static inline int bfdec_cmp_full ( const bfdec_t * a , const bfdec_t * b )
```

**Нативный результат:** `int`.

**Форма вызова [`bfdec_cmp_full`](../number.lm2#L17745):**

```lm2
number\real\libbf\bfdec_cmp_full(input_a input_b)
```

**Реализация в заголовке:** [libbf.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-479) · [Адаптер LMX: number.lm2:17726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17726)

Источник: [libbf.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-479) · [Адаптер LMX: number.lm2:17726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17726)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_9ff606d07da55da3"></a>
## `bfdec_cmp_le`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |
| `b` | `const: @bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |

**Тип результата LMX:** `int`.

```c
static inline int bfdec_cmp_le ( const bfdec_t * a , const bfdec_t * b )
```

**Нативный результат:** `int`.

**Форма вызова [`bfdec_cmp_le`](../number.lm2#L17751):**

```lm2
number\real\libbf\bfdec_cmp_le(input_a input_b)
```

**Реализация в заголовке:** [libbf.h:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-491) · [Адаптер LMX: number.lm2:17726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17726)

Источник: [libbf.h:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-491) · [Адаптер LMX: number.lm2:17726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17726)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_7c021c27ea610efb"></a>
## `bfdec_cmp_lt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |
| `b` | `const: @bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |

**Тип результата LMX:** `int`.

```c
static inline int bfdec_cmp_lt ( const bfdec_t * a , const bfdec_t * b )
```

**Нативный результат:** `int`.

**Форма вызова [`bfdec_cmp_lt`](../number.lm2#L17757):**

```lm2
number\real\libbf\bfdec_cmp_lt(input_a input_b)
```

**Реализация в заголовке:** [libbf.h:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-495) · [Адаптер LMX: number.lm2:17726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17726)

Источник: [libbf.h:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-495) · [Адаптер LMX: number.lm2:17726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17726)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_0eee2c75869d4b56"></a>
## `bfdec_cmpu`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |
| `b` | `const: @bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |

**Тип результата LMX:** `int`.

```c
static inline int bfdec_cmpu ( const bfdec_t * a , const bfdec_t * b )
```

**Нативный результат:** `int`.

**Форма вызова [`bfdec_cmpu`](../number.lm2#L17763):**

```lm2
number\real\libbf\bfdec_cmpu(input_a input_b)
```

**Реализация в заголовке:** [libbf.h:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-475) · [Адаптер LMX: number.lm2:17726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17726)

Источник: [libbf.h:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-475) · [Адаптер LMX: number.lm2:17726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17726)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_cf1e4849947b38bf"></a>
## `bfdec_delete`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |

```c
static inline void bfdec_delete ( bfdec_t * r )
```

**Нативный результат:** `void`.

**Форма вызова [`bfdec_delete`](../number.lm2#L17607):**

```lm2
number\real\libbf\bfdec_delete(input_r)
```

**Реализация в заголовке:** [libbf.h:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-422) · [Адаптер LMX: number.lm2:17603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17603)

Источник: [libbf.h:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-422) · [Адаптер LMX: number.lm2:17603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17603)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_6dd19e96cf628012"></a>
## `bfdec_div`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |
| `a` | `const: @bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |
| `b` | `const: @bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |
| `prec` | `limb_t` | Требуемая арифметическая точность операции. † |
| `flags` | `bf_flags_t` | Режим округления и ограничения показателя или представления, кодированные в bf_flags_t. † |

**Тип результата LMX:** `int`.

```c
int bfdec_div ( bfdec_t * r , const bfdec_t * a , const bfdec_t * b , limb_t prec , bf_flags_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`bfdec_div`](../number.lm2#L17207):**

```lm2
number\real\libbf\bfdec_div(input_r input_a input_b input_prec input_flags)
```

**Реализация C:** [libbf.c:6901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-6901)

Источник: [libbf.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-510) · [Адаптер LMX: number.lm2:17185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17185)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_edd2de0aa5e8c2c8"></a>
## `bfdec_divrem`

деление и остаток.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `q` | `@bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |
| `r` | `@bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |
| `a` | `const: @bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |
| `b` | `const: @bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |
| `prec` | `limb_t` | Требуемая арифметическая точность операции. † |
| `flags` | `bf_flags_t` | Режим округления и ограничения показателя или представления, кодированные в bf_flags_t. † |
| `rnd_mode` | `int` | Режим округления числового результата. † |

**Тип результата LMX:** `int`.

```c
int bfdec_divrem ( bfdec_t * q , bfdec_t * r , const bfdec_t * a , const bfdec_t * b , limb_t prec , bf_flags_t flags , int rnd_mode )
```

**Нативный результат:** `int`.

**Форма вызова [`bfdec_divrem`](../number.lm2#L17083):**

```lm2
number\real\libbf\bfdec_divrem(input_q input_r input_a input_b input_prec input_flags input_rnd_mode)
```

<details>
<summary>Подробности из документации библиотеки</summary>

rnd_mode — режим округления частного. Поддерживается дополнительный режим округления BF_RND_EUCLIDIAN.

'q' — integer. 'r' округляется с помощью prec и flag (prec может быть BF_PREC_INF).

</details>

**Реализация C:** [libbf.c:6931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-6931)

Источник: [libbf.c:6923](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-6923) · [libbf.h:512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-512) · [Адаптер LMX: number.lm2:17065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17065)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_8cde6e90baae9fd4"></a>
## `bfdec_from_f`

преобразовать двоичное число float в десятичное float.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |
| `a` | `const: @bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `prec` | `limb_t` | Требуемая арифметическая точность операции. † |
| `flags` | `bf_flags_t` | Режим округления и ограничения показателя или представления, кодированные в bf_flags_t. † |

**Тип результата LMX:** `int`.

```c
int bfdec_from_f ( bfdec_t * r , const bf_t * a , limb_t prec , bf_flags_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`bfdec_from_f`](../number.lm2#L17100):**

```lm2
number\real\libbf\bfdec_from_f(input_r input_a input_prec input_flags)
```

**Реализация C:** [libbf.c:7243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-7243)

Источник: [libbf.c:7242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-7242) · [libbf.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-526) · [Адаптер LMX: number.lm2:17088](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17088)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_5e8f3d6fcfbc7438"></a>
## `bfdec_ftoa`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `plen` | `@size_t` | Место для длины сформированного числового текста. † |
| `a` | `const: @bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |
| `prec` | `limb_t` | Требуемая арифметическая точность операции. † |
| `flags` | `bf_flags_t` | Режим и параметры форматирования: округление, фиксированная/дробная/свободная запись, экспоненциальная форма и префиксы. † |

**Тип результата LMX:** `@char`.

```c
char * bfdec_ftoa ( size_t * plen , const bfdec_t * a , limb_t prec , bf_flags_t flags )
```

**Нативный результат:** `char *`.

**Форма вызова [`bfdec_ftoa`](../number.lm2#L17442):**

```lm2
number\real\libbf\bfdec_ftoa(input_plen input_a input_prec input_flags)
```

**Реализация C:** [libbf.c:7203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-7203)

Источник: [libbf.h:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-522) · [Адаптер LMX: number.lm2:17430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17430)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_bbefd6dc01cb1250"></a>
## `bfdec_get_int32`

Режим округления всегда BF_RNDZ. Верните BF_ST_OVERFLOW, если произошло переполнение, и 0 в противном случае. Ошибка memory невозможна.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pres` | `@int` | Место для преобразованного нативного числового значения. † |
| `a` | `const: @bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |

**Тип результата LMX:** `int`.

```c
int bfdec_get_int32 ( int * pres , const bfdec_t * a )
```

**Нативный результат:** `int`.

**Форма вызова [`bfdec_get_int32`](../number.lm2#L17359):**

```lm2
number\real\libbf\bfdec_get_int32(input_pres input_a)
```

<a id="worked-capi_bbefd6dc01cb1250"></a>
**Пример на LMX · `bfdec_get_int32`**

Сверим ответ `bfdec_get_int32` с контрольным значением `expected` того же типа.

```lm2
int: observed := number\real\libbf\bfdec_get_int32(pres a)
int: matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [libbf.c:7138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-7138)

Источник: [libbf.c:7136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-7136) · [libbf.h:519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-519) · [Адаптер LMX: number.lm2:17350](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17350)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_260405adae2be8c3"></a>
## `bfdec_init`

десятичная с плавающей запятой

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@bf_context_t` | Контекст арифметики LibBF с выделением памяти и общим состоянием вычислений. † |
| `r` | `@bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |

```c
static inline void bfdec_init ( bf_context_t * s , bfdec_t * r )
```

**Нативный результат:** `void`.

**Форма вызова [`bfdec_init`](../number.lm2#L16337):**

```lm2
number\real\libbf\bfdec_init(input_s input_r)
```

**Реализация в заголовке:** [libbf.h:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-418) · [Адаптер LMX: number.lm2:16330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16330)

Источник: [libbf.h:416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-416) · [Адаптер LMX: number.lm2:16330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16330) · [libbf.h:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-418) · [Адаптер LMX: number.lm2:16330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16330)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_1c24b4caa6fbd56d"></a>
## `bfdec_is_finite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |

**Тип результата LMX:** `int`.

```c
static inline int bfdec_is_finite ( const bfdec_t * a )
```

**Нативный результат:** `int`.

**Форма вызова [`bfdec_is_finite`](../number.lm2#L17712):**

```lm2
number\real\libbf\bfdec_is_finite(input_a)
```

**Реализация в заголовке:** [libbf.h:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-432) · [Адаптер LMX: number.lm2:17707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17707)

Источник: [libbf.h:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-432) · [Адаптер LMX: number.lm2:17707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17707)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_99e98c85bda73cb1"></a>
## `bfdec_is_nan`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |

**Тип результата LMX:** `int`.

```c
static inline int bfdec_is_nan ( const bfdec_t * a )
```

**Нативный результат:** `int`.

**Форма вызова [`bfdec_is_nan`](../number.lm2#L17717):**

```lm2
number\real\libbf\bfdec_is_nan(input_a)
```

**Реализация в заголовке:** [libbf.h:437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-437) · [Адаптер LMX: number.lm2:17707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17707)

Источник: [libbf.h:437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-437) · [Адаптер LMX: number.lm2:17707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17707)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_63cae543134b0467"></a>
## `bfdec_is_zero`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |

**Тип результата LMX:** `int`.

```c
static inline int bfdec_is_zero ( const bfdec_t * a )
```

**Нативный результат:** `int`.

**Форма вызова [`bfdec_is_zero`](../number.lm2#L17722):**

```lm2
number\real\libbf\bfdec_is_zero(input_a)
```

**Реализация в заголовке:** [libbf.h:442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-442) · [Адаптер LMX: number.lm2:17707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17707)

Источник: [libbf.h:442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-442) · [Адаптер LMX: number.lm2:17707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17707)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_cc9862ef86beeb78"></a>
## `bfdec_memcpy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |
| `a` | `const: @bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |

```c
static inline void bfdec_memcpy ( bfdec_t * r , const bfdec_t * a )
```

**Нативный результат:** `void`.

**Форма вызова [`bfdec_memcpy`](../number.lm2#L17122):**

```lm2
number\real\libbf\bfdec_memcpy(input_r input_a)
```

**Реализация в заголовке:** [libbf.h:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-447) · [Адаптер LMX: number.lm2:17116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17116)

Источник: [libbf.h:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-447) · [Адаптер LMX: number.lm2:17116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17116)

**По теме:** [DevDocs: memcpy (связанная операция C)](https://devdocs.io/c/string/byte/memcpy) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_479c50cc8742a857"></a>
## `bfdec_move`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |
| `a` | `@bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |

```c
static inline void bfdec_move ( bfdec_t * r , bfdec_t * a )
```

**Нативный результат:** `void`.

**Форма вызова [`bfdec_move`](../number.lm2#L17627):**

```lm2
number\real\libbf\bfdec_move(input_r input_a)
```

**Реализация в заголовке:** [libbf.h:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-471) · [Адаптер LMX: number.lm2:17621](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17621)

Источник: [libbf.h:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-471) · [Адаптер LMX: number.lm2:17621](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17621)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_f0bdfa54c8acb96c"></a>
## `bfdec_mul`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |
| `a` | `const: @bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |
| `b` | `const: @bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |
| `prec` | `limb_t` | Требуемая арифметическая точность операции. † |
| `flags` | `bf_flags_t` | Режим округления и ограничения показателя или представления, кодированные в bf_flags_t. † |

**Тип результата LMX:** `int`.

```c
int bfdec_mul ( bfdec_t * r , const bfdec_t * a , const bfdec_t * b , limb_t prec , bf_flags_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`bfdec_mul`](../number.lm2#L17216):**

```lm2
number\real\libbf\bfdec_mul(input_r input_a input_b input_prec input_flags)
```

**Реализация C:** [libbf.c:6723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-6723)

Источник: [libbf.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-506) · [Адаптер LMX: number.lm2:17185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17185)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_8d9f06075530acf5"></a>
## `bfdec_mul_si`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |
| `a` | `const: @bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |
| `b1` | `int64_t` | Нативное целое слагаемое либо множитель операнда произвольной точности. † |
| `prec` | `limb_t` | Требуемая арифметическая точность операции. † |
| `flags` | `bf_flags_t` | Режим округления и ограничения показателя или представления, кодированные в bf_flags_t. † |

**Тип результата LMX:** `int`.

```c
int bfdec_mul_si ( bfdec_t * r , const bfdec_t * a , int64_t b1 , limb_t prec , bf_flags_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`bfdec_mul_si`](../number.lm2#L17149):**

```lm2
number\real\libbf\bfdec_mul_si(input_r input_a input_b1 input_prec input_flags)
```

**Реализация C:** [libbf.c:6783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-6783)

Источник: [libbf.h:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-508) · [Адаптер LMX: number.lm2:17127](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17127)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_ec0d3338f87c168e"></a>
## `bfdec_neg`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |

```c
static inline void bfdec_neg ( bfdec_t * r )
```

**Нативный результат:** `void`.

**Форма вызова [`bfdec_neg`](../number.lm2#L17612):**

```lm2
number\real\libbf\bfdec_neg(input_r)
```

<a id="worked-capi_ec0d3338f87c168e"></a>
**Пример на LMX · `bfdec_neg`**

Посчитаем вызовы `bfdec_neg` при обработке очередного элемента.

```lm2
if: hasItem
    number\real\libbf\bfdec_neg(r)
    calls += 1
```

Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

**Реализация в заголовке:** [libbf.h:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-427) · [Адаптер LMX: number.lm2:17603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17603)

Источник: [libbf.h:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-427) · [Адаптер LMX: number.lm2:17603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17603)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_2b573dc88d5868fd"></a>
## `bfdec_normalize_and_round`

'r' должно быть конечным числом. Невозможно выполнить ошибку с BF_ST_MEM_ERROR.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |
| `prec1` | `limb_t` | Требуемая точность мантиссы для нормализации и округления. † |
| `flags` | `bf_flags_t` | Режим округления и ограничения показателя или представления, кодированные в bf_flags_t. † |

**Тип результата LMX:** `int`.

```c
int bfdec_normalize_and_round ( bfdec_t * r , limb_t prec1 , bf_flags_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`bfdec_normalize_and_round`](../number.lm2#L17046):**

```lm2
number\real\libbf\bfdec_normalize_and_round(input_r input_prec1 input_flags)
```

**Реализация C:** [libbf.c:6509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-6509)

Источник: [libbf.c:6508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-6508) · [libbf.h:535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-535) · [Адаптер LMX: number.lm2:17036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17036)

**По теме:** [DevDocs: round (связанная операция C)](https://devdocs.io/c/numeric/math/round) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_e451b242b811ff66"></a>
## `bfdec_pow_ui`

степень до integer с бесконечной точностью

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |
| `a` | `const: @bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |
| `b` | `limb_t` | Беззнаковый целый показатель степени десятичного числа. † |

**Тип результата LMX:** `int`.

```c
int bfdec_pow_ui ( bfdec_t * r , const bfdec_t * a , limb_t b )
```

**Нативный результат:** `int`.

**Форма вызова [`bfdec_pow_ui`](../number.lm2#L17164):**

```lm2
number\real\libbf\bfdec_pow_ui(input_r input_a input_b)
```

**Реализация C:** [libbf.c:7186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-7186)

Источник: [libbf.c:7185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-7185) · [libbf.h:520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-520) · [Адаптер LMX: number.lm2:17154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17154)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Возведение в степень](https://ru.wikipedia.org/wiki/%D0%92%D0%BE%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5_%D0%B2_%D1%81%D1%82%D0%B5%D0%BF%D0%B5%D0%BD%D1%8C) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_d518c77c391450a3"></a>
## `bfdec_print_str`

для отладки

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `a` | `const: @bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |

```c
void bfdec_print_str ( const char * str , const bfdec_t * a )
```

**Нативный результат:** `void`.

**Форма вызова [`bfdec_print_str`](../number.lm2#L16142):**

```lm2
number\real\libbf\bfdec_print_str(input_str input_a)
```

**Реализация C:** [libbf.c:6252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-6252)

Источник: [libbf.c:6251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-6251) · [libbf.h:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-530) · [Адаптер LMX: number.lm2:16135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16135)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_5db9bb540f23fe41"></a>
## `bfdec_rem`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |
| `a` | `const: @bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |
| `b` | `const: @bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |
| `prec` | `limb_t` | Требуемая арифметическая точность операции. † |
| `flags` | `bf_flags_t` | Режим округления и ограничения показателя или представления, кодированные в bf_flags_t. † |
| `rnd_mode` | `int` | Режим округления числового результата. † |

**Тип результата LMX:** `int`.

```c
int bfdec_rem ( bfdec_t * r , const bfdec_t * a , const bfdec_t * b , limb_t prec , bf_flags_t flags , int rnd_mode )
```

**Нативный результат:** `int`.

**Форма вызова [`bfdec_rem`](../number.lm2#L17245):**

```lm2
number\real\libbf\bfdec_rem(input_r input_a input_b input_prec input_flags input_rnd_mode)
```

**Реализация C:** [libbf.c:7036](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-7036)

Источник: [libbf.h:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-514) · [Адаптер LMX: number.lm2:17230](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17230)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_420dd0ba183f77a4"></a>
## `bfdec_resize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |
| `len` | `limb_t` | Требуемая длина хранения мантиссы во внутренних словах limb_t. † |

**Тип результата LMX:** `int`.

```c
static inline int bfdec_resize ( bfdec_t * r , limb_t len )
```

**Нативный результат:** `int`.

**Форма вызова [`bfdec_resize`](../number.lm2#L17031):**

```lm2
number\real\libbf\bfdec_resize(input_r input_len)
```

**Реализация в заголовке:** [libbf.h:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-531) · [Адаптер LMX: number.lm2:17024](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17024)

Источник: [libbf.h:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-531) · [Адаптер LMX: number.lm2:17024](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17024)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_a50ce035e8b8625f"></a>
## `bfdec_rint`

преобразовать в integer (бесконечная точность)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |
| `rnd_mode` | `int` | Режим округления числового результата. † |

**Тип результата LMX:** `int`.

```c
int bfdec_rint ( bfdec_t * r , int rnd_mode )
```

**Нативный результат:** `int`.

**Форма вызова [`bfdec_rint`](../number.lm2#L17007):**

```lm2
number\real\libbf\bfdec_rint(input_r input_rnd_mode)
```

**Реализация C:** [libbf.c:7049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-7049)

Источник: [libbf.c:7048](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-7048) · [libbf.h:516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-516) · [Адаптер LMX: number.lm2:16999](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16999)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_4e67051435674471"></a>
## `bfdec_round`

Невозможно выполнить ошибку с BF_ST_MEM_ERROR.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |
| `prec` | `limb_t` | Требуемая арифметическая точность операции. † |
| `flags` | `bf_flags_t` | Режим округления и ограничения показателя или представления, кодированные в bf_flags_t. † |

**Тип результата LMX:** `int`.

```c
int bfdec_round ( bfdec_t * r , limb_t prec , bf_flags_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`bfdec_round`](../number.lm2#L17060):**

```lm2
number\real\libbf\bfdec_round(input_r input_prec input_flags)
```

**Реализация C:** [libbf.c:6501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-6501)

Источник: [libbf.c:6500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-6500) · [libbf.h:518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-518) · [Адаптер LMX: number.lm2:17050](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17050)

**По теме:** [DevDocs: round (связанная операция C)](https://devdocs.io/c/numeric/math/round) · [Википедия: Округление](https://ru.wikipedia.org/wiki/%D0%9E%D0%BA%D1%80%D1%83%D0%B3%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_3e68d59ab265b450"></a>
## `bfdec_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |
| `a` | `const: @bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |

**Тип результата LMX:** `int`.

```c
static inline int bfdec_set ( bfdec_t * r , const bfdec_t * a )
```

**Нативный результат:** `int`.

**Форма вызова [`bfdec_set`](../number.lm2#L17112):**

```lm2
number\real\libbf\bfdec_set(input_r input_a)
```

**Реализация в заголовке:** [libbf.h:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-467) · [Адаптер LMX: number.lm2:17105](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17105)

Источник: [libbf.h:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-467) · [Адаптер LMX: number.lm2:17105](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17105)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_d223ca9914128778"></a>
## `bfdec_set_inf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |
| `is_neg` | `int` | Ненулевое значение задаёт отрицательный знак бесконечности или нуля. † |

```c
static inline void bfdec_set_inf ( bfdec_t * r , int is_neg )
```

**Нативный результат:** `void`.

**Форма вызова [`bfdec_set_inf`](../number.lm2#L16989):**

```lm2
number\real\libbf\bfdec_set_inf(input_r input_is_neg)
```

**Реализация в заголовке:** [libbf.h:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-463) · [Адаптер LMX: number.lm2:16983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16983)

Источник: [libbf.h:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-463) · [Адаптер LMX: number.lm2:16983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16983)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_9dac58158323e931"></a>
## `bfdec_set_nan`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |

```c
static inline void bfdec_set_nan ( bfdec_t * r )
```

**Нативный результат:** `void`.

**Форма вызова [`bfdec_set_nan`](../number.lm2#L17617):**

```lm2
number\real\libbf\bfdec_set_nan(input_r)
```

**Реализация в заголовке:** [libbf.h:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-455) · [Адаптер LMX: number.lm2:17603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17603)

Источник: [libbf.h:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-455) · [Адаптер LMX: number.lm2:17603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17603)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_7991ddc3b763cefa"></a>
## `bfdec_set_si`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |
| `a` | `int64_t` | Нативное целое или binary64 для записи в объект произвольной точности. † |

**Тип результата LMX:** `int`.

```c
int bfdec_set_si ( bfdec_t * r , int64_t a )
```

**Нативный результат:** `int`.

**Форма вызова [`bfdec_set_si`](../number.lm2#L17019):**

```lm2
number\real\libbf\bfdec_set_si(input_r input_a)
```

**Реализация C:** [libbf.c:6570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-6570)

Источник: [libbf.h:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-453) · [Адаптер LMX: number.lm2:17012](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17012)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_cf16cf534f9875f5"></a>
## `bfdec_set_ui`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |
| `a` | `uint64_t` | Нативное целое или binary64 для записи в объект произвольной точности. † |

**Тип результата LMX:** `int`.

```c
int bfdec_set_ui ( bfdec_t * r , uint64_t a )
```

**Нативный результат:** `int`.

**Форма вызова [`bfdec_set_ui`](../number.lm2#L17257):**

```lm2
number\real\libbf\bfdec_set_ui(input_r input_a)
```

**Реализация C:** [libbf.c:6538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-6538)

Источник: [libbf.h:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-452) · [Адаптер LMX: number.lm2:17250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17250)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_84db3940ff82e735"></a>
## `bfdec_set_zero`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |
| `is_neg` | `int` | Ненулевое значение задаёт отрицательный знак бесконечности или нуля. † |

```c
static inline void bfdec_set_zero ( bfdec_t * r , int is_neg )
```

**Нативный результат:** `void`.

**Форма вызова [`bfdec_set_zero`](../number.lm2#L16995):**

```lm2
number\real\libbf\bfdec_set_zero(input_r input_is_neg)
```

**Реализация в заголовке:** [libbf.h:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-459) · [Адаптер LMX: number.lm2:16983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16983)

Источник: [libbf.h:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-459) · [Адаптер LMX: number.lm2:16983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16983)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_a9964ff9e4118428"></a>
## `bfdec_sqrt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |
| `a` | `const: @bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |
| `prec` | `limb_t` | Требуемая арифметическая точность операции. † |
| `flags` | `bf_flags_t` | Режим округления и ограничения показателя или представления, кодированные в bf_flags_t. † |

**Тип результата LMX:** `int`.

```c
int bfdec_sqrt ( bfdec_t * r , const bfdec_t * a , limb_t prec , bf_flags_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`bfdec_sqrt`](../number.lm2#L17180):**

```lm2
number\real\libbf\bfdec_sqrt(input_r input_a input_prec input_flags)
```

**Реализация C:** [libbf.c:7054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-7054)

Источник: [libbf.h:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-517) · [Адаптер LMX: number.lm2:17169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17169)

**По теме:** [DevDocs: sqrt (связанная операция C)](https://devdocs.io/c/numeric/math/sqrt) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_4d2a7af96201d181"></a>
## `bfdec_sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |
| `a` | `const: @bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |
| `b` | `const: @bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |
| `prec` | `limb_t` | Требуемая арифметическая точность операции. † |
| `flags` | `bf_flags_t` | Режим округления и ограничения показателя или представления, кодированные в bf_flags_t. † |

**Тип результата LMX:** `int`.

```c
int bfdec_sub ( bfdec_t * r , const bfdec_t * a , const bfdec_t * b , limb_t prec , bf_flags_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`bfdec_sub`](../number.lm2#L17225):**

```lm2
number\real\libbf\bfdec_sub(input_r input_a input_b input_prec input_flags)
```

**Реализация C:** [libbf.c:6716](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-6716)

Источник: [libbf.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-502) · [Адаптер LMX: number.lm2:17185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17185)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_4fba6d3872f296b5"></a>
## `bfdec_to_f`

преобразовать десятичное число float в двоичное float.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@bf_t` | Двоичное число с плавающей точкой произвольной точности. † |
| `a` | `const: @bfdec_t` | Десятичное число с плавающей точкой произвольной точности. † |
| `prec` | `limb_t` | Требуемая арифметическая точность операции. † |
| `flags` | `bf_flags_t` | Режим округления и ограничения показателя или представления, кодированные в bf_flags_t. † |

**Тип результата LMX:** `int`.

```c
int bfdec_to_f ( bf_t * r , const bfdec_t * a , limb_t prec , bf_flags_t flags )
```

**Нативный результат:** `int`.

**Форма вызова [`bfdec_to_f`](../number.lm2#L16905):**

```lm2
number\real\libbf\bfdec_to_f(input_r input_a input_prec input_flags)
```

**Реализация C:** [libbf.c:7217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-7217)

Источник: [libbf.c:7216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-7216) · [libbf.h:525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-525) · [Адаптер LMX: number.lm2:16893](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16893)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_50ad8168b6ceb3ba"></a>
## `clamp_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `val` | `int` | Целое, ограничиваемое интервалом от min_val до max_val. † |
| `min_val` | `int` | Нижняя или верхняя граница интервала ограничения целого. † |
| `max_val` | `int` | Нижняя или верхняя граница интервала ограничения целого. † |

**Тип результата LMX:** `int`.

```c
static inline int clamp_int ( int val , int min_val , int max_val )
```

**Нативный результат:** `int`.

**Форма вызова [`clamp_int`](../number.lm2#L16083):**

```lm2
number\real\libbf\clamp_int(input_val input_min_val input_max_val)
```

**Реализация в заголовке:** [cutils.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-77) · [Адаптер LMX: number.lm2:16074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16074)

Источник: [cutils.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-77) · [Адаптер LMX: number.lm2:16074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16074)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_a78e57fb2a55e230"></a>
## `clz32`

предупреждение: не определено, если a = 0

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `uint` | Беззнаковое слово, у которого подсчитываются начальные либо конечные нулевые биты. † |

**Тип результата LMX:** `int`.

```c
static inline int clz32 ( unsigned int a )
```

**Нативный результат:** `int`.

**Форма вызова [`clz32`](../number.lm2#L17802):**

```lm2
number\real\libbf\clz32(input_a)
```

<a id="worked-capi_a78e57fb2a55e230"></a>
**Пример на LMX · `clz32`**

Сколько двоичных цифр требуется для числа 37? Из длины 32-битного слова вычтем число начальных нулей.

```lm2
uint: value := 37
int: digits := 32 - number\real\libbf\clz32(value)
```

Запись 100101 занимает шесть разрядов.

**Реализация в заголовке:** [cutils.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-88) · [Адаптер LMX: number.lm2:17796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17796)

Источник: [cutils.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-87) · [Адаптер LMX: number.lm2:17796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17796) · [cutils.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-88) · [Адаптер LMX: number.lm2:17796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17796)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_94c0b73bb37c7b47"></a>
## `clz64`

предупреждение: не определено, если a = 0

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `uint64_t` | Беззнаковое слово, у которого подсчитываются начальные либо конечные нулевые биты. † |

**Тип результата LMX:** `int`.

```c
static inline int clz64 ( uint64_t a )
```

**Нативный результат:** `int`.

**Форма вызова [`clz64`](../number.lm2#L17819):**

```lm2
number\real\libbf\clz64(input_a)
```

**Реализация в заголовке:** [cutils.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-94) · [Адаптер LMX: number.lm2:17813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17813)

Источник: [cutils.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-93) · [Адаптер LMX: number.lm2:17813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17813) · [cutils.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-94) · [Адаптер LMX: number.lm2:17813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17813)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_aa932435fa2a5e51"></a>
## `ctz32`

предупреждение: не определено, если a = 0

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `uint` | Беззнаковое слово, у которого подсчитываются начальные либо конечные нулевые биты. † |

**Тип результата LMX:** `int`.

```c
static inline int ctz32 ( unsigned int a )
```

**Нативный результат:** `int`.

**Форма вызова [`ctz32`](../number.lm2#L17808):**

```lm2
number\real\libbf\ctz32(input_a)
```

**Реализация в заголовке:** [cutils.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-100) · [Адаптер LMX: number.lm2:17796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17796)

Источник: [cutils.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-99) · [Адаптер LMX: number.lm2:17796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17796) · [cutils.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-100) · [Адаптер LMX: number.lm2:17796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17796)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_94c5bffbfa030b78"></a>
## `ctz64`

предупреждение: не определено, если a = 0

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `uint64_t` | Беззнаковое слово, у которого подсчитываются начальные либо конечные нулевые биты. † |

**Тип результата LMX:** `int`.

```c
static inline int ctz64 ( uint64_t a )
```

**Нативный результат:** `int`.

**Форма вызова [`ctz64`](../number.lm2#L17825):**

```lm2
number\real\libbf\ctz64(input_a)
```

**Реализация в заголовке:** [cutils.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-106) · [Адаптер LMX: number.lm2:17813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17813)

Источник: [cutils.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-105) · [Адаптер LMX: number.lm2:17813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17813) · [cutils.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-106) · [Адаптер LMX: number.lm2:17813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17813)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_daeafcb0e886021c"></a>
## `dbuf_error`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@DynBuf` | Расширяемый байтовый буфер и состояние выделенной для него памяти. † |

**Тип результата LMX:** `BOOL`.

```c
static inline BOOL dbuf_error ( DynBuf * s )
```

**Нативный результат:** `BOOL`.

**Форма вызова [`dbuf_error`](../number.lm2#L17540):**

```lm2
number\real\libbf\dbuf_error(input_s)
```

**Реализация в заголовке:** [cutils.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-168) · [Адаптер LMX: number.lm2:17535](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17535)

Источник: [cutils.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-168) · [Адаптер LMX: number.lm2:17535](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17535)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_24734d37f4d63c22"></a>
## `dbuf_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@DynBuf` | Расширяемый байтовый буфер и состояние выделенной для него памяти. † |

```c
void dbuf_free ( DynBuf * s )
```

**Нативный результат:** `void`.

**Форма вызова [`dbuf_free`](../number.lm2#L17548):**

```lm2
number\real\libbf\dbuf_free(input_s)
```

**Реализация C:** [cutils.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=ru#line-240)

Источник: [cutils.h:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-167) · [Адаптер LMX: number.lm2:17544](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17544)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_b6e8d4bacefbee34"></a>
## `dbuf_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@DynBuf` | Расширяемый байтовый буфер и состояние выделенной для него памяти. † |

```c
void dbuf_init ( DynBuf * s )
```

**Нативный результат:** `void`.

**Форма вызова [`dbuf_init`](../number.lm2#L17553):**

```lm2
number\real\libbf\dbuf_init(input_s)
```

**Реализация C:** [cutils.c:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=ru#line-155)

Источник: [cutils.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-150) · [Адаптер LMX: number.lm2:17544](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17544)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_37d4e8eb69b291fe"></a>
## `dbuf_init2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@DynBuf` | Расширяемый байтовый буфер и состояние выделенной для него памяти. † |
| `opaque` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |
| `realloc_func` | `@DynBufReallocFunc` | Callback для увеличения или освобождения динамического байтового буфера. † |

```c
void dbuf_init2 ( DynBuf * s , void * opaque , DynBufReallocFunc * realloc_func )
```

**Нативный результат:** `void`.

**Форма вызова [`dbuf_init2`](../number.lm2#L16210):**

```lm2
number\real\libbf\dbuf_init2(input_s input_opaque input_realloc_func)
```

**Реализация C:** [cutils.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=ru#line-143)

Источник: [cutils.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-151) · [Адаптер LMX: number.lm2:16202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16202)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_cc04122f1d3d5c9e"></a>
## `dbuf_printf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@DynBuf` | Расширяемый байтовый буфер и состояние выделенной для него памяти. † |
| `fmt` | `const: @char` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

```c
int __attribute__ ( ( format ( printf , 2 , 3 ) ) ) dbuf_printf ( DynBuf * s , const char * fmt , ... )
```

**Нативный результат:** `int )`.

**Форма вызова `dbuf_printf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.; Результат: несбалансированное объявление C

**Реализация C:** [cutils.c:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=ru#line-215)

Источник: [cutils.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-165) · [Описание LMX: numeric_extra_libbf.lmx:183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_libbf.lmx&lang=ru#line-183)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_db5f88b4de481195"></a>
## `dbuf_put`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@DynBuf` | Расширяемый байтовый буфер и состояние выделенной для него памяти. † |
| `data` | `const: @uint8_t` | Исходные байты для добавления либо записи в динамический буфер. † |
| `len` | `size_t` | Число исходных байтов для копирования в динамический буфер. † |

**Тип результата LMX:** `int`.

```c
int dbuf_put ( DynBuf * s , const uint8_t * data , size_t len )
```

**Нативный результат:** `int`.

**Форма вызова [`dbuf_put`](../number.lm2#L16197):**

```lm2
number\real\libbf\dbuf_put(input_s input_data input_len)
```

**Реализация C:** [cutils.c:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=ru#line-194)

Источник: [cutils.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-154) · [Адаптер LMX: number.lm2:16188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16188)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_d587c69df2190991"></a>
## `dbuf_put_u16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@DynBuf` | Расширяемый байтовый буфер и состояние выделенной для него памяти. † |
| `val` | `uint16_t` | Нативное целое либо байт для добавления в динамический буфер. † |

**Тип результата LMX:** `int`.

```c
static inline int dbuf_put_u16 ( DynBuf * s , uint16_t val )
```

**Нативный результат:** `int`.

**Форма вызова [`dbuf_put_u16`](../number.lm2#L16251):**

```lm2
number\real\libbf\dbuf_put_u16(input_s input_val)
```

**Реализация в заголовке:** [cutils.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-161) · [Адаптер LMX: number.lm2:16244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16244)

Источник: [cutils.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-161) · [Адаптер LMX: number.lm2:16244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16244)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_9d21cf271e0c05b3"></a>
## `dbuf_put_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@DynBuf` | Расширяемый байтовый буфер и состояние выделенной для него памяти. † |
| `val` | `uint32_t` | Нативное целое либо байт для добавления в динамический буфер. † |

**Тип результата LMX:** `int`.

```c
static inline int dbuf_put_u32 ( DynBuf * s , uint32_t val )
```

**Нативный результат:** `int`.

**Форма вызова [`dbuf_put_u32`](../number.lm2#L16263):**

```lm2
number\real\libbf\dbuf_put_u32(input_s input_val)
```

**Реализация в заголовке:** [cutils.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-157) · [Адаптер LMX: number.lm2:16256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16256)

Источник: [cutils.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-157) · [Адаптер LMX: number.lm2:16256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16256)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_4db99230635cbedd"></a>
## `dbuf_putc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@DynBuf` | Расширяемый байтовый буфер и состояние выделенной для него памяти. † |
| `c` | `uint8_t` | Нативное целое либо байт для добавления в динамический буфер. † |

**Тип результата LMX:** `int`.

```c
int dbuf_putc ( DynBuf * s , uint8_t c )
```

**Нативный результат:** `int`.

**Форма вызова [`dbuf_putc`](../number.lm2#L16275):**

```lm2
number\real\libbf\dbuf_putc(input_s input_c)
```

**Реализация C:** [cutils.c:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=ru#line-205)

Источник: [cutils.h:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-155) · [Адаптер LMX: number.lm2:16268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16268)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_f5a681b15b72a573"></a>
## `dbuf_putstr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@DynBuf` | Расширяемый байтовый буфер и состояние выделенной для него памяти. † |
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

**Тип результата LMX:** `int`.

```c
int dbuf_putstr ( DynBuf * s , const char * str )
```

**Нативный результат:** `int`.

**Форма вызова [`dbuf_putstr`](../number.lm2#L16183):**

```lm2
number\real\libbf\dbuf_putstr(input_s input_str)
```

**Реализация C:** [cutils.c:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=ru#line-210)

Источник: [cutils.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-156) · [Адаптер LMX: number.lm2:16176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16176)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_ba894702a7d1b1cf"></a>
## `dbuf_realloc`

вернуть < 0, если ошибка

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@DynBuf` | Расширяемый байтовый буфер и состояние выделенной для него памяти. † |
| `new_size` | `size_t` | Требуемая вместимость динамического буфера в байтах. † |

**Тип результата LMX:** `int`.

```c
int dbuf_realloc ( DynBuf * s , size_t new_size )
```

**Нативный результат:** `int`.

**Форма вызова [`dbuf_realloc`](../number.lm2#L16223):**

```lm2
number\real\libbf\dbuf_realloc(input_s input_new_size)
```

**Реализация C:** [cutils.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=ru#line-161)

Источник: [cutils.c:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=ru#line-160) · [cutils.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-152) · [Адаптер LMX: number.lm2:16215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16215)

**По теме:** [DevDocs: realloc (связанная операция C)](https://devdocs.io/c/memory/realloc) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_089d2c3ccf35cb00"></a>
## `dbuf_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@DynBuf` | Расширяемый байтовый буфер и состояние выделенной для него памяти. † |
| `offset` | `size_t` | Байтовое смещение в выходном динамическом буфере. † |
| `data` | `const: @uint8_t` | Исходные байты для добавления либо записи в динамический буфер. † |
| `len` | `size_t` | Число исходных байтов для копирования в динамический буфер. † |

**Тип результата LMX:** `int`.

```c
int dbuf_write ( DynBuf * s , size_t offset , const uint8_t * data , size_t len )
```

**Нативный результат:** `int`.

**Форма вызова [`dbuf_write`](../number.lm2#L16239):**

```lm2
number\real\libbf\dbuf_write(input_s input_offset input_data input_len)
```

**Реализация C:** [cutils.c:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=ru#line-182)

Источник: [cutils.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-153) · [Адаптер LMX: number.lm2:16228](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16228)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_b2b9719a77e881b7"></a>
## `get_u16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tab` | `const: @uint8_t` | Входная байтовая память для загрузки целого заданной ширины. † |

**Тип результата LMX:** `uint32_t`.

```c
static inline uint32_t get_u16 ( const uint8_t * tab )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`get_u16`](../number.lm2#L16038):**

```lm2
number\real\libbf\get_u16(input_tab)
```

**Реализация в заголовке:** [cutils.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-129) · [Адаптер LMX: number.lm2:16033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16033)

Источник: [cutils.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-129) · [Адаптер LMX: number.lm2:16033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16033)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_a1bf1a3f0c71b441"></a>
## `get_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tab` | `const: @uint8_t` | Входная байтовая память для загрузки целого заданной ширины. † |

**Тип результата LMX:** `uint32_t`.

```c
static inline uint32_t get_u32 ( const uint8_t * tab )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`get_u32`](../number.lm2#L16043):**

```lm2
number\real\libbf\get_u32(input_tab)
```

**Реализация в заголовке:** [cutils.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-119) · [Адаптер LMX: number.lm2:16033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16033)

Источник: [cutils.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-119) · [Адаптер LMX: number.lm2:16033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16033)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_e2197016912d4fff"></a>
## `max_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `int` | Целый операнд для выбора максимума либо минимума. † |
| `b` | `int` | Целый операнд для выбора максимума либо минимума. † |

**Тип результата LMX:** `int`.

```c
static inline int max_int ( int a , int b )
```

**Нативный результат:** `int`.

**Форма вызова [`max_int`](../number.lm2#L16055):**

```lm2
number\real\libbf\max_int(input_a input_b)
```

**Реализация в заголовке:** [cutils.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-61) · [Адаптер LMX: number.lm2:16048](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16048)

Источник: [cutils.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-61) · [Адаптер LMX: number.lm2:16048](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16048)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_5b4d32ac5267f622"></a>
## `min_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `int` | Целый операнд для выбора максимума либо минимума. † |
| `b` | `int` | Целый операнд для выбора максимума либо минимума. † |

**Тип результата LMX:** `int`.

```c
static inline int min_int ( int a , int b )
```

**Нативный результат:** `int`.

**Форма вызова [`min_int`](../number.lm2#L16061):**

```lm2
number\real\libbf\min_int(input_a input_b)
```

**Реализация в заголовке:** [cutils.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-69) · [Адаптер LMX: number.lm2:16048](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16048)

Источник: [cutils.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-69) · [Адаптер LMX: number.lm2:16048](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16048)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_8312182933c41b88"></a>
## `mp_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `@limb_t` | Выходная сумма op1, op2 и входного переноса из n машинных разрядов; итоговый перенос возвращается отдельно. † |
| `op1` | `const: @limb_t` | Входное беззнаковое слагаемое из n машинных разрядов от младшего к старшему. † |
| `op2` | `const: @limb_t` | Входное беззнаковое слагаемое из n машинных разрядов от младшего к старшему. † |
| `n` | `limb_t` | Число машинных разрядов в массиве операнда. † |
| `carry` | `limb_t` | Входной перенос, прибавляемый к младшему разряду суммы. † |

**Тип результата LMX:** `limb_t`.

```c
limb_t mp_add ( limb_t * res , const limb_t * op1 , const limb_t * op2 , limb_t n , limb_t carry )
```

**Нативный результат:** `limb_t`.

**Форма вызова [`mp_add`](../number.lm2#L17405):**

```lm2
number\real\libbf\mp_add(input_res input_op1 input_op2 input_n input_carry)
```

**Реализация C:** [libbf.c:1042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-1042)

Источник: [libbf.h:393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-393) · [Адаптер LMX: number.lm2:17392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17392)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_f6eec8629a9d1111"></a>
## `mp_add_ui`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tab` | `@limb_t` | Многословное целое, к которому на месте прибавляется однословное значение b. † |
| `b` | `limb_t` | Однословное беззнаковое слагаемое с распространением переноса по массиву разрядов. † |
| `n` | `size_t` | Число машинных разрядов в массиве операнда. † |

**Тип результата LMX:** `limb_t`.

```c
limb_t mp_add_ui ( limb_t * tab , limb_t b , size_t n )
```

**Нативный результат:** `limb_t`.

**Форма вызова [`mp_add_ui`](../number.lm2#L17387):**

```lm2
number\real\libbf\mp_add_ui(input_tab input_b input_n)
```

**Реализация C:** [libbf.c:1060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-1060)

Источник: [libbf.h:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-395) · [Адаптер LMX: number.lm2:17378](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17378)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_cdfa10d0667a4a68"></a>
## `mp_mul`

XXX: измените API, чтобы можно было распределить результат.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@bf_context_t` | Контекст арифметики LibBF с выделением памяти и общим состоянием вычислений. † |
| `result` | `@limb_t` | Место результата умножения для op1_size + op2_size машинных разрядов. † |
| `op1` | `const: @limb_t` | Входной многословный беззнаковый множитель; длина задаётся соответствующим op1_size или op2_size. † |
| `op1_size` | `limb_t` | Длина или размер данных, на которые ссылается `op1`. † |
| `op2` | `const: @limb_t` | Входной многословный беззнаковый множитель; длина задаётся соответствующим op1_size или op2_size. † |
| `op2_size` | `limb_t` | Длина или размер данных, на которые ссылается `op2`. † |

**Тип результата LMX:** `int`.

```c
int mp_mul ( bf_context_t * s , limb_t * result , const limb_t * op1 , limb_t op1_size , const limb_t * op2 , limb_t op2_size )
```

**Нативный результат:** `int`.

**Форма вызова [`mp_mul`](../number.lm2#L16379):**

```lm2
number\real\libbf\mp_mul(input_s input_result input_op1 input_op1_size input_op2 input_op2_size)
```

**Реализация C:** [libbf.c:1194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-1194)

Источник: [libbf.c:1193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-1193) · [libbf.h:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-390) · [Адаптер LMX: number.lm2:16361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16361)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_5bbfe1a319d1ffab"></a>
## `mp_print_str`

следующие function экспортируются только для тестирования.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `tab` | `const: @limb_t` | Входное многословное целое для шестнадцатеричной печати; в памяти младшие разряды идут первыми. † |
| `n` | `limb_t` | Число машинных разрядов в массиве операнда. † |

```c
void mp_print_str ( const char * str , const limb_t * tab , limb_t n )
```

**Нативный результат:** `void`.

**Форма вызова [`mp_print_str`](../number.lm2#L16156):**

```lm2
number\real\libbf\mp_print_str(input_str input_tab input_n)
```

**Реализация C:** [libbf.c:703](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-703)

Источник: [libbf.h:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-381) · [Адаптер LMX: number.lm2:16147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16147) · [libbf.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-382) · [Адаптер LMX: number.lm2:16147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16147)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_e648f88c0ca0576a"></a>
## `mp_recip`

вычислите r=B^(2*n)/a, например a*r < B^(2*n) < a*r + 2 с n >= 1. 'a' has n конечностей с a[n-1] >= B/2 и 'r' имеет n+1 ветвей с r[n] = 1.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@bf_context_t` | Контекст арифметики LibBF с выделением памяти и общим состоянием вычислений. † |
| `tabr` | `@limb_t` | Выходное приближение масштабированного обратного числа из n+1 разрядов для алгоритма многословного деления. † |
| `taba` | `const: @limb_t` | Нормализованный делитель из n разрядов со старшим разрядом не меньше половины основания машинного разряда. † |
| `n` | `limb_t` | Число машинных разрядов в массиве операнда. † |

**Тип результата LMX:** `int`.

```c
int mp_recip ( bf_context_t * s , limb_t * tabr , const limb_t * taba , limb_t n )
```

**Нативный результат:** `int`.

**Форма вызова [`mp_recip`](../number.lm2#L16356):**

```lm2
number\real\libbf\mp_recip(input_s input_tabr input_taba input_n)
```

<details>
<summary>Подробности из документации библиотеки</summary>

См. «Современная компьютерная арифметика» Ричарда П. Брента и Пола Циммермана, алгоритм 3.5.

</details>

**Реализация C:** [libbf.c:1367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-1367)

Источник: [libbf.c:1362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-1362) · [libbf.h:397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-397) · [Адаптер LMX: number.lm2:16342](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16342)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_f9f1ec93d6bc034e"></a>
## `mp_sqrtrem`

Алгоритм из статьи "Karatsuba Square Root" Пола Циммермана, вдохновленный его реализацией GMP.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@bf_context_t` | Контекст арифметики LibBF с выделением памяти и общим состоянием вычислений. † |
| `tabs` | `@limb_t` | Выходной целочисленный квадратный корень floor(sqrt(a)) из n разрядов. † |
| `taba` | `@limb_t` | Нормализованное входное целое из 2n разрядов; используется как рабочая память и получает младшие n разрядов остатка a − floor(sqrt(a))². † |
| `n` | `limb_t` | Число разрядов корня; вход содержит вдвое больше разрядов, n должно быть не меньше единицы. † |

**Тип результата LMX:** `int`.

```c
int mp_sqrtrem ( bf_context_t * s , limb_t * tabs , limb_t * taba , limb_t n )
```

**Нативный результат:** `int`.

**Форма вызова [`mp_sqrtrem`](../number.lm2#L16397):**

```lm2
number\real\libbf\mp_sqrtrem(input_s input_tabs input_taba input_n)
```

**Реализация C:** [libbf.c:2069](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2069)

Источник: [libbf.c:2067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=ru#line-2067) · [libbf.h:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=ru#line-396) · [Адаптер LMX: number.lm2:16384](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16384)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_4700be90f5073a78"></a>
## `pstrcat`

strcat и обрезать.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@char` | Строковый буфер для ограниченного копирования либо конкатенации. † |
| `buf_size` | `int` | Длина или размер данных, на которые ссылается `buf`. † |
| `s` | `const: @char` | Завершённая нулём строка для добавления к результату. † |

**Тип результата LMX:** `@char`.

```c
char * pstrcat ( char * buf , int buf_size , const char * s )
```

**Нативный результат:** `char *`.

**Форма вызова [`pstrcat`](../number.lm2#L17272):**

```lm2
number\real\libbf\pstrcat(input_buf input_buf_size input_s)
```

**Реализация C:** [cutils.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=ru#line-48)

Источник: [cutils.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=ru#line-47) · [cutils.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-58) · [Адаптер LMX: number.lm2:17262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17262)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_4b70cc672378faa6"></a>
## `pstrcpy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@char` | Строковый буфер для ограниченного копирования либо конкатенации. † |
| `buf_size` | `int` | Длина или размер данных, на которые ссылается `buf`. † |
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |

```c
void pstrcpy ( char * buf , int buf_size , const char * str )
```

**Нативный результат:** `void`.

**Форма вызова [`pstrcpy`](../number.lm2#L17284):**

```lm2
number\real\libbf\pstrcpy(input_buf input_buf_size input_str)
```

**Реализация C:** [cutils.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=ru#line-30)

Источник: [cutils.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-57) · [Адаптер LMX: number.lm2:17276](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17276)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_1de74354ee1a02fa"></a>
## `put_u16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tab` | `@uint8_t` | Выходная байтовая память для целого заданной ширины. † |
| `val` | `uint16_t` | Целое значение для записи в байтовую память. † |

```c
static inline void put_u16 ( uint8_t * tab , uint16_t val )
```

**Нативный результат:** `void`.

**Форма вызова [`put_u16`](../number.lm2#L17501):**

```lm2
number\real\libbf\put_u16(input_tab input_val)
```

**Реализация в заголовке:** [cutils.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-134) · [Адаптер LMX: number.lm2:17495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17495)

Источник: [cutils.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-134) · [Адаптер LMX: number.lm2:17495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17495)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_f06e09c4c96a910f"></a>
## `put_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tab` | `@uint8_t` | Выходная байтовая память для целого заданной ширины. † |
| `val` | `uint32_t` | Целое значение для записи в байтовую память. † |

```c
static inline void put_u32 ( uint8_t * tab , uint32_t val )
```

**Нативный результат:** `void`.

**Форма вызова [`put_u32`](../number.lm2#L17512):**

```lm2
number\real\libbf\put_u32(input_tab input_val)
```

**Реализация в заголовке:** [cutils.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-124) · [Адаптер LMX: number.lm2:17506](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17506)

Источник: [cutils.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-124) · [Адаптер LMX: number.lm2:17506](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17506)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_e4216f6ad082ba4b"></a>
## `strstart`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `val` | `const: @char` | Строка-префикс для проверки начала входной строки. † |
| `ptr` | `const: @@char` | Место для указателя сразу после совпавшего префикса. † |

**Тип результата LMX:** `int`.

```c
int strstart ( const char * str , const char * val , const char * * ptr )
```

**Нативный результат:** `int`.

**Форма вызова [`strstart`](../number.lm2#L16118):**

```lm2
number\real\libbf\strstart(input_str input_val input_ptr)
```

**Реализация C:** [cutils.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=ru#line-57)

Источник: [cutils.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-59) · [Адаптер LMX: number.lm2:16109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16109)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_d828f607eb066697"></a>
## `unicode_from_utf8`

верните -1 в случае ошибки. *pp в этом случае не обновляется. max_len должен быть >= 1.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `const: @uint8_t` | Входная последовательность UTF-8 с очередной кодовой точкой. † |
| `max_len` | `int` | Предельное число доступных входных байтов. † |
| `pp` | `const: @@uint8_t` | Место для входного указателя, продвинутого за декодированную кодовую точку. † |

**Тип результата LMX:** `int`.

```c
int unicode_from_utf8 ( const uint8_t * p , int max_len , const uint8_t * * pp )
```

**Нативный результат:** `int`.

**Форма вызова [`unicode_from_utf8`](../number.lm2#L16171):**

```lm2
number\real\libbf\unicode_from_utf8(input_p input_max_len input_pp)
```

**Реализация C:** [cutils.c:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=ru#line-104)

Источник: [cutils.c:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=ru#line-102) · [cutils.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-176) · [Адаптер LMX: number.lm2:16161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-16161)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)


<a id="method-capi_d7e23a9e8940c7b4"></a>
## `unicode_to_utf8`

Примечание. Закодировано не более bit 21. Выводится не более UTF8_CHAR_LEN_MAX byte.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@uint8_t` | Выходные байты кодировки заданной кодовой точки Unicode. † |
| `c` | `uint` | Кодовая точка Unicode для кодирования в UTF-8. † |

**Тип результата LMX:** `int`.

```c
int unicode_to_utf8 ( uint8_t * buf , unsigned int c )
```

**Нативный результат:** `int`.

**Форма вызова [`unicode_to_utf8`](../number.lm2#L17490):**

```lm2
number\real\libbf\unicode_to_utf8(input_buf input_c)
```

**Реализация C:** [cutils.c:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=ru#line-75)

Источник: [cutils.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=ru#line-73) · [cutils.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=ru#line-175) · [Адаптер LMX: number.lm2:17482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-17482)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Исходники автора: libbf](https://bellard.org/libbf/)
