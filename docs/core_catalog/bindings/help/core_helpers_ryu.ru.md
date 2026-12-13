# core_helpers:ryu — справка по методам

Закреплённая версия исходников: `pinned snapshot 2026-02-09 (upstream CMake version 2.0)`. Лицензия: Apache-2.0.

<a id="example"></a>
## Пример на LMX · `d2s_buffered_n`

Запишем число 1 в научной форме. Подготовим доступный для записи буфер `buffer` не меньше 25 байтов.

```lm2
ScientificText:
    @char: buffer
    return: int
    run:
        double: value := 1.0
        return: text\ryu\d2s_buffered_n(value buffer)
```

Первые три байта содержат `1E0`. Функция возвращает длину 3 и не дописывает нуль в конце.

[`d2s_buffered_n`](#method-capi_03546f11cfae0158)

## Практические примеры

- [Записать десятичную цену и малое число](#scenario-more_data_ryu_decimal)

## Примеры вызовов

[`d2s`](#worked-capi_fd0a3185c5797f11)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_11025e2f6345f24a"></a>
## `d2exp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `double` | Двоичное число с плавающей точкой для представления десятичным текстом. † |
| `precision` | `uint32_t` | Число цифр после десятичной точки в запрошенном десятичном представлении. † |

**Тип результата LMX:** `@char`.

```c
char * d2exp ( double d , uint32_t precision )
```

**Нативный результат:** `char *`.

**Форма вызова [`d2exp`](../text.lm2#L8127):**

```lm2
text\ryu\d2exp(input_d input_precision)
```

**Реализация C:** [d2fixed.c:814](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2fixed.c&lang=ru#line-814)

Источник: [ryu.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=ru#line-40) · [Адаптер LMX: text.lm2:8120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8120)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: ryu.h:40 (ryu: d2exp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=ru#line-40) · [Адаптер LMX: text.lm2:8120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8120)


<a id="method-capi_77ce8f061c5aaffe"></a>
## `d2exp_buffered`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `double` | Двоичное число с плавающей точкой для представления десятичным текстом. † |
| `precision` | `uint32_t` | Число цифр после десятичной точки в запрошенном десятичном представлении. † |
| `result` | `@char` | Целевой буфер десятичного текста вместе с завершающим нулём. † |

```c
void d2exp_buffered ( double d , uint32_t precision , char * result )
```

**Нативный результат:** `void`.

**Форма вызова [`d2exp_buffered`](../text.lm2#L8168):**

```lm2
text\ryu\d2exp_buffered(input_d input_precision input_result)
```

**Реализация C:** [d2fixed.c:809](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2fixed.c&lang=ru#line-809)

Источник: [ryu.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=ru#line-39) · [Адаптер LMX: text.lm2:8160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8160)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: ryu.h:39 (ryu: d2exp_buffered)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=ru#line-39) · [Адаптер LMX: text.lm2:8160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8160)


<a id="method-capi_cdbcbe22a8a84fae"></a>
## `d2exp_buffered_n`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `double` | Двоичное число с плавающей точкой для представления десятичным текстом. † |
| `precision` | `uint32_t` | Число цифр после десятичной точки в запрошенном десятичном представлении. † |
| `result` | `@char` | Целевой буфер десятичных символов; этот вариант возвращает их число и не добавляет завершающий ноль. † |

**Тип результата LMX:** `int`.

```c
int d2exp_buffered_n ( double d , uint32_t precision , char * result )
```

**Нативный результат:** `int`.

**Форма вызова [`d2exp_buffered_n`](../text.lm2#L8148):**

```lm2
text\ryu\d2exp_buffered_n(input_d input_precision input_result)
```

**Реализация C:** [d2fixed.c:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2fixed.c&lang=ru#line-566)

Источник: [ryu.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=ru#line-38) · [Адаптер LMX: text.lm2:8138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8138)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: ryu.h:38 (ryu: d2exp_buffered_n)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=ru#line-38) · [Адаптер LMX: text.lm2:8138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8138)


<a id="method-capi_b5fb26a82ffe72f5"></a>
## `d2fixed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `double` | Двоичное число с плавающей точкой для представления десятичным текстом. † |
| `precision` | `uint32_t` | Число цифр после десятичной точки в запрошенном десятичном представлении. † |

**Тип результата LMX:** `@char`.

```c
char * d2fixed ( double d , uint32_t precision )
```

**Нативный результат:** `char *`.

**Форма вызова [`d2fixed`](../text.lm2#L8133):**

```lm2
text\ryu\d2fixed(input_d input_precision)
```

**Реализация C:** [d2fixed.c:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2fixed.c&lang=ru#line-557)

Источник: [ryu.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=ru#line-36) · [Адаптер LMX: text.lm2:8120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8120)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: ryu.h:36 (ryu: d2fixed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=ru#line-36) · [Адаптер LMX: text.lm2:8120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8120)


<a id="method-capi_72fc51554d93895d"></a>
## `d2fixed_buffered`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `double` | Двоичное число с плавающей точкой для представления десятичным текстом. † |
| `precision` | `uint32_t` | Число цифр после десятичной точки в запрошенном десятичном представлении. † |
| `result` | `@char` | Целевой буфер десятичного текста вместе с завершающим нулём. † |

```c
void d2fixed_buffered ( double d , uint32_t precision , char * result )
```

**Нативный результат:** `void`.

**Форма вызова [`d2fixed_buffered`](../text.lm2#L8175):**

```lm2
text\ryu\d2fixed_buffered(input_d input_precision input_result)
```

**Реализация C:** [d2fixed.c:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2fixed.c&lang=ru#line-552)

Источник: [ryu.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=ru#line-35) · [Адаптер LMX: text.lm2:8160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8160)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: ryu.h:35 (ryu: d2fixed_buffered)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=ru#line-35) · [Адаптер LMX: text.lm2:8160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8160)


<a id="method-capi_186a896bcd88ac05"></a>
## `d2fixed_buffered_n`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `double` | Двоичное число с плавающей точкой для представления десятичным текстом. † |
| `precision` | `uint32_t` | Число цифр после десятичной точки в запрошенном десятичном представлении. † |
| `result` | `@char` | Целевой буфер десятичных символов; этот вариант возвращает их число и не добавляет завершающий ноль. † |

**Тип результата LMX:** `int`.

```c
int d2fixed_buffered_n ( double d , uint32_t precision , char * result )
```

**Нативный результат:** `int`.

**Форма вызова [`d2fixed_buffered_n`](../text.lm2#L8156):**

```lm2
text\ryu\d2fixed_buffered_n(input_d input_precision input_result)
```

**Реализация C:** [d2fixed.c:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2fixed.c&lang=ru#line-358)

Источник: [ryu.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=ru#line-34) · [Адаптер LMX: text.lm2:8138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8138)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: ryu.h:34 (ryu: d2fixed_buffered_n)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=ru#line-34) · [Адаптер LMX: text.lm2:8138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8138)

<a id="scenario-more_data_ryu_decimal"></a>
**Записать десятичную цену и малое число**

Запишем цену с двумя цифрами после точки и отдельно представим малое число в краткой форме. Варианты buffered_n возвращают число записанных байтов без завершающего нуля.

```lm3
include: "../bindings/text.lm2"
include: "../bindings/standard.lm2"

RyuDecimal:
    return: int
    run:
        [32]char: price
        [32]char: small
        int: priceLength := text\d2fixed_buffered_n(12.5, 2, @price[0])
        int: smallLength := text\d2s_buffered_n(0.000000125, @small[0])
        Standard\assert(priceLength > 0 && priceLength < 32)
        Standard\assert(smallLength > 0 && smallLength < 32)
        price[priceLength] := 0
        small[smallLength] := 0
        Standard\assert(Standard\strcmp(@price[0], "12.50") = 0)
        Standard\assert(Standard\strcmp(@small[0], "1.25E-7") = 0)
        Standard\puts("price 12.50; small 1.25E-7")
        return: 0
```

Добавим нуль в свободную ячейку каждого буфера и проверим строки 12.50 и 1.25E-7. Фиксированная точность подходит для вывода цены, краткая запись сохраняет значение числа.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_ryu_decimal.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_ryu_decimal.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_fd0a3185c5797f11"></a>
## `d2s`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `double` | Двоичное число с плавающей точкой для представления десятичным текстом. † |

**Тип результата LMX:** `@char`.

```c
char * d2s ( double f )
```

**Нативный результат:** `char *`.

**Форма вызова [`d2s`](../text.lm2#L8082):**

```lm2
text\ryu\d2s(input_f)
```

<a id="worked-capi_fd0a3185c5797f11"></a>
**Пример на LMX · `d2s`**

Сохраним адрес, возвращённый `d2s`, и проверим его перед обращением к данным.

```lm2
@char: address := text\ryu\d2s(f)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [d2s.c:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2s.c&lang=ru#line-505)

Источник: [ryu.h:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=ru#line-28) · [Адаптер LMX: text.lm2:8077](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8077)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: ryu.h:28 (ryu: d2s)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=ru#line-28) · [Адаптер LMX: text.lm2:8077](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8077)


<a id="method-capi_ff5cc0f5708b61df"></a>
## `d2s_buffered`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `double` | Двоичное число с плавающей точкой для представления десятичным текстом. † |
| `result` | `@char` | Целевой буфер десятичного текста вместе с завершающим нулём. † |

```c
void d2s_buffered ( double f , char * result )
```

**Нативный результат:** `void`.

**Форма вызова [`d2s_buffered`](../text.lm2#L8115):**

```lm2
text\ryu\d2s_buffered(input_f input_result)
```

**Реализация C:** [d2s.c:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2s.c&lang=ru#line-498)

Источник: [ryu.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=ru#line-27) · [Адаптер LMX: text.lm2:8109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8109)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: ryu.h:27 (ryu: d2s_buffered)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=ru#line-27) · [Адаптер LMX: text.lm2:8109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8109)


<a id="method-capi_03546f11cfae0158"></a>
## `d2s_buffered_n`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `double` | Двоичное число с плавающей точкой для представления десятичным текстом. † |
| `result` | `@char` | Целевой буфер десятичных символов; этот вариант возвращает их число и не добавляет завершающий ноль. † |

**Тип результата LMX:** `int`.

```c
int d2s_buffered_n ( double f , char * result )
```

**Нативный результат:** `int`.

**Форма вызова [`d2s_buffered_n`](../text.lm2#L8105):**

```lm2
text\ryu\d2s_buffered_n(input_f input_result)
```

**Реализация C:** [d2s.c:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2s.c&lang=ru#line-454)

Источник: [ryu.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=ru#line-26) · [Адаптер LMX: text.lm2:8097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8097)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: ryu.h:26 (ryu: d2s_buffered_n)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=ru#line-26) · [Адаптер LMX: text.lm2:8097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8097)


<a id="method-capi_21c07d03e1e746aa"></a>
## `f2s`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `float` | Двоичное число с плавающей точкой для представления десятичным текстом. † |

**Тип результата LMX:** `@char`.

```c
char * f2s ( float f )
```

**Нативный результат:** `char *`.

**Форма вызова [`f2s`](../text.lm2#L8092):**

```lm2
text\ryu\f2s(input_f)
```

**Реализация C:** [f2s.c:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Ff2s.c&lang=ru#line-341)

Источник: [ryu.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=ru#line-32) · [Адаптер LMX: text.lm2:8087](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8087)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: ryu.h:32 (ryu: f2s)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=ru#line-32) · [Адаптер LMX: text.lm2:8087](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8087)


<a id="method-capi_8caf7ed9e43a3908"></a>
## `f2s_buffered`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `float` | Двоичное число с плавающей точкой для представления десятичным текстом. † |
| `result` | `@char` | Целевой буфер десятичного текста вместе с завершающим нулём. † |

```c
void f2s_buffered ( float f , char * result )
```

**Нативный результат:** `void`.

**Форма вызова [`f2s_buffered`](../text.lm2#L8198):**

```lm2
text\ryu\f2s_buffered(input_f input_result)
```

**Реализация C:** [f2s.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Ff2s.c&lang=ru#line-334)

Источник: [ryu.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=ru#line-31) · [Адаптер LMX: text.lm2:8192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8192)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: ryu.h:31 (ryu: f2s_buffered)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=ru#line-31) · [Адаптер LMX: text.lm2:8192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8192)


<a id="method-capi_f03718d55ca214de"></a>
## `f2s_buffered_n`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `float` | Двоичное число с плавающей точкой для представления десятичным текстом. † |
| `result` | `@char` | Целевой буфер десятичных символов; этот вариант возвращает их число и не добавляет завершающий ноль. † |

**Тип результата LMX:** `int`.

```c
int f2s_buffered_n ( float f , char * result )
```

**Нативный результат:** `int`.

**Форма вызова [`f2s_buffered_n`](../text.lm2#L8188):**

```lm2
text\ryu\f2s_buffered_n(input_f input_result)
```

**Реализация C:** [f2s.c:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Ff2s.c&lang=ru#line-308)

Источник: [ryu.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=ru#line-30) · [Адаптер LMX: text.lm2:8180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8180)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Исходник C: ryu.h:30 (ryu: f2s_buffered_n)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fryu.h&lang=ru#line-30) · [Адаптер LMX: text.lm2:8180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-8180)
