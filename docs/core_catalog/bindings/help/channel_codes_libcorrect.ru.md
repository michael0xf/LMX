# channel_codes:libcorrect — справка по методам

Закреплённая версия исходников: `pinned snapshot 2026-02-04; upstream has no release/tag`. Лицензия: BSD-3-Clause.

<a id="example"></a>
## Пример на LMX · `parity`

У числа 7 двоичная запись `111`. Узнаем, нечётно ли количество единиц.

```lm2
OddBitCount:
    return: int
    run:
        uint: word := 7
        return: code\channel\libcorrect\parity(word)
```

Три единицы дают результат 1. Для числа 3 с двумя единицами результат равен 0.

[`parity`](#method-capi_3a3fdd65c233230c)

## Практические примеры

- [Восстановить сообщение с двумя повреждёнными байтами](#scenario-more_systems_reed_solomon_repair)

## Примеры вызовов

[`correct_convolutional_encode_len`](#worked-capi_7417b0b7eb49a01f) · [`correct_reed_solomon_decode`](#worked-capi_bb61b7190aef74af) · [`correct_reed_solomon_destroy`](#worked-capi_b72530ca8e8be5f3) · [`create_viterbi27`](#worked-capi_054767d4a3f7c150)

[`delete_viterbi27`](#worked-capi_6f40a0da46ff3025)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_9c69bf27d8d6e854"></a>
## `chainback_viterbi27`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vit` | `@` | Состояние совместимости Витерби со свёрточным декодером и буфером декодированных байтов. † |
| `decoded` | `@uchar` | Буфер для уже декодированных байтов из внутреннего буфера оболочки. † |
| `n_decoded_bits` | `uint` | Запрошенное число декодированных битов для копирования из накопленного результата. † |
| `_mystery` | `uint` | Аргумент совместимости, игнорируемый этой оболочкой; он не выбирает конечное состояние решётки. † |

**Тип результата LMX:** `int`.

```c
int chainback_viterbi27 ( void * vit , unsigned char * decoded , unsigned int n_decoded_bits , unsigned int _mystery )
```

**Нативный результат:** `int`.

**Форма вызова [`chainback_viterbi27`](../code.lm2#L223):**

```lm2
code\channel\libcorrect\chainback_viterbi27(input_vit input_decoded input_n_decoded_bits input__mystery)
```

**Реализация C:** [fec_shim.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-179)

Источник: [fec_shim.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-43) · [Адаптер LMX: code.lm2:211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-211) · [fec_shim.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-168) · [fec_shim.c:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-192) · [fec_shim.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-216) · [fec_shim.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-240) · [fec_shim.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-179) · [fec_shim.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-203) · [fec_shim.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-227) · [fec_shim.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-251)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:43 (libcorrect: chainback_viterbi27)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-43) · [Адаптер LMX: code.lm2:211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-211)


<a id="method-capi_56e18e9879de279c"></a>
## `chainback_viterbi29`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vit` | `@` | Состояние совместимости Витерби со свёрточным декодером и буфером декодированных байтов. † |
| `decoded` | `@uchar` | Буфер для уже декодированных байтов из внутреннего буфера оболочки. † |
| `n_decoded_bits` | `uint` | Запрошенное число декодированных битов для копирования из накопленного результата. † |
| `_mystery` | `uint` | Аргумент совместимости, игнорируемый этой оболочкой; он не выбирает конечное состояние решётки. † |

**Тип результата LMX:** `int`.

```c
int chainback_viterbi29 ( void * vit , unsigned char * decoded , unsigned int n_decoded_bits , unsigned int _mystery )
```

**Нативный результат:** `int`.

**Форма вызова [`chainback_viterbi29`](../code.lm2#L232):**

```lm2
code\channel\libcorrect\chainback_viterbi29(input_vit input_decoded input_n_decoded_bits input__mystery)
```

**Реализация C:** [fec_shim.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-203)

Источник: [fec_shim.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-49) · [Адаптер LMX: code.lm2:211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-211) · [fec_shim.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-168) · [fec_shim.c:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-192) · [fec_shim.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-216) · [fec_shim.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-240) · [fec_shim.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-179) · [fec_shim.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-203) · [fec_shim.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-227) · [fec_shim.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-251)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:49 (libcorrect: chainback_viterbi29)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-49) · [Адаптер LMX: code.lm2:211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-211)


<a id="method-capi_973feced513ef94f"></a>
## `chainback_viterbi39`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vit` | `@` | Состояние совместимости Витерби со свёрточным декодером и буфером декодированных байтов. † |
| `decoded` | `@uchar` | Буфер для уже декодированных байтов из внутреннего буфера оболочки. † |
| `n_decoded_bits` | `uint` | Запрошенное число декодированных битов для копирования из накопленного результата. † |
| `_mystery` | `uint` | Аргумент совместимости, игнорируемый этой оболочкой; он не выбирает конечное состояние решётки. † |

**Тип результата LMX:** `int`.

```c
int chainback_viterbi39 ( void * vit , unsigned char * decoded , unsigned int n_decoded_bits , unsigned int _mystery )
```

**Нативный результат:** `int`.

**Форма вызова [`chainback_viterbi39`](../code.lm2#L241):**

```lm2
code\channel\libcorrect\chainback_viterbi39(input_vit input_decoded input_n_decoded_bits input__mystery)
```

**Реализация C:** [fec_shim.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-227)

Источник: [fec_shim.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-55) · [Адаптер LMX: code.lm2:211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-211) · [fec_shim.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-168) · [fec_shim.c:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-192) · [fec_shim.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-216) · [fec_shim.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-240) · [fec_shim.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-179) · [fec_shim.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-203) · [fec_shim.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-227) · [fec_shim.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-251)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:55 (libcorrect: chainback_viterbi39)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-55) · [Адаптер LMX: code.lm2:211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-211)


<a id="method-capi_33f36c148b5822b4"></a>
## `chainback_viterbi615`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vit` | `@` | Состояние совместимости Витерби со свёрточным декодером и буфером декодированных байтов. † |
| `decoded` | `@uchar` | Буфер для уже декодированных байтов из внутреннего буфера оболочки. † |
| `n_decoded_bits` | `uint` | Запрошенное число декодированных битов для копирования из накопленного результата. † |
| `_mystery` | `uint` | Аргумент совместимости, игнорируемый этой оболочкой; он не выбирает конечное состояние решётки. † |

**Тип результата LMX:** `int`.

```c
int chainback_viterbi615 ( void * vit , unsigned char * decoded , unsigned int n_decoded_bits , unsigned int _mystery )
```

**Нативный результат:** `int`.

**Форма вызова [`chainback_viterbi615`](../code.lm2#L250):**

```lm2
code\channel\libcorrect\chainback_viterbi615(input_vit input_decoded input_n_decoded_bits input__mystery)
```

**Реализация C:** [fec_shim.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-251)

Источник: [fec_shim.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-61) · [Адаптер LMX: code.lm2:211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-211) · [fec_shim.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-168) · [fec_shim.c:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-192) · [fec_shim.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-216) · [fec_shim.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-240) · [fec_shim.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-179) · [fec_shim.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-203) · [fec_shim.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-227) · [fec_shim.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-251)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:61 (libcorrect: chainback_viterbi615)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-61) · [Адаптер LMX: code.lm2:211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-211)


<a id="method-capi_474805c5f9d651f6"></a>
## `correct_convolutional_create`

correct_convolutional_create выделяет и инициализирует кодер/декодер для сверточного кода с заданными parameter. Эта function ожидает, что поли будет содержать элементы inv_rate. Например, чтобы создать конв. instance кода со скоростью 1/2, order 7 и полиномами 0161, 0127, call correct_convolutional_create(2, 7, []correct_convolutional_polynomial_t{0161, 0127});

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `inv_rate` | `size_t` | Число закодированных выходных битов на входной бит; скорость кода равна обратной величине. † |
| `order` | `size_t` | Длина ограничения свёрточного кода, определяющая память кодера и размер решётки. † |
| `poly` | `const: @correct_convolutional_polynomial_t` | По одному порождающему полиному на каждый кодовый бит, выдаваемый для входного бита. † |

**Тип результата LMX:** `@correct_convolutional`.

```c
correct_convolutional * correct_convolutional_create ( size_t inv_rate , size_t order , const correct_convolutional_polynomial_t * poly )
```

**Нативный результат:** `correct_convolutional *`.

**Форма вызова [`correct_convolutional_create`](../code.lm2#L476):**

```lm2
code\channel\libcorrect\correct_convolutional_create(input_inv_rate input_order input_poly)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если этот вызов успешен, он возвращает pointer, отличный от NULL.

</details>

**Реализация C:** [convolutional.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fconvolutional.c&lang=ru#line-34)

Источник: [correct.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-36) · [Адаптер LMX: code.lm2:463](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-463) · [correct.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-44) · [Адаптер LMX: code.lm2:463](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-463)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: correct.h:44 (libcorrect: correct_convolutional_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-44) · [Адаптер LMX: code.lm2:463](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-463)


<a id="method-capi_993620d9b9309b06"></a>
## `correct_convolutional_decode`

correct_convolutional_decode использует данный instance conv для декодирования блока, закодированного correct_convolutional_encode. Этот вызов может справиться с повреждением некоторых bit. Однако эта function не может обнаружить, если повреждено слишком много bit, и все равно запишет сообщение, даже если оно не будет восстановлено правильно. Пользователь должен выполнить контрольные суммы или CRC, чтобы гарантировать целостность декодированного сообщения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conv` | `@correct_convolutional` | Экземпляр свёрточного кода с частотой/порядком, порождающими полиномами и состоянием кодера/декодера Витерби. † |
| `encoded` | `const: @uint8_t` | Упакованные кодовые биты для декодирования по решётке Витерби. † |
| `num_encoded_bits` | `size_t` | Число закодированных битов, кратное обратной скорости кода; мягкий вход содержит один байт достоверности на бит. † |
| `msg` | `@uint8_t` | Буфер восстановленных байтов сообщения. † |

**Тип результата LMX:** `native_ssize_t`.

```c
ssize_t correct_convolutional_decode ( correct_convolutional * conv , const uint8_t * encoded , size_t num_encoded_bits , uint8_t * msg )
```

**Нативный результат:** `ssize_t`.

**Форма вызова [`correct_convolutional_decode`](../code.lm2#L272):**

```lm2
code\channel\libcorrect\correct_convolutional_decode(input_conv input_encoded input_num_encoded_bits input_msg)
```

<details>
<summary>Подробности из документации библиотеки</summary>

num_encoded_bits должен содержать длину, закодированную в *bit*.
Это значение не обязательно должно быть кратным 8. Однако оно должно быть кратно inv_rate, использованному для создания instance conv.

Эта function записывает результат в файл msg, который должен быть достаточно большим, чтобы вместить декодированное сообщение. Хороший консервативный размер для этого buffer — это количество закодированных bit, умноженное на скорость кода, например для кода тарифа 1/2  разделите на 2. Затем это значение следует преобразовать в byte, чтобы найти правильную длину сообщения.

Эта function возвращает количество byte, записанных в msg. В случае неудачи возвращается -1.

выполнить декодирование Витерби с помощью жесткого декодера

</details>

**Реализация C:** [decode.c:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fdecode.c&lang=ru#line-294)

Источник: [decode.c:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fdecode.c&lang=ru#line-292) · [correct.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-76) · [Адаптер LMX: code.lm2:255](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-255) · [correct.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-99) · [Адаптер LMX: code.lm2:255](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-255)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: correct.h:99 (libcorrect: correct_convolutional_decode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-99) · [Адаптер LMX: code.lm2:255](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-255)


<a id="method-capi_0798ab870cb95668"></a>
## `correct_convolutional_decode_soft`

correct_convolutional_decode_soft использует данный instance conv для декодирования блока, закодированного correct_convolutional_encode, а затем модулированного/демодулированного в битовые символы 8. Эта function ожидает, что 1 сопоставлен с 255, а 0 — с 0. Стертый символ должен быть установлен на 128. Декодированное сообщение может содержать ошибки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conv` | `@correct_convolutional` | Экземпляр свёрточного кода с частотой/порядком, порождающими полиномами и состоянием кодера/декодера Витерби. † |
| `encoded` | `const: @correct_convolutional_soft_t` | Значения мягких решений: 0 означает бит 0, 255 — бит 1, 128 — стёртый или неопределённый бит. † |
| `num_encoded_bits` | `size_t` | Число закодированных битов, кратное обратной скорости кода; мягкий вход содержит один байт достоверности на бит. † |
| `msg` | `@uint8_t` | Буфер восстановленных байтов сообщения. † |

**Тип результата LMX:** `native_ssize_t`.

```c
ssize_t correct_convolutional_decode_soft ( correct_convolutional * conv , const correct_convolutional_soft_t * encoded , size_t num_encoded_bits , uint8_t * msg )
```

**Нативный результат:** `ssize_t`.

**Форма вызова [`correct_convolutional_decode_soft`](../code.lm2#L313):**

```lm2
code\channel\libcorrect\correct_convolutional_decode_soft(input_conv input_encoded input_num_encoded_bits input_msg)
```

<details>
<summary>Подробности из документации библиотеки</summary>

num_encoded_bits должен содержать длину, закодированную в *bit*.
Это значение не обязательно должно быть кратным 8. Однако оно должно быть кратно inv_rate, использованному для создания instance conv.

Эта function записывает результат в файл msg, который должен быть достаточно большим, чтобы вместить декодированное сообщение. Хороший консервативный размер для этого buffer — это количество закодированных bit, умноженное на скорость кода, например для кода тарифа 1/2  разделите на 2. Затем это значение следует преобразовать в byte, чтобы найти правильную длину сообщения.

Эта function возвращает количество byte, записанных в msg. В случае неудачи возвращается -1.

</details>

**Реализация C:** [decode.c:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fdecode.c&lang=ru#line-309)

Источник: [correct.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-102) · [Адаптер LMX: code.lm2:296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-296) · [correct.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-123) · [Адаптер LMX: code.lm2:296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-296)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: correct.h:123 (libcorrect: correct_convolutional_decode_soft)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-123) · [Адаптер LMX: code.lm2:296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-296)


<a id="method-capi_b1249244e2976ccc"></a>
## `correct_convolutional_destroy`

correct_convolutional_destroy освобождает все ресурсы, связанные с конв. Этот pointer не следует использовать для дальнейших вызовов после вызова уничтожения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conv` | `@correct_convolutional` | Экземпляр свёрточного кода с частотой/порядком, порождающими полиномами и состоянием кодера/декодера Витерби. † |

```c
void correct_convolutional_destroy ( correct_convolutional * conv )
```

**Нативный результат:** `void`.

**Форма вызова [`correct_convolutional_destroy`](../code.lm2#L555):**

```lm2
code\channel\libcorrect\correct_convolutional_destroy(input_conv)
```

**Реализация C:** [convolutional.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fconvolutional.c&lang=ru#line-56)

Источник: [correct.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-47) · [Адаптер LMX: code.lm2:548](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-548) · [correct.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-51) · [Адаптер LMX: code.lm2:548](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-548)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: correct.h:51 (libcorrect: correct_convolutional_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-51) · [Адаптер LMX: code.lm2:548](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-548)


<a id="method-capi_128e6e0a854da17b"></a>
## `correct_convolutional_encode`

correct_convolutional_encode использует данный instance conv для кодирования блока данных и записи его в закодированный. Длина закодированного значения должна быть достаточно длинной, чтобы вместить результирующую закодированную длину, которую можно вычислить, вызвав correct_convolutional_encode_len. Однако эту длину сначала следует преобразовать в byte, поскольку эта function возвращает длину в bit.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conv` | `@correct_convolutional` | Экземпляр свёрточного кода с частотой/порядком, порождающими полиномами и состоянием кодера/декодера Витерби. † |
| `msg` | `const: @uint8_t` | Некодированные байты сообщения для защиты свёрточным кодом. † |
| `msg_len` | `size_t` | Длина или размер данных, на которые ссылается `msg`. † |
| `encoded` | `@uint8_t` | Буфер упакованных кодовых битов, включая завершение кода. † |

**Тип результата LMX:** `size_t`.

```c
size_t correct_convolutional_encode ( correct_convolutional * conv , const uint8_t * msg , size_t msg_len , uint8_t * encoded )
```

**Нативный результат:** `size_t`.

**Форма вызова [`correct_convolutional_encode`](../code.lm2#L291):**

```lm2
code\channel\libcorrect\correct_convolutional_encode(input_conv input_msg input_msg_len input_encoded)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта function возвращает количество bit, записанных в закодированные. Если это число не кратно 8, то оно занимает дополнительный byte.

сдвиг старшего bit каждый раз, один byte за раз регистр сдвига занимает последний bit справа, сдвигает влево поли записывается в том же порядке, просто & сообщение mask с поли

предположим, что закодированная длина достаточно велика?

</details>

**Реализация C:** [encode.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fencode.c&lang=ru#line-14)

Источник: [encode.c:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fencode.c&lang=ru#line-9) · [correct.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-62) · [Адаптер LMX: code.lm2:276](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-276) · [correct.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-73) · [Адаптер LMX: code.lm2:276](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-276)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: correct.h:73 (libcorrect: correct_convolutional_encode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-73) · [Адаптер LMX: code.lm2:276](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-276)


<a id="method-capi_7417b0b7eb49a01f"></a>
## `correct_convolutional_encode_len`

correct_convolutional_encode_len возвращает количество *bit* в msg_len заданного размера в *byte*. Чтобы преобразовать полученную длину в byte, сохраните результат длины по модулю 8. Если оно не равно нулю, то длина в byte равна длине/8 + 1. . Если оно равно нулю, то длина равна просто длине/8.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conv` | `@correct_convolutional` | Экземпляр свёрточного кода с частотой/порядком, порождающими полиномами и состоянием кодера/декодера Витерби. † |
| `msg_len` | `size_t` | Длина входного сообщения в байтах; возвращаемая кодовая длина измеряется в битах. † |

**Тип результата LMX:** `size_t`.

```c
size_t correct_convolutional_encode_len ( correct_convolutional * conv , size_t msg_len )
```

**Нативный результат:** `size_t`.

**Форма вызова [`correct_convolutional_encode_len`](../code.lm2#L329):**

```lm2
code\channel\libcorrect\correct_convolutional_encode_len(input_conv input_msg_len)
```

<a id="worked-capi_7417b0b7eb49a01f"></a>
**Пример на LMX · `correct_convolutional_encode_len`**

Сравним результат `correct_convolutional_encode_len` с порогом 16, включая саму границу.

```lm2
size_t: measured := code\channel\libcorrect\correct_convolutional_encode_len(conv msg_len)
int: atLeast16 := measured >= 16
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация C:** [encode.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fencode.c&lang=ru#line-3)

Источник: [correct.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-53) · [Адаптер LMX: code.lm2:318](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-318) · [correct.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-60) · [Адаптер LMX: code.lm2:318](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-318)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: correct.h:60 (libcorrect: correct_convolutional_encode_len)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-60) · [Адаптер LMX: code.lm2:318](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-318)


<a id="method-capi_3679d2f31b1c9741"></a>
## `correct_convolutional_sse_create`

SSE версии сверточного кодера/декодера libcorrect. Эти instance не следует использовать с function, отличными от sse, а instance, отличные от sse, не следует использовать с function sse.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rate` | `size_t` | Число закодированных выходных битов на входной бит; скорость кода равна обратной величине. † |
| `order` | `size_t` | Длина ограничения свёрточного кода, определяющая память кодера и размер решётки. † |
| `poly` | `const: @correct_convolutional_polynomial_t` | По одному порождающему полиному на каждый кодовый бит, выдаваемый для входного бита. † |

**Тип результата LMX:** `@correct_convolutional_sse`.

```c
correct_convolutional_sse * correct_convolutional_sse_create ( size_t rate , size_t order , const correct_convolutional_polynomial_t * poly )
```

**Нативный результат:** `correct_convolutional_sse *`.

**Форма вызова [`correct_convolutional_sse_create`](../code.lm2#L492):**

```lm2
code\channel\libcorrect\correct_convolutional_sse_create(input_rate input_order input_poly)
```

Источник: [correct-sse.h:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect-sse.h&lang=ru#line-8) · [Адаптер LMX: code.lm2:480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-480) · [correct-sse.h:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect-sse.h&lang=ru#line-13) · [Адаптер LMX: code.lm2:480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-480)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: correct-sse.h:13 (libcorrect: correct_convolutional_sse_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect-sse.h&lang=ru#line-13) · [Адаптер LMX: code.lm2:480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-480)


<a id="method-capi_62ba1c366a2693ac"></a>
## `correct_convolutional_sse_decode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conv` | `@correct_convolutional_sse` | Экземпляр свёрточного кода с частотой/порядком, порождающими полиномами и состоянием кодера/декодера Витерби. † |
| `encoded` | `const: @uint8_t` | Упакованные кодовые биты для декодирования по решётке Витерби. † |
| `num_encoded_bits` | `size_t` | Число закодированных битов, кратное обратной скорости кода; мягкий вход содержит один байт достоверности на бит. † |
| `msg` | `@uint8_t` | Буфер восстановленных байтов сообщения. † |

**Тип результата LMX:** `native_ssize_t`.

```c
ssize_t correct_convolutional_sse_decode ( correct_convolutional_sse * conv , const uint8_t * encoded , size_t num_encoded_bits , uint8_t * msg )
```

**Нативный результат:** `ssize_t`.

**Форма вызова [`correct_convolutional_sse_decode`](../code.lm2#L347):**

```lm2
code\channel\libcorrect\correct_convolutional_sse_decode(input_conv input_encoded input_num_encoded_bits input_msg)
```

Источник: [correct-sse.h:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect-sse.h&lang=ru#line-23) · [Адаптер LMX: code.lm2:334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-334)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: correct-sse.h:23 (libcorrect: correct_convolutional_sse_decode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect-sse.h&lang=ru#line-23) · [Адаптер LMX: code.lm2:334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-334)


<a id="method-capi_6c101c1e93ca8fc8"></a>
## `correct_convolutional_sse_decode_soft`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conv` | `@correct_convolutional_sse` | Экземпляр свёрточного кода с частотой/порядком, порождающими полиномами и состоянием кодера/декодера Витерби. † |
| `encoded` | `const: @correct_convolutional_soft_t` | Значения мягких решений: 0 означает бит 0, 255 — бит 1, 128 — стёртый или неопределённый бит. † |
| `num_encoded_bits` | `size_t` | Число закодированных битов, кратное обратной скорости кода; мягкий вход содержит один байт достоверности на бит. † |
| `msg` | `@uint8_t` | Буфер восстановленных байтов сообщения. † |

**Тип результата LMX:** `native_ssize_t`.

```c
ssize_t correct_convolutional_sse_decode_soft ( correct_convolutional_sse * conv , const correct_convolutional_soft_t * encoded , size_t num_encoded_bits , uint8_t * msg )
```

**Нативный результат:** `ssize_t`.

**Форма вызова [`correct_convolutional_sse_decode_soft`](../code.lm2#L382):**

```lm2
code\channel\libcorrect\correct_convolutional_sse_decode_soft(input_conv input_encoded input_num_encoded_bits input_msg)
```

Источник: [correct-sse.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect-sse.h&lang=ru#line-26) · [Адаптер LMX: code.lm2:368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-368)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: correct-sse.h:26 (libcorrect: correct_convolutional_sse_decode_soft)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect-sse.h&lang=ru#line-26) · [Адаптер LMX: code.lm2:368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-368)


<a id="method-capi_055b0252dade3088"></a>
## `correct_convolutional_sse_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conv` | `@correct_convolutional_sse` | Экземпляр свёрточного кода с частотой/порядком, порождающими полиномами и состоянием кодера/декодера Витерби. † |

```c
void correct_convolutional_sse_destroy ( correct_convolutional_sse * conv )
```

**Нативный результат:** `void`.

**Форма вызова [`correct_convolutional_sse_destroy`](../code.lm2#L565):**

```lm2
code\channel\libcorrect\correct_convolutional_sse_destroy(input_conv)
```

Источник: [correct-sse.h:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect-sse.h&lang=ru#line-16) · [Адаптер LMX: code.lm2:560](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-560)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: correct-sse.h:16 (libcorrect: correct_convolutional_sse_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect-sse.h&lang=ru#line-16) · [Адаптер LMX: code.lm2:560](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-560)


<a id="method-capi_dac08bc78825b8dd"></a>
## `correct_convolutional_sse_encode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conv` | `@correct_convolutional_sse` | Экземпляр свёрточного кода с частотой/порядком, порождающими полиномами и состоянием кодера/декодера Витерби. † |
| `msg` | `const: @uint8_t` | Некодированные байты сообщения для защиты свёрточным кодом. † |
| `msg_len` | `size_t` | Длина или размер данных, на которые ссылается `msg`. † |
| `encoded` | `@uint8_t` | Буфер упакованных кодовых битов, включая завершение кода. † |

**Тип результата LMX:** `size_t`.

```c
size_t correct_convolutional_sse_encode ( correct_convolutional_sse * conv , const uint8_t * msg , size_t msg_len , uint8_t * encoded )
```

**Нативный результат:** `size_t`.

**Форма вызова [`correct_convolutional_sse_encode`](../code.lm2#L363):**

```lm2
code\channel\libcorrect\correct_convolutional_sse_encode(input_conv input_msg input_msg_len input_encoded)
```

Источник: [correct-sse.h:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect-sse.h&lang=ru#line-20) · [Адаптер LMX: code.lm2:351](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-351)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: correct-sse.h:20 (libcorrect: correct_convolutional_sse_encode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect-sse.h&lang=ru#line-20) · [Адаптер LMX: code.lm2:351](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-351)


<a id="method-capi_35a518dcb32ca340"></a>
## `correct_convolutional_sse_encode_len`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conv` | `@correct_convolutional_sse` | Экземпляр свёрточного кода с частотой/порядком, порождающими полиномами и состоянием кодера/декодера Витерби. † |
| `msg_len` | `size_t` | Длина входного сообщения в байтах; возвращаемая кодовая длина измеряется в битах. † |

**Тип результата LMX:** `size_t`.

```c
size_t correct_convolutional_sse_encode_len ( correct_convolutional_sse * conv , size_t msg_len )
```

**Нативный результат:** `size_t`.

**Форма вызова [`correct_convolutional_sse_encode_len`](../code.lm2#L395):**

```lm2
code\channel\libcorrect\correct_convolutional_sse_encode_len(input_conv input_msg_len)
```

Источник: [correct-sse.h:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect-sse.h&lang=ru#line-18) · [Адаптер LMX: code.lm2:387](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-387)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: correct-sse.h:18 (libcorrect: correct_convolutional_sse_encode_len)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect-sse.h&lang=ru#line-18) · [Адаптер LMX: code.lm2:387](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-387)


<a id="method-capi_97379cf98839f8c8"></a>
## `correct_reed_solomon_create`

correct_reed_solomon_create выделяет и инициализирует кодер/декодер для данного кода коррекции ошибок Рида-Соломона. Размер блока должен составлять 255 byte с 8-битовыми символами.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `primitive_polynomial` | `uint16_t` | Примитивный неприводимый полином, задающий конечное поле восьмибитных символов. † |
| `first_consecutive_root` | `uint8_t` | Показатель первого корня порождающего полинома. † |
| `generator_root_gap` | `uint8_t` | Шаг показателей соседних корней порождающего полинома. † |
| `num_roots` | `size_t` | Число корней генератора, равное числу проверочных символов. † |

**Тип результата LMX:** `@correct_reed_solomon`.

```c
correct_reed_solomon * correct_reed_solomon_create ( uint16_t primitive_polynomial , uint8_t first_consecutive_root , uint8_t generator_root_gap , size_t num_roots )
```

**Нативный результат:** `correct_reed_solomon *`.

**Форма вызова [`correct_reed_solomon_create`](../code.lm2#L510):**

```lm2
code\channel\libcorrect\correct_reed_solomon_create(input_primitive_polynomial input_first_consecutive_root input_generator_root_gap input_num_roots)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Этот блок может восстанавливать поврежденные byte. Он может обрабатывать до num_roots/2 byte, поврежденных, и при этом восстанавливать закодированную payload. Однако использование большего количества num_roots добавляет больше накладных расходов на четность и существенно увеличивает время вычислений для декодирования.

primitive_polynomial должно быть одним из заданных значений в этом файле. Разумные значения для first_consecutive_root и generator_root_gap — 1 и 1. Не все комбинации значений создают действительные коды.

</details>

**Реализация C:** [reed-solomon.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Freed-solomon%2Freed-solomon.c&lang=ru#line-14)

Источник: [correct.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-183) · [Адаптер LMX: code.lm2:497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-497) · [correct.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-198) · [Адаптер LMX: code.lm2:497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-497)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: correct.h:198 (libcorrect: correct_reed_solomon_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-198) · [Адаптер LMX: code.lm2:497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-497)

<a id="scenario-more_systems_reed_solomon_repair"></a>
**Восстановить сообщение с двумя повреждёнными байтами**

Добавим к 247 байтам сообщения восемь проверочных байтов Рида—Соломона. Такой код способен исправить до четырёх неизвестных повреждений байтов в блоке.

```lm3
include: "../bindings/code.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/channel_codes_libcorrect.lm2"

MoreSystemsReedSolomonRepair:
    return: int
    run:
        [247]uchar: message
        int: i := 0
        while: i < 247
            message[i] := i
            i += 1
        [255]uchar: encoded
        [247]uchar: restored
        @code\channel\libcorrect\correct_reed_solomon: codec := code\channel\libcorrect\correct_reed_solomon_create(CorrectNative\correct_rs_primitive_polynomial_8_4_3_2_0() 1 1 8)
        Standard\assert(codec != 0)
        Standard\assert(code\channel\libcorrect\correct_reed_solomon_encode(codec @message[0] 247 @encoded[0]) = 255)
        encoded[1] := encoded[1] ^ 0x55
        encoded[249] := encoded[249] ^ 0xa3
        Standard\assert(code\channel\libcorrect\correct_reed_solomon_decode(codec @encoded[0] 255 @restored[0]) = 247)
        Standard\assert(Standard\memcmp(@message[0] @restored[0] 247) = 0)
        code\channel\libcorrect\correct_reed_solomon_destroy(codec)
        Standard\puts("Reed-Solomon: 2 corrupted bytes repaired")
        return: 0
```

Испортим два байта закодированного блока. Декодирование вернёт исходные 247 байтов сообщения.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_reed_solomon_repair.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_reed_solomon_repair.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_bb61b7190aef74af"></a>
## `correct_reed_solomon_decode`

correct_reed_solomon_decode использует instance rs для декодирования payload из блока, содержащего byte payload и четности. Эта function может восстановиться, несмотря на повреждение некоторых byte.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rs` | `@correct_reed_solomon` | Экземпляр кода Рида–Соломона с таблицами конечного поля, корнями генератора и состоянием чётности/исправления. † |
| `encoded` | `const: @uint8_t` | Принятое кодовое слово с полезными и проверочными байтами, возможно с ошибками. † |
| `encoded_length` | `size_t` | Длина или размер данных, на которые ссылается `encoded`. † |
| `msg` | `@uint8_t` | Буфер исправленных полезных байтов. † |

**Тип результата LMX:** `native_ssize_t`.

```c
ssize_t correct_reed_solomon_decode ( correct_reed_solomon * rs , const uint8_t * encoded , size_t encoded_length , uint8_t * msg )
```

**Нативный результат:** `ssize_t`.

**Форма вызова [`correct_reed_solomon_decode`](../code.lm2#L439):**

```lm2
code\channel\libcorrect\correct_reed_solomon_decode(input_rs input_encoded input_encoded_length input_msg)
```

<a id="worked-capi_bb61b7190aef74af"></a>
**Пример на LMX · `correct_reed_solomon_decode`**

Соберём входные данные для `correct_reed_solomon_decode` в одном описании метода.

```lm2
ReadCorrectReedSolomonDecode:
    @code\channel\libcorrect\correct_reed_solomon: rs
    const: @uint8_t: encoded
    size_t: encoded_length
    @uint8_t: msg
    return: native_ssize_t
    run:
        return: code\channel\libcorrect\correct_reed_solomon_decode(rs encoded encoded_length msg)
```

При вызове `run` получим значение типа `native_ssize_t`. Его можно передать следующему методу с таким же типом входа.

<details>
<summary>Подробности из документации библиотеки</summary>

В большинстве случаев, если блок слишком поврежден, эта function вернет -1 и не выполнит декодирование. Возможно, но маловероятно, что payload, записанные в msg, будут содержать ошибки, когда эта function возвращает положительное значение.

msg должно быть достаточно длинным, чтобы содержать декодированную payload для этого закодированного блока.

Эта function возвращает положительное количество byte, записанных в msg, если оно декодировано, или -1, если произошла ошибка.

</details>

**Реализация C:** [decode.c:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Freed-solomon%2Fdecode.c&lang=ru#line-299)

Источник: [correct.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-220) · [Адаптер LMX: code.lm2:425](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-425) · [correct.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-235) · [Адаптер LMX: code.lm2:425](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-425)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: correct.h:235 (libcorrect: correct_reed_solomon_decode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-235) · [Адаптер LMX: code.lm2:425](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-425)


<a id="method-capi_4e1e5b57421ba93e"></a>
## `correct_reed_solomon_decode_with_erasures`

correct_reed_solomon_decode_with_erasures использует instance rs для декодирования payload из блока, содержащего byte payload и четности. Кроме того, пользователь может предоставить index byte, которые предположительно повреждены. Эта информация об удалении обычно предоставляется демодулирующим или приемным устройством. Эта function может восстанавливаться с некоторыми дополнительными ошибками помимо стираний.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rs` | `@correct_reed_solomon` | Экземпляр кода Рида–Соломона с таблицами конечного поля, корнями генератора и состоянием чётности/исправления. † |
| `encoded` | `const: @uint8_t` | Принятое кодовое слово с полезными и проверочными байтами, возможно с ошибками. † |
| `encoded_length` | `size_t` | Длина или размер данных, на которые ссылается `encoded`. † |
| `erasure_locations` | `const: @uint8_t` | Позиции известных стёртых символов в предоставленном кодовом блоке. † |
| `erasure_length` | `size_t` | Число позиций известных стёртых символов. † |
| `msg` | `@uint8_t` | Буфер исправленных полезных байтов. † |

**Тип результата LMX:** `native_ssize_t`.

```c
ssize_t correct_reed_solomon_decode_with_erasures ( correct_reed_solomon * rs , const uint8_t * encoded , size_t encoded_length , const uint8_t * erasure_locations , size_t erasure_length , uint8_t * msg )
```

**Нативный результат:** `ssize_t`.

**Форма вызова [`correct_reed_solomon_decode_with_erasures`](../code.lm2#L420):**

```lm2
code\channel\libcorrect\correct_reed_solomon_decode_with_erasures(input_rs input_encoded input_encoded_length input_erasure_locations input_erasure_length input_msg)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Для успешного декодирования количество (num_erasures + 2*num_errors)  должно быть меньше num_roots.

erasure_locations ) должно содержать элементы erasure_length.
erasure_length не должен превышать количество byte четности, закодированных в этом блоке.

В большинстве случаев, если блок слишком поврежден, эта function вернет -1 и не выполнит декодирование. Возможно, но маловероятно, что payload, записанные в msg, будут содержать ошибки, когда эта function возвращает положительное значение.

msg должно быть достаточно длинным, чтобы содержать декодированную payload для этого закодированного блока.

Эта function возвращает положительное количество byte, записанных в msg, если оно декодировалось, или -1, если произошла ошибка.

</details>

**Реализация C:** [decode.c:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Freed-solomon%2Fdecode.c&lang=ru#line-381)

Источник: [correct.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-238) · [Адаптер LMX: code.lm2:400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-400) · [correct.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-265) · [Адаптер LMX: code.lm2:400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-400)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: correct.h:265 (libcorrect: correct_reed_solomon_decode_with_erasures)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-265) · [Адаптер LMX: code.lm2:400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-400)


<a id="method-capi_b72530ca8e8be5f3"></a>
## `correct_reed_solomon_destroy`

correct_reed_solomon_destroy освобождает ресурсы, связанные с rs. Этот pointer не следует использовать ни для каких function после этого вызова.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rs` | `@correct_reed_solomon` | Экземпляр кода Рида–Соломона с таблицами конечного поля, корнями генератора и состоянием чётности/исправления. † |

```c
void correct_reed_solomon_destroy ( correct_reed_solomon * rs )
```

**Нативный результат:** `void`.

**Форма вызова [`correct_reed_solomon_destroy`](../code.lm2#L577):**

```lm2
code\channel\libcorrect\correct_reed_solomon_destroy(input_rs)
```

<a id="worked-capi_b72530ca8e8be5f3"></a>
**Пример на LMX · `correct_reed_solomon_destroy`**

Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

```lm2
if: releasePending
    code\channel\libcorrect\correct_reed_solomon_destroy(rs)
    releasePending := 0
```

Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `correct_reed_solomon_destroy`.

**Реализация C:** [reed-solomon.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Freed-solomon%2Freed-solomon.c&lang=ru#line-37)

Источник: [correct.h:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-270) · [Адаптер LMX: code.lm2:570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-570) · [correct.h:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-274) · [Адаптер LMX: code.lm2:570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-570)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: correct.h:274 (libcorrect: correct_reed_solomon_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-274) · [Адаптер LMX: code.lm2:570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-570)


<a id="method-capi_320400d09ffa620f"></a>
## `correct_reed_solomon_encode`

correct_reed_solomon_encode использует instance rs для кодирования информации о четности в блок данных. msg_length не должен превышать размер payload для одного блока, например не более 223 для (255, 223) code. Более короткие блоки будут закодированы с виртуальным заполнением, где дополнение не создается.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rs` | `@correct_reed_solomon` | Экземпляр кода Рида–Соломона с таблицами конечного поля, корнями генератора и состоянием чётности/исправления. † |
| `msg` | `const: @uint8_t` | Байты полезного сообщения для добавления проверочных символов Рида–Соломона. † |
| `msg_length` | `size_t` | Длина или размер данных, на которые ссылается `msg`. † |
| `encoded` | `@uint8_t` | Буфер полезных байтов с последующими проверочными символами Рида–Соломона. † |

**Тип результата LMX:** `native_ssize_t`.

```c
ssize_t correct_reed_solomon_encode ( correct_reed_solomon * rs , const uint8_t * msg , size_t msg_length , uint8_t * encoded )
```

**Нативный результат:** `ssize_t`.

**Форма вызова [`correct_reed_solomon_encode`](../code.lm2#L458):**

```lm2
code\channel\libcorrect\correct_reed_solomon_encode(input_rs input_msg input_msg_length input_encoded)
```

<details>
<summary>Подробности из документации библиотеки</summary>

закодированная длина должна быть не менее msg_length + длина четности в byte

Допустимо, чтобы сообщение и закодировано были одним и тем же pointer. В этом случае byte четности будут записаны после окончания byte сообщения.

Эта function возвращает количество записанных в закодированные byte.

</details>

**Реализация C:** [encode.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Freed-solomon%2Fencode.c&lang=ru#line-3)

Источник: [correct.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-203) · [Адаптер LMX: code.lm2:443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-443) · [correct.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-217) · [Адаптер LMX: code.lm2:443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-443)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: correct.h:217 (libcorrect: correct_reed_solomon_encode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=ru#line-217) · [Адаптер LMX: code.lm2:443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-443)


<a id="method-capi_054767d4a3f7c150"></a>
## `create_viterbi27`

Сверточные method

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `num_decoded_bits` | `int` | Ожидаемое число декодированных битов для выделения выходного буфера оболочки. † |

**Тип результата LMX:** `@`.

```c
void * create_viterbi27 ( int num_decoded_bits )
```

**Нативный результат:** `void *`.

**Форма вызова [`create_viterbi27`](../code.lm2#L66):**

```lm2
code\channel\libcorrect\create_viterbi27(input_num_decoded_bits)
```

<a id="worked-capi_054767d4a3f7c150"></a>
**Пример на LMX · `create_viterbi27`**

Сохраним адрес, возвращённый `create_viterbi27`, и проверим его перед обращением к данным.

```lm2
@: address := code\channel\libcorrect\create_viterbi27(num_decoded_bits)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

<details>
<summary>Подробности из документации библиотеки</summary>

Курс 1/2, k = 7

</details>

**Реализация C:** [fec_shim.c:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-162)

Источник: [fec_shim.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-161) · [fec_shim.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-39) · [Адаптер LMX: code.lm2:60](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-60) · [fec_shim.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-40) · [Адаптер LMX: code.lm2:60](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-60)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:40 (libcorrect: create_viterbi27)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-40) · [Адаптер LMX: code.lm2:60](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-60)


<a id="method-capi_5c6d0b1cc6364c3d"></a>
## `create_viterbi29`

Курс 1/2, k = 9

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `num_decoded_bits` | `int` | Ожидаемое число декодированных битов для выделения выходного буфера оболочки. † |

**Тип результата LMX:** `@`.

```c
void * create_viterbi29 ( int num_decoded_bits )
```

**Нативный результат:** `void *`.

**Форма вызова [`create_viterbi29`](../code.lm2#L72):**

```lm2
code\channel\libcorrect\create_viterbi29(input_num_decoded_bits)
```

**Реализация C:** [fec_shim.c:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-186)

Источник: [fec_shim.c:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-185) · [fec_shim.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-46) · [Адаптер LMX: code.lm2:60](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-60)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:46 (libcorrect: create_viterbi29)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-46) · [Адаптер LMX: code.lm2:60](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-60)


<a id="method-capi_90329349fc535a03"></a>
## `create_viterbi39`

Курс 1/3, k = 9

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `num_decoded_bits` | `int` | Ожидаемое число декодированных битов для выделения выходного буфера оболочки. † |

**Тип результата LMX:** `@`.

```c
void * create_viterbi39 ( int num_decoded_bits )
```

**Нативный результат:** `void *`.

**Форма вызова [`create_viterbi39`](../code.lm2#L78):**

```lm2
code\channel\libcorrect\create_viterbi39(input_num_decoded_bits)
```

**Реализация C:** [fec_shim.c:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-210)

Источник: [fec_shim.c:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-209) · [fec_shim.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-52) · [Адаптер LMX: code.lm2:60](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-60)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:52 (libcorrect: create_viterbi39)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-52) · [Адаптер LMX: code.lm2:60](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-60)


<a id="method-capi_5919f728de22d7df"></a>
## `create_viterbi615`

Курс 1/6, k = 15

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `num_decoded_bits` | `int` | Ожидаемое число декодированных битов для выделения выходного буфера оболочки. † |

**Тип результата LMX:** `@`.

```c
void * create_viterbi615 ( int num_decoded_bits )
```

**Нативный результат:** `void *`.

**Форма вызова [`create_viterbi615`](../code.lm2#L84):**

```lm2
code\channel\libcorrect\create_viterbi615(input_num_decoded_bits)
```

**Реализация C:** [fec_shim.c:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-234)

Источник: [fec_shim.c:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-233) · [fec_shim.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-58) · [Адаптер LMX: code.lm2:60](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-60)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:58 (libcorrect: create_viterbi615)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-58) · [Адаптер LMX: code.lm2:60](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-60)


<a id="method-capi_5ca74bd1b5fba838"></a>
## `decode_rs_char`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rs` | `@` | Оболочка совместимости с экземпляром Рида–Соломона, размерами укороченных блоков, дополнением и рабочими буферами. † |
| `block` | `@uchar` | Принятое укороченное кодовое слово; исправленные полезные данные записываются в начало этого буфера. † |
| `erasure_locations` | `@int` | Позиции стираний в координатах полного кодового слова; оболочка вычитает настроенное укорочение. † |
| `num_erasures` | `int` | Число позиций известных стёртых символов. † |

```c
void decode_rs_char ( void * rs , unsigned char * block , int * erasure_locations , int num_erasures )
```

**Нативный результат:** `void`.

**Форма вызова [`decode_rs_char`](../code.lm2#L206):**

```lm2
code\channel\libcorrect\decode_rs_char(input_rs input_block input_erasure_locations input_num_erasures)
```

**Реализация C:** [fec_shim.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-51)

Источник: [fec_shim.h:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-13) · [Адаптер LMX: code.lm2:193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-193)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:13 (libcorrect: decode_rs_char)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-13) · [Адаптер LMX: code.lm2:193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-193)


<a id="method-capi_6f40a0da46ff3025"></a>
## `delete_viterbi27`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vit` | `@` | Состояние совместимости Витерби со свёрточным декодером и буфером декодированных байтов. † |

```c
void delete_viterbi27 ( void * vit )
```

**Нативный результат:** `void`.

**Форма вызова [`delete_viterbi27`](../code.lm2#L528):**

```lm2
code\channel\libcorrect\delete_viterbi27(input_vit)
```

<a id="worked-capi_6f40a0da46ff3025"></a>
**Пример на LMX · `delete_viterbi27`**

Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

```lm2
if: releasePending
    code\channel\libcorrect\delete_viterbi27(vit)
    releasePending := 0
```

Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `delete_viterbi27`.

**Реализация C:** [fec_shim.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-166)

Источник: [fec_shim.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-44) · [Адаптер LMX: code.lm2:524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-524)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:44 (libcorrect: delete_viterbi27)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-44) · [Адаптер LMX: code.lm2:524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-524)


<a id="method-capi_f0bd3dfb5c9cf168"></a>
## `delete_viterbi29`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vit` | `@` | Состояние совместимости Витерби со свёрточным декодером и буфером декодированных байтов. † |

```c
void delete_viterbi29 ( void * vit )
```

**Нативный результат:** `void`.

**Форма вызова [`delete_viterbi29`](../code.lm2#L533):**

```lm2
code\channel\libcorrect\delete_viterbi29(input_vit)
```

**Реализация C:** [fec_shim.c:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-190)

Источник: [fec_shim.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-50) · [Адаптер LMX: code.lm2:524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-524)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:50 (libcorrect: delete_viterbi29)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-50) · [Адаптер LMX: code.lm2:524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-524)


<a id="method-capi_ed6311cb1c6231d6"></a>
## `delete_viterbi39`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vit` | `@` | Состояние совместимости Витерби со свёрточным декодером и буфером декодированных байтов. † |

```c
void delete_viterbi39 ( void * vit )
```

**Нативный результат:** `void`.

**Форма вызова [`delete_viterbi39`](../code.lm2#L538):**

```lm2
code\channel\libcorrect\delete_viterbi39(input_vit)
```

**Реализация C:** [fec_shim.c:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-214)

Источник: [fec_shim.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-56) · [Адаптер LMX: code.lm2:524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-524)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:56 (libcorrect: delete_viterbi39)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-56) · [Адаптер LMX: code.lm2:524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-524)


<a id="method-capi_825b0d1b5f0746b8"></a>
## `delete_viterbi615`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vit` | `@` | Состояние совместимости Витерби со свёрточным декодером и буфером декодированных байтов. † |

```c
void delete_viterbi615 ( void * vit )
```

**Нативный результат:** `void`.

**Форма вызова [`delete_viterbi615`](../code.lm2#L543):**

```lm2
code\channel\libcorrect\delete_viterbi615(input_vit)
```

**Реализация C:** [fec_shim.c:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-238)

Источник: [fec_shim.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-62) · [Адаптер LMX: code.lm2:524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-524)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:62 (libcorrect: delete_viterbi615)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-62) · [Адаптер LMX: code.lm2:524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-524)


<a id="method-capi_8dc624226f7b146c"></a>
## `encode_rs_char`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rs` | `@` | Оболочка совместимости с экземпляром Рида–Соломона, размерами укороченных блоков, дополнением и рабочими буферами. † |
| `msg` | `const: @uchar` | Байты полезного сообщения для добавления проверочных символов Рида–Соломона. † |
| `parity` | `@uchar` | Буфер только для сформированных проверочных символов. † |

```c
void encode_rs_char ( void * rs , const unsigned char * msg , unsigned char * parity )
```

**Нативный результат:** `void`.

**Форма вызова [`encode_rs_char`](../code.lm2#L119):**

```lm2
code\channel\libcorrect\encode_rs_char(input_rs input_msg input_parity)
```

**Реализация C:** [fec_shim.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-45)

Источник: [fec_shim.h:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-12) · [Адаптер LMX: code.lm2:110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-110)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:12 (libcorrect: encode_rs_char)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-12) · [Адаптер LMX: code.lm2:110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-110)


<a id="method-capi_79473fa948ada8b0"></a>
## `free_rs_char`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rs` | `@` | Оболочка совместимости с экземпляром Рида–Соломона, размерами укороченных блоков, дополнением и рабочими буферами. † |

```c
void free_rs_char ( void * rs )
```

**Нативный результат:** `void`.

**Форма вызова [`free_rs_char`](../code.lm2#L520):**

```lm2
code\channel\libcorrect\free_rs_char(input_rs)
```

**Реализация C:** [fec_shim.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-37)

Источник: [fec_shim.h:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-11) · [Адаптер LMX: code.lm2:515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-515)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:11 (libcorrect: free_rs_char)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-11) · [Адаптер LMX: code.lm2:515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-515)


<a id="method-capi_2368c531b6f44f28"></a>
## `init_rs_char`

Рид-Соломон

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `symbol_size` | `int` | Число битов символа Рида–Соломона; сохранённая реализация принимает только 8. † |
| `primitive_polynomial` | `int` | Примитивный неприводимый полином, задающий конечное поле восьмибитных символов. † |
| `first_consecutive_root` | `int` | Показатель первого корня порождающего полинома. † |
| `root_gap` | `int` | Шаг показателей соседних корней порождающего полинома. † |
| `number_roots` | `int` | Число корней генератора, равное числу проверочных символов. † |
| `pad` | `uint` | Число неявных начальных символов, исключаемых для укорочения 255-символьного кодового слова. † |

**Тип результата LMX:** `@`.

```c
void * init_rs_char ( int symbol_size , int primitive_polynomial , int first_consecutive_root , int root_gap , int number_roots , unsigned int pad )
```

**Нативный результат:** `void *`.

**Форма вызова [`init_rs_char`](../code.lm2#L105):**

```lm2
code\channel\libcorrect\init_rs_char(input_symbol_size input_primitive_polynomial input_first_consecutive_root input_root_gap input_number_roots input_pad)
```

**Реализация C:** [fec_shim.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-16)

Источник: [fec_shim.h:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-8) · [Адаптер LMX: code.lm2:89](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-89) · [fec_shim.h:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-9) · [Адаптер LMX: code.lm2:89](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-89)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:9 (libcorrect: init_rs_char)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-9) · [Адаптер LMX: code.lm2:89](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-89)


<a id="method-capi_e62b8c064b548fa2"></a>
## `init_viterbi27`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vit` | `@` | Состояние совместимости Витерби со свёрточным декодером и буфером декодированных байтов. † |
| `_mystery` | `int` | Аргумент совместимости, игнорируемый этой оболочкой; он не выбирает конечное состояние решётки. † |

**Тип результата LMX:** `int`.

```c
int init_viterbi27 ( void * vit , int _mystery )
```

**Нативный результат:** `int`.

**Форма вызова [`init_viterbi27`](../code.lm2#L131):**

```lm2
code\channel\libcorrect\init_viterbi27(input_vit input__mystery)
```

**Реализация C:** [fec_shim.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-168)

Источник: [fec_shim.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-41) · [Адаптер LMX: code.lm2:124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-124) · [fec_shim.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-168) · [fec_shim.c:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-192) · [fec_shim.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-216) · [fec_shim.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-240) · [fec_shim.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-179) · [fec_shim.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-203) · [fec_shim.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-227) · [fec_shim.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-251)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:41 (libcorrect: init_viterbi27)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-41) · [Адаптер LMX: code.lm2:124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-124)


<a id="method-capi_0923d6291774812a"></a>
## `init_viterbi29`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vit` | `@` | Состояние совместимости Витерби со свёрточным декодером и буфером декодированных байтов. † |
| `_mystery` | `int` | Аргумент совместимости, игнорируемый этой оболочкой; он не выбирает конечное состояние решётки. † |

**Тип результата LMX:** `int`.

```c
int init_viterbi29 ( void * vit , int _mystery )
```

**Нативный результат:** `int`.

**Форма вызова [`init_viterbi29`](../code.lm2#L137):**

```lm2
code\channel\libcorrect\init_viterbi29(input_vit input__mystery)
```

**Реализация C:** [fec_shim.c:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-192)

Источник: [fec_shim.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-47) · [Адаптер LMX: code.lm2:124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-124) · [fec_shim.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-168) · [fec_shim.c:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-192) · [fec_shim.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-216) · [fec_shim.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-240) · [fec_shim.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-179) · [fec_shim.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-203) · [fec_shim.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-227) · [fec_shim.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-251)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:47 (libcorrect: init_viterbi29)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-47) · [Адаптер LMX: code.lm2:124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-124)


<a id="method-capi_8b8212a2a0056eef"></a>
## `init_viterbi39`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vit` | `@` | Состояние совместимости Витерби со свёрточным декодером и буфером декодированных байтов. † |
| `_mystery` | `int` | Аргумент совместимости, игнорируемый этой оболочкой; он не выбирает конечное состояние решётки. † |

**Тип результата LMX:** `int`.

```c
int init_viterbi39 ( void * vit , int _mystery )
```

**Нативный результат:** `int`.

**Форма вызова [`init_viterbi39`](../code.lm2#L143):**

```lm2
code\channel\libcorrect\init_viterbi39(input_vit input__mystery)
```

**Реализация C:** [fec_shim.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-216)

Источник: [fec_shim.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-53) · [Адаптер LMX: code.lm2:124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-124) · [fec_shim.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-168) · [fec_shim.c:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-192) · [fec_shim.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-216) · [fec_shim.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-240) · [fec_shim.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-179) · [fec_shim.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-203) · [fec_shim.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-227) · [fec_shim.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-251)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:53 (libcorrect: init_viterbi39)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-53) · [Адаптер LMX: code.lm2:124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-124)


<a id="method-capi_2ea9799492b5ed67"></a>
## `init_viterbi615`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vit` | `@` | Состояние совместимости Витерби со свёрточным декодером и буфером декодированных байтов. † |
| `_mystery` | `int` | Аргумент совместимости, игнорируемый этой оболочкой; он не выбирает конечное состояние решётки. † |

**Тип результата LMX:** `int`.

```c
int init_viterbi615 ( void * vit , int _mystery )
```

**Нативный результат:** `int`.

**Форма вызова [`init_viterbi615`](../code.lm2#L149):**

```lm2
code\channel\libcorrect\init_viterbi615(input_vit input__mystery)
```

**Реализация C:** [fec_shim.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-240)

Источник: [fec_shim.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-59) · [Адаптер LMX: code.lm2:124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-124) · [fec_shim.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-168) · [fec_shim.c:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-192) · [fec_shim.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-216) · [fec_shim.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-240) · [fec_shim.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-179) · [fec_shim.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-203) · [fec_shim.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-227) · [fec_shim.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-251)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:59 (libcorrect: init_viterbi615)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-59) · [Адаптер LMX: code.lm2:124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-124)


<a id="method-capi_3a3fdd65c233230c"></a>
## `parity`

Разное другое

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `uint` | Битовое слово для вычисления чётности числа установленных битов. † |

**Тип результата LMX:** `int`.

```c
static inline int parity ( unsigned int x )
```

**Нативный результат:** `int`.

**Пример LMX:**

```lm2
code\channel\libcorrect\parity(7)
```

Ожидаемый результат — `1`.

**Форма вызова [`parity`](../code.lm2#L588):**

```lm2
code\channel\libcorrect\parity(input_x)
```

**Реализация в заголовке:** [fec_shim.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-65) · [Адаптер LMX: code.lm2:582](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-582)

Источник: [fec_shim.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-64) · [Адаптер LMX: code.lm2:582](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-582) · [fec_shim.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-65) · [Адаптер LMX: code.lm2:582](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-582)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:65 (libcorrect: parity)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-65) · [Адаптер LMX: code.lm2:582](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-582)


<a id="method-capi_06465746ed8393b4"></a>
## `update_viterbi27_blk`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vit` | `@` | Состояние совместимости Витерби со свёрточным декодером и буфером декодированных байтов. † |
| `encoded_soft` | `@uchar` | Байт мягкого решения для каждого принятого кодового бита. † |
| `n_encoded_groups` | `int` | Число групп мягких битов размера rate, включая завершение; декодер получает это число, умноженное на обратную скорость кода. † |

**Тип результата LMX:** `int`.

```c
int update_viterbi27_blk ( void * vit , unsigned char * encoded_soft , int n_encoded_groups )
```

**Нативный результат:** `int`.

**Форма вызова [`update_viterbi27_blk`](../code.lm2#L164):**

```lm2
code\channel\libcorrect\update_viterbi27_blk(input_vit input_encoded_soft input_n_encoded_groups)
```

**Реализация C:** [fec_shim.c:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-173)

Источник: [fec_shim.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-42) · [Адаптер LMX: code.lm2:154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-154)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:42 (libcorrect: update_viterbi27_blk)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-42) · [Адаптер LMX: code.lm2:154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-154)


<a id="method-capi_08298eab287c426a"></a>
## `update_viterbi29_blk`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vit` | `@` | Состояние совместимости Витерби со свёрточным декодером и буфером декодированных байтов. † |
| `encoded_soft` | `@uchar` | Байт мягкого решения для каждого принятого кодового бита. † |
| `n_encoded_groups` | `int` | Число групп мягких битов размера rate, включая завершение; декодер получает это число, умноженное на обратную скорость кода. † |

**Тип результата LMX:** `int`.

```c
int update_viterbi29_blk ( void * vit , unsigned char * encoded_soft , int n_encoded_groups )
```

**Нативный результат:** `int`.

**Форма вызова [`update_viterbi29_blk`](../code.lm2#L172):**

```lm2
code\channel\libcorrect\update_viterbi29_blk(input_vit input_encoded_soft input_n_encoded_groups)
```

**Реализация C:** [fec_shim.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-197)

Источник: [fec_shim.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-48) · [Адаптер LMX: code.lm2:154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-154)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:48 (libcorrect: update_viterbi29_blk)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-48) · [Адаптер LMX: code.lm2:154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-154)


<a id="method-capi_bfc2c1072983a795"></a>
## `update_viterbi39_blk`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vit` | `@` | Состояние совместимости Витерби со свёрточным декодером и буфером декодированных байтов. † |
| `encoded_soft` | `@uchar` | Байт мягкого решения для каждого принятого кодового бита. † |
| `n_encoded_groups` | `int` | Число групп мягких битов размера rate, включая завершение; декодер получает это число, умноженное на обратную скорость кода. † |

**Тип результата LMX:** `int`.

```c
int update_viterbi39_blk ( void * vit , unsigned char * encoded_soft , int n_encoded_groups )
```

**Нативный результат:** `int`.

**Форма вызова [`update_viterbi39_blk`](../code.lm2#L180):**

```lm2
code\channel\libcorrect\update_viterbi39_blk(input_vit input_encoded_soft input_n_encoded_groups)
```

**Реализация C:** [fec_shim.c:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-221)

Источник: [fec_shim.h:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-54) · [Адаптер LMX: code.lm2:154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-154)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:54 (libcorrect: update_viterbi39_blk)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-54) · [Адаптер LMX: code.lm2:154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-154)


<a id="method-capi_6fa3f67d6947da85"></a>
## `update_viterbi615_blk`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vit` | `@` | Состояние совместимости Витерби со свёрточным декодером и буфером декодированных байтов. † |
| `encoded_soft` | `@uchar` | Байт мягкого решения для каждого принятого кодового бита. † |
| `n_encoded_groups` | `int` | Число групп мягких битов размера rate, включая завершение; декодер получает это число, умноженное на обратную скорость кода. † |

**Тип результата LMX:** `int`.

```c
int update_viterbi615_blk ( void * vit , unsigned char * encoded_soft , int n_encoded_groups )
```

**Нативный результат:** `int`.

**Форма вызова [`update_viterbi615_blk`](../code.lm2#L188):**

```lm2
code\channel\libcorrect\update_viterbi615_blk(input_vit input_encoded_soft input_n_encoded_groups)
```

**Реализация C:** [fec_shim.c:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-245)

Источник: [fec_shim.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-60) · [Адаптер LMX: code.lm2:154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-154)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Исходник C: fec_shim.h:60 (libcorrect: update_viterbi615_blk)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-60) · [Адаптер LMX: code.lm2:154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-154)
