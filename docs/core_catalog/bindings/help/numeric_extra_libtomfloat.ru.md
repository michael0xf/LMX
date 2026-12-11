# numeric_extra:libtomfloat — справка по методам

Закреплённая версия исходников: `0.02 / e7812b59bbe1`. Лицензия: Общественное достояние или WTFPL-2.0 (двойное лицензирование исходной библиотеки).

<a id="example"></a>
## Пример на LMX · `mpf_cmp`

Создадим два числа `mp_float` одинаковой точности со значениями 1 и 2. Сравним их средствами самой библиотеки.

```lm2
ComparePrecise:
    @number\real\libtomfloat\mp_float: first
    @number\real\libtomfloat\mp_float: second
    return: int
    run:
        return: number\real\libtomfloat\mpf_cmp(first second)
```

Отрицательный результат −1 ставит первое число перед вторым при сортировке по возрастанию.

[`mpf_cmp`](#method-capi_48095c3c0ba9665c)

## Практические примеры

- [Приращение в расширенной точности](#scenario-more_science_extended_precision_increment)

## Примеры вызовов

[`mpf_abs`](#worked-capi_87cafad4034d4a0a) · [`mpf_const_0`](#worked-capi_f730f5dac6fc7c4d) · [`mpf_cos`](#worked-capi_d5aa6643b3cc0f87) · [`mpf_ln`](#worked-capi_69c7250e3bd01b34)

[`mpf_normalize`](#worked-capi_84d532432567cdf5)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_87cafad4034d4a0a"></a>
## `mpf_abs`

operator знаков

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |
| `b` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |

**Тип результата LMX:** `int`.

```c
int mpf_abs ( mp_float * a , mp_float * b )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_abs`](../number.lm2#L18102):**

```lm2
number\real\libtomfloat\mpf_abs(input_a input_b)
```

<a id="worked-capi_87cafad4034d4a0a"></a>
**Пример на LMX · `mpf_abs`**

Сверим ответ `mpf_abs` с контрольным значением `expected` того же типа.

```lm2
int: observed number\real\libtomfloat\mpf_abs(a b)
int: matches observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

<details>
<summary>Подробности из документации библиотеки</summary>

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

</details>

**Реализация C:** [mpf_abs.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_abs.c&lang=ru#line-15)

Источник: [mpf_abs.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_abs.c#L1) · [tomfloat.h:62](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L62) · [tomfloat.h:63](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L63)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_abs](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L63)


<a id="method-capi_688b08b1817f98c5"></a>
## `mpf_acos`

б = акос(а)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |
| `b` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |

**Тип результата LMX:** `int`.

```c
int mpf_acos ( mp_float * a , mp_float * b )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_acos`](../number.lm2#L18109):**

```lm2
number\real\libtomfloat\mpf_acos(input_a input_b)
```

<details>
<summary>Подробности из документации библиотеки</summary>

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

</details>

**Реализация C:** [mpf_acos.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_acos.c&lang=ru#line-15)

Источник: [mpf_acos.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_acos.c#L1) · [tomfloat.h:97](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L97)

**По теме:** [DevDocs: acos (связанная операция C)](https://devdocs.io/c/numeric/math/acos) · [Википедия: Обратные тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D1%8B%D0%B5_%D1%82%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_acos](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L97)


<a id="method-capi_ffcea5ccf6129986"></a>
## `mpf_add`

в = а + б

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |
| `b` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |
| `c` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |

**Тип результата LMX:** `int`.

```c
int mpf_add ( mp_float * a , mp_float * b , mp_float * c )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_add`](../number.lm2#L18246):**

```lm2
number\real\libtomfloat\mpf_add(input_a input_b input_c)
```

<details>
<summary>Подробности из документации библиотеки</summary>

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

</details>

**Реализация C:** [mpf_add.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_add.c&lang=ru#line-15)

Источник: [mpf_add.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_add.c#L1) · [tomfloat.h:69](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L69)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_add](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L69)

<a id="scenario-more_science_extended_precision_increment"></a>
**Приращение в расширенной точности**

В LibTomFloat зададим 256 бит мантиссы и представим 2⁻¹⁰⁰ уменьшением двоичного показателя единицы. Прибавим это число к 1, затем вычтем 1.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/extensions/numeric_extra_libtomfloat.lm2"

ExtendedPrecisionIncrement:
    return: int
    run:
        number\real\libtomfloat\mp_float: one
        number\real\libtomfloat\mp_float: epsilon
        number\real\libtomfloat\mp_float: sum
        number\real\libtomfloat\mp_float: difference
        Standard\assert(number\real\mpf_init(@one 256) = LibTomFloatNative\okay() && number\real\mpf_init(@epsilon 256) = LibTomFloatNative\okay())
        Standard\assert(number\real\mpf_init(@sum 256) = LibTomFloatNative\okay() && number\real\mpf_init(@difference 256) = LibTomFloatNative\okay())
        Standard\assert(number\real\mpf_const_d(@one 1) = LibTomFloatNative\okay() && number\real\mpf_const_d(@epsilon 1) = LibTomFloatNative\okay())
        epsilon\exp := epsilon\exp - 100
        Standard\assert(number\real\mpf_add(@one @epsilon @sum) = LibTomFloatNative\okay())
        Standard\assert(number\real\mpf_sub(@sum @one @difference) = LibTomFloatNative\okay())
        Standard\assert(number\real\mpf_cmp(@difference @epsilon) = LibTomFloatNative\equal())
        Standard\assert(LibTomFloatNative\isZero(@difference) = LibTomFloatNative\no())
        number\real\mpf_clear(@difference)
        number\real\mpf_clear(@sum)
        number\real\mpf_clear(@epsilon)
        number\real\mpf_clear(@one)
        Standard\puts("LibTomFloat: 2^-100 survives addition to and subtraction from 1")
        return: 0
```

Восстановленное приращение точно совпадает с исходным ненулевым числом. Такой опыт проверяет сохранение разрядов, которые потерялись бы при binary64; все четыре числа освобождаются.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_extended_precision_increment.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_extended_precision_increment.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_f44fa6912feb2c9e"></a>
## `mpf_add_d`

в = а + б

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |
| `b` | `long` | Нативное целое слагаемое числа с плавающей точкой произвольной точности. † |
| `c` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |

**Тип результата LMX:** `int`.

```c
int mpf_add_d ( mp_float * a , long b , mp_float * c )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_add_d`](../number.lm2#L17942):**

```lm2
number\real\libtomfloat\mpf_add_d(input_a input_b input_c)
```

<details>
<summary>Подробности из документации библиотеки</summary>

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

</details>

**Реализация C:** [mpf_add_d.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_add_d.c&lang=ru#line-15)

Источник: [mpf_add_d.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_add_d.c#L1) · [tomfloat.h:75](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L75)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_add_d](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L75)


<a id="method-capi_e70f465842658115"></a>
## `mpf_asin`

б = асин(а)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |
| `b` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |

**Тип результата LMX:** `int`.

```c
int mpf_asin ( mp_float * a , mp_float * b )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_asin`](../number.lm2#L18116):**

```lm2
number\real\libtomfloat\mpf_asin(input_a input_b)
```

<details>
<summary>Подробности из документации библиотеки</summary>

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

</details>

**Реализация C:** [mpf_asin.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_asin.c&lang=ru#line-15)

Источник: [mpf_asin.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_asin.c#L1) · [tomfloat.h:98](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L98)

**По теме:** [DevDocs: asin (связанная операция C)](https://devdocs.io/c/numeric/math/asin) · [Википедия: Обратные тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D1%8B%D0%B5_%D1%82%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_asin](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L98)


<a id="method-capi_fc987d7507330bc2"></a>
## `mpf_atan`

б = атан(а)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |
| `b` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |

**Тип результата LMX:** `int`.

```c
int mpf_atan ( mp_float * a , mp_float * b )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_atan`](../number.lm2#L18123):**

```lm2
number\real\libtomfloat\mpf_atan(input_a input_b)
```

<details>
<summary>Подробности из документации библиотеки</summary>

y = y - (tan(y) - x)/(tan(y+0.1)-tan(x))

</details>

**Реализация C:** [mpf_atan.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_atan.c&lang=ru#line-17)

Источник: [mpf_atan.c:15](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_atan.c#L15) · [tomfloat.h:99](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L99)

**По теме:** [DevDocs: atan (связанная операция C)](https://devdocs.io/c/numeric/math/atan) · [Википедия: Обратные тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%9E%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D1%8B%D0%B5_%D1%82%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_atan](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L99)


<a id="method-capi_20240fc501ba4d4f"></a>
## `mpf_clear`

LibTomFloat, библиотека операций с плавающей запятой многократной точности

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |

```c
void mpf_clear ( mp_float * a )
```

**Нативный результат:** `void`.

**Форма вызова [`mpf_clear`](../number.lm2#L18090):**

```lm2
number\real\libtomfloat\mpf_clear(input_a)
```

<details>
<summary>Подробности из документации библиотеки</summary>

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

</details>

**Реализация C:** [mpf_clear.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_clear.c&lang=ru#line-15)

Источник: [mpf_clear.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_clear.c#L1) · [tomfloat.h:27](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L27)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_clear](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L27)


<a id="method-capi_2f1b4a09677d8ef8"></a>
## `mpf_clear_multi`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

```c
void mpf_clear_multi ( mp_float * a , ... )
```

**Нативный результат:** `void`.

**Форма вызова `mpf_clear_multi`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [mpf_clear_multi.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_clear_multi.c&lang=ru#line-16)

Источник: [tomfloat.h:30](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L30)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_clear_multi](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L30)


<a id="method-capi_48095c3c0ba9665c"></a>
## `mpf_cmp`

сравнивает

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |
| `b` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |

**Тип результата LMX:** `int`.

```c
int mpf_cmp ( mp_float * a , mp_float * b )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_cmp`](../number.lm2#L18130):**

```lm2
number\real\libtomfloat\mpf_cmp(input_a input_b)
```

<details>
<summary>Подробности из документации библиотеки</summary>

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

</details>

**Реализация C:** [mpf_cmp.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_cmp.c&lang=ru#line-15)

Источник: [mpf_cmp.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_cmp.c#L1) · [tomfloat.h:80](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L80) · [tomfloat.h:81](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L81)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_cmp](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L81)


<a id="method-capi_2f9408b56a46ad38"></a>
## `mpf_cmp_d`

LibTomFloat, библиотека операций с плавающей запятой многократной точности

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |
| `b` | `long` | Нативное целое для сравнения с числом с плавающей точкой. † |
| `res` | `@int` | Место для результата сравнения по порядку. † |

**Тип результата LMX:** `int`.

```c
int mpf_cmp_d ( mp_float * a , long b , int * res )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_cmp_d`](../number.lm2#L17927):**

```lm2
number\real\libtomfloat\mpf_cmp_d(input_a input_b input_res)
```

<details>
<summary>Подробности из документации библиотеки</summary>

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

</details>

**Реализация C:** [mpf_cmp_d.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_cmp_d.c&lang=ru#line-15)

Источник: [mpf_cmp_d.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_cmp_d.c#L1) · [tomfloat.h:82](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L82)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_cmp_d](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L82)


<a id="method-capi_f730f5dac6fc7c4d"></a>
## `mpf_const_0`

константы

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |

**Тип результата LMX:** `int`.

```c
int mpf_const_0 ( mp_float * a )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_const_0`](../number.lm2#L17997):**

```lm2
number\real\libtomfloat\mpf_const_0(input_a)
```

<a id="worked-capi_f730f5dac6fc7c4d"></a>
**Пример на LMX · `mpf_const_0`**

Сверим ответ `mpf_const_0` с контрольным значением `expected` того же типа.

```lm2
int: observed number\real\libtomfloat\mpf_const_0(a)
int: matches observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

<details>
<summary>Подробности из документации библиотеки</summary>

ноль определяется как 0 * 2^1

</details>

**Реализация C:** [mpf_const_0.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_0.c&lang=ru#line-16)

Источник: [mpf_const_0.c:15](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_0.c#L15) · [tomfloat.h:42](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L42) · [tomfloat.h:43](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L43)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_const_0](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L43)


<a id="method-capi_98ca656df55090da"></a>
## `mpf_const_1pi`

1/Пи

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |

**Тип результата LMX:** `int`.

```c
int mpf_const_1pi ( mp_float * a )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_const_1pi`](../number.lm2#L18003):**

```lm2
number\real\libtomfloat\mpf_const_1pi(input_a)
```

<details>
<summary>Подробности из документации библиотеки</summary>

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

</details>

**Реализация C:** [mpf_const_1pi.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_1pi.c&lang=ru#line-15)

Источник: [mpf_const_1pi.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_1pi.c#L1) · [tomfloat.h:56](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L56)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_const_1pi](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L56)


<a id="method-capi_7b0ed449f1d4ffcc"></a>
## `mpf_const_1r2`

1/кв.(2)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |

**Тип результата LMX:** `int`.

```c
int mpf_const_1r2 ( mp_float * a )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_const_1r2`](../number.lm2#L18009):**

```lm2
number\real\libtomfloat\mpf_const_1r2(input_a)
```

<details>
<summary>Подробности из документации библиотеки</summary>

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

</details>

**Реализация C:** [mpf_const_1r2.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_1r2.c&lang=ru#line-15)

Источник: [mpf_const_1r2.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_1r2.c#L1) · [tomfloat.h:60](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L60)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_const_1r2](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L60)


<a id="method-capi_7aa952d7cb6ac57f"></a>
## `mpf_const_2pi`

2/Пи

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |

**Тип результата LMX:** `int`.

```c
int mpf_const_2pi ( mp_float * a )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_const_2pi`](../number.lm2#L18015):**

```lm2
number\real\libtomfloat\mpf_const_2pi(input_a)
```

<details>
<summary>Подробности из документации библиотеки</summary>

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

</details>

**Реализация C:** [mpf_const_2pi.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_2pi.c&lang=ru#line-15)

Источник: [mpf_const_2pi.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_2pi.c#L1) · [tomfloat.h:57](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L57)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_const_2pi](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L57)


<a id="method-capi_c333f3df8b97b454"></a>
## `mpf_const_2rpi`

2/кв.(Пи)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |

**Тип результата LMX:** `int`.

```c
int mpf_const_2rpi ( mp_float * a )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_const_2rpi`](../number.lm2#L18021):**

```lm2
number\real\libtomfloat\mpf_const_2rpi(input_a)
```

<details>
<summary>Подробности из документации библиотеки</summary>

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

</details>

**Реализация C:** [mpf_const_2rpi.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_2rpi.c&lang=ru#line-15)

Источник: [mpf_const_2rpi.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_2rpi.c#L1) · [tomfloat.h:58](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L58)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_const_2rpi](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L58)


<a id="method-capi_18a254230cc03683"></a>
## `mpf_const_d`

действительный д

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |
| `d` | `long` | Нативная целая константа для представления с произвольной точностью. † |

**Тип результата LMX:** `int`.

```c
int mpf_const_d ( mp_float * a , long d )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_const_d`](../number.lm2#L17912):**

```lm2
number\real\libtomfloat\mpf_const_d(input_a input_d)
```

<details>
<summary>Подробности из документации библиотеки</summary>

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

</details>

**Реализация C:** [mpf_const_d.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_d.c&lang=ru#line-15)

Источник: [mpf_const_d.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_d.c#L1) · [tomfloat.h:44](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L44)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_const_d](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L44)


<a id="method-capi_a9c26559e130ddba"></a>
## `mpf_const_e`

математические константы в том виде, в котором они представлены в math.h

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |

**Тип результата LMX:** `int`.

```c
int mpf_const_e ( mp_float * a )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_const_e`](../number.lm2#L18027):**

```lm2
number\real\libtomfloat\mpf_const_e(input_a)
```

<details>
<summary>Подробности из документации библиотеки</summary>

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

</details>

**Реализация C:** [mpf_const_e.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_e.c&lang=ru#line-15)

Источник: [mpf_const_e.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_e.c#L1) · [tomfloat.h:48](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L48) · [tomfloat.h:49](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L49)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_const_e](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L49)


<a id="method-capi_d4cf5f51443d88f1"></a>
## `mpf_const_l10e`

log_10 е

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |

**Тип результата LMX:** `int`.

```c
int mpf_const_l10e ( mp_float * a )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_const_l10e`](../number.lm2#L18033):**

```lm2
number\real\libtomfloat\mpf_const_l10e(input_a)
```

<details>
<summary>Подробности из документации библиотеки</summary>

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

</details>

**Реализация C:** [mpf_const_l10e.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_l10e.c&lang=ru#line-15)

Источник: [mpf_const_l10e.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_l10e.c#L1) · [tomfloat.h:51](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L51)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_const_l10e](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L51)


<a id="method-capi_02d37ba18de7d7bc"></a>
## `mpf_const_l2e`

log_2 е

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |

**Тип результата LMX:** `int`.

```c
int mpf_const_l2e ( mp_float * a )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_const_l2e`](../number.lm2#L18039):**

```lm2
number\real\libtomfloat\mpf_const_l2e(input_a)
```

<details>
<summary>Подробности из документации библиотеки</summary>

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

</details>

**Реализация C:** [mpf_const_l2e.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_l2e.c&lang=ru#line-15)

Источник: [mpf_const_l2e.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_l2e.c#L1) · [tomfloat.h:50](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L50)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_const_l2e](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L50)


<a id="method-capi_007bc709b0f5f8a4"></a>
## `mpf_const_le2`

log_e 2

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |

**Тип результата LMX:** `int`.

```c
int mpf_const_le2 ( mp_float * a )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_const_le2`](../number.lm2#L18045):**

```lm2
number\real\libtomfloat\mpf_const_le2(input_a)
```

<details>
<summary>Подробности из документации библиотеки</summary>

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

</details>

**Реализация C:** [mpf_const_le2.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_le2.c&lang=ru#line-15)

Источник: [mpf_const_le2.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_le2.c#L1) · [tomfloat.h:52](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L52)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_const_le2](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L52)


<a id="method-capi_3fbe6e72764f71ef"></a>
## `mpf_const_ln_d`

а = ln(б)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |
| `b` | `long` | Целое, натуральный логарифм которого вычисляется. † |

**Тип результата LMX:** `int`.

```c
int mpf_const_ln_d ( mp_float * a , long b )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_const_ln_d`](../number.lm2#L17893):**

```lm2
number\real\libtomfloat\mpf_const_ln_d(input_a input_b)
```

<details>
<summary>Подробности из документации библиотеки</summary>

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

</details>

**Реализация C:** [mpf_const_ln_d.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_ln_d.c&lang=ru#line-15)

Источник: [mpf_const_ln_d.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_ln_d.c#L1) · [tomfloat.h:45](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L45)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_const_ln_d](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L45)


<a id="method-capi_84bae14db7413476"></a>
## `mpf_const_pi`

Пи

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |

**Тип результата LMX:** `int`.

```c
int mpf_const_pi ( mp_float * a )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_const_pi`](../number.lm2#L18051):**

```lm2
number\real\libtomfloat\mpf_const_pi(input_a)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Пи = 4 Арктана(1)

</details>

**Реализация C:** [mpf_const_pi.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_pi.c&lang=ru#line-17)

Источник: [mpf_const_pi.c:16](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_pi.c#L16) · [tomfloat.h:53](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L53)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_const_pi](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L53)


<a id="method-capi_e8c0c280fa256be8"></a>
## `mpf_const_pi2`

Пи/2

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |

**Тип результата LMX:** `int`.

```c
int mpf_const_pi2 ( mp_float * a )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_const_pi2`](../number.lm2#L18057):**

```lm2
number\real\libtomfloat\mpf_const_pi2(input_a)
```

<details>
<summary>Подробности из документации библиотеки</summary>

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

</details>

**Реализация C:** [mpf_const_pi2.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_pi2.c&lang=ru#line-15)

Источник: [mpf_const_pi2.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_pi2.c#L1) · [tomfloat.h:54](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L54)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_const_pi2](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L54)


<a id="method-capi_375b1c9ba8112b5c"></a>
## `mpf_const_pi4`

Пи/4

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |

**Тип результата LMX:** `int`.

```c
int mpf_const_pi4 ( mp_float * a )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_const_pi4`](../number.lm2#L18063):**

```lm2
number\real\libtomfloat\mpf_const_pi4(input_a)
```

<details>
<summary>Подробности из документации библиотеки</summary>

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

</details>

**Реализация C:** [mpf_const_pi4.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_pi4.c&lang=ru#line-15)

Источник: [mpf_const_pi4.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_pi4.c#L1) · [tomfloat.h:55](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L55)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_const_pi4](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L55)


<a id="method-capi_8a841622c7c8fd55"></a>
## `mpf_const_r2`

кврт(2)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |

**Тип результата LMX:** `int`.

```c
int mpf_const_r2 ( mp_float * a )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_const_r2`](../number.lm2#L18069):**

```lm2
number\real\libtomfloat\mpf_const_r2(input_a)
```

<details>
<summary>Подробности из документации библиотеки</summary>

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

</details>

**Реализация C:** [mpf_const_r2.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_r2.c&lang=ru#line-15)

Источник: [mpf_const_r2.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_r2.c#L1) · [tomfloat.h:59](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L59)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_const_r2](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L59)


<a id="method-capi_fc0c8b3f89779159"></a>
## `mpf_const_sqrt_d`

а = sqrt(б);

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |
| `b` | `long` | Целое, квадратный корень которого вычисляется. † |

**Тип результата LMX:** `int`.

```c
int mpf_const_sqrt_d ( mp_float * a , long b )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_const_sqrt_d`](../number.lm2#L17900):**

```lm2
number\real\libtomfloat\mpf_const_sqrt_d(input_a input_b)
```

<details>
<summary>Подробности из документации библиотеки</summary>

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

</details>

**Реализация C:** [mpf_const_sqrt_d.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_sqrt_d.c&lang=ru#line-15)

Источник: [mpf_const_sqrt_d.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_sqrt_d.c#L1) · [tomfloat.h:46](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L46)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_const_sqrt_d](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L46)


<a id="method-capi_2f421e9a36dd92d9"></a>
## `mpf_copy`

LibTomFloat, библиотека операций с плавающей запятой многократной точности

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |
| `dest` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |

**Тип результата LMX:** `int`.

```c
int mpf_copy ( mp_float * src , mp_float * dest )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_copy`](../number.lm2#L18290):**

```lm2
number\real\libtomfloat\mpf_copy(input_src input_dest)
```

<details>
<summary>Подробности из документации библиотеки</summary>

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

</details>

**Реализация C:** [mpf_copy.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_copy.c&lang=ru#line-15)

Источник: [mpf_copy.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_copy.c#L1) · [tomfloat.h:34](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L34)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_copy](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L34)


<a id="method-capi_d5aa6643b3cc0f87"></a>
## `mpf_cos`

Триг

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |
| `b` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |

**Тип результата LMX:** `int`.

```c
int mpf_cos ( mp_float * a , mp_float * b )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_cos`](../number.lm2#L18137):**

```lm2
number\real\libtomfloat\mpf_cos(input_a input_b)
```

<a id="worked-capi_d5aa6643b3cc0f87"></a>
**Пример на LMX · `mpf_cos`**

Сверим ответ `mpf_cos` с контрольным значением `expected` того же типа.

```lm2
int: observed number\real\libtomfloat\mpf_cos(a b)
int: matches observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

<details>
<summary>Подробности из документации библиотеки</summary>

используя cos x == \sum_{n=0}^{\infty} ((-1)^n/(2n)) * x^2n

</details>

**Реализация C:** [mpf_cos.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_cos.c&lang=ru#line-16)

Источник: [mpf_cos.c:15](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_cos.c#L15) · [tomfloat.h:93](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L93) · [tomfloat.h:94](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L94)

**По теме:** [DevDocs: cos (связанная операция C)](https://devdocs.io/c/numeric/math/cos) · [Википедия: Тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_cos](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L94)


<a id="method-capi_03ccb17d61954630"></a>
## `mpf_div`

с = а/б

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |
| `b` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |
| `c` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |

**Тип результата LMX:** `int`.

```c
int mpf_div ( mp_float * a , mp_float * b , mp_float * c )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_div`](../number.lm2#L18254):**

```lm2
number\real\libtomfloat\mpf_div(input_a input_b input_c)
```

<details>
<summary>Подробности из документации библиотеки</summary>

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

</details>

**Реализация C:** [mpf_div.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_div.c&lang=ru#line-15)

Источник: [mpf_div.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_div.c#L1) · [tomfloat.h:72](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L72)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_div](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L72)


<a id="method-capi_0aa63fe908b6a181"></a>
## `mpf_div_2`

б = а/2

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |
| `b` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |

**Тип результата LMX:** `int`.

```c
int mpf_div_2 ( mp_float * a , mp_float * b )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_div_2`](../number.lm2#L18144):**

```lm2
number\real\libtomfloat\mpf_div_2(input_a input_b)
```

<details>
<summary>Подробности из документации библиотеки</summary>

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

</details>

**Реализация C:** [mpf_div_2.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_div_2.c&lang=ru#line-15)

Источник: [mpf_div_2.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_div_2.c#L1) · [tomfloat.h:68](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L68)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_div_2](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L68)


<a id="method-capi_2744afd3163b7aa4"></a>
## `mpf_div_d`

с = а/б

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |
| `b` | `long` | Нативный целый делитель. † |
| `c` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |

**Тип результата LMX:** `int`.

```c
int mpf_div_d ( mp_float * a , long b , mp_float * c )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_div_d`](../number.lm2#L17950):**

```lm2
number\real\libtomfloat\mpf_div_d(input_a input_b input_c)
```

<details>
<summary>Подробности из документации библиотеки</summary>

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

</details>

**Реализация C:** [mpf_div_d.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_div_d.c&lang=ru#line-15)

Источник: [mpf_div_d.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_div_d.c#L1) · [tomfloat.h:78](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L78)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_div_d](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L78)


<a id="method-capi_8c46b35b56ad2f9b"></a>
## `mpf_exch`

LibTomFloat, библиотека операций с плавающей запятой многократной точности

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |
| `b` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |

```c
void mpf_exch ( mp_float * a , mp_float * b )
```

**Нативный результат:** `void`.

**Форма вызова [`mpf_exch`](../number.lm2#L18232):**

```lm2
number\real\libtomfloat\mpf_exch(input_a input_b)
```

<details>
<summary>Подробности из документации библиотеки</summary>

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

</details>

**Реализация C:** [mpf_exch.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_exch.c&lang=ru#line-15)

Источник: [mpf_exch.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_exch.c#L1) · [tomfloat.h:35](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L35)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_exch](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L35)


<a id="method-capi_8cd3d17e7e95bc52"></a>
## `mpf_exp`

Алгебра

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |
| `b` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |

**Тип результата LMX:** `int`.

```c
int mpf_exp ( mp_float * a , mp_float * b )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_exp`](../number.lm2#L18151):**

```lm2
number\real\libtomfloat\mpf_exp(input_a input_b)
```

<details>
<summary>Подробности из документации библиотеки</summary>

вычислите b = e^a, используя e^x == \sum_{n=0}^{\infty} {1 \over n!}x^n

</details>

**Реализация C:** [mpf_exp.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_exp.c&lang=ru#line-17)

Источник: [mpf_exp.c:16](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_exp.c#L16) · [tomfloat.h:85](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L85) · [tomfloat.h:86](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L86)

**По теме:** [DevDocs: exp (связанная операция C)](https://devdocs.io/c/numeric/math/exp) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_exp](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L86)


<a id="method-capi_5abf8394302bb334"></a>
## `mpf_from_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |
| `str` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `radix` | `mp_digit` | Основание системы счисления для преобразования числа. † |

**Тип результата LMX:** `int`.

```c
int mpf_from_string ( mp_float * a , const char * str , mp_digit radix )
```

**Нативный результат:** `int`.

**Форма вызова `mpf_from_string`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [tomfloat.h:103](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L103)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_from_string](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L103)


<a id="method-capi_8e03711a1c8704c5"></a>
## `mpf_init`

инициализаторы

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |
| `radix` | `long` | Основание системы счисления для преобразования числа. † |

**Тип результата LMX:** `int`.

```c
int mpf_init ( mp_float * a , long radix )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_init`](../number.lm2#L17874):**

```lm2
number\real\libtomfloat\mpf_init(input_a input_radix)
```

<details>
<summary>Подробности из документации библиотеки</summary>

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

</details>

**Реализация C:** [mpf_init.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_init.c&lang=ru#line-15)

Источник: [mpf_init.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_init.c#L1) · [tomfloat.h:25](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L25) · [tomfloat.h:26](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L26)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_init](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L26)


<a id="method-capi_7311b870ffdbb78e"></a>
## `mpf_init_copy`

LibTomFloat, библиотека операций с плавающей запятой многократной точности

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |
| `b` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |

**Тип результата LMX:** `int`.

```c
int mpf_init_copy ( mp_float * a , mp_float * b )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_init_copy`](../number.lm2#L18158):**

```lm2
number\real\libtomfloat\mpf_init_copy(input_a input_b)
```

<details>
<summary>Подробности из документации библиотеки</summary>

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

</details>

**Реализация C:** [mpf_init_copy.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_init_copy.c&lang=ru#line-15)

Источник: [mpf_init_copy.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_init_copy.c#L1) · [tomfloat.h:32](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L32)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_init_copy](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L32)


<a id="method-capi_b27014a0c9682c7b"></a>
## `mpf_init_multi`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `radix` | `long` | Основание системы счисления для преобразования числа. † |
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `int`.

```c
int mpf_init_multi ( long radix , mp_float * a , ... )
```

**Нативный результат:** `int`.

**Форма вызова `mpf_init_multi`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [mpf_init_multi.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_init_multi.c&lang=ru#line-16)

Источник: [tomfloat.h:29](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L29)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_init_multi](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L29)


<a id="method-capi_19dc811c7ef17da6"></a>
## `mpf_inv`

б = 1/а

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |
| `b` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |

**Тип результата LMX:** `int`.

```c
int mpf_inv ( mp_float * a , mp_float * b )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_inv`](../number.lm2#L18165):**

```lm2
number\real\libtomfloat\mpf_inv(input_a input_b)
```

<details>
<summary>Подробности из документации библиотеки</summary>

вычислить 1/x по (1/sqrt(x))^2

</details>

**Реализация C:** [mpf_inv.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_inv.c&lang=ru#line-16)

Источник: [mpf_inv.c:15](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_inv.c#L15) · [tomfloat.h:90](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L90)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_inv](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L90)


<a id="method-capi_afce5d2174c7764a"></a>
## `mpf_invsqrt`

б = 1/кв.(а)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |
| `b` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |

**Тип результата LMX:** `int`.

```c
int mpf_invsqrt ( mp_float * a , mp_float * b )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_invsqrt`](../number.lm2#L18172):**

```lm2
number\real\libtomfloat\mpf_invsqrt(input_a input_b)
```

<details>
<summary>Подробности из документации библиотеки</summary>

используя method Ньютонов, мы имеем 1/sqrt(x) = Y_{n+1} = y_n * ((3 - xy^2_n)/2)

</details>

**Реализация C:** [mpf_invsqrt.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_invsqrt.c&lang=ru#line-16)

Источник: [mpf_invsqrt.c:15](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_invsqrt.c#L15) · [tomfloat.h:89](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L89)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_invsqrt](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L89)


<a id="method-capi_582d2cacdc5ad7c3"></a>
## `mpf_iterations`

LibTomFloat, библиотека операций с плавающей запятой многократной точности

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |

**Тип результата LMX:** `int`.

```c
int mpf_iterations ( mp_float * a )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_iterations`](../number.lm2#L18075):**

```lm2
number\real\libtomfloat\mpf_iterations(input_a)
```

<details>
<summary>Подробности из документации библиотеки</summary>

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

</details>

**Реализация C:** [mpf_iterations.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_iterations.c&lang=ru#line-15)

Источник: [mpf_iterations.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_iterations.c#L1) · [tomfloat.h:40](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L40)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_iterations](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L40)


<a id="method-capi_69c7250e3bd01b34"></a>
## `mpf_ln`

б = ln а

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |
| `b` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |

**Тип результата LMX:** `int`.

```c
int mpf_ln ( mp_float * a , mp_float * b )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_ln`](../number.lm2#L18179):**

```lm2
number\real\libtomfloat\mpf_ln(input_a input_b)
```

<a id="worked-capi_69c7250e3bd01b34"></a>
**Пример на LMX · `mpf_ln`**

Сверим ответ `mpf_ln` с контрольным значением `expected` того же типа.

```lm2
int: observed number\real\libtomfloat\mpf_ln(a b)
int: matches observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

<details>
<summary>Подробности из документации библиотеки</summary>

Используя приближение Ньютона y1 = y - (e^y - x)/e^y

Который быстро сходится, и мы можем повторно использовать e^y, поэтому вычисляем его только один раз за цикл.

</details>

**Реализация C:** [mpf_ln.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_ln.c&lang=ru#line-22)

Источник: [mpf_ln.c:15](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_ln.c#L15) · [tomfloat.h:88](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L88)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_ln](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L88)


<a id="method-capi_2186c8ebda070eb5"></a>
## `mpf_mul`

в = а * б

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |
| `b` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |
| `c` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |

**Тип результата LMX:** `int`.

```c
int mpf_mul ( mp_float * a , mp_float * b , mp_float * c )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_mul`](../number.lm2#L18262):**

```lm2
number\real\libtomfloat\mpf_mul(input_a input_b input_c)
```

<details>
<summary>Подробности из документации библиотеки</summary>

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

</details>

**Реализация C:** [mpf_mul.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_mul.c&lang=ru#line-15)

Источник: [mpf_mul.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_mul.c#L1) · [tomfloat.h:71](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L71)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_mul](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L71)


<a id="method-capi_e6f12c286aebde9a"></a>
## `mpf_mul_2`

базовая математика

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |
| `b` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |

**Тип результата LMX:** `int`.

```c
int mpf_mul_2 ( mp_float * a , mp_float * b )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_mul_2`](../number.lm2#L18186):**

```lm2
number\real\libtomfloat\mpf_mul_2(input_a input_b)
```

<details>
<summary>Подробности из документации библиотеки</summary>

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

</details>

**Реализация C:** [mpf_mul_2.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_mul_2.c&lang=ru#line-15)

Источник: [mpf_mul_2.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_mul_2.c#L1) · [tomfloat.h:66](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L66) · [tomfloat.h:67](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L67)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_mul_2](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L67)


<a id="method-capi_e6c67d24cd0d5706"></a>
## `mpf_mul_d`

в = а * б

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |
| `b` | `long` | Нативный целый множитель. † |
| `c` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |

**Тип результата LMX:** `int`.

```c
int mpf_mul_d ( mp_float * a , long b , mp_float * c )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_mul_d`](../number.lm2#L17958):**

```lm2
number\real\libtomfloat\mpf_mul_d(input_a input_b input_c)
```

<details>
<summary>Подробности из документации библиотеки</summary>

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

</details>

**Реализация C:** [mpf_mul_d.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_mul_d.c&lang=ru#line-15)

Источник: [mpf_mul_d.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_mul_d.c#L1) · [tomfloat.h:77](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L77)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_mul_d](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L77)


<a id="method-capi_9df98605170586f7"></a>
## `mpf_neg`

отрицание

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |
| `b` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |

**Тип результата LMX:** `int`.

```c
int mpf_neg ( mp_float * a , mp_float * b )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_neg`](../number.lm2#L18193):**

```lm2
number\real\libtomfloat\mpf_neg(input_a input_b)
```

<details>
<summary>Подробности из документации библиотеки</summary>

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

</details>

**Реализация C:** [mpf_neg.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_neg.c&lang=ru#line-15)

Источник: [mpf_neg.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_neg.c#L1) · [tomfloat.h:64](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L64)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_neg](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L64)


<a id="method-capi_84d532432567cdf5"></a>
## `mpf_normalize`

сопровождающие/разное

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |

**Тип результата LMX:** `int`.

```c
int mpf_normalize ( mp_float * a )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_normalize`](../number.lm2#L18081):**

```lm2
number\real\libtomfloat\mpf_normalize(input_a)
```

<a id="worked-capi_84d532432567cdf5"></a>
**Пример на LMX · `mpf_normalize`**

Сверим ответ `mpf_normalize` с контрольным значением `expected` того же типа.

```lm2
int: observed number\real\libtomfloat\mpf_normalize(a)
int: matches observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

<details>
<summary>Подробности из документации библиотеки</summary>

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

</details>

**Реализация C:** [mpf_normalize.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_normalize.c&lang=ru#line-15)

Источник: [mpf_normalize.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_normalize.c#L1) · [tomfloat.h:37](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L37) · [tomfloat.h:38](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L38)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_normalize](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L38)


<a id="method-capi_936f2bedaf895c87"></a>
## `mpf_normalize_to`

LibTomFloat, библиотека операций с плавающей запятой многократной точности

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |
| `radix` | `long` | Основание системы счисления для преобразования числа. † |

**Тип результата LMX:** `int`.

```c
int mpf_normalize_to ( mp_float * a , long radix )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_normalize_to`](../number.lm2#L17881):**

```lm2
number\real\libtomfloat\mpf_normalize_to(input_a input_radix)
```

<details>
<summary>Подробности из документации библиотеки</summary>

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

</details>

**Реализация C:** [mpf_normalize_to.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_normalize_to.c&lang=ru#line-15)

Источник: [mpf_normalize_to.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_normalize_to.c#L1) · [tomfloat.h:39](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L39)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_normalize_to](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L39)


<a id="method-capi_b586c0bbce1f11e6"></a>
## `mpf_pow`

с = а^б

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |
| `b` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |
| `c` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |

**Тип результата LMX:** `int`.

```c
int mpf_pow ( mp_float * a , mp_float * b , mp_float * c )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_pow`](../number.lm2#L18270):**

```lm2
number\real\libtomfloat\mpf_pow(input_a input_b input_c)
```

<details>
<summary>Подробности из документации библиотеки</summary>

у нас есть e^x, так почему бы не написать a^b как e^(lna * b);-) w00t w00t

</details>

**Реализация C:** [mpf_pow.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_pow.c&lang=ru#line-16)

Источник: [mpf_pow.c:15](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_pow.c#L15) · [tomfloat.h:87](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L87)

**По теме:** [DevDocs: pow (связанная операция C)](https://devdocs.io/c/numeric/math/pow) · [Википедия: Возведение в степень](https://ru.wikipedia.org/wiki/%D0%92%D0%BE%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5_%D0%B2_%D1%81%D1%82%D0%B5%D0%BF%D0%B5%D0%BD%D1%8C) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_pow](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L87)


<a id="method-capi_466d7935555a7392"></a>
## `mpf_sin`

б = грех(а)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |
| `b` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |

**Тип результата LMX:** `int`.

```c
int mpf_sin ( mp_float * a , mp_float * b )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_sin`](../number.lm2#L18200):**

```lm2
number\real\libtomfloat\mpf_sin(input_a input_b)
```

<details>
<summary>Подробности из документации библиотеки</summary>

используя sin x == \sum_{n=0}^{\infty} ((-1)^n/(2n+1)) * x^(2n+1)

</details>

**Реализация C:** [mpf_sin.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_sin.c&lang=ru#line-16)

Источник: [mpf_sin.c:15](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_sin.c#L15) · [tomfloat.h:95](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L95)

**По теме:** [DevDocs: sin (связанная операция C)](https://devdocs.io/c/numeric/math/sin) · [Википедия: Тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_sin](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L95)


<a id="method-capi_f6f51896f924bded"></a>
## `mpf_sqr`

б = а^2

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |
| `b` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |

**Тип результата LMX:** `int`.

```c
int mpf_sqr ( mp_float * a , mp_float * b )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_sqr`](../number.lm2#L18207):**

```lm2
number\real\libtomfloat\mpf_sqr(input_a input_b)
```

<details>
<summary>Подробности из документации библиотеки</summary>

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

</details>

**Реализация C:** [mpf_sqr.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_sqr.c&lang=ru#line-15)

Источник: [mpf_sqr.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_sqr.c#L1) · [tomfloat.h:73](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L73)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_sqr](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L73)


<a id="method-capi_82518e7ce3f7f104"></a>
## `mpf_sqrt`

б = кврт(а)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |
| `b` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |

**Тип результата LMX:** `int`.

```c
int mpf_sqrt ( mp_float * a , mp_float * b )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_sqrt`](../number.lm2#L18214):**

```lm2
number\real\libtomfloat\mpf_sqrt(input_a input_b)
```

<details>
<summary>Подробности из документации библиотеки</summary>

вычислить, используя sqrt(x) = y_{n+1} = 0.5 * (y_{n} + x/y_{n})

</details>

**Реализация C:** [mpf_sqrt.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_sqrt.c&lang=ru#line-16)

Источник: [mpf_sqrt.c:15](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_sqrt.c#L15) · [tomfloat.h:91](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L91)

**По теме:** [DevDocs: sqrt (связанная операция C)](https://devdocs.io/c/numeric/math/sqrt) · [Википедия: Корень (математика)](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D0%B5%D0%BD%D1%8C_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_sqrt](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L91)


<a id="method-capi_12cbe832d8704371"></a>
## `mpf_sub`

в = а - б

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |
| `b` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |
| `c` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |

**Тип результата LMX:** `int`.

```c
int mpf_sub ( mp_float * a , mp_float * b , mp_float * c )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_sub`](../number.lm2#L18278):**

```lm2
number\real\libtomfloat\mpf_sub(input_a input_b input_c)
```

<details>
<summary>Подробности из документации библиотеки</summary>

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

</details>

**Реализация C:** [mpf_sub.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_sub.c&lang=ru#line-15)

Источник: [mpf_sub.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_sub.c#L1) · [tomfloat.h:70](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L70)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_sub](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L70)


<a id="method-capi_82f606dc7085092e"></a>
## `mpf_sub_d`

в = а - б

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |
| `b` | `long` | Нативное целое вычитаемое из числа с плавающей точкой произвольной точности. † |
| `c` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |

**Тип результата LMX:** `int`.

```c
int mpf_sub_d ( mp_float * a , long b , mp_float * c )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_sub_d`](../number.lm2#L17966):**

```lm2
number\real\libtomfloat\mpf_sub_d(input_a input_b input_c)
```

<details>
<summary>Подробности из документации библиотеки</summary>

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

</details>

**Реализация C:** [mpf_sub_d.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_sub_d.c&lang=ru#line-15)

Источник: [mpf_sub_d.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_sub_d.c#L1) · [tomfloat.h:76](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L76)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_sub_d](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L76)


<a id="method-capi_d08816e66a905e52"></a>
## `mpf_tan`

б = загар(а)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |
| `b` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |

**Тип результата LMX:** `int`.

```c
int mpf_tan ( mp_float * a , mp_float * b )
```

**Нативный результат:** `int`.

**Форма вызова [`mpf_tan`](../number.lm2#L18221):**

```lm2
number\real\libtomfloat\mpf_tan(input_a input_b)
```

<details>
<summary>Подробности из документации библиотеки</summary>

tan = sin/cos, возможно, исправим это позже

</details>

**Реализация C:** [mpf_tan.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_tan.c&lang=ru#line-16)

Источник: [mpf_tan.c:15](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_tan.c#L15) · [tomfloat.h:96](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L96)

**По теме:** [DevDocs: tan (связанная операция C)](https://devdocs.io/c/numeric/math/tan) · [Википедия: Тригонометрические функции](https://ru.wikipedia.org/wiki/%D0%A2%D1%80%D0%B8%D0%B3%D0%BE%D0%BD%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D0%B8) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_tan](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L96)


<a id="method-capi_7ddf466f5c2f9226"></a>
## `mpf_to_string`

ASCII <=> mp_float конверсии

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `@mp_float` | Число с плавающей точкой повышенной точности для арифметики LibTomFloat. † |
| `radix` | `mp_digit` | Основание системы счисления для преобразования числа. † |

**Тип результата LMX:** `@char`.

```c
char * mpf_to_string ( mp_float * a , mp_digit radix )
```

**Нативный результат:** `char *`.

**Форма вызова `mpf_to_string`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [tomfloat.h:101](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L101) · [tomfloat.h:102](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L102)

**По теме:** [DevDocs: Арифметические типы C](https://devdocs.io/c/language/arithmetic_types) · [Википедия: Длинная арифметика](https://ru.wikipedia.org/wiki/%D0%94%D0%BB%D0%B8%D0%BD%D0%BD%D0%B0%D1%8F_%D0%B0%D1%80%D0%B8%D1%84%D0%BC%D0%B5%D1%82%D0%B8%D0%BA%D0%B0) · [Репозиторий: libtomfloat: mpf_to_string](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L102)
