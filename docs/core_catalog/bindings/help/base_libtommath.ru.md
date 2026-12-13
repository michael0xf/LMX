# base:libtommath — справка по методам

Закреплённая версия исходников: `1.3.0`. Лицензия: Unlicense.

<a id="example"></a>
## Пример на LMX · `mp_prime_rabin_miller_trials`

Планируем проверку простоты числа длиной 2048 бит. Узнаем, сколько раундов теста Миллера — Рабина рекомендует LibTomMath для такого размера.

```lm2
PrimalityRounds:
    return: int
    run:
        int: bitCount := 2048
        return: number\bigint\libtommath\prime_rabin_miller_trials(bitCount)
```

Результат 6 задаёт число раундов. Само число на простоту проверяет отдельная операция.

[`mp_prime_rabin_miller_trials`](#method-capi_b86a2b9115a978ef)

## Практические примеры

- [Целое число шириной более 64 бит](#scenario-more_science_hundred_bit_integer)

## Примеры вызовов

[`mp_decr`](#worked-capi_4f3c05bc6a799252) · [`mp_rand_source`](#worked-capi_12ca1caf1f2a83a0) · [`mp_sbin_size`](#worked-capi_64f7b3ffed7be063)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_7bf0305c58d102b4"></a>
## `mp_2expt`

вычисляет a = 2**b

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `int` | Неотрицательный целый показатель степени; 2expt использует основание два, остальные варианты — переданное длинное целое. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_2expt ( mp_int * a , int b ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_2expt`](../number.lm2#L2532):**

```lm2
number\bigint\libtommath\op_2expt(input_a input_b)
```

<details>
<summary>Подробности из документации библиотеки</summary>

вычисляет a = 2**b

Простой алгоритм, который обнуляет int, увеличивает его, а затем просто устанавливает один bit по мере необходимости.

</details>

**Реализация C:** [bn_mp_2expt.c:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_2expt.c&lang=ru#line-11)

Источник: [bn_mp_2expt.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_2expt.c&lang=ru#line-6) · [tommath.h:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-417) · [Адаптер LMX: number.lm2:2516](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2516) · [tommath.h:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-418) · [Адаптер LMX: number.lm2:2516](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2516)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)

<a id="scenario-more_science_hundred_bit_integer"></a>
**Целое число шириной более 64 бит**

Вычислим 2¹⁰⁰ в целом числе произвольной точности. Преобразуем значение в десятичную строку, выделив достаточно места для 31 цифры и завершающего нуля.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/extensions/base_libtommath.lm2"

HundredBitInteger:
    return: int
    run:
        number\bigint\libtommath\mp_int: value
        [32]char: text
        Standard\assert(number\bigint\init(@value) = LibTomMathNative\okay())
        Standard\assert(number\bigint\op_2expt(@value 100) = LibTomMathNative\okay())
        Standard\assert(number\bigint\to_radix(@value @text[0] 32 0 10) = LibTomMathNative\okay())
        Standard\assert(Standard\strcmp(@text[0] "1267650600228229401496703205376") = 0)
        number\bigint\clear(@value)
        Standard\puts("2^100 = 1267650600228229401496703205376")
        return: 0
```

Точный результат — 1267650600228229401496703205376. Сверим всю строку и освободим внутренние разряды большого числа.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_hundred_bit_integer.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_hundred_bit_integer.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_f48f701633b0e71e"></a>
## `mp_abs`

б = |а|

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_abs ( const mp_int * a , mp_int * b ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_abs`](../number.lm2#L2324):**

```lm2
number\bigint\libtommath\abs(input_a input_b)
```

<details>
<summary>Подробности из документации библиотеки</summary>

б = |а|

Простая function копирует входные данные и фиксирует положительный знак.

</details>

**Реализация C:** [bn_mp_abs.c:10](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_abs.c&lang=ru#line-10)

Источник: [bn_mp_abs.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_abs.c&lang=ru#line-6) · [tommath.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-474) · [Адаптер LMX: number.lm2:2316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2316) · [tommath.h:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-475) · [Адаптер LMX: number.lm2:2316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2316)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_03a2cbfe161da319"></a>
## `mp_add`

в = а + б

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `c` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_add ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_add`](../number.lm2#L2110):**

```lm2
number\bigint\libtommath\add(input_a input_b input_c)
```

<details>
<summary>Подробности из документации библиотеки</summary>

дополнение высокого уровня (обрабатывает знаки)

</details>

**Реализация C:** [bn_mp_add.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_add.c&lang=ru#line-7)

Источник: [bn_mp_add.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_add.c&lang=ru#line-6) · [tommath.h:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-483) · [Адаптер LMX: number.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2101) · [tommath.h:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-484) · [Адаптер LMX: number.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2101)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_6c2c62ecfa3479fe"></a>
## `mp_add_d`

в = а + б

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `mp_digit` | Одноразрядное слагаемое. † |
| `c` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_add_d ( const mp_int * a , mp_digit b , mp_int * c ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_add_d`](../number.lm2#L1961):**

```lm2
number\bigint\libtommath\add_d(input_a input_b input_c)
```

<details>
<summary>Подробности из документации библиотеки</summary>

сложение одной цифры

</details>

**Реализация C:** [bn_mp_add_d.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_add_d.c&lang=ru#line-7)

Источник: [bn_mp_add_d.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_add_d.c&lang=ru#line-6) · [tommath.h:512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-512) · [Адаптер LMX: number.lm2:1951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1951) · [tommath.h:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-513) · [Адаптер LMX: number.lm2:1951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1951)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_9255715cc5162f3a"></a>
## `mp_addmod`

d = a + b (по модулю c)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `c` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `d` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_addmod ( const mp_int * a , const mp_int * b , const mp_int * c , mp_int * d ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_addmod`](../number.lm2#L2042):**

```lm2
number\bigint\libtommath\addmod(input_a input_b input_c input_d)
```

**Реализация C:** [bn_mp_addmod.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_addmod.c&lang=ru#line-7)

Источник: [bn_mp_addmod.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_addmod.c&lang=ru#line-6) · [tommath.h:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-529) · [Адаптер LMX: number.lm2:2032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2032) · [tommath.h:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-530) · [Адаптер LMX: number.lm2:2032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2032)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_a961e3c61cc8ca81"></a>
## `mp_and`

два дополнения и

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `c` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_and ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_and`](../number.lm2#L2118):**

```lm2
number\bigint\libtommath\and(input_a input_b input_c)
```

**Реализация C:** [bn_mp_and.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_and.c&lang=ru#line-7)

Источник: [bn_mp_and.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_and.c&lang=ru#line-6) · [tommath.h:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-460) · [Адаптер LMX: number.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2101)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Битовая операция](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D1%82%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%BF%D0%B5%D1%80%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_f8d948a89afb2526"></a>
## `mp_clamp`

обрезать неиспользуемые цифры

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

```c
void mp_clamp ( mp_int * a )
```

**Нативный результат:** `void`.

**Форма вызова [`mp_clamp`](../number.lm2#L3186):**

```lm2
number\bigint\libtommath\clamp(input_a)
```

<details>
<summary>Подробности из документации библиотеки</summary>

обрезать неиспользуемые цифры

Это используется для того, чтобы гарантировать, что начальные нулевые цифры будут обрезаны, а первая цифра "used" будет ненулевой. Обычно очень быстро.  Также исправляет знак, если ведущих цифр больше нет.

</details>

**Реализация C:** [bn_mp_clamp.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_clamp.c&lang=ru#line-13)

Источник: [bn_mp_clamp.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_clamp.c&lang=ru#line-6) · [tommath.h:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-369) · [Адаптер LMX: number.lm2:3181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3181) · [tommath.h:370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-370) · [Адаптер LMX: number.lm2:3181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3181)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_b2d0947fc601d6d9"></a>
## `mp_clear`

освободить бигнум

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

```c
void mp_clear ( mp_int * a )
```

**Нативный результат:** `void`.

**Форма вызова [`mp_clear`](../number.lm2#L3192):**

```lm2
number\bigint\libtommath\clear(input_a)
```

<details>
<summary>Подробности из документации библиотеки</summary>

очистить один (освобождает)

</details>

**Реализация C:** [bn_mp_clear.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_clear.c&lang=ru#line-7)

Источник: [bn_mp_clear.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_clear.c&lang=ru#line-6) · [tommath.h:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-270) · [Адаптер LMX: number.lm2:3181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3181) · [tommath.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-271) · [Адаптер LMX: number.lm2:3181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3181)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_b740e224d8a03aea"></a>
## `mp_clear_multi`

очистить серию argument, оканчивающуюся нулем

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mp` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

```c
void mp_clear_multi ( mp_int * mp , ... ) MP_NULL_TERMINATED
```

**Нативный результат:** `void`.

**Форма вызова `mp_clear_multi`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [bn_mp_clear_multi.c:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_clear_multi.c&lang=ru#line-8)

Источник: [tommath.h:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-276) · [Описание LMX: base_libtommath.lmx:72](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-72) · [tommath.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-277) · [Описание LMX: base_libtommath.lmx:72](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-72)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_704cd97626f0a092"></a>
## `mp_cmp`

сравнить а и б

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_ord`.

```c
mp_ord mp_cmp ( const mp_int * a , const mp_int * b ) MP_WUR
```

**Нативный результат:** `mp_ord`.

**Форма вызова [`mp_cmp`](../number.lm2#L3141):**

```lm2
number\bigint\libtommath\cmp(input_a input_b)
```

<details>
<summary>Подробности из документации библиотеки</summary>

сравнить два целых числа (со знаком)

</details>

**Реализация C:** [bn_mp_cmp.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cmp.c&lang=ru#line-7)

Источник: [bn_mp_cmp.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cmp.c&lang=ru#line-6) · [tommath.h:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-477) · [Адаптер LMX: number.lm2:3134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3134) · [tommath.h:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-478) · [Адаптер LMX: number.lm2:3134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3134)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_534f0222676992be"></a>
## `mp_cmp_d`

сравнить с одной цифрой

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `mp_digit` | Одноразрядное число для сравнения с длинным целым. † |

**Тип результата LMX:** `mp_ord`.

```c
mp_ord mp_cmp_d ( const mp_int * a , mp_digit b ) MP_WUR
```

**Нативный результат:** `mp_ord`.

**Форма вызова [`mp_cmp_d`](../number.lm2#L1931):**

```lm2
number\bigint\libtommath\cmp_d(input_a input_b)
```

<details>
<summary>Подробности из документации библиотеки</summary>

сравнить цифру

</details>

**Реализация C:** [bn_mp_cmp_d.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cmp_d.c&lang=ru#line-7)

Источник: [bn_mp_cmp_d.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cmp_d.c&lang=ru#line-6) · [tommath.h:509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-509) · [Адаптер LMX: number.lm2:1923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1923) · [tommath.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-510) · [Адаптер LMX: number.lm2:1923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1923)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_9c6423daf619404a"></a>
## `mp_cmp_mag`

сравнить |а| до |b|

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_ord`.

```c
mp_ord mp_cmp_mag ( const mp_int * a , const mp_int * b ) MP_WUR
```

**Нативный результат:** `mp_ord`.

**Форма вызова [`mp_cmp_mag`](../number.lm2#L3148):**

```lm2
number\bigint\libtommath\cmp_mag(input_a input_b)
```

<details>
<summary>Подробности из документации библиотеки</summary>

сравнить величину двух целых чисел (без знака)

</details>

**Реализация C:** [bn_mp_cmp_mag.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cmp_mag.c&lang=ru#line-7)

Источник: [bn_mp_cmp_mag.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cmp_mag.c&lang=ru#line-6) · [tommath.h:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-480) · [Адаптер LMX: number.lm2:3134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3134) · [tommath.h:481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-481) · [Адаптер LMX: number.lm2:3134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3134)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_9670897f3a7aa1e7"></a>
## `mp_cnt_lsb`

Подсчитывает количество младших разрядов, которые равны нулю перед первым нулевым bit.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `int`.

```c
int mp_cnt_lsb ( const mp_int * a ) MP_WUR
```

**Нативный результат:** `int`.

**Форма вызова [`mp_cnt_lsb`](../number.lm2#L3017):**

```lm2
number\bigint\libtommath\cnt_lsb(input_a)
```

**Реализация C:** [bn_mp_cnt_lsb.c:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cnt_lsb.c&lang=ru#line-11)

Источник: [bn_mp_cnt_lsb.c:10](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cnt_lsb.c&lang=ru#line-10) · [tommath.h:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-420) · [Адаптер LMX: number.lm2:3011](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3011) · [tommath.h:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-421) · [Адаптер LMX: number.lm2:3011](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3011)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_43aee53d3bdb5673"></a>
## `mp_complement`

b = ~a (побитовое нет, два дополнения)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_complement ( const mp_int * a , mp_int * b ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_complement`](../number.lm2#L2331):**

```lm2
number\bigint\libtommath\complement(input_a input_b)
```

<details>
<summary>Подробности из документации библиотеки</summary>

б = ~а

</details>

**Реализация C:** [bn_mp_complement.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_complement.c&lang=ru#line-7)

Источник: [bn_mp_complement.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_complement.c&lang=ru#line-6) · [tommath.h:462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-462) · [Адаптер LMX: number.lm2:2316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2316) · [tommath.h:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-463) · [Адаптер LMX: number.lm2:2316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2316)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_f505c364daa01929"></a>
## `mp_copy`

копия, б = а

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_copy ( const mp_int * a , mp_int * b ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_copy`](../number.lm2#L2338):**

```lm2
number\bigint\libtommath\copy(input_a input_b)
```

**Реализация C:** [bn_mp_copy.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_copy.c&lang=ru#line-7)

Источник: [bn_mp_copy.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_copy.c&lang=ru#line-6) · [tommath.h:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-363) · [Адаптер LMX: number.lm2:2316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2316) · [tommath.h:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-364) · [Адаптер LMX: number.lm2:2316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2316)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_4bbad46bb4a08c8e"></a>
## `mp_count_bits`

---> преобразование системы счисления <---

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `int`.

```c
int mp_count_bits ( const mp_int * a ) MP_WUR
```

**Нативный результат:** `int`.

**Форма вызова [`mp_count_bits`](../number.lm2#L3023):**

```lm2
number\bigint\libtommath\count_bits(input_a)
```

<details>
<summary>Подробности из документации библиотеки</summary>

возвращает количество bit в int

</details>

**Реализация C:** [bn_mp_count_bits.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_count_bits.c&lang=ru#line-7)

Источник: [bn_mp_count_bits.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_count_bits.c&lang=ru#line-6) · [tommath.h:730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-730) · [Адаптер LMX: number.lm2:3011](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3011) · [tommath.h:731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-731) · [Адаптер LMX: number.lm2:3011](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3011)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_4f3c05bc6a799252"></a>
## `mp_decr`

Уменьшите "a" на единицу, например "a--". Меняет ввод!

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_decr ( mp_int * a ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_decr`](../number.lm2#L3159):**

```lm2
number\bigint\libtommath\decr(input_a)
```

<a id="worked-capi_4f3c05bc6a799252"></a>
**Пример на LMX · `mp_decr`**

Соберём входные данные для `decr` в одном описании метода.

```lm2
ReadDecr:
    @number\bigint\libtommath\mp_int: a
    return: number\bigint\libtommath\mp_err
    run:
        return: number\bigint\libtommath\decr(a)
```

При вызове `run` получим значение типа `mp_err`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [bn_mp_decr.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_decr.c&lang=ru#line-7)

Источник: [bn_mp_decr.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_decr.c&lang=ru#line-6) · [tommath.h:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-504) · [Адаптер LMX: number.lm2:3153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3153) · [tommath.h:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-505) · [Адаптер LMX: number.lm2:3153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3153)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_c19155abc8c40dd9"></a>
## `mp_div`

a/b => cb + d == а

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `c` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `d` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_div ( const mp_int * a , const mp_int * b , mp_int * c , mp_int * d ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_div`](../number.lm2#L2218):**

```lm2
number\bigint\libtommath\div(input_a input_b input_c input_d)
```

**Реализация C — варианты исходников:** [bn_mp_div.c:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div.c&lang=ru#line-9) · [bn_mp_div.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div.c&lang=ru#line-86)

Источник: [tommath.h:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-495) · [Адаптер LMX: number.lm2:2208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2208) · [tommath.h:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-496) · [Адаптер LMX: number.lm2:2208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2208)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_64a128886b35665d"></a>
## `mp_div_2`

б = а/2

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_div_2 ( const mp_int * a , mp_int * b ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_div_2`](../number.lm2#L2345):**

```lm2
number\bigint\libtommath\div_2(input_a input_b)
```

**Реализация C:** [bn_mp_div_2.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div_2.c&lang=ru#line-7)

Источник: [bn_mp_div_2.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div_2.c&lang=ru#line-6) · [tommath.h:402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-402) · [Адаптер LMX: number.lm2:2316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2316) · [tommath.h:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-403) · [Адаптер LMX: number.lm2:2316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2316)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_d587a1e8459aa0f1"></a>
## `mp_div_2d`

c = a / 2**b, реализовано как c = a >> b

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `int` | Число двоичных разрядов для сдвига либо сохранения в операции со степенью двух. † |
| `c` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `d` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_div_2d ( const mp_int * a , int b , mp_int * c , mp_int * d ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_div_2d`](../number.lm2#L1918):**

```lm2
number\bigint\libtommath\div_2d(input_a input_b input_c input_d)
```

<details>
<summary>Подробности из документации библиотеки</summary>

сдвиг вправо на определенное количество bit (сохраните частное в c, необязательный остаток в d)

</details>

**Реализация C:** [bn_mp_div_2d.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div_2d.c&lang=ru#line-7)

Источник: [bn_mp_div_2d.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div_2d.c&lang=ru#line-6) · [tommath.h:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-399) · [Адаптер LMX: number.lm2:1907](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1907) · [tommath.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-400) · [Адаптер LMX: number.lm2:1907](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1907)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_3f7d19478fbf95a1"></a>
## `mp_div_3`

а/3 => 3c + d == а

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `c` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `d` | `@mp_digit` | Место для записи одноразрядного остатка целочисленного деления. † |

```c
MP_DEPRECATED ( mp_div_d ) mp_err mp_div_3 ( const mp_int * a , mp_int * c , mp_digit * d ) MP_WUR
```

**Нативный результат:** `MP_DEPRECATED ( mp_div_d ) mp_err`.

**Форма вызова `mp_div_3`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [bn_deprecated.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-78)

Источник: [tommath.h:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-405) · [Описание LMX: base_libtommath.lmx:84](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-84) · [tommath.h:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-406) · [Описание LMX: base_libtommath.lmx:84](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-84)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_23b30b0685478908"></a>
## `mp_div_d`

a/b => cb + d == а

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `mp_digit` | Одноразрядный делитель. † |
| `c` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `d` | `@mp_digit` | Место для записи одноразрядного остатка целочисленного деления. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_div_d ( const mp_int * a , mp_digit b , mp_int * c , mp_digit * d ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_div_d`](../number.lm2#L1994):**

```lm2
number\bigint\libtommath\div_d(input_a input_b input_c input_d)
```

<details>
<summary>Подробности из документации библиотеки</summary>

деление одной цифры (на основе процедуры из MPI)

</details>

**Реализация C:** [bn_mp_div_d.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div_d.c&lang=ru#line-7)

Источник: [bn_mp_div_d.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div_d.c&lang=ru#line-6) · [tommath.h:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-521) · [Адаптер LMX: number.lm2:1982](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1982) · [tommath.h:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-522) · [Адаптер LMX: number.lm2:1982](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1982)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_1fcb3bc6774ec982"></a>
## `mp_dr_is_modulus`

возвращает 1, если a является допустимым модулем DR

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_bool`.

```c
mp_bool mp_dr_is_modulus ( const mp_int * a ) MP_WUR
```

**Нативный результат:** `mp_bool`.

**Форма вызова [`mp_dr_is_modulus`](../number.lm2#L3063):**

```lm2
number\bigint\libtommath\dr_is_modulus(input_a)
```

<details>
<summary>Подробности из документации библиотеки</summary>

определяет, является ли число действительным модулем DR

</details>

**Реализация C:** [bn_mp_dr_is_modulus.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_dr_is_modulus.c&lang=ru#line-7)

Источник: [bn_mp_dr_is_modulus.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_dr_is_modulus.c&lang=ru#line-6) · [tommath.h:608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-608) · [Адаптер LMX: number.lm2:3057](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3057) · [tommath.h:609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-609) · [Адаптер LMX: number.lm2:3057](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3057)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_9978f7ce57f85710"></a>
## `mp_dr_reduce`

уменьшает по модулю n, используя method уменьшенного основания

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `n` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `k` | `mp_digit` | Ранее вычисленная константа редукции для того же модуля. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_dr_reduce ( mp_int * x , const mp_int * n , mp_digit k ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_dr_reduce`](../number.lm2#L2747):**

```lm2
number\bigint\libtommath\dr_reduce(input_x input_n input_k)
```

<details>
<summary>Подробности из документации библиотеки</summary>

уменьшите "x" по модулю "n", используя алгоритм уменьшенного основания.

На основе алгоритма из статьи

"Generating Efficient Primes for Discrete Log Cryptosystems" Чхэ Хун Лим, Пиль Джун Ли, POSTECH Лаборатории информационных исследований

Модуль должен иметь специальный format [см. руководство]

Был изменен для использования вместо него алгоритма 7.10 из книги LTM.

Входной сигнал x должен находиться в диапазоне 0 <= x <= (n-1)**2

</details>

**Реализация C:** [bn_mp_dr_reduce.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_dr_reduce.c&lang=ru#line-20)

Источник: [bn_mp_dr_reduce.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_dr_reduce.c&lang=ru#line-6) · [tommath.h:614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-614) · [Адаптер LMX: number.lm2:2737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2737) · [tommath.h:615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-615) · [Адаптер LMX: number.lm2:2737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2737)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_9ad190ad064b1d0c"></a>
## `mp_dr_setup`

устанавливает значение "d", необходимое для mp_dr_reduce

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `d` | `@mp_digit` | Место для записи заранее вычисляемой константы модульной редукции для заданного модуля. † |

```c
void mp_dr_setup ( const mp_int * a , mp_digit * d )
```

**Нативный результат:** `void`.

**Форма вызова [`mp_dr_setup`](../number.lm2#L2298):**

```lm2
number\bigint\libtommath\dr_setup(input_a input_d)
```

<details>
<summary>Подробности из документации библиотеки</summary>

определяет значение настройки

</details>

**Реализация C:** [bn_mp_dr_setup.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_dr_setup.c&lang=ru#line-7)

Источник: [bn_mp_dr_setup.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_dr_setup.c&lang=ru#line-6) · [tommath.h:611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-611) · [Адаптер LMX: number.lm2:2290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2290) · [tommath.h:612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-612) · [Адаптер LMX: number.lm2:2290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2290)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_55f02c9fae6fb6c6"></a>
## `mp_error_to_string`

error code в string char*

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `code` | `mp_err` | Код состояния LibTomMath, для которого требуется поясняющая строка. † |

**Тип результата LMX:** `const: @char`.

```c
const char * mp_error_to_string ( mp_err code ) MP_WUR
```

**Нативный результат:** `const char *`.

**Форма вызова [`mp_error_to_string`](../number.lm2#L2925):**

```lm2
number\bigint\libtommath\error_to_string(input_code)
```

<details>
<summary>Подробности из документации библиотеки</summary>

вернуть string char * для заданного кода

</details>

**Реализация C:** [bn_mp_error_to_string.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_error_to_string.c&lang=ru#line-7)

Источник: [bn_mp_error_to_string.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_error_to_string.c&lang=ru#line-6) · [tommath.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-263) · [Адаптер LMX: number.lm2:2919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2919) · [tommath.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-264) · [Адаптер LMX: number.lm2:2919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2919)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_91fa7c0c1f9a25a4"></a>
## `mp_exch`

поменять два целых числа

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

```c
void mp_exch ( mp_int * a , mp_int * b )
```

**Нативный результат:** `void`.

**Форма вызова [`mp_exch`](../number.lm2#L3208):**

```lm2
number\bigint\libtommath\exch(input_a input_b)
```

<details>
<summary>Подробности из документации библиотеки</summary>

поменяйте местами элементы двух целых чисел, в тех случаях, когда вы не можете просто поменять местами pointer mp_int.

</details>

**Реализация C:** [bn_mp_exch.c:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_exch.c&lang=ru#line-9)

Источник: [bn_mp_exch.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_exch.c&lang=ru#line-6) · [tommath.h:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-279) · [Адаптер LMX: number.lm2:3202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3202) · [tommath.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-280) · [Адаптер LMX: number.lm2:3202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3202)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_0fc6532b84edda47"></a>
## `mp_export`

экспортировать двоичные данные

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rop` | `@` | Буфер для упакованного представления длинного целого. † |
| `countp` | `@size_t` | Место для записи количества сформированных упакованных слов. † |
| `order` | `int` | Порядок значимости упакованных слов: старшее либо младшее слово первым. † |
| `size` | `size_t` | Размер одного упакованного внешнего слова в байтах. † |
| `endian` | `int` | Порядок байтов внутри каждого упакованного внешнего слова. † |
| `nails` | `size_t` | Число неиспользуемых старших битов каждого упакованного внешнего слова. † |
| `op` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

```c
MP_DEPRECATED ( mp_pack ) mp_err mp_export ( void * rop , size_t * countp , int order , size_t size , int endian , size_t nails , const mp_int * op ) MP_WUR
```

**Нативный результат:** `MP_DEPRECATED ( mp_pack ) mp_err`.

**Форма вызова `mp_export`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [bn_deprecated.c:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-367)

Источник: [tommath.h:373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-373) · [Описание LMX: base_libtommath.lmx:91](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-91) · [tommath.h:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-374) · [Описание LMX: base_libtommath.lmx:91](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-91)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_e51991dbf753d87d"></a>
## `mp_expt_d`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `mp_digit` | Неотрицательный целый показатель степени; 2expt использует основание два, остальные варианты — переданное длинное целое. † |
| `c` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

```c
MP_DEPRECATED ( mp_expt_n ) mp_err mp_expt_d ( const mp_int * a , mp_digit b , mp_int * c ) MP_WUR
```

**Нативный результат:** `MP_DEPRECATED ( mp_expt_n ) mp_err`.

**Форма вызова `mp_expt_d`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [bn_deprecated.c:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-244)

Источник: [tommath.h:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-560) · [Описание LMX: base_libtommath.lmx:92](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-92)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_faa180432200c00b"></a>
## `mp_expt_d_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `mp_digit` | Неотрицательный целый показатель степени; 2expt использует основание два, остальные варианты — переданное длинное целое. † |
| `c` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `fast` | `int` | Устаревший параметр выбора алгоритма, сохранённый для совместимости API; закреплённая реализация явно его игнорирует. † |

```c
MP_DEPRECATED ( mp_expt_n ) mp_err mp_expt_d_ex ( const mp_int * a , mp_digit b , mp_int * c , int fast ) MP_WUR
```

**Нативный результат:** `MP_DEPRECATED ( mp_expt_n ) mp_err`.

**Форма вызова `mp_expt_d_ex`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [bn_deprecated.c:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-234)

Источник: [tommath.h:561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-561) · [Описание LMX: base_libtommath.lmx:93](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-93) · [bn_deprecated.c:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-234) · [bn_deprecated.c:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-262)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_a780d15b3d001aeb"></a>
## `mp_expt_n`

с = а**б

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `int` | Неотрицательный целый показатель степени; 2expt использует основание два, остальные варианты — переданное длинное целое. † |
| `c` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_expt_n ( const mp_int * a , int b , mp_int * c ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_expt_n`](../number.lm2#L1870):**

```lm2
number\bigint\libtommath\expt_n(input_a input_b input_c)
```

<details>
<summary>Подробности из документации библиотеки</summary>

вычислить c = a**b, используя алгоритм умножения на квадрат

</details>

**Реализация C:** [bn_mp_expt_n.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_expt_n.c&lang=ru#line-7)

Источник: [bn_mp_expt_n.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_expt_n.c&lang=ru#line-6) · [tommath.h:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-557) · [Адаптер LMX: number.lm2:1859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1859) · [tommath.h:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-558) · [Адаптер LMX: number.lm2:1859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1859)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_e96d4cc438076720"></a>
## `mp_expt_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `uint32_t` | Неотрицательный целый показатель степени; 2expt использует основание два, остальные варианты — переданное длинное целое. † |
| `c` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

```c
MP_DEPRECATED ( mp_expt_n ) mp_err mp_expt_u32 ( const mp_int * a , uint32_t b , mp_int * c ) MP_WUR
```

**Нативный результат:** `MP_DEPRECATED ( mp_expt_n ) mp_err`.

**Форма вызова `mp_expt_u32`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [bn_deprecated.c:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-253)

Источник: [tommath.h:559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-559) · [Описание LMX: base_libtommath.lmx:95](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-95)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_5d958ebb15a49453"></a>
## `mp_exptmod`

Y = G**X (мод. P)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `G` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `X` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `P` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `Y` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_exptmod ( const mp_int * G , const mp_int * X , const mp_int * P , mp_int * Y ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_exptmod`](../number.lm2#L2028):**

```lm2
number\bigint\libtommath\exptmod(input_G input_X input_P input_Y)
```

<details>
<summary>Подробности из документации библиотеки</summary>

это function оболочки, которая вызывает либо нормальную function, либо function Montgomery exptmod.  Первоначально вызов кода Монтгомери был встроен в обычную function, но это тратило много места в stack впустую (поскольку 99% времени вызова кода Монтгомери)

</details>

**Реализация C:** [bn_mp_exptmod.c:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_exptmod.c&lang=ru#line-11)

Источник: [bn_mp_exptmod.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_exptmod.c&lang=ru#line-6) · [tommath.h:635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-635) · [Адаптер LMX: number.lm2:2018](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2018) · [tommath.h:636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-636) · [Адаптер LMX: number.lm2:2018](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2018)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_cf3d22fd7e46915b"></a>
## `mp_exteuclid`

выдает такое значение, что U1*a + U2*b = U3

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `U1` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `U2` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `U3` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_exteuclid ( const mp_int * a , const mp_int * b , mp_int * U1 , mp_int * U2 , mp_int * U3 ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_exteuclid`](../number.lm2#L2234):**

```lm2
number\bigint\libtommath\exteuclid(input_a input_b input_U1 input_U2 input_U3)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Расширенный евклидов алгоритм (a, b) дает a*u1 + b*u2 = u3

</details>

**Реализация C:** [bn_mp_exteuclid.c:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_exteuclid.c&lang=ru#line-9)

Источник: [bn_mp_exteuclid.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_exteuclid.c&lang=ru#line-6) · [tommath.h:547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-547) · [Адаптер LMX: number.lm2:2223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2223) · [tommath.h:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-548) · [Адаптер LMX: number.lm2:2223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2223)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_608cf2ee02bed00d"></a>
## `mp_fread`

прочитать bigint из файлового stream в ASCII

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `radix` | `int` | Основание системы счисления для преобразования числа. † |
| `stream` | `@FILE` | Файловый поток C, используемый операцией. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_fread ( mp_int * a , int radix , FILE * stream ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_fread`](../number.lm2#L2630):**

```lm2
number\bigint\libtommath\fread(input_a input_radix input_stream)
```

**Реализация C:** [bn_mp_fread.c:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_fread.c&lang=ru#line-8)

Источник: [bn_mp_fread.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_fread.c&lang=ru#line-7) · [tommath.h:759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-759) · [Адаптер LMX: number.lm2:2620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2620)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_426a4324c0e76b23"></a>
## `mp_from_sbin`

чтение ячейки со знаком, обратный порядок byte, первый byte 0==положительный или 1==отрицательный

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `buf` | `const: @uchar` | Входные байты, кодирующие знаковое либо беззнаковое длинное целое. † |
| `size` | `size_t` | Длина входного двоичного представления в байтах. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_from_sbin ( mp_int * a , const unsigned char * buf , size_t size ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_from_sbin`](../number.lm2#L2460):**

```lm2
number\bigint\libtommath\from_sbin(input_a input_buf input_size)
```

**Реализация C:** [bn_mp_from_sbin.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_from_sbin.c&lang=ru#line-7)

Источник: [bn_mp_from_sbin.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_from_sbin.c&lang=ru#line-6) · [tommath.h:749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-749) · [Адаптер LMX: number.lm2:2450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2450)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_09b55f04473abaa4"></a>
## `mp_from_ubin`

читает unsigned array char, предполагает, что старший бит сохраняется первым [с прямым порядком байтов]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `buf` | `const: @uchar` | Входные байты, кодирующие знаковое либо беззнаковое длинное целое. † |
| `size` | `size_t` | Длина входного двоичного представления в байтах. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_from_ubin ( mp_int * a , const unsigned char * buf , size_t size ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_from_ubin`](../number.lm2#L2468):**

```lm2
number\bigint\libtommath\from_ubin(input_a input_buf input_size)
```

**Реализация C:** [bn_mp_from_ubin.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_from_ubin.c&lang=ru#line-7)

Источник: [bn_mp_from_ubin.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_from_ubin.c&lang=ru#line-6) · [tommath.h:745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-745) · [Адаптер LMX: number.lm2:2450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2450)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_925a00adad70bbc7"></a>
## `mp_fwrite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `radix` | `int` | Основание системы счисления для преобразования числа. † |
| `stream` | `@FILE` | Файловый поток C, используемый операцией. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_fwrite ( const mp_int * a , int radix , FILE * stream ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_fwrite`](../number.lm2#L1808):**

```lm2
number\bigint\libtommath\fwrite(input_a input_radix input_stream)
```

**Реализация C:** [bn_mp_fwrite.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_fwrite.c&lang=ru#line-7)

Источник: [tommath.h:760](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-760) · [Адаптер LMX: number.lm2:1799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1799)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_957948db98088987"></a>
## `mp_gcd`

в = (а, б)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `c` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_gcd ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_gcd`](../number.lm2#L2126):**

```lm2
number\bigint\libtommath\gcd(input_a input_b input_c)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Наибольший общий делитель с использованием двоичного method.

</details>

**Реализация C:** [bn_mp_gcd.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_gcd.c&lang=ru#line-7)

Источник: [bn_mp_gcd.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_gcd.c&lang=ru#line-6) · [tommath.h:544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-544) · [Адаптер LMX: number.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2101) · [tommath.h:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-545) · [Адаптер LMX: number.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2101)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Наибольший общий делитель](https://ru.wikipedia.org/wiki/%D0%9D%D0%B0%D0%B8%D0%B1%D0%BE%D0%BB%D1%8C%D1%88%D0%B8%D0%B9_%D0%BE%D0%B1%D1%89%D0%B8%D0%B9_%D0%B4%D0%B5%D0%BB%D0%B8%D1%82%D0%B5%D0%BB%D1%8C) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_32cab9aadde67e17"></a>
## `mp_get_bit`

Проверяет bit в позиции b и возвращает MP_YES, если bit равен 1, MP_NO , если это 0, и MP_VAL в случае ошибки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `int` | Позиция проверяемого бита, начиная с нуля. † |

```c
MP_DEPRECATED ( s_mp_get_bit ) int mp_get_bit ( const mp_int * a , int b ) MP_WUR
```

**Нативный результат:** `MP_DEPRECATED ( s_mp_get_bit ) int`.

**Форма вызова `mp_get_bit`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [bn_deprecated.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-7)

Источник: [tommath.h:444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-444) · [Описание LMX: base_libtommath.lmx:103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-103) · [tommath.h:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-448) · [Описание LMX: base_libtommath.lmx:103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-103)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_7bb8b38fbbb2da64"></a>
## `mp_get_double`

получить и установить дубли

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `double`.

```c
double mp_get_double ( const mp_int * a ) MP_WUR
```

**Нативный результат:** `double`.

**Форма вызова [`mp_get_double`](../number.lm2#L3007):**

```lm2
number\bigint\libtommath\get_double(input_a)
```

**Реализация C:** [bn_mp_get_double.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_double.c&lang=ru#line-6)

Источник: [tommath.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-300) · [Адаптер LMX: number.lm2:3001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3001) · [tommath.h:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-301) · [Адаптер LMX: number.lm2:3001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3001)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_e7123a0906c409f3"></a>
## `mp_get_i32`

получить integer, установить integer и инициализировать integer (int32_t)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `int32_t`.

```c
int32_t mp_get_i32 ( const mp_int * a ) MP_WUR
```

**Нативный результат:** `int32_t`.

**Форма вызова [`mp_get_i32`](../number.lm2#L3033):**

```lm2
number\bigint\libtommath\get_i32(input_a)
```

**Реализация через макрос:** [bn_mp_get_i32.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_i32.c&lang=ru#line-6) · [тело макроса: tommath_private.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-302) · [Адаптер LMX: number.lm2:3027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3027)

Источник: [tommath.h:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-304) · [Адаптер LMX: number.lm2:3027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3027) · [tommath.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-305) · [Адаптер LMX: number.lm2:3027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3027)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_c9350ec5cc24ef65"></a>
## `mp_get_i64`

получить integer, установить integer и инициализировать integer (int64_t)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `int64_t`.

```c
int64_t mp_get_i64 ( const mp_int * a ) MP_WUR
```

**Нативный результат:** `int64_t`.

**Форма вызова [`mp_get_i64`](../number.lm2#L3043):**

```lm2
number\bigint\libtommath\get_i64(input_a)
```

**Реализация через макрос:** [bn_mp_get_i64.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_i64.c&lang=ru#line-6) · [тело макроса: tommath_private.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-302) · [Адаптер LMX: number.lm2:3037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3037)

Источник: [tommath.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-314) · [Адаптер LMX: number.lm2:3037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3037) · [tommath.h:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-315) · [Адаптер LMX: number.lm2:3037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3037)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_08da9e5ced56110e"></a>
## `mp_get_int`

получить integer, установить integer и инициализировать integer (устарело)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

```c
MP_DEPRECATED ( mp_get_mag_u32 / mp_get_u32 ) unsigned long mp_get_int ( const mp_int * a ) MP_WUR
```

**Нативный результат:** `MP_DEPRECATED ( mp_get_mag_u32 / mp_get_u32 ) unsigned long`.

**Форма вызова `mp_get_int`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [bn_deprecated.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-179)

Источник: [tommath.h:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-354) · [Описание LMX: base_libtommath.lmx:107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-107) · [tommath.h:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-355) · [Описание LMX: base_libtommath.lmx:107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-107)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_067256a088606b31"></a>
## `mp_get_l`

получить integer, установить integer (длинное)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `long`.

```c
long mp_get_l ( const mp_int * a ) MP_WUR
```

**Нативный результат:** `long`.

**Форма вызова [`mp_get_l`](../number.lm2#L3053):**

```lm2
number\bigint\libtommath\get_l(input_a)
```

**Реализация через макрос:** [bn_mp_get_l.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_l.c&lang=ru#line-6) · [тело макроса: tommath_private.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-302) · [Адаптер LMX: number.lm2:3047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3047)

Источник: [tommath.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-330) · [Адаптер LMX: number.lm2:3047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3047) · [tommath.h:331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-331) · [Адаптер LMX: number.lm2:3047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3047)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_98c2e1e97bce49da"></a>
## `mp_get_ll`

получить integer, установить integer (длинное длинное)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

```c
MP_DEPRECATED ( mp_get_i64 ) long long mp_get_ll ( const mp_int * a ) MP_WUR
```

**Нативный результат:** `MP_DEPRECATED ( mp_get_i64 ) long long`.

**Форма вызова `mp_get_ll`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация через макрос:** [bn_deprecated.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-197) · [тело макроса: tommath_private.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-302) · [Описание LMX: base_libtommath.lmx:109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-109)

Источник: [tommath.h:340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-340) · [Описание LMX: base_libtommath.lmx:109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-109) · [tommath.h:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-341) · [Описание LMX: base_libtommath.lmx:109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-109)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_e22a4119a07b9d1e"></a>
## `mp_get_long`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

```c
MP_DEPRECATED ( mp_get_mag_ul / mp_get_ul ) unsigned long mp_get_long ( const mp_int * a ) MP_WUR
```

**Нативный результат:** `MP_DEPRECATED ( mp_get_mag_ul / mp_get_ul ) unsigned long`.

**Форма вызова `mp_get_long`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [bn_deprecated.c:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-185)

Источник: [tommath.h:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-356) · [Описание LMX: base_libtommath.lmx:110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-110)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_d8e24dc8034caa63"></a>
## `mp_get_long_long`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

```c
MP_DEPRECATED ( mp_get_mag_u64 / mp_get_u64 ) unsigned long long mp_get_long_long ( const mp_int * a ) MP_WUR
```

**Нативный результат:** `MP_DEPRECATED ( mp_get_mag_u64 / mp_get_u64 ) unsigned long long`.

**Форма вызова `mp_get_long_long`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [bn_deprecated.c:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-191)

Источник: [tommath.h:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-357) · [Описание LMX: base_libtommath.lmx:111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-111)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_2981800eef7812b1"></a>
## `mp_get_mag_u32`

получить величину

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `uint32_t`.

```c
uint32_t mp_get_mag_u32 ( const mp_int * a ) MP_WUR
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`mp_get_mag_u32`](../number.lm2#L3112):**

```lm2
number\bigint\libtommath\get_mag_u32(input_a)
```

**Реализация через макрос:** [bn_mp_get_mag_u32.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_mag_u32.c&lang=ru#line-6) · [тело макроса: tommath_private.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-289) · [Адаптер LMX: number.lm2:3106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3106)

Источник: [tommath.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-324) · [Адаптер LMX: number.lm2:3106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3106) · [tommath.h:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-325) · [Адаптер LMX: number.lm2:3106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3106)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_7f39d6886f66be56"></a>
## `mp_get_mag_u64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `uint64_t`.

```c
uint64_t mp_get_mag_u64 ( const mp_int * a ) MP_WUR
```

**Нативный результат:** `uint64_t`.

**Форма вызова [`mp_get_mag_u64`](../number.lm2#L3121):**

```lm2
number\bigint\libtommath\get_mag_u64(input_a)
```

**Реализация через макрос:** [bn_mp_get_mag_u64.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_mag_u64.c&lang=ru#line-6) · [тело макроса: tommath_private.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-289) · [Адаптер LMX: number.lm2:3116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3116)

Источник: [tommath.h:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-326) · [Адаптер LMX: number.lm2:3116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3116)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_1c72f443e540b268"></a>
## `mp_get_mag_ul`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `ulong`.

```c
unsigned long mp_get_mag_ul ( const mp_int * a ) MP_WUR
```

**Нативный результат:** `unsigned long`.

**Форма вызова [`mp_get_mag_ul`](../number.lm2#L3130):**

```lm2
number\bigint\libtommath\get_mag_ul(input_a)
```

**Реализация через макрос:** [bn_mp_get_mag_ul.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_mag_ul.c&lang=ru#line-6) · [тело макроса: tommath_private.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-289) · [Адаптер LMX: number.lm2:3125](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3125)

Источник: [tommath.h:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-327) · [Адаптер LMX: number.lm2:3125](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3125)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_80db944468b6045c"></a>
## `mp_get_mag_ull`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

```c
MP_DEPRECATED ( mp_get_mag_u64 ) unsigned long long mp_get_mag_ull ( const mp_int * a ) MP_WUR
```

**Нативный результат:** `MP_DEPRECATED ( mp_get_mag_u64 ) unsigned long long`.

**Форма вызова `mp_get_mag_ull`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация через макрос:** [bn_deprecated.c:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-200) · [тело макроса: tommath_private.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-289) · [Описание LMX: base_libtommath.lmx:115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-115)

Источник: [tommath.h:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-328) · [Описание LMX: base_libtommath.lmx:115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-115)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_07adb676375e08b3"></a>
## `mp_grow`

вырастить int до заданного размера

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `size` | `int` | Требуемая вместимость во внутренних разрядах mp_digit. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_grow ( mp_int * a , int size ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_grow`](../number.lm2#L2505):**

```lm2
number\bigint\libtommath\grow(input_a input_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

расти по мере необходимости

</details>

**Реализация C:** [bn_mp_grow.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_grow.c&lang=ru#line-7)

Источник: [bn_mp_grow.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_grow.c&lang=ru#line-6) · [tommath.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-285) · [Адаптер LMX: number.lm2:2497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2497) · [tommath.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-286) · [Адаптер LMX: number.lm2:2497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2497)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_c6f34384de7490a4"></a>
## `mp_import`

импортировать двоичные данные

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rop` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `count` | `size_t` | Число упакованных входных слов для импорта. † |
| `order` | `int` | Порядок значимости упакованных слов: старшее либо младшее слово первым. † |
| `size` | `size_t` | Размер одного упакованного внешнего слова в байтах. † |
| `endian` | `int` | Порядок байтов внутри каждого упакованного внешнего слова. † |
| `nails` | `size_t` | Число неиспользуемых старших битов каждого упакованного внешнего слова. † |
| `op` | `const: @` | Исходное представление длинного целого упакованными словами. † |

```c
MP_DEPRECATED ( mp_unpack ) mp_err mp_import ( mp_int * rop , size_t count , int order , size_t size , int endian , size_t nails , const void * op ) MP_WUR
```

**Нативный результат:** `MP_DEPRECATED ( mp_unpack ) mp_err`.

**Форма вызова `mp_import`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [bn_deprecated.c:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-360)

Источник: [tommath.h:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-377) · [Описание LMX: base_libtommath.lmx:121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-121) · [tommath.h:378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-378) · [Описание LMX: base_libtommath.lmx:121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-121)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_1f7658d910c8c9ee"></a>
## `mp_incr`

Увеличьте "a" на единицу, например "a++". Меняет ввод!

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_incr ( mp_int * a ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_incr`](../number.lm2#L3165):**

```lm2
number\bigint\libtommath\incr(input_a)
```

**Реализация C:** [bn_mp_incr.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_incr.c&lang=ru#line-7)

Источник: [bn_mp_incr.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_incr.c&lang=ru#line-6) · [tommath.h:501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-501) · [Адаптер LMX: number.lm2:3153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3153) · [tommath.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-502) · [Адаптер LMX: number.lm2:3153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3153)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_cb2a6d9bbfc3fddf"></a>
## `mp_init`

инициализировать большое число

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_init ( mp_int * a ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_init`](../number.lm2#L3171):**

```lm2
number\bigint\libtommath\init(input_a)
```

<details>
<summary>Подробности из документации библиотеки</summary>

инициализировать новый mp_int

</details>

**Реализация C:** [bn_mp_init.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init.c&lang=ru#line-7)

Источник: [bn_mp_init.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init.c&lang=ru#line-6) · [tommath.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-267) · [Адаптер LMX: number.lm2:3153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3153) · [tommath.h:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-268) · [Адаптер LMX: number.lm2:3153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3153)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_53d36f2f4c60e9fb"></a>
## `mp_init_copy`

инициализации и копии, a = b

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_init_copy ( mp_int * a , const mp_int * b ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_init_copy`](../number.lm2#L2689):**

```lm2
number\bigint\libtommath\init_copy(input_a input_b)
```

<details>
<summary>Подробности из документации библиотеки</summary>

создает "a", а затем копирует в него b

</details>

**Реализация C:** [bn_mp_init_copy.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_copy.c&lang=ru#line-7)

Источник: [bn_mp_init_copy.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_copy.c&lang=ru#line-6) · [tommath.h:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-366) · [Адаптер LMX: number.lm2:2681](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2681) · [tommath.h:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-367) · [Адаптер LMX: number.lm2:2681](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2681)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_8a5a7cf8d76bf5f0"></a>
## `mp_init_i32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `int32_t` | Нативное числовое значение для записи в длинное целое. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_init_i32 ( mp_int * a , int32_t b ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_init_i32`](../number.lm2#L2555):**

```lm2
number\bigint\libtommath\init_i32(input_a input_b)
```

**Реализация через макрос:** [bn_mp_init_i32.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_i32.c&lang=ru#line-6) · [тело макроса: tommath_private.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-278) · [Адаптер LMX: number.lm2:2548](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2548)

Источник: [tommath.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-307) · [Адаптер LMX: number.lm2:2548](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2548)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_91a9cbdd4e4e1854"></a>
## `mp_init_i64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `int64_t` | Нативное числовое значение для записи в длинное целое. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_init_i64 ( mp_int * a , int64_t b ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_init_i64`](../number.lm2#L2577):**

```lm2
number\bigint\libtommath\init_i64(input_a input_b)
```

**Реализация через макрос:** [bn_mp_init_i64.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_i64.c&lang=ru#line-6) · [тело макроса: tommath_private.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-278) · [Адаптер LMX: number.lm2:2570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2570)

Источник: [tommath.h:317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-317) · [Адаптер LMX: number.lm2:2570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2570)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_dc50ad3b4609725e"></a>
## `mp_init_l`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `long` | Нативное числовое значение для записи в длинное целое. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_init_l ( mp_int * a , long b ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_init_l`](../number.lm2#L2642):**

```lm2
number\bigint\libtommath\init_l(input_a input_b)
```

**Реализация через макрос:** [bn_mp_init_l.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_l.c&lang=ru#line-6) · [тело макроса: tommath_private.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-278) · [Адаптер LMX: number.lm2:2635](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2635)

Источник: [tommath.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-333) · [Адаптер LMX: number.lm2:2635](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2635)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_599af3be7720a827"></a>
## `mp_init_ll`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `longlong` | Нативное числовое значение для записи в длинное целое. † |

```c
MP_DEPRECATED ( mp_init_i64 ) mp_err mp_init_ll ( mp_int * a , long long b ) MP_WUR
```

**Нативный результат:** `MP_DEPRECATED ( mp_init_i64 ) mp_err`.

**Форма вызова `mp_init_ll`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация через макрос:** [bn_deprecated.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-203) · [тело макроса: tommath_private.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-278) · [Описание LMX: base_libtommath.lmx:128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-128)

Источник: [tommath.h:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-343) · [Описание LMX: base_libtommath.lmx:128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-128)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_d55bf0188cd67d83"></a>
## `mp_init_multi`

инициализировать серию argument, завершающуюся нулем

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mp` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_init_multi ( mp_int * mp , ... ) MP_NULL_TERMINATED MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова `mp_init_multi`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [bn_mp_init_multi.c:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_multi.c&lang=ru#line-8)

Источник: [tommath.h:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-273) · [Описание LMX: base_libtommath.lmx:129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-129) · [tommath.h:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-274) · [Описание LMX: base_libtommath.lmx:129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-129)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_3db1938bde4a60f0"></a>
## `mp_init_set`

инициализировать и установить цифру

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `mp_digit` | Нативное числовое значение для записи в длинное целое. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_init_set ( mp_int * a , mp_digit b ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_init_set`](../number.lm2#L2665):**

```lm2
number\bigint\libtommath\init_set(input_a input_b)
```

**Реализация C:** [bn_mp_init_set.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_set.c&lang=ru#line-7)

Источник: [bn_mp_init_set.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_set.c&lang=ru#line-6) · [tommath.h:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-352) · [Адаптер LMX: number.lm2:2657](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2657)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_31a7332a96b2a366"></a>
## `mp_init_set_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `ulong` | Нативное числовое значение для записи в длинное целое. † |

```c
MP_DEPRECATED ( mp_init_ul ) mp_err mp_init_set_int ( mp_int * a , unsigned long b ) MP_WUR
```

**Нативный результат:** `MP_DEPRECATED ( mp_init_ul ) mp_err`.

**Форма вызова `mp_init_set_int`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [bn_deprecated.c:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-152)

Источник: [tommath.h:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-361) · [Описание LMX: base_libtommath.lmx:131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-131)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_e5ca473c67c58de4"></a>
## `mp_init_size`

инициализировать заданное количество цифр

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `size` | `int` | Требуемая вместимость во внутренних разрядах mp_digit. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_init_size ( mp_int * a , int size ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_init_size`](../number.lm2#L2512):**

```lm2
number\bigint\libtommath\init_size(input_a input_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

инициализировать mp_init для заданного размера

</details>

**Реализация C:** [bn_mp_init_size.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_size.c&lang=ru#line-7)

Источник: [bn_mp_init_size.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_size.c&lang=ru#line-6) · [tommath.h:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-288) · [Адаптер LMX: number.lm2:2497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2497) · [tommath.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-289) · [Адаптер LMX: number.lm2:2497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2497)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_f47b19ba33c66943"></a>
## `mp_init_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `uint32_t` | Нативное числовое значение для записи в длинное целое. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_init_u32 ( mp_int * a , uint32_t b ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_init_u32`](../number.lm2#L2809):**

```lm2
number\bigint\libtommath\init_u32(input_a input_b)
```

**Реализация через макрос:** [bn_mp_init_u32.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_u32.c&lang=ru#line-6) · [тело макроса: tommath_private.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-278) · [Адаптер LMX: number.lm2:2802](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2802)

Источник: [tommath.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-312) · [Адаптер LMX: number.lm2:2802](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2802)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_63dfcf291fca99f5"></a>
## `mp_init_u64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `uint64_t` | Нативное числовое значение для записи в длинное целое. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_init_u64 ( mp_int * a , uint64_t b ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_init_u64`](../number.lm2#L2832):**

```lm2
number\bigint\libtommath\init_u64(input_a input_b)
```

**Реализация через макрос:** [bn_mp_init_u64.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_u64.c&lang=ru#line-6) · [тело макроса: tommath_private.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-278) · [Адаптер LMX: number.lm2:2825](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2825)

Источник: [tommath.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-322) · [Адаптер LMX: number.lm2:2825](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2825)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_dfffac776edb1703"></a>
## `mp_init_ul`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `ulong` | Нативное числовое значение для записи в длинное целое. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_init_ul ( mp_int * a , unsigned long b ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_init_ul`](../number.lm2#L2855):**

```lm2
number\bigint\libtommath\init_ul(input_a input_b)
```

**Реализация через макрос:** [bn_mp_init_ul.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_ul.c&lang=ru#line-6) · [тело макроса: tommath_private.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-278) · [Адаптер LMX: number.lm2:2848](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2848)

Источник: [tommath.h:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-338) · [Адаптер LMX: number.lm2:2848](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2848)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_c355d766de326d31"></a>
## `mp_init_ull`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `ulonglong` | Нативное числовое значение для записи в длинное целое. † |

```c
MP_DEPRECATED ( mp_init_u64 ) mp_err mp_init_ull ( mp_int * a , unsigned long long b ) MP_WUR
```

**Нативный результат:** `MP_DEPRECATED ( mp_init_u64 ) mp_err`.

**Форма вызова `mp_init_ull`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация через макрос:** [bn_deprecated.c:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-209) · [тело макроса: tommath_private.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-278) · [Описание LMX: base_libtommath.lmx:136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-136)

Источник: [tommath.h:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-348) · [Описание LMX: base_libtommath.lmx:136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-136)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_2c63e5d25bbf9a8d"></a>
## `mp_invmod`

c = 1/a (мод b)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `c` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_invmod ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_invmod`](../number.lm2#L2134):**

```lm2
number\bigint\libtommath\invmod(input_a input_b input_c)
```

<details>
<summary>Подробности из документации библиотеки</summary>

hac 14.61, стр. 608

</details>

**Реализация C:** [bn_mp_invmod.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_invmod.c&lang=ru#line-7)

Источник: [bn_mp_invmod.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_invmod.c&lang=ru#line-6) · [tommath.h:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-541) · [Адаптер LMX: number.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2101) · [tommath.h:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-542) · [Адаптер LMX: number.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2101)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Обратное по модулю число](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D0%BE%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E_%D1%87%D0%B8%D1%81%D0%BB%D0%BE) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_3cb3a209ffa2e9ec"></a>
## `mp_is_square`

число квадратное?

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `ret` | `@mp_bool` | Место для результата проверки, является ли входное целое точным квадратом. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_is_square ( const mp_int * arg , mp_bool * ret ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_is_square`](../number.lm2#L2272):**

```lm2
number\bigint\libtommath\is_square(input_arg input_ret)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Сохраните ненулевое значение для возврата, если arg квадратное, и ноль, если нет.

</details>

**Реализация C:** [bn_mp_is_square.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_is_square.c&lang=ru#line-29)

Источник: [bn_mp_is_square.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_is_square.c&lang=ru#line-28) · [tommath.h:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-578) · [Адаптер LMX: number.lm2:2264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2264) · [tommath.h:579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-579) · [Адаптер LMX: number.lm2:2264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2264)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_61830b6d38b9039d"></a>
## `mp_iseven`

---> Основные манипуляции <---

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_bool`.

```c
mp_bool mp_iseven ( const mp_int * a ) MP_WUR
```

**Нативный результат:** `mp_bool`.

**Форма вызова [`mp_iseven`](../number.lm2#L3069):**

```lm2
number\bigint\libtommath\iseven(input_a)
```

**Реализация C:** [bn_mp_iseven.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_iseven.c&lang=ru#line-6)

Источник: [tommath.h:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-291) · [Адаптер LMX: number.lm2:3057](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3057) · [tommath.h:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-293) · [Адаптер LMX: number.lm2:3057](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3057)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_d7e4ae3a77aee60e"></a>
## `mp_isodd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_bool`.

```c
mp_bool mp_isodd ( const mp_int * a ) MP_WUR
```

**Нативный результат:** `mp_bool`.

**Форма вызова [`mp_isodd`](../number.lm2#L3074):**

```lm2
number\bigint\libtommath\isodd(input_a)
```

**Реализация C:** [bn_mp_isodd.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_isodd.c&lang=ru#line-6)

Источник: [tommath.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-294) · [Адаптер LMX: number.lm2:3057](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3057)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_07e0ef36e514c2ef"></a>
## `mp_jacobi`

вычисляет Якоби c = (a | n) (или Лежандра, если b простое число)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `n` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `c` | `@int` | Место для символа Якоби или Кронекера — целого из {-1,0,1}. † |

```c
MP_DEPRECATED ( mp_kronecker ) mp_err mp_jacobi ( const mp_int * a , const mp_int * n , int * c ) MP_WUR
```

**Нативный результат:** `MP_DEPRECATED ( mp_kronecker ) mp_err`.

**Форма вызова `mp_jacobi`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [bn_deprecated.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-16)

Источник: [tommath.h:581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-581) · [Описание LMX: base_libtommath.lmx:143](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-143) · [tommath.h:582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-582) · [Описание LMX: base_libtommath.lmx:143](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-143)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_fad1032de6d70a03"></a>
## `mp_kronecker`

вычисляет символ Кронекера c = (a | p) (как jacobi(), но с {a,p} в Z

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `p` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `c` | `@int` | Место для символа Якоби или Кронекера — целого из {-1,0,1}. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_kronecker ( const mp_int * a , const mp_int * p , int * c ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_kronecker`](../number.lm2#L2074):**

```lm2
number\bigint\libtommath\kronecker(input_a input_p input_c)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Символ Кронекера (a|p) Простая реализация алгоритма 1.4.10  в Анри Коэне: "A Course in Computational Algebraic Number Theory"

{cohen2013course, title={Курс вычислительной алгебраической теории чисел}, автор={Коэн, Анри}, том={138}, год={2013}, издатель={Springer Science \& Business Media} }

</details>

**Реализация C:** [bn_mp_kronecker.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_kronecker.c&lang=ru#line-20)

Источник: [bn_mp_kronecker.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_kronecker.c&lang=ru#line-7) · [tommath.h:584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-584) · [Адаптер LMX: number.lm2:2065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2065) · [tommath.h:585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-585) · [Адаптер LMX: number.lm2:2065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2065)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_fb359c2124716241"></a>
## `mp_lcm`

c = [a, b] или (a*b)/(a, b)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `c` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_lcm ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_lcm`](../number.lm2#L2142):**

```lm2
number\bigint\libtommath\lcm(input_a input_b input_c)
```

<details>
<summary>Подробности из документации библиотеки</summary>

вычисляет наименьшее общее кратное как |a*b|/(a, b)

</details>

**Реализация C:** [bn_mp_lcm.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_lcm.c&lang=ru#line-7)

Источник: [bn_mp_lcm.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_lcm.c&lang=ru#line-6) · [tommath.h:550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-550) · [Адаптер LMX: number.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2101) · [tommath.h:551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-551) · [Адаптер LMX: number.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2101)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Наименьшее общее кратное](https://ru.wikipedia.org/wiki/%D0%9D%D0%B0%D0%B8%D0%BC%D0%B5%D0%BD%D1%8C%D1%88%D0%B5%D0%B5_%D0%BE%D0%B1%D1%89%D0%B5%D0%B5_%D0%BA%D1%80%D0%B0%D1%82%D0%BD%D0%BE%D0%B5) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_d5b4081c9fd2e24d"></a>
## `mp_log_n`

integer логарифм по основанию integer

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `base` | `int` | Основание целочисленного логарифма. † |
| `c` | `@int` | Место для целочисленного логарифма длинного целого. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_log_n ( const mp_int * a , int base , int * c ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_log_n`](../number.lm2#L1823):**

```lm2
number\bigint\libtommath\log_n(input_a input_base input_c)
```

**Реализация C:** [bn_mp_log_n.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_log_n.c&lang=ru#line-6)

Источник: [tommath.h:553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-553) · [Адаптер LMX: number.lm2:1813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1813) · [tommath.h:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-554) · [Адаптер LMX: number.lm2:1813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1813)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_77d4ecf2485fd4db"></a>
## `mp_log_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `base` | `uint32_t` | Основание целочисленного логарифма. † |
| `c` | `@uint32_t` | Место для целочисленного логарифма длинного целого. † |

```c
MP_DEPRECATED ( mp_log_n ) mp_err mp_log_u32 ( const mp_int * a , uint32_t base , uint32_t * c ) MP_WUR
```

**Нативный результат:** `MP_DEPRECATED ( mp_log_n ) mp_err`.

**Форма вызова `mp_log_u32`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [bn_deprecated.c:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-221)

Источник: [tommath.h:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-555) · [Описание LMX: base_libtommath.lmx:147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-147)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_b09432b6bd8cbebd"></a>
## `mp_lshd`

сдвиг влево на цифры "b"

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `int` | Число целых внутренних разрядов mp_digit для сдвига. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_lshd ( mp_int * a , int b ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_lshd`](../number.lm2#L2524):**

```lm2
number\bigint\libtommath\lshd(input_a input_b)
```

<details>
<summary>Подробности из документации библиотеки</summary>

сдвиг влево на определенное количество цифр

</details>

**Реализация C:** [bn_mp_lshd.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_lshd.c&lang=ru#line-7)

Источник: [bn_mp_lshd.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_lshd.c&lang=ru#line-6) · [tommath.h:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-396) · [Адаптер LMX: number.lm2:2516](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2516) · [tommath.h:397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-397) · [Адаптер LMX: number.lm2:2516](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2516)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_3eefdf9ddf1279f9"></a>
## `mp_mod`

c = a mod b, 0 <= c < b

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `c` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_mod ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_mod`](../number.lm2#L2150):**

```lm2
number\bigint\libtommath\mod(input_a input_b input_c)
```

<details>
<summary>Подробности из документации библиотеки</summary>

c = a mod b, 0 <= c < b, если b > 0, b < c <= 0, если b < 0

</details>

**Реализация C:** [bn_mp_mod.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mod.c&lang=ru#line-7)

Источник: [bn_mp_mod.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mod.c&lang=ru#line-6) · [tommath.h:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-498) · [Адаптер LMX: number.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2101) · [tommath.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-499) · [Адаптер LMX: number.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2101)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_9134862c7215b2b2"></a>
## `mp_mod_2d`

c = мод 2**b

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `int` | Число двоичных разрядов для сдвига либо сохранения в операции со степенью двух. † |
| `c` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_mod_2d ( const mp_int * a , int b , mp_int * c ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_mod_2d`](../number.lm2#L1878):**

```lm2
number\bigint\libtommath\mod_2d(input_a input_b input_c)
```

<details>
<summary>Подробности из документации библиотеки</summary>

вычислить значение мод. 2**b

</details>

**Реализация C:** [bn_mp_mod_2d.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mod_2d.c&lang=ru#line-7)

Источник: [bn_mp_mod_2d.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mod_2d.c&lang=ru#line-6) · [tommath.h:414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-414) · [Адаптер LMX: number.lm2:1859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1859) · [tommath.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-415) · [Адаптер LMX: number.lm2:1859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1859)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_244c199681f044b3"></a>
## `mp_mod_d`

c = a mod b, 0 <= c < b

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `mp_digit` | Одноразрядный модуль. † |
| `c` | `@mp_digit` | Место для записи одноразрядного остатка целочисленного деления. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_mod_d ( const mp_int * a , mp_digit b , mp_digit * c ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_mod_d`](../number.lm2#L1946):**

```lm2
number\bigint\libtommath\mod_d(input_a input_b input_c)
```

**Реализация C:** [bn_mp_mod_d.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mod_d.c&lang=ru#line-6)

Источник: [tommath.h:524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-524) · [Адаптер LMX: number.lm2:1936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1936) · [tommath.h:525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-525) · [Адаптер LMX: number.lm2:1936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1936)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_266cc35cff4714bc"></a>
## `mp_montgomery_calc_normalization`

вычисляет a = B**n mod b без деления и умножения, что полезно для нормализации чисел в системе Монтгомери.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_montgomery_calc_normalization ( mp_int * a , const mp_int * b ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_montgomery_calc_normalization`](../number.lm2#L2697):**

```lm2
number\bigint\libtommath\montgomery_calc_normalization(input_a input_b)
```

<details>
<summary>Подробности из документации библиотеки</summary>

сдвигается с вычитанием, когда результат больше b.

method немного модифицирован для безусловного сдвига B чуть ниже ведущего bit b.  Это экономит много прецизионного переключения передач.

</details>

**Реализация C:** [bn_mp_montgomery_calc_normalization.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_montgomery_calc_normalization.c&lang=ru#line-12)

Источник: [bn_mp_montgomery_calc_normalization.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_montgomery_calc_normalization.c&lang=ru#line-6) · [tommath.h:600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-600) · [Адаптер LMX: number.lm2:2681](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2681) · [tommath.h:603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-603) · [Адаптер LMX: number.lm2:2681](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2681)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_b5f6805170af69c2"></a>
## `mp_montgomery_reduce`

вычисляет x/R == x (mod N) с помощью сокращения Монтгомери

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `n` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `rho` | `mp_digit` | Ранее вычисленная константа редукции для того же модуля. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_montgomery_reduce ( mp_int * x , const mp_int * n , mp_digit rho ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_montgomery_reduce`](../number.lm2#L2733):**

```lm2
number\bigint\libtommath\montgomery_reduce(input_x input_n input_rho)
```

<details>
<summary>Подробности из документации библиотеки</summary>

вычисляет xR**-1 == x (модуль N) с помощью сокращения Монтгомери

</details>

**Реализация C:** [bn_mp_montgomery_reduce.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_montgomery_reduce.c&lang=ru#line-7)

Источник: [bn_mp_montgomery_reduce.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_montgomery_reduce.c&lang=ru#line-6) · [tommath.h:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-605) · [Адаптер LMX: number.lm2:2723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2723) · [tommath.h:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-606) · [Адаптер LMX: number.lm2:2723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2723)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_049ed31fad62616e"></a>
## `mp_montgomery_setup`

настраивает редукцию Монтгомери

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `rho` | `@mp_digit` | Место для записи заранее вычисляемой константы модульной редукции для заданного модуля. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_montgomery_setup ( const mp_int * n , mp_digit * rho ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_montgomery_setup`](../number.lm2#L2311):**

```lm2
number\bigint\libtommath\montgomery_setup(input_n input_rho)
```

<details>
<summary>Подробности из документации библиотеки</summary>

настраивает функцию сокращения Монтгомери

</details>

**Реализация C:** [bn_mp_montgomery_setup.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_montgomery_setup.c&lang=ru#line-7)

Источник: [bn_mp_montgomery_setup.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_montgomery_setup.c&lang=ru#line-6) · [tommath.h:597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-597) · [Адаптер LMX: number.lm2:2302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2302) · [tommath.h:598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-598) · [Адаптер LMX: number.lm2:2302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2302)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_36b2e2a232e5145c"></a>
## `mp_mul`

в = а * б

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `c` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_mul ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_mul`](../number.lm2#L2158):**

```lm2
number\bigint\libtommath\mul(input_a input_b input_c)
```

<details>
<summary>Подробности из документации библиотеки</summary>

умножение высокого уровня (обрабатывает знак)

</details>

**Реализация C:** [bn_mp_mul.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul.c&lang=ru#line-7)

Источник: [bn_mp_mul.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul.c&lang=ru#line-6) · [tommath.h:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-489) · [Адаптер LMX: number.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2101) · [tommath.h:490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-490) · [Адаптер LMX: number.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2101)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_486af8a475fa80f7"></a>
## `mp_mul_2`

б = а*2

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_mul_2 ( const mp_int * a , mp_int * b ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_mul_2`](../number.lm2#L2352):**

```lm2
number\bigint\libtommath\mul_2(input_a input_b)
```

**Реализация C:** [bn_mp_mul_2.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul_2.c&lang=ru#line-7)

Источник: [bn_mp_mul_2.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul_2.c&lang=ru#line-6) · [tommath.h:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-411) · [Адаптер LMX: number.lm2:2316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2316) · [tommath.h:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-412) · [Адаптер LMX: number.lm2:2316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2316)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_20dda597d58ddc90"></a>
## `mp_mul_2d`

c = a * 2**b, реализовано как c = a << b

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `int` | Число двоичных разрядов для сдвига либо сохранения в операции со степенью двух. † |
| `c` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_mul_2d ( const mp_int * a , int b , mp_int * c ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_mul_2d`](../number.lm2#L1886):**

```lm2
number\bigint\libtommath\mul_2d(input_a input_b input_c)
```

<details>
<summary>Подробности из документации библиотеки</summary>

сдвиг влево на определенное количество bit

</details>

**Реализация C:** [bn_mp_mul_2d.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul_2d.c&lang=ru#line-7)

Источник: [bn_mp_mul_2d.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul_2d.c&lang=ru#line-6) · [tommath.h:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-408) · [Адаптер LMX: number.lm2:1859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1859) · [tommath.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-409) · [Адаптер LMX: number.lm2:1859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1859)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_e80714d0610555ea"></a>
## `mp_mul_d`

в = а * б

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `mp_digit` | Одноразрядный множитель. † |
| `c` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_mul_d ( const mp_int * a , mp_digit b , mp_int * c ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_mul_d`](../number.lm2#L1969):**

```lm2
number\bigint\libtommath\mul_d(input_a input_b input_c)
```

<details>
<summary>Подробности из документации библиотеки</summary>

умножить на цифру

</details>

**Реализация C:** [bn_mp_mul_d.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul_d.c&lang=ru#line-7)

Источник: [bn_mp_mul_d.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul_d.c&lang=ru#line-6) · [tommath.h:518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-518) · [Адаптер LMX: number.lm2:1951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1951) · [tommath.h:519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-519) · [Адаптер LMX: number.lm2:1951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1951)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_b3cc9f9592b75f54"></a>
## `mp_mulmod`

d = a * b (модуль c)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `c` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `d` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_mulmod ( const mp_int * a , const mp_int * b , const mp_int * c , mp_int * d ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_mulmod`](../number.lm2#L2051):**

```lm2
number\bigint\libtommath\mulmod(input_a input_b input_c input_d)
```

**Реализация C:** [bn_mp_mulmod.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mulmod.c&lang=ru#line-7)

Источник: [bn_mp_mulmod.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mulmod.c&lang=ru#line-6) · [tommath.h:535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-535) · [Адаптер LMX: number.lm2:2032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2032) · [tommath.h:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-536) · [Адаптер LMX: number.lm2:2032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2032)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_d91ded948cc87e45"></a>
## `mp_n_root`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `mp_digit` | Положительная степень вычисляемого целочисленного корня. † |
| `c` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

```c
MP_DEPRECATED ( mp_root_n ) mp_err mp_n_root ( const mp_int * a , mp_digit b , mp_int * c ) MP_WUR
```

**Нативный результат:** `MP_DEPRECATED ( mp_root_n ) mp_err`.

**Форма вызова `mp_n_root`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [bn_deprecated.c:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-272)

Источник: [tommath.h:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-569) · [Описание LMX: base_libtommath.lmx:161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-161)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_c0e5e0c8808e062d"></a>
## `mp_n_root_ex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `mp_digit` | Положительная степень вычисляемого целочисленного корня. † |
| `c` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `fast` | `int` | Устаревший параметр выбора алгоритма, сохранённый для совместимости API; закреплённая реализация явно его игнорирует. † |

```c
MP_DEPRECATED ( mp_root_n ) mp_err mp_n_root_ex ( const mp_int * a , mp_digit b , mp_int * c , int fast ) MP_WUR
```

**Нативный результат:** `MP_DEPRECATED ( mp_root_n ) mp_err`.

**Форма вызова `mp_n_root_ex`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [bn_deprecated.c:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-262)

Источник: [tommath.h:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-570) · [Описание LMX: base_libtommath.lmx:162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-162) · [bn_deprecated.c:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-234) · [bn_deprecated.c:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-262)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_500cb103e5b222ac"></a>
## `mp_neg`

б = -а

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_neg ( const mp_int * a , mp_int * b ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_neg`](../number.lm2#L2359):**

```lm2
number\bigint\libtommath\neg(input_a input_b)
```

**Реализация C:** [bn_mp_neg.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_neg.c&lang=ru#line-7)

Источник: [bn_mp_neg.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_neg.c&lang=ru#line-6) · [tommath.h:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-471) · [Адаптер LMX: number.lm2:2316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2316) · [tommath.h:472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-472) · [Адаптер LMX: number.lm2:2316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2316)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_3681e4c001570eff"></a>
## `mp_or`

два дополнения или

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `c` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_or ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_or`](../number.lm2#L2166):**

```lm2
number\bigint\libtommath\or(input_a input_b input_c)
```

**Реализация C:** [bn_mp_or.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_or.c&lang=ru#line-7)

Источник: [bn_mp_or.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_or.c&lang=ru#line-6) · [tommath.h:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-456) · [Адаптер LMX: number.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2101)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Битовая операция](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D1%82%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%BF%D0%B5%D1%80%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_c27f9d4f1a89b30f"></a>
## `mp_pack`

на основе GMP mpz_export. см. http://gmplib.org/manual/Integer-Import-and-Export.html

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rop` | `@` | Буфер для упакованного представления длинного целого. † |
| `maxcount` | `size_t` | Вместимость rop в упакованных выходных словах. † |
| `written` | `@size_t` | Место для записи количества сформированных упакованных слов. † |
| `order` | `mp_order` | Порядок значимости упакованных слов: старшее либо младшее слово первым. † |
| `size` | `size_t` | Размер одного упакованного внешнего слова в байтах. † |
| `endian` | `mp_endian` | Порядок байтов внутри каждого упакованного внешнего слова. † |
| `nails` | `size_t` | Число неиспользуемых старших битов каждого упакованного внешнего слова. † |
| `op` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_pack ( void * rop , size_t maxcount , size_t * written , mp_order order , size_t size , mp_endian endian , size_t nails , const mp_int * op ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_pack`](../number.lm2#L1794):**

```lm2
number\bigint\libtommath\pack(input_rop input_maxcount input_written input_order input_size input_endian input_nails input_op)
```

**Реализация C:** [bn_mp_pack.c:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_pack.c&lang=ru#line-9)

Источник: [bn_mp_pack.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_pack.c&lang=ru#line-6) · [tommath.h:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-388) · [Адаптер LMX: number.lm2:1774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1774)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_83901ec919793590"></a>
## `mp_pack_count`

упаковать двоичные данные

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `nails` | `size_t` | Число неиспользуемых старших битов каждого упакованного внешнего слова. † |
| `size` | `size_t` | Размер одного упакованного внешнего слова в байтах. † |

**Тип результата LMX:** `size_t`.

```c
size_t mp_pack_count ( const mp_int * a , size_t nails , size_t size ) MP_WUR
```

**Нативный результат:** `size_t`.

**Форма вызова [`mp_pack_count`](../number.lm2#L2430):**

```lm2
number\bigint\libtommath\pack_count(input_a input_nails input_size)
```

**Реализация C:** [bn_mp_pack_count.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_pack_count.c&lang=ru#line-6)

Источник: [tommath.h:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-386) · [Адаптер LMX: number.lm2:2421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2421) · [tommath.h:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-387) · [Адаптер LMX: number.lm2:2421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2421)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_c0a71bb2daac7a72"></a>
## `mp_prime_fermat`

выполняет один тест Ферма "a" с использованием базы "b". Устанавливает результат 0, если составной, или 1, если вероятно простое число.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `result` | `@mp_bool` | Место для результата проверки вероятной простоты. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_prime_fermat ( const mp_int * a , const mp_int * b , mp_bool * result ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_prime_fermat`](../number.lm2#L2088):**

```lm2
number\bigint\libtommath\prime_fermat(input_a input_b input_result)
```

<details>
<summary>Подробности из документации библиотеки</summary>

выполняет один тест Ферма.

Если бы "a" было простым, то b**a == b (mod a), поскольку порядок мультипликативной подгруппы был бы phi(a) = a-1.  Это означает, что это будет то же самое, что b**(a mod (a-1)) == b**1 == b (mod a).

Устанавливает результат в 1, если сравнение выполнено, или в ноль в противном случае.

</details>

**Реализация C:** [bn_mp_prime_fermat.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_fermat.c&lang=ru#line-14)

Источник: [bn_mp_prime_fermat.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_fermat.c&lang=ru#line-6) · [tommath.h:654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-654) · [Адаптер LMX: number.lm2:2079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2079) · [tommath.h:657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-657) · [Адаптер LMX: number.lm2:2079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2079)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Тест простоты](https://ru.wikipedia.org/wiki/%D0%A2%D0%B5%D1%81%D1%82_%D0%BF%D1%80%D0%BE%D1%81%D1%82%D0%BE%D1%82%D1%8B) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_78856e9a69c32405"></a>
## `mp_prime_frobenius_underwood`

выполняет один тест Фробениуса "a", как описано Полом Андервудом. Устанавливает результат 0, если составной, или 1, если вероятно простое число.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `N` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `result` | `@mp_bool` | Место для результата проверки вероятной простоты. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_prime_frobenius_underwood ( const mp_int * N , mp_bool * result ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_prime_frobenius_underwood`](../number.lm2#L2248):**

```lm2
number\bigint\libtommath\prime_frobenius_underwood(input_N input_result)
```

<details>
<summary>Подробности из документации библиотеки</summary>

уровень положительного решения (2^16)-1 = (a+4)*(2*a+5)
TODO: Оба значения меньше N^(1/4),  пришлось бы использовать вместо a bigint, но любые числа, превышающие примерно 120, уже настолько редки, что их можно игнорировать и все еще получают достаточно псевдопростых чисел.
Но это по-прежнему ограничение набора доступных псевдопростых чисел, что делает эту реализацию менее безопасной при автономном использовании.

</details>

**Реализация C:** [bn_mp_prime_frobenius_underwood.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_frobenius_underwood.c&lang=ru#line-26)

Источник: [bn_mp_prime_frobenius_underwood.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_frobenius_underwood.c&lang=ru#line-13) · [tommath.h:674](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-674) · [Адаптер LMX: number.lm2:2239](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2239) · [tommath.h:677](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-677) · [Адаптер LMX: number.lm2:2239](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2239)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Тест простоты](https://ru.wikipedia.org/wiki/%D0%A2%D0%B5%D1%81%D1%82_%D0%BF%D1%80%D0%BE%D1%81%D1%82%D0%BE%D1%82%D1%8B) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_3643562065c28013"></a>
## `mp_prime_is_divisible`

result=1, если a делится на одно из первых простых чисел PRIME_SIZE

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `result` | `@mp_bool` | Место для результата проверки делимости кандидата на малое пробное простое число. † |

```c
MP_DEPRECATED ( mp_prime_is_prime ) mp_err mp_prime_is_divisible ( const mp_int * a , mp_bool * result ) MP_WUR
```

**Нативный результат:** `MP_DEPRECATED ( mp_prime_is_prime ) mp_err`.

**Форма вызова `mp_prime_is_divisible`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [bn_deprecated.c:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-215)

Источник: [tommath.h:651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-651) · [Описание LMX: base_libtommath.lmx:169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-169) · [tommath.h:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-652) · [Описание LMX: base_libtommath.lmx:169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-169)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Тест простоты](https://ru.wikipedia.org/wiki/%D0%A2%D0%B5%D1%81%D1%82_%D0%BF%D1%80%D0%BE%D1%81%D1%82%D0%BE%D1%82%D1%8B) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_641289b3554a64c4"></a>
## `mp_prime_is_prime`

выполняет t случайных раундов Миллера-Рабина на "a" дополнительно к базам 2 и 3.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `t` | `int` | Заданное число или режим раундов вероятностной проверки простоты. † |
| `result` | `@mp_bool` | Место для результата проверки вероятной простоты. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_prime_is_prime ( const mp_int * a , int t , mp_bool * result ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_prime_is_prime`](../number.lm2#L1854):**

```lm2
number\bigint\libtommath\prime_is_prime(input_a input_t input_result)
```

<details>
<summary>Подробности из документации библиотеки</summary>

выполняет t случайных раундов Миллера-Рабина на "a" дополнительно к базам 2 и 3. Также выполняет начальное сито пробного деления. Определяет, является ли "a" простым числом с вероятностью ошибки не более (1/4)**t). Во время компиляции доступны как сильный тест Лукаса-Селфриджа для завершения теста BPSW, так и отдельный тест Фробениуса. При t<0 выполняется детерминированный тест для простых чисел до 318665857834031151167461. С t<13 (abs(t)-13) дополнительные тесты с последовательными маленькими простыми числами выполняются, начиная с 43. Соответствует ли Fips 186.4, если вызывается с t, вычисленным mp_prime_rabin_miller_trials();

Устанавливает результат в 1, если вероятно простое число, 0 в противном случае.

</details>

**Реализация C:** [bn_mp_prime_is_prime.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_is_prime.c&lang=ru#line-17)

Источник: [tommath.h:679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-679) · [Адаптер LMX: number.lm2:1842](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1842) · [tommath.h:693](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-693) · [Адаптер LMX: number.lm2:1842](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1842)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Тест простоты](https://ru.wikipedia.org/wiki/%D0%A2%D0%B5%D1%81%D1%82_%D0%BF%D1%80%D0%BE%D1%81%D1%82%D0%BE%D1%82%D1%8B) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_016e56216d0bc901"></a>
## `mp_prime_miller_rabin`

выполняет один тест Миллера-Рабина "a" с использованием базы "b". Устанавливает результат 0, если составной, или 1, если вероятно простое число.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `result` | `@mp_bool` | Место для результата проверки вероятной простоты. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_prime_miller_rabin ( const mp_int * a , const mp_int * b , mp_bool * result ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_prime_miller_rabin`](../number.lm2#L2096):**

```lm2
number\bigint\libtommath\prime_miller_rabin(input_a input_b input_result)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Тест Миллера-Рабина от "a" до основания "b", как описано в HAC, стр. 139 Алгоритм 4.24

Устанавливает результат 0, если он определенно составной, или 1, если он, вероятно, простой.
В случайном порядке вероятность ошибки не превышает 1/4 , а зачастую и намного ниже.

</details>

**Реализация C:** [bn_mp_prime_miller_rabin.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_miller_rabin.c&lang=ru#line-13)

Источник: [bn_mp_prime_miller_rabin.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_miller_rabin.c&lang=ru#line-6) · [tommath.h:659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-659) · [Адаптер LMX: number.lm2:2079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2079) · [tommath.h:662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-662) · [Адаптер LMX: number.lm2:2079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2079)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Тест простоты](https://ru.wikipedia.org/wiki/%D0%A2%D0%B5%D1%81%D1%82_%D0%BF%D1%80%D0%BE%D1%81%D1%82%D0%BE%D1%82%D1%8B) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_1b4d6b38da939111"></a>
## `mp_prime_next_prime`

находит следующее простое число после числа "a", используя "t" испытания Миллера-Рабина.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `t` | `int` | Заданное число или режим раундов вероятностной проверки простоты. † |
| `bbs_style` | `int` | Ненулевое значение требует простое, сравнимое с 3 по модулю 4. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_prime_next_prime ( mp_int * a , int t , int bbs_style ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_prime_next_prime`](../number.lm2#L2601):**

```lm2
number\bigint\libtommath\prime_next_prime(input_a input_t input_bbs_style)
```

<details>
<summary>Подробности из документации библиотеки</summary>

bbs_style = 1  означает, что штрих должен соответствовать модулю 3 4.

</details>

**Реализация C:** [bn_mp_prime_next_prime.c:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_next_prime.c&lang=ru#line-11)

Источник: [bn_mp_prime_next_prime.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_next_prime.c&lang=ru#line-6) · [tommath.h:695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-695) · [Адаптер LMX: number.lm2:2592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2592) · [tommath.h:700](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-700) · [Адаптер LMX: number.lm2:2592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2592)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Тест простоты](https://ru.wikipedia.org/wiki/%D0%A2%D0%B5%D1%81%D1%82_%D0%BF%D1%80%D0%BE%D1%81%D1%82%D0%BE%D1%82%D1%8B) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_b86a2b9115a978ef"></a>
## `mp_prime_rabin_miller_trials`

Это дает [для заданного размера bit] необходимое количество попыток, при котором Миллер-Рабин дает вероятность отказа ниже, чем 2^-96.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `size` | `int` | Размер кандидата в простые числа в битах. † |

**Тип результата LMX:** `int`.

```c
int mp_prime_rabin_miller_trials ( int size ) MP_WUR
```

**Нативный результат:** `int`.

**Пример LMX:**

```lm2
number\bigint\libtommath\prime_rabin_miller_trials(2048)
```

Ожидаемый результат — `6`.

**Форма вызова [`mp_prime_rabin_miller_trials`](../number.lm2#L1769):**

```lm2
number\bigint\libtommath\prime_rabin_miller_trials(input_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

возвращает количество попыток RM, необходимых для заданного размера bit.

</details>

**Реализация C:** [bn_mp_prime_rabin_miller_trials.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_rabin_miller_trials.c&lang=ru#line-32)

Источник: [bn_mp_prime_rabin_miller_trials.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_rabin_miller_trials.c&lang=ru#line-31) · [tommath.h:664](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-664) · [Адаптер LMX: number.lm2:1762](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1762) · [tommath.h:667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-667) · [Адаптер LMX: number.lm2:1762](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1762)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Тест простоты](https://ru.wikipedia.org/wiki/%D0%A2%D0%B5%D1%81%D1%82_%D0%BF%D1%80%D0%BE%D1%81%D1%82%D0%BE%D1%82%D1%8B) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_0946b56af6bba175"></a>
## `mp_prime_rand`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `t` | `int` | Заданное число или режим раундов вероятностной проверки простоты. † |
| `size` | `int` | Размер кандидата в простые числа в битах. † |
| `flags` | `int` | Ограничения генерации простого, например безопасное простое либо сравнимость с тремя по модулю четыре. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_prime_rand ( mp_int * a , int t , int size , int flags ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_prime_rand`](../number.lm2#L2615):**

```lm2
number\bigint\libtommath\prime_rand(input_a input_t input_size input_flags)
```

**Реализация C:** [bn_mp_prime_rand.c:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_rand.c&lang=ru#line-139)

Источник: [tommath.h:728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-728) · [Адаптер LMX: number.lm2:2606](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2606)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Тест простоты](https://ru.wikipedia.org/wiki/%D0%A2%D0%B5%D1%81%D1%82_%D0%BF%D1%80%D0%BE%D1%81%D1%82%D0%BE%D1%82%D1%8B) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_0363f1f66d54e477"></a>
## `mp_prime_random_ex`

создает действительно случайное простое число заданного размера (в bit),

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `t` | `int` | Заданное число или режим раундов вероятностной проверки простоты. † |
| `size` | `int` | Размер кандидата в простые числа в битах. † |
| `flags` | `int` | Ограничения генерации простого, например безопасное простое либо сравнимость с тремя по модулю четыре. † |
| `cb` | `private_mp_prime_callback` | Callback, поставляющий случайные байты для генерации кандидатов в простые. † |
| `dat` | `@` | Прикладной контекст, передаваемый callback случайных байтов. † |

```c
MP_DEPRECATED ( mp_prime_rand ) mp_err mp_prime_random_ex ( mp_int * a , int t , int size , int flags , private_mp_prime_callback cb , void * dat ) MP_WUR
```

**Нативный результат:** `MP_DEPRECATED ( mp_prime_rand ) mp_err`.

**Форма вызова `mp_prime_random_ex`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

<details>
<summary>Подробности из документации библиотеки</summary>

flag следующие:

MP_PRIME_BBS — сделать простое число соответствующим 3 mod 4
MP_PRIME_SAFE     - убедиться, что (p-1)/2  также является простым числом (подразумевается, что MP_PRIME_BBS)
MP_PRIME_2MSB_ON  -  сделать второй старший bit единицей)

Вам необходимо предоставить callback, который заполняет buffer случайными byte.  "dat" — это parameter, который вы можете передать callback (например, состояние или что-то в этом роде).  Эта function сама не использует "dat", поэтому она может быть NULL.

</details>

**Реализация C:** [bn_deprecated.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-28)

Источник: [tommath.h:713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-713) · [Описание LMX: base_libtommath.lmx:176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-176) · [tommath.h:726](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-726) · [Описание LMX: base_libtommath.lmx:176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-176)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Тест простоты](https://ru.wikipedia.org/wiki/%D0%A2%D0%B5%D1%81%D1%82_%D0%BF%D1%80%D0%BE%D1%81%D1%82%D0%BE%D1%82%D1%8B) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_97f5ed29ae1080d9"></a>
## `mp_prime_strong_lucas_selfridge`

выполняет один сильный тест Лукаса-Селфриджа "a". Устанавливает результат 0, если составной, или 1, если вероятно простое число.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `result` | `@mp_bool` | Место для результата проверки вероятной простоты. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_prime_strong_lucas_selfridge ( const mp_int * a , mp_bool * result ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_prime_strong_lucas_selfridge`](../number.lm2#L2260):**

```lm2
number\bigint\libtommath\prime_strong_lucas_selfridge(input_a input_result)
```

**Реализация C:** [bn_mp_prime_strong_lucas_selfridge.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_strong_lucas_selfridge.c&lang=ru#line-57)

Источник: [tommath.h:669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-669) · [Адаптер LMX: number.lm2:2252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2252) · [tommath.h:672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-672) · [Адаптер LMX: number.lm2:2252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2252)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Тест простоты](https://ru.wikipedia.org/wiki/%D0%A2%D0%B5%D1%81%D1%82_%D0%BF%D1%80%D0%BE%D1%81%D1%82%D0%BE%D1%82%D1%8B) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_ec510dbc03221436"></a>
## `mp_radix_size`

возвращает размер представления ASCII

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `radix` | `int` | Основание системы счисления для преобразования числа. † |
| `size` | `@int` | Место для записи требуемого размера строкового буфера для выбранного основания. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_radix_size ( const mp_int * a , int radix , int * size ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_radix_size`](../number.lm2#L1837):**

```lm2
number\bigint\libtommath\radix_size(input_a input_radix input_size)
```

**Реализация C:** [bn_mp_radix_size.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_radix_size.c&lang=ru#line-7)

Источник: [bn_mp_radix_size.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_radix_size.c&lang=ru#line-6) · [tommath.h:756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-756) · [Адаптер LMX: number.lm2:1827](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1827)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_3214e93c519f4119"></a>
## `mp_rand`

создает псевдослучайный mp_int заданного размера

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `digits` | `int` | Число внутренних разрядов mp_digit в генерируемом случайном целом. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_rand ( mp_int * a , int digits ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_rand`](../number.lm2#L2493):**

```lm2
number\bigint\libtommath\rand(input_a input_digits)
```

**Реализация C:** [bn_mp_rand.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_rand.c&lang=ru#line-13)

Источник: [tommath.h:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-425) · [Адаптер LMX: number.lm2:2485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2485) · [tommath.h:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-426) · [Адаптер LMX: number.lm2:2485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2485)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_5b82b6295ee2ce15"></a>
## `mp_rand_digit`

создает псевдослучайный маленький int заданного размера

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `r` | `@mp_digit` | Место для одного случайного внутреннего разряда mp_digit. † |

```c
MP_DEPRECATED ( mp_rand ) mp_err mp_rand_digit ( mp_digit * r ) MP_WUR
```

**Нативный результат:** `MP_DEPRECATED ( mp_rand ) mp_err`.

**Форма вызова `mp_rand_digit`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [bn_deprecated.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-34)

Источник: [tommath.h:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-427) · [Описание LMX: base_libtommath.lmx:180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-180) · [tommath.h:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-428) · [Описание LMX: base_libtommath.lmx:180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-180)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_12ca1caf1f2a83a0"></a>
## `mp_rand_source`

использовать собственный источник случайных данных вместо источника, предоставленного платформой

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `source` | `mp_rand_source_source_callback` | Обработчик, предоставляющий случайные байты для генерации целых чисел произвольной точности. † |

```c
void mp_rand_source ( mp_err ( * source ) ( void * out , size_t size ) )
```

**Нативный результат:** `void`.

**Форма вызова [`mp_rand_source`](../number.lm2#L2984):**

```lm2
number\bigint\libtommath\rand_source(input_source)
```

<a id="worked-capi_12ca1caf1f2a83a0"></a>
**Пример на LMX · `mp_rand_source`**

Посчитаем вызовы `rand_source` при обработке очередного элемента.

```lm2
if: hasItem
    number\bigint\libtommath\rand_source(source)
    calls += 1
```

Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

**Реализация C:** [bn_mp_rand.c:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_rand.c&lang=ru#line-8)

Источник: [tommath.h:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-429) · [Адаптер LMX: number.lm2:2978](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2978) · [tommath.h:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-430) · [Адаптер LMX: number.lm2:2978](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2978)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_1d401281a99d3c40"></a>
## `mp_read_radix`

прочитать string [ASCII] в заданном основании

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `str` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `radix` | `int` | Основание системы счисления для преобразования числа. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_read_radix ( mp_int * a , const char * str , int radix ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_read_radix`](../number.lm2#L2445):**

```lm2
number\bigint\libtommath\read_radix(input_a input_str input_radix)
```

**Реализация C:** [bn_mp_read_radix.c:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_read_radix.c&lang=ru#line-9)

Источник: [bn_mp_read_radix.c:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_read_radix.c&lang=ru#line-8) · [tommath.h:752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-752) · [Адаптер LMX: number.lm2:2435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2435)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_a9c9a7811d664895"></a>
## `mp_read_signed_bin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `const: @uchar` | Входные байты, кодирующие знаковое либо беззнаковое длинное целое. † |
| `c` | `int` | Длина входного двоичного представления в байтах. † |

```c
MP_DEPRECATED ( mp_from_sbin ) mp_err mp_read_signed_bin ( mp_int * a , const unsigned char * b , int c ) MP_WUR
```

**Нативный результат:** `MP_DEPRECATED ( mp_from_sbin ) mp_err`.

**Форма вызова `mp_read_signed_bin`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [bn_deprecated.c:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-322)

Источник: [tommath.h:740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-740) · [Описание LMX: base_libtommath.lmx:186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-186)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_a9efc5ed0670483a"></a>
## `mp_read_unsigned_bin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `const: @uchar` | Входные байты, кодирующие знаковое либо беззнаковое длинное целое. † |
| `c` | `int` | Длина входного двоичного представления в байтах. † |

```c
MP_DEPRECATED ( mp_from_ubin ) mp_err mp_read_unsigned_bin ( mp_int * a , const unsigned char * b , int c ) MP_WUR
```

**Нативный результат:** `MP_DEPRECATED ( mp_from_ubin ) mp_err`.

**Форма вызова `mp_read_unsigned_bin`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [bn_deprecated.c:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-293)

Источник: [tommath.h:735](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-735) · [Описание LMX: base_libtommath.lmx:187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-187)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_5e685ac402914bfd"></a>
## `mp_reduce`

Сокращение Барретта: вычисляет a (mod b) с заранее вычисленным значением c.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `m` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `mu` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_reduce ( mp_int * x , const mp_int * m , const mp_int * mu ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_reduce`](../number.lm2#L2774):**

```lm2
number\bigint\libtommath\reduce(input_x input_m input_mu)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Предполагается, что 0 < x <= m*m, обратите внимание, что если 0 > x > -(m*m), то вы можете просто вычислить сокращение как -1 * mp_reduce(mp_abs(x)) [псевдокод].

уменьшает x по модулю m, предполагает 0 < x < m**2, mu предварительно вычисляется с помощью mp_reduce_setup.
Из HAC стр. 604 Алгоритм 14.42

</details>

**Реализация C:** [bn_mp_reduce.c:10](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce.c&lang=ru#line-10)

Источник: [bn_mp_reduce.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce.c&lang=ru#line-6) · [tommath.h:590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-590) · [Адаптер LMX: number.lm2:2765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2765) · [tommath.h:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-595) · [Адаптер LMX: number.lm2:2765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2765)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_d8f07865e7540aba"></a>
## `mp_reduce_2k`

уменьшает a по модулю b, где b имеет вид 2**p - k [0 <= a]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `n` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `d` | `mp_digit` | Ранее вычисленная константа редукции для того же модуля. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_reduce_2k ( mp_int * a , const mp_int * n , mp_digit d ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_reduce_2k`](../number.lm2#L2719):**

```lm2
number\bigint\libtommath\reduce_2k(input_a input_n input_d)
```

<details>
<summary>Подробности из документации библиотеки</summary>

уменьшает по модулю n, где n имеет вид 2**p - d

</details>

**Реализация C:** [bn_mp_reduce_2k.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k.c&lang=ru#line-7)

Источник: [bn_mp_reduce_2k.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k.c&lang=ru#line-6) · [tommath.h:623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-623) · [Адаптер LMX: number.lm2:2709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2709) · [tommath.h:624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-624) · [Адаптер LMX: number.lm2:2709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2709)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_a7c481b0834a2316"></a>
## `mp_reduce_2k_l`

уменьшает a по модулю b, где b имеет вид 2**p - k [0 <= a]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `n` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `d` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_reduce_2k_l ( mp_int * a , const mp_int * n , const mp_int * d ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_reduce_2k_l`](../number.lm2#L2761):**

```lm2
number\bigint\libtommath\reduce_2k_l(input_a input_n input_d)
```

<details>
<summary>Подробности из документации библиотеки</summary>

уменьшает по модулю n, где n имеет вид 2**p - d. Это отличается от reduce_2k, поскольку "d" может быть больше одной цифры.

</details>

**Реализация C:** [bn_mp_reduce_2k_l.c:10](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k_l.c&lang=ru#line-10)

Источник: [bn_mp_reduce_2k_l.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k_l.c&lang=ru#line-6) · [tommath.h:632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-632) · [Адаптер LMX: number.lm2:2752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2752) · [tommath.h:633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-633) · [Адаптер LMX: number.lm2:2752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2752)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_6feb6fffda545ecc"></a>
## `mp_reduce_2k_setup`

определяет значение k для уменьшения на 2k

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `d` | `@mp_digit` | Место для записи заранее вычисляемой константы модульной редукции для заданного модуля. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_reduce_2k_setup ( const mp_int * a , mp_digit * d ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_reduce_2k_setup`](../number.lm2#L2286):**

```lm2
number\bigint\libtommath\reduce_2k_setup(input_a input_d)
```

<details>
<summary>Подробности из документации библиотеки</summary>

определяет значение настройки

</details>

**Реализация C:** [bn_mp_reduce_2k_setup.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k_setup.c&lang=ru#line-7)

Источник: [bn_mp_reduce_2k_setup.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k_setup.c&lang=ru#line-6) · [tommath.h:620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-620) · [Адаптер LMX: number.lm2:2277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2277) · [tommath.h:621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-621) · [Адаптер LMX: number.lm2:2277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2277)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_2870094ed61a8b14"></a>
## `mp_reduce_2k_setup_l`

определяет значение k для уменьшения на 2k

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `d` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_reduce_2k_setup_l ( const mp_int * a , mp_int * d ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_reduce_2k_setup_l`](../number.lm2#L2378):**

```lm2
number\bigint\libtommath\reduce_2k_setup_l(input_a input_d)
```

<details>
<summary>Подробности из документации библиотеки</summary>

определяет значение настройки

</details>

**Реализация C:** [bn_mp_reduce_2k_setup_l.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k_setup_l.c&lang=ru#line-7)

Источник: [bn_mp_reduce_2k_setup_l.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k_setup_l.c&lang=ru#line-6) · [tommath.h:629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-629) · [Адаптер LMX: number.lm2:2370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2370) · [tommath.h:630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-630) · [Адаптер LMX: number.lm2:2370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2370)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_f6114f046903487d"></a>
## `mp_reduce_is_2k`

возвращает true, если a можно уменьшить с помощью mp_reduce_2k

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_bool`.

```c
mp_bool mp_reduce_is_2k ( const mp_int * a ) MP_WUR
```

**Нативный результат:** `mp_bool`.

**Форма вызова [`mp_reduce_is_2k`](../number.lm2#L3080):**

```lm2
number\bigint\libtommath\reduce_is_2k(input_a)
```

<details>
<summary>Подробности из документации библиотеки</summary>

определяет, можно ли использовать mp_reduce_2k

</details>

**Реализация C:** [bn_mp_reduce_is_2k.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_is_2k.c&lang=ru#line-7)

Источник: [bn_mp_reduce_is_2k.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_is_2k.c&lang=ru#line-6) · [tommath.h:617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-617) · [Адаптер LMX: number.lm2:3057](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3057) · [tommath.h:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-618) · [Адаптер LMX: number.lm2:3057](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3057)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_ddf698368aa81c27"></a>
## `mp_reduce_is_2k_l`

возвращает true, если a можно уменьшить с помощью mp_reduce_2k_l

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_bool`.

```c
mp_bool mp_reduce_is_2k_l ( const mp_int * a ) MP_WUR
```

**Нативный результат:** `mp_bool`.

**Форма вызова [`mp_reduce_is_2k_l`](../number.lm2#L3086):**

```lm2
number\bigint\libtommath\reduce_is_2k_l(input_a)
```

<details>
<summary>Подробности из документации библиотеки</summary>

определяет, можно ли использовать reduce_2k_l

</details>

**Реализация C:** [bn_mp_reduce_is_2k_l.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_is_2k_l.c&lang=ru#line-7)

Источник: [bn_mp_reduce_is_2k_l.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_is_2k_l.c&lang=ru#line-6) · [tommath.h:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-626) · [Адаптер LMX: number.lm2:3057](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3057) · [tommath.h:627](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-627) · [Адаптер LMX: number.lm2:3057](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3057)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_cb1c0ff43043e897"></a>
## `mp_reduce_setup`

используется для настройки уменьшения Барретта для данного модуля b

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_reduce_setup ( mp_int * a , const mp_int * b ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_reduce_setup`](../number.lm2#L2704):**

```lm2
number\bigint\libtommath\reduce_setup(input_a input_b)
```

<details>
<summary>Подробности из документации библиотеки</summary>

предварительно рассчитать значение, необходимое для уменьшения Барретта. Для данного модуля "b" рассчитывается значение, необходимое в "a".

</details>

**Реализация C:** [bn_mp_reduce_setup.c:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_setup.c&lang=ru#line-9)

Источник: [bn_mp_reduce_setup.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_setup.c&lang=ru#line-6) · [tommath.h:587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-587) · [Адаптер LMX: number.lm2:2681](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2681) · [tommath.h:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-588) · [Адаптер LMX: number.lm2:2681](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2681)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_30716cd3a5c41069"></a>
## `mp_root_n`

находит один из корней b-й степени a, такой что |c|**b <= |a|

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `int` | Положительная степень вычисляемого целочисленного корня. † |
| `c` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_root_n ( const mp_int * a , int b , mp_int * c ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_root_n`](../number.lm2#L1894):**

```lm2
number\bigint\libtommath\root_n(input_a input_b input_c)
```

<details>
<summary>Подробности из документации библиотеки</summary>

возвращает ошибку, если a < 0 и b четное

найти корень n-й степени из integer

Результат найден так, что (c)**b <= a и (c+1)**b > a

Этот алгоритм использует аппроксимацию Ньютона x[i+1] = x[i] - f(x[i])/f'(x[i]), которая находит корень за время log(N), где каждый шаг включает в себя справедливый bit.

</details>

**Реализация C:** [bn_mp_root_n.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_root_n.c&lang=ru#line-15)

Источник: [bn_mp_root_n.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_root_n.c&lang=ru#line-6) · [tommath.h:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-563) · [Адаптер LMX: number.lm2:1859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1859) · [tommath.h:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-567) · [Адаптер LMX: number.lm2:1859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1859)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_0b572148d32896ad"></a>
## `mp_root_u32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `uint32_t` | Положительная степень вычисляемого целочисленного корня. † |
| `c` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

```c
MP_DEPRECATED ( mp_root_n ) mp_err mp_root_u32 ( const mp_int * a , uint32_t b , mp_int * c ) MP_WUR
```

**Нативный результат:** `MP_DEPRECATED ( mp_root_n ) mp_err`.

**Форма вызова `mp_root_u32`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [bn_deprecated.c:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-281)

Источник: [tommath.h:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-568) · [Описание LMX: base_libtommath.lmx:197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-197)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_ec89ea52dda71902"></a>
## `mp_rshd`

сдвиг вправо на цифры "b"

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `int` | Число целых внутренних разрядов mp_digit для сдвига. † |

```c
void mp_rshd ( mp_int * a , int b )
```

**Нативный результат:** `void`.

**Форма вызова [`mp_rshd`](../number.lm2#L2543):**

```lm2
number\bigint\libtommath\rshd(input_a input_b)
```

<details>
<summary>Подробности из документации библиотеки</summary>

сдвиг вправо на определенное количество цифр

</details>

**Реализация C:** [bn_mp_rshd.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_rshd.c&lang=ru#line-7)

Источник: [bn_mp_rshd.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_rshd.c&lang=ru#line-6) · [tommath.h:393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-393) · [Адаптер LMX: number.lm2:2536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2536) · [tommath.h:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-394) · [Адаптер LMX: number.lm2:2536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2536)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_64f7b3ffed7be063"></a>
## `mp_sbin_size`

получить размер подписанного эквивалента

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `size_t`.

```c
size_t mp_sbin_size ( const mp_int * a ) MP_WUR
```

**Нативный результат:** `size_t`.

**Форма вызова [`mp_sbin_size`](../number.lm2#L3096):**

```lm2
number\bigint\libtommath\sbin_size(input_a)
```

<a id="worked-capi_64f7b3ffed7be063"></a>
**Пример на LMX · `mp_sbin_size`**

Сравним результат `sbin_size` с порогом 16, включая саму границу.

```lm2
size_t: measured := number\bigint\libtommath\sbin_size(a)
int: atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация C:** [bn_mp_sbin_size.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sbin_size.c&lang=ru#line-7)

Источник: [bn_mp_sbin_size.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sbin_size.c&lang=ru#line-6) · [tommath.h:748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-748) · [Адаптер LMX: number.lm2:3090](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3090)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_23260085fb192654"></a>
## `mp_set`

устанавливается на одну unsigned цифру, до MP_DIGIT_MAX

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `mp_digit` | Нативное числовое значение для записи в длинное целое. † |

```c
void mp_set ( mp_int * a , mp_digit b )
```

**Нативный результат:** `void`.

**Форма вызова [`mp_set`](../number.lm2#L2676):**

```lm2
number\bigint\libtommath\set(input_a input_b)
```

<details>
<summary>Подробности из документации библиотеки</summary>

установить на цифру

</details>

**Реализация C:** [bn_mp_set.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set.c&lang=ru#line-7)

Источник: [bn_mp_set.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set.c&lang=ru#line-6) · [tommath.h:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-350) · [Адаптер LMX: number.lm2:2669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2669) · [tommath.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-351) · [Адаптер LMX: number.lm2:2669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2669)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_d97b97682247eeac"></a>
## `mp_set_double`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `double` | Нативное числовое значение для записи в длинное целое. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_set_double ( mp_int * a , double b ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_set_double`](../number.lm2#L2480):**

```lm2
number\bigint\libtommath\set_double(input_a input_b)
```

**Реализация C:** [bn_mp_set_double.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_double.c&lang=ru#line-7)

Источник: [tommath.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-302) · [Адаптер LMX: number.lm2:2473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2473)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_ba41119b5e7d809f"></a>
## `mp_set_i32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `int32_t` | Нативное числовое значение для записи в длинное целое. † |

```c
void mp_set_i32 ( mp_int * a , int32_t b )
```

**Нативный результат:** `void`.

**Форма вызова [`mp_set_i32`](../number.lm2#L2565):**

```lm2
number\bigint\libtommath\set_i32(input_a input_b)
```

**Реализация через макрос:** [bn_mp_set_i32.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_i32.c&lang=ru#line-6) · [тело макроса: tommath_private.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-271) · [Адаптер LMX: number.lm2:2559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2559)

Источник: [tommath.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-306) · [Адаптер LMX: number.lm2:2559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2559)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_72d23b83bfefec63"></a>
## `mp_set_i64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `int64_t` | Нативное числовое значение для записи в длинное целое. † |

```c
void mp_set_i64 ( mp_int * a , int64_t b )
```

**Нативный результат:** `void`.

**Форма вызова [`mp_set_i64`](../number.lm2#L2587):**

```lm2
number\bigint\libtommath\set_i64(input_a input_b)
```

**Реализация через макрос:** [bn_mp_set_i64.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_i64.c&lang=ru#line-6) · [тело макроса: tommath_private.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-271) · [Адаптер LMX: number.lm2:2581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2581)

Источник: [tommath.h:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-316) · [Адаптер LMX: number.lm2:2581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2581)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_5144b5e315e767c4"></a>
## `mp_set_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `ulong` | Нативное числовое значение для записи в длинное целое. † |

```c
MP_DEPRECATED ( mp_set_ul ) mp_err mp_set_int ( mp_int * a , unsigned long b )
```

**Нативный результат:** `MP_DEPRECATED ( mp_set_ul ) mp_err`.

**Форма вызова `mp_set_int`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [bn_deprecated.c:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-158)

Источник: [tommath.h:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-358) · [Описание LMX: base_libtommath.lmx:204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-204)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_4c4b5eaab6bdf421"></a>
## `mp_set_l`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `long` | Нативное числовое значение для записи в длинное целое. † |

```c
void mp_set_l ( mp_int * a , long b )
```

**Нативный результат:** `void`.

**Форма вызова [`mp_set_l`](../number.lm2#L2652):**

```lm2
number\bigint\libtommath\set_l(input_a input_b)
```

**Реализация через макрос:** [bn_mp_set_l.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_l.c&lang=ru#line-6) · [тело макроса: tommath_private.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-271) · [Адаптер LMX: number.lm2:2646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2646)

Источник: [tommath.h:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-332) · [Адаптер LMX: number.lm2:2646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2646)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_fca3e4b3bec760a3"></a>
## `mp_set_ll`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `longlong` | Нативное числовое значение для записи в длинное целое. † |

```c
MP_DEPRECATED ( mp_set_i64 ) void mp_set_ll ( mp_int * a , long long b )
```

**Нативный результат:** `MP_DEPRECATED ( mp_set_i64 ) void`.

**Форма вызова `mp_set_ll`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация через макрос:** [bn_deprecated.c:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-206) · [тело макроса: tommath_private.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-271) · [Описание LMX: base_libtommath.lmx:206](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-206)

Источник: [tommath.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-342) · [Описание LMX: base_libtommath.lmx:206](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-206)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_fe203695bb62caa7"></a>
## `mp_set_long`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `ulong` | Нативное числовое значение для записи в длинное целое. † |

```c
MP_DEPRECATED ( mp_set_ul ) mp_err mp_set_long ( mp_int * a , unsigned long b )
```

**Нативный результат:** `MP_DEPRECATED ( mp_set_ul ) mp_err`.

**Форма вызова `mp_set_long`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [bn_deprecated.c:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-165)

Источник: [tommath.h:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-359) · [Описание LMX: base_libtommath.lmx:207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-207)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_cfef607d4d87abd1"></a>
## `mp_set_long_long`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `ulonglong` | Нативное числовое значение для записи в длинное целое. † |

```c
MP_DEPRECATED ( mp_set_ull ) mp_err mp_set_long_long ( mp_int * a , unsigned long long b )
```

**Нативный результат:** `MP_DEPRECATED ( mp_set_ull ) mp_err`.

**Форма вызова `mp_set_long_long`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [bn_deprecated.c:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-172)

Источник: [tommath.h:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-360) · [Описание LMX: base_libtommath.lmx:208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-208)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_29c46e11ec87e5ad"></a>
## `mp_set_u32`

получить integer, установить integer и инициализировать integer, ведет себя как дополнение к двум отрицательным числам (uint32_t)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `uint32_t` | Нативное числовое значение для записи в длинное целое. † |

```c
void mp_set_u32 ( mp_int * a , uint32_t b )
```

**Нативный результат:** `void`.

**Форма вызова [`mp_set_u32`](../number.lm2#L2820):**

```lm2
number\bigint\libtommath\set_u32(input_a input_b)
```

**Реализация через макрос:** [bn_mp_set_u32.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_u32.c&lang=ru#line-6) · [тело макроса: tommath_private.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-257) · [Адаптер LMX: number.lm2:2813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2813)

Источник: [tommath.h:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-309) · [Адаптер LMX: number.lm2:2813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2813) · [tommath.h:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-311) · [Адаптер LMX: number.lm2:2813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2813)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_1cb43a1015d00d1c"></a>
## `mp_set_u64`

получить integer, установить integer и инициализировать integer, ведет себя как дополнение к двум отрицательным числам (uint64_t)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `uint64_t` | Нативное числовое значение для записи в длинное целое. † |

```c
void mp_set_u64 ( mp_int * a , uint64_t b )
```

**Нативный результат:** `void`.

**Форма вызова [`mp_set_u64`](../number.lm2#L2843):**

```lm2
number\bigint\libtommath\set_u64(input_a input_b)
```

**Реализация через макрос:** [bn_mp_set_u64.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_u64.c&lang=ru#line-6) · [тело макроса: tommath_private.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-257) · [Адаптер LMX: number.lm2:2836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2836)

Источник: [tommath.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-319) · [Адаптер LMX: number.lm2:2836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2836) · [tommath.h:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-321) · [Адаптер LMX: number.lm2:2836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2836)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_a775c3d9381ff682"></a>
## `mp_set_ul`

получить integer, установить integer (длинное без знака)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `ulong` | Нативное числовое значение для записи в длинное целое. † |

```c
void mp_set_ul ( mp_int * a , unsigned long b )
```

**Нативный результат:** `void`.

**Форма вызова [`mp_set_ul`](../number.lm2#L2866):**

```lm2
number\bigint\libtommath\set_ul(input_a input_b)
```

**Реализация через макрос:** [bn_mp_set_ul.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_ul.c&lang=ru#line-6) · [тело макроса: tommath_private.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-257) · [Адаптер LMX: number.lm2:2859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2859)

Источник: [tommath.h:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-335) · [Адаптер LMX: number.lm2:2859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2859) · [tommath.h:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-337) · [Адаптер LMX: number.lm2:2859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2859)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_65d0c1ad7749ee64"></a>
## `mp_set_ull`

получить integer, установить integer (длинное без знака)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `ulonglong` | Нативное числовое значение для записи в длинное целое. † |

```c
MP_DEPRECATED ( mp_set_u64 ) void mp_set_ull ( mp_int * a , unsigned long long b )
```

**Нативный результат:** `MP_DEPRECATED ( mp_set_u64 ) void`.

**Форма вызова `mp_set_ull`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация через макрос:** [bn_deprecated.c:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-212) · [тело макроса: tommath_private.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=ru#line-257) · [Описание LMX: base_libtommath.lmx:212](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-212)

Источник: [tommath.h:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-345) · [Описание LMX: base_libtommath.lmx:212](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-212) · [tommath.h:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-347) · [Описание LMX: base_libtommath.lmx:212](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-212)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_f818a2efc282cd70"></a>
## `mp_shrink`

для бигнума требуется термоусадочный плунжер

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_shrink ( mp_int * a ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_shrink`](../number.lm2#L3177):**

```lm2
number\bigint\libtommath\shrink(input_a)
```

<details>
<summary>Подробности из документации библиотеки</summary>

уменьшить величину

</details>

**Реализация C:** [bn_mp_shrink.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_shrink.c&lang=ru#line-7)

Источник: [bn_mp_shrink.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_shrink.c&lang=ru#line-6) · [tommath.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-282) · [Адаптер LMX: number.lm2:3153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3153) · [tommath.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-283) · [Адаптер LMX: number.lm2:3153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3153)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_4947d9db285bfb16"></a>
## `mp_signed_bin_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

```c
MP_DEPRECATED ( mp_sbin_size ) int mp_signed_bin_size ( const mp_int * a ) MP_WUR
```

**Нативный результат:** `MP_DEPRECATED ( mp_sbin_size ) int`.

**Форма вызова `mp_signed_bin_size`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [bn_deprecated.c:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-316)

Источник: [tommath.h:739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-739) · [Описание LMX: base_libtommath.lmx:214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-214)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_ef0347ba0b973f26"></a>
## `mp_signed_rsh`

сдвиг вправо на определенное количество bit с расширением знака

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `int` | Число двоичных разрядов для сдвига либо сохранения в операции со степенью двух. † |
| `c` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_signed_rsh ( const mp_int * a , int b , mp_int * c ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_signed_rsh`](../number.lm2#L1902):**

```lm2
number\bigint\libtommath\signed_rsh(input_a input_b input_c)
```

**Реализация C:** [bn_mp_signed_rsh.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_signed_rsh.c&lang=ru#line-7)

Источник: [bn_mp_signed_rsh.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_signed_rsh.c&lang=ru#line-6) · [tommath.h:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-467) · [Адаптер LMX: number.lm2:1859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1859)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_29d19bbe125cfcf4"></a>
## `mp_sqr`

б = а*а

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_sqr ( const mp_int * a , mp_int * b ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_sqr`](../number.lm2#L2366):**

```lm2
number\bigint\libtommath\sqr(input_a input_b)
```

<details>
<summary>Подробности из документации библиотеки</summary>

вычисляет b = a*a

</details>

**Реализация C:** [bn_mp_sqr.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqr.c&lang=ru#line-7)

Источник: [bn_mp_sqr.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqr.c&lang=ru#line-6) · [tommath.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-492) · [Адаптер LMX: number.lm2:2316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2316) · [tommath.h:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-493) · [Адаптер LMX: number.lm2:2316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2316)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_0f563d79693cd2c7"></a>
## `mp_sqrmod`

с = а * а (мод b)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `c` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_sqrmod ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_sqrmod`](../number.lm2#L2174):**

```lm2
number\bigint\libtommath\sqrmod(input_a input_b input_c)
```

**Реализация C:** [bn_mp_sqrmod.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqrmod.c&lang=ru#line-7)

Источник: [bn_mp_sqrmod.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqrmod.c&lang=ru#line-6) · [tommath.h:538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-538) · [Адаптер LMX: number.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2101) · [tommath.h:539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-539) · [Адаптер LMX: number.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2101)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_3961f3d228006c26"></a>
## `mp_sqrt`

специальный алгоритм sqrt

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `ret` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_sqrt ( const mp_int * arg , mp_int * ret ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_sqrt`](../number.lm2#L2390):**

```lm2
number\bigint\libtommath\sqrt(input_arg input_ret)
```

<details>
<summary>Подробности из документации библиотеки</summary>

эта function менее универсальна, чем mp_n_root, проще и быстрее.

</details>

**Реализация C:** [bn_mp_sqrt.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqrt.c&lang=ru#line-7)

Источник: [bn_mp_sqrt.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqrt.c&lang=ru#line-6) · [tommath.h:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-572) · [Адаптер LMX: number.lm2:2382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2382) · [tommath.h:573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-573) · [Адаптер LMX: number.lm2:2382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2382)

**По теме:** [DevDocs: sqrt (связанная операция C)](https://devdocs.io/c/numeric/math/sqrt) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_20dde80af74fdca1"></a>
## `mp_sqrtmod_prime`

специальный sqrt (мод прайм)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `n` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `prime` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `ret` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_sqrtmod_prime ( const mp_int * n , const mp_int * prime , mp_int * ret ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_sqrtmod_prime`](../number.lm2#L2203):**

```lm2
number\bigint\libtommath\sqrtmod_prime(input_n input_prime input_ret)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Алгоритм Тонелли-Шанкса https://en.wikipedia.org/wiki/Tonelli%E2%80%93Shanks_algorithm
https://gmplib.org/list-archives/gmp-discuss/2013-April/005300.html

</details>

**Реализация C:** [bn_mp_sqrtmod_prime.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqrtmod_prime.c&lang=ru#line-12)

Источник: [bn_mp_sqrtmod_prime.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqrtmod_prime.c&lang=ru#line-6) · [tommath.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-575) · [Адаптер LMX: number.lm2:2194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2194) · [tommath.h:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-576) · [Адаптер LMX: number.lm2:2194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2194)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Тест простоты](https://ru.wikipedia.org/wiki/%D0%A2%D0%B5%D1%81%D1%82_%D0%BF%D1%80%D0%BE%D1%81%D1%82%D0%BE%D1%82%D1%8B) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_bd98e352b1f932dd"></a>
## `mp_sub`

в = а - б

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `c` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_sub ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_sub`](../number.lm2#L2182):**

```lm2
number\bigint\libtommath\sub(input_a input_b input_c)
```

<details>
<summary>Подробности из документации библиотеки</summary>

вычитание высокого уровня (обрабатывает знаки)

</details>

**Реализация C:** [bn_mp_sub.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sub.c&lang=ru#line-7)

Источник: [bn_mp_sub.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sub.c&lang=ru#line-6) · [tommath.h:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-486) · [Адаптер LMX: number.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2101) · [tommath.h:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-487) · [Адаптер LMX: number.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2101)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_7d7b4366cdb86145"></a>
## `mp_sub_d`

в = а - б

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `mp_digit` | Одноразрядное вычитаемое. † |
| `c` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_sub_d ( const mp_int * a , mp_digit b , mp_int * c ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_sub_d`](../number.lm2#L1977):**

```lm2
number\bigint\libtommath\sub_d(input_a input_b input_c)
```

<details>
<summary>Подробности из документации библиотеки</summary>

вычитание одной цифры

</details>

**Реализация C:** [bn_mp_sub_d.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sub_d.c&lang=ru#line-7)

Источник: [bn_mp_sub_d.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sub_d.c&lang=ru#line-6) · [tommath.h:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-515) · [Адаптер LMX: number.lm2:1951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1951) · [tommath.h:516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-516) · [Адаптер LMX: number.lm2:1951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1951)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_4840fb75a07decef"></a>
## `mp_submod`

d = a - b (по модулю c)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `c` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `d` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_submod ( const mp_int * a , const mp_int * b , const mp_int * c , mp_int * d ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_submod`](../number.lm2#L2060):**

```lm2
number\bigint\libtommath\submod(input_a input_b input_c input_d)
```

**Реализация C:** [bn_mp_submod.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_submod.c&lang=ru#line-7)

Источник: [bn_mp_submod.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_submod.c&lang=ru#line-6) · [tommath.h:532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-532) · [Адаптер LMX: number.lm2:2032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2032) · [tommath.h:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-533) · [Адаптер LMX: number.lm2:2032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2032)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Сравнение по модулю](https://ru.wikipedia.org/wiki/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5_%D0%BF%D0%BE_%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D1%8E) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_2b330026a0a322c8"></a>
## `mp_tc_and`

c = a AND b (двоичное дополнение)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `c` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

```c
MP_DEPRECATED ( mp_and ) mp_err mp_tc_and ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

**Нативный результат:** `MP_DEPRECATED ( mp_and ) mp_err`.

**Форма вызова `mp_tc_and`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [bn_deprecated.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-128)

Источник: [tommath.h:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-458) · [Описание LMX: base_libtommath.lmx:223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-223) · [tommath.h:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-459) · [Описание LMX: base_libtommath.lmx:223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-223)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Битовая операция](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D1%82%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%BF%D0%B5%D1%80%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_29a3ec7f5530c3d9"></a>
## `mp_tc_div_2d`

сдвиг вправо с расширением знака

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `int` | Число двоичных разрядов для сдвига либо сохранения в операции со степенью двух. † |
| `c` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

```c
MP_DEPRECATED ( mp_signed_rsh ) mp_err mp_tc_div_2d ( const mp_int * a , int b , mp_int * c ) MP_WUR
```

**Нативный результат:** `MP_DEPRECATED ( mp_signed_rsh ) mp_err`.

**Форма вызова `mp_tc_div_2d`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [bn_deprecated.c:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-146)

Источник: [tommath.h:465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-465) · [Описание LMX: base_libtommath.lmx:224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-224) · [tommath.h:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-466) · [Описание LMX: base_libtommath.lmx:224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-224)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_9b41d7077a18fb99"></a>
## `mp_tc_or`

c = a OR b (двоичное дополнение)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `c` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

```c
MP_DEPRECATED ( mp_or ) mp_err mp_tc_or ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

**Нативный результат:** `MP_DEPRECATED ( mp_or ) mp_err`.

**Форма вызова `mp_tc_or`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [bn_deprecated.c:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-134)

Источник: [tommath.h:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-454) · [Описание LMX: base_libtommath.lmx:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-225) · [tommath.h:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-455) · [Описание LMX: base_libtommath.lmx:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-225)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Битовая операция](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D1%82%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%BF%D0%B5%D1%80%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_daec448a93946ab0"></a>
## `mp_tc_xor`

c = a XOR b (двоичное дополнение)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `c` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

```c
MP_DEPRECATED ( mp_xor ) mp_err mp_tc_xor ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

**Нативный результат:** `MP_DEPRECATED ( mp_xor ) mp_err`.

**Форма вызова `mp_tc_xor`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [bn_deprecated.c:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-140)

Источник: [tommath.h:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-450) · [Описание LMX: base_libtommath.lmx:226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-226) · [tommath.h:451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-451) · [Описание LMX: base_libtommath.lmx:226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-226)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Битовая операция](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D1%82%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%BF%D0%B5%D1%80%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_5692dd8af0803e2d"></a>
## `mp_to_radix`

хранит большое число в виде string ASCII в заданном основании (2..64)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `str` | `@char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `maxlen` | `size_t` | Вместимость буфера выходного представления в байтах. † |
| `written` | `@size_t` | Место для записи количества выведенных байтов или символов. † |
| `radix` | `int` | Основание системы счисления для преобразования числа. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_to_radix ( const mp_int * a , char * str , size_t maxlen , size_t * written , int radix ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_to_radix`](../number.lm2#L2013):**

```lm2
number\bigint\libtommath\to_radix(input_a input_str input_maxlen input_written input_radix)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Хранит до символов "size - 1" и всегда byte NULL, помещает количество записанных символов, включая '\0', в "written".

</details>

**Реализация C:** [bn_mp_to_radix.c:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_to_radix.c&lang=ru#line-11)

Источник: [bn_mp_to_radix.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_to_radix.c&lang=ru#line-6) · [tommath.h:755](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-755) · [Адаптер LMX: number.lm2:1999](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-1999)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_2cdda95ed214c5bb"></a>
## `mp_to_sbin`

хранить в подписанном format [big endian]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `buf` | `@uchar` | Буфер для знакового либо беззнакового двоичного представления целого. † |
| `maxlen` | `size_t` | Вместимость буфера выходного представления в байтах. † |
| `written` | `@size_t` | Место для записи количества выведенных байтов или символов. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_to_sbin ( const mp_int * a , unsigned char * buf , size_t maxlen , size_t * written ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_to_sbin`](../number.lm2#L2407):**

```lm2
number\bigint\libtommath\to_sbin(input_a input_buf input_maxlen input_written)
```

**Реализация C:** [bn_mp_to_sbin.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_to_sbin.c&lang=ru#line-7)

Источник: [bn_mp_to_sbin.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_to_sbin.c&lang=ru#line-6) · [tommath.h:750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-750) · [Адаптер LMX: number.lm2:2395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2395)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_73221b50acdfd89c"></a>
## `mp_to_signed_bin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `@uchar` | Буфер для знакового либо беззнакового двоичного представления целого. † |

```c
MP_DEPRECATED ( mp_to_sbin ) mp_err mp_to_signed_bin ( const mp_int * a , unsigned char * b ) MP_WUR
```

**Нативный результат:** `MP_DEPRECATED ( mp_to_sbin ) mp_err`.

**Форма вызова `mp_to_signed_bin`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [bn_deprecated.c:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-328)

Источник: [tommath.h:741](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-741) · [Описание LMX: base_libtommath.lmx:233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-233)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_129283116da75af2"></a>
## `mp_to_signed_bin_n`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `@uchar` | Буфер для знакового либо беззнакового двоичного представления целого. † |
| `outlen` | `@ulong` | Входная/выходная длина двоичного буфера: вместимость на входе и длина представления при успехе. † |

```c
MP_DEPRECATED ( mp_to_sbin ) mp_err mp_to_signed_bin_n ( const mp_int * a , unsigned char * b , unsigned long * outlen ) MP_WUR
```

**Нативный результат:** `MP_DEPRECATED ( mp_to_sbin ) mp_err`.

**Форма вызова `mp_to_signed_bin_n`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [bn_deprecated.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-334)

Источник: [tommath.h:742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-742) · [Описание LMX: base_libtommath.lmx:234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-234)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_1bfed8adc91a5f78"></a>
## `mp_to_ubin`

хранить в unsigned format [с прямым порядком байтов]

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `buf` | `@uchar` | Буфер для знакового либо беззнакового двоичного представления целого. † |
| `maxlen` | `size_t` | Вместимость буфера выходного представления в байтах. † |
| `written` | `@size_t` | Место для записи количества выведенных байтов или символов. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_to_ubin ( const mp_int * a , unsigned char * buf , size_t maxlen , size_t * written ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_to_ubin`](../number.lm2#L2416):**

```lm2
number\bigint\libtommath\to_ubin(input_a input_buf input_maxlen input_written)
```

**Реализация C:** [bn_mp_to_ubin.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_to_ubin.c&lang=ru#line-7)

Источник: [bn_mp_to_ubin.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_to_ubin.c&lang=ru#line-6) · [tommath.h:746](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-746) · [Адаптер LMX: number.lm2:2395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2395)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_dadc010eca5339ea"></a>
## `mp_to_unsigned_bin`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `@uchar` | Буфер для знакового либо беззнакового двоичного представления целого. † |

```c
MP_DEPRECATED ( mp_to_ubin ) mp_err mp_to_unsigned_bin ( const mp_int * a , unsigned char * b ) MP_WUR
```

**Нативный результат:** `MP_DEPRECATED ( mp_to_ubin ) mp_err`.

**Форма вызова `mp_to_unsigned_bin`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [bn_deprecated.c:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-299)

Источник: [tommath.h:736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-736) · [Описание LMX: base_libtommath.lmx:236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-236)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_0ffb1d8448bd98fb"></a>
## `mp_to_unsigned_bin_n`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `@uchar` | Буфер для знакового либо беззнакового двоичного представления целого. † |
| `outlen` | `@ulong` | Входная/выходная длина двоичного буфера: вместимость на входе и длина представления при успехе. † |

```c
MP_DEPRECATED ( mp_to_ubin ) mp_err mp_to_unsigned_bin_n ( const mp_int * a , unsigned char * b , unsigned long * outlen ) MP_WUR
```

**Нативный результат:** `MP_DEPRECATED ( mp_to_ubin ) mp_err`.

**Форма вызова `mp_to_unsigned_bin_n`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [bn_deprecated.c:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-305)

Источник: [tommath.h:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-737) · [Описание LMX: base_libtommath.lmx:237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-237)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_c63dea798718a2c4"></a>
## `mp_toradix`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `str` | `@char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `radix` | `int` | Основание системы счисления для преобразования числа. † |

```c
MP_DEPRECATED ( mp_to_radix ) mp_err mp_toradix ( const mp_int * a , char * str , int radix ) MP_WUR
```

**Нативный результат:** `MP_DEPRECATED ( mp_to_radix ) mp_err`.

**Форма вызова `mp_toradix`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [bn_deprecated.c:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-354)

Источник: [tommath.h:753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-753) · [Описание LMX: base_libtommath.lmx:243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-243)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_cae0ffc1e379c7a2"></a>
## `mp_toradix_n`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `str` | `@char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `radix` | `int` | Основание системы счисления для преобразования числа. † |
| `maxlen` | `int` | Вместимость буфера выходного представления в байтах. † |

```c
MP_DEPRECATED ( mp_to_radix ) mp_err mp_toradix_n ( const mp_int * a , char * str , int radix , int maxlen ) MP_WUR
```

**Нативный результат:** `MP_DEPRECATED ( mp_to_radix ) mp_err`.

**Форма вызова `mp_toradix_n`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [bn_deprecated.c:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-345)

Источник: [tommath.h:754](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-754) · [Описание LMX: base_libtommath.lmx:244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-244)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_626bb659695a1e30"></a>
## `mp_ubin_size`

получить размер unsigned эквивалента

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `size_t`.

```c
size_t mp_ubin_size ( const mp_int * a ) MP_WUR
```

**Нативный результат:** `size_t`.

**Форма вызова [`mp_ubin_size`](../number.lm2#L3102):**

```lm2
number\bigint\libtommath\ubin_size(input_a)
```

**Реализация C:** [bn_mp_ubin_size.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_ubin_size.c&lang=ru#line-7)

Источник: [bn_mp_ubin_size.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_ubin_size.c&lang=ru#line-6) · [tommath.h:744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-744) · [Адаптер LMX: number.lm2:3090](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3090)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_ea42969b9745009f"></a>
## `mp_unpack`

распаковать двоичные данные

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rop` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `count` | `size_t` | Число упакованных входных слов для импорта. † |
| `order` | `mp_order` | Порядок значимости упакованных слов: старшее либо младшее слово первым. † |
| `size` | `size_t` | Размер одного упакованного внешнего слова в байтах. † |
| `endian` | `mp_endian` | Порядок байтов внутри каждого упакованного внешнего слова. † |
| `nails` | `size_t` | Число неиспользуемых старших битов каждого упакованного внешнего слова. † |
| `op` | `const: @` | Исходное представление длинного целого упакованными словами. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_unpack ( mp_int * rop , size_t count , mp_order order , size_t size , mp_endian endian , size_t nails , const void * op ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_unpack`](../number.lm2#L2797):**

```lm2
number\bigint\libtommath\unpack(input_rop input_count input_order input_size input_endian input_nails input_op)
```

<details>
<summary>Подробности из документации библиотеки</summary>

на основе GMP mpz_import.
см. http://gmplib.org/manual/Integer-Import-and-Export.html

</details>

**Реализация C:** [bn_mp_unpack.c:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_unpack.c&lang=ru#line-9)

Источник: [bn_mp_unpack.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_unpack.c&lang=ru#line-6) · [tommath.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-382) · [Адаптер LMX: number.lm2:2779](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2779) · [tommath.h:383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-383) · [Адаптер LMX: number.lm2:2779](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2779)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_191d70292c07264e"></a>
## `mp_unsigned_bin_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

```c
MP_DEPRECATED ( mp_ubin_size ) int mp_unsigned_bin_size ( const mp_int * a ) MP_WUR
```

**Нативный результат:** `MP_DEPRECATED ( mp_ubin_size ) int`.

**Форма вызова `mp_unsigned_bin_size`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация C:** [bn_deprecated.c:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=ru#line-287)

Источник: [tommath.h:734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-734) · [Описание LMX: base_libtommath.lmx:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=ru#line-248)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_2a44efa7e77c9700"></a>
## `mp_xor`

два дополнения XOR

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `b` | `const: @mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |
| `c` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

**Тип результата LMX:** `mp_err`.

```c
mp_err mp_xor ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

**Нативный результат:** `mp_err`.

**Форма вызова [`mp_xor`](../number.lm2#L2190):**

```lm2
number\bigint\libtommath\xor(input_a input_b input_c)
```

**Реализация C:** [bn_mp_xor.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_xor.c&lang=ru#line-7)

Источник: [bn_mp_xor.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_xor.c&lang=ru#line-6) · [tommath.h:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-452) · [Адаптер LMX: number.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-2101)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Битовая операция](https://ru.wikipedia.org/wiki/%D0%91%D0%B8%D1%82%D0%BE%D0%B2%D0%B0%D1%8F_%D0%BE%D0%BF%D0%B5%D1%80%D0%B0%D1%86%D0%B8%D1%8F) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_16fed40bb227fa14"></a>
## `mp_zero`

установить на ноль

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_int` | Целое число произвольной точности, представленное знаком и хранимыми разрядами. † |

```c
void mp_zero ( mp_int * a )
```

**Нативный результат:** `void`.

**Форма вызова [`mp_zero`](../number.lm2#L3198):**

```lm2
number\bigint\libtommath\zero(input_a)
```

**Реализация C:** [bn_mp_zero.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_zero.c&lang=ru#line-7)

Источник: [bn_mp_zero.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_zero.c&lang=ru#line-6) · [tommath.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-297) · [Адаптер LMX: number.lm2:3181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3181) · [tommath.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=ru#line-298) · [Адаптер LMX: number.lm2:3181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=ru#line-3181)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtommath](https://github.com/libtom/libtommath)
