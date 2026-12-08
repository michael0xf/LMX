# channel_codes:libcorrect — справка по методам

Закреплённая версия исходников: `pinned snapshot 2026-02-04; upstream has no release/tag`. Лицензия: BSD-3-Clause.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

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

**Форма вызова [`chainback_viterbi27`](../code.lm2#L214):**

```lm2
code\channel\libcorrect\chainback_viterbi27(input_vit input_decoded input_n_decoded_bits input__mystery)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fec_shim.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-179)

Источник: [fec_shim.h:43](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L43) · [fec_shim.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L168) · [fec_shim.c:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L192) · [fec_shim.c:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L216) · [fec_shim.c:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L240) · [fec_shim.c:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L179) · [fec_shim.c:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L203) · [fec_shim.c:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L227) · [fec_shim.c:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L251)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: chainback_viterbi27](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L43)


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

**Форма вызова [`chainback_viterbi29`](../code.lm2#L222):**

```lm2
code\channel\libcorrect\chainback_viterbi29(input_vit input_decoded input_n_decoded_bits input__mystery)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fec_shim.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-203)

Источник: [fec_shim.h:49](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L49) · [fec_shim.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L168) · [fec_shim.c:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L192) · [fec_shim.c:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L216) · [fec_shim.c:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L240) · [fec_shim.c:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L179) · [fec_shim.c:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L203) · [fec_shim.c:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L227) · [fec_shim.c:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L251)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: chainback_viterbi29](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L49)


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

**Форма вызова [`chainback_viterbi39`](../code.lm2#L230):**

```lm2
code\channel\libcorrect\chainback_viterbi39(input_vit input_decoded input_n_decoded_bits input__mystery)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fec_shim.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-227)

Источник: [fec_shim.h:55](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L55) · [fec_shim.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L168) · [fec_shim.c:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L192) · [fec_shim.c:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L216) · [fec_shim.c:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L240) · [fec_shim.c:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L179) · [fec_shim.c:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L203) · [fec_shim.c:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L227) · [fec_shim.c:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L251)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: chainback_viterbi39](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L55)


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

**Форма вызова [`chainback_viterbi615`](../code.lm2#L238):**

```lm2
code\channel\libcorrect\chainback_viterbi615(input_vit input_decoded input_n_decoded_bits input__mystery)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fec_shim.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-251)

Источник: [fec_shim.h:61](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L61) · [fec_shim.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L168) · [fec_shim.c:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L192) · [fec_shim.c:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L216) · [fec_shim.c:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L240) · [fec_shim.c:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L179) · [fec_shim.c:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L203) · [fec_shim.c:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L227) · [fec_shim.c:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L251)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: chainback_viterbi615](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L61)


<a id="method-capi_474805c5f9d651f6"></a>
## `correct_convolutional_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `inv_rate` | `size_t` | Число закодированных выходных битов на входной бит; скорость кода равна обратной величине. † |
| `order` | `size_t` | Длина ограничения свёрточного кода, определяющая память кодера и размер решётки. † |
| `poly` | `@const_correct_convolutional_polynomial_t` | По одному порождающему полиному на каждый кодовый бит, выдаваемый для входного бита. † |

**Тип результата LMX:** `@correct_convolutional`.

```c
correct_convolutional * correct_convolutional_create ( size_t inv_rate , size_t order , const correct_convolutional_polynomial_t * poly )
```

correct_convolutional_create выделяет и инициализирует кодер/декодер для сверточного кода с заданными parameter. Эта function ожидает, что поли будет содержать элементы inv_rate. Например, чтобы создать конв. instance кода со скоростью 1/2, order 7 и полиномами 0161, 0127, call correct_convolutional_create(2, 7, []correct_convolutional_polynomial_t{0161, 0127});

Если этот вызов успешен, он возвращает pointer, отличный от NULL.

**Нативный результат:** `correct_convolutional *`.

**Форма вызова [`correct_convolutional_create`](../code.lm2#L446):**

```lm2
code\channel\libcorrect\correct_convolutional_create(input_inv_rate input_order input_poly)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [convolutional.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fconvolutional.c&lang=ru#line-34)

Источник: [correct.h:36](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L36) · [correct.h:44](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L44)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: correct_convolutional_create](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L44)


<a id="method-capi_993620d9b9309b06"></a>
## `correct_convolutional_decode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conv` | `@correct_convolutional` | Экземпляр свёрточного кода с частотой/порядком, порождающими полиномами и состоянием кодера/декодера Витерби. † |
| `encoded` | `const_uint8_t_ptr` | Упакованные кодовые биты для декодирования по решётке Витерби. † |
| `num_encoded_bits` | `size_t` | Число закодированных битов, кратное обратной скорости кода; мягкий вход содержит один байт достоверности на бит. † |
| `msg` | `@uint8_t` | Буфер восстановленных байтов сообщения. † |

**Тип результата LMX:** `native_ssize_t`.

```c
ssize_t correct_convolutional_decode ( correct_convolutional * conv , const uint8_t * encoded , size_t num_encoded_bits , uint8_t * msg )
```

correct_convolutional_decode использует данный instance conv для декодирования блока, закодированного correct_convolutional_encode. Этот вызов может справиться с повреждением некоторых bit. Однако эта function не может обнаружить, если повреждено слишком много bit, и все равно запишет сообщение, даже если оно не будет восстановлено правильно. Пользователь должен выполнить контрольные суммы или CRC, чтобы гарантировать целостность декодированного сообщения.

num_encoded_bits должен содержать длину, закодированную в *bit*.
Это значение не обязательно должно быть кратным 8. Однако оно должно быть кратно inv_rate, использованному для создания instance conv.

Эта function записывает результат в файл msg, который должен быть достаточно большим, чтобы вместить декодированное сообщение. Хороший консервативный размер для этого buffer — это количество закодированных bit, умноженное на скорость кода, например для кода тарифа 1/2  разделите на 2. Затем это значение следует преобразовать в byte, чтобы найти правильную длину сообщения.

Эта function возвращает количество byte, записанных в msg. В случае неудачи возвращается -1.

выполнить декодирование Витерби с помощью жесткого декодера

**Нативный результат:** `ssize_t`.

**Форма вызова [`correct_convolutional_decode`](../code.lm2#L258):**

```lm2
code\channel\libcorrect\correct_convolutional_decode(input_conv input_encoded input_num_encoded_bits input_msg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [decode.c:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fdecode.c&lang=ru#line-294)

Источник: [decode.c:292](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/src/convolutional/decode.c#L292) · [correct.h:76](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L76) · [correct.h:99](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L99)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: correct_convolutional_decode](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L99)


<a id="method-capi_0798ab870cb95668"></a>
## `correct_convolutional_decode_soft`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conv` | `@correct_convolutional` | Экземпляр свёрточного кода с частотой/порядком, порождающими полиномами и состоянием кодера/декодера Витерби. † |
| `encoded` | `@const_correct_convolutional_soft_t` | Значения мягких решений: 0 означает бит 0, 255 — бит 1, 128 — стёртый или неопределённый бит. † |
| `num_encoded_bits` | `size_t` | Число закодированных битов, кратное обратной скорости кода; мягкий вход содержит один байт достоверности на бит. † |
| `msg` | `@uint8_t` | Буфер восстановленных байтов сообщения. † |

**Тип результата LMX:** `native_ssize_t`.

```c
ssize_t correct_convolutional_decode_soft ( correct_convolutional * conv , const correct_convolutional_soft_t * encoded , size_t num_encoded_bits , uint8_t * msg )
```

correct_convolutional_decode_soft использует данный instance conv для декодирования блока, закодированного correct_convolutional_encode, а затем модулированного/демодулированного в битовые символы 8. Эта function ожидает, что 1 сопоставлен с 255, а 0 — с 0. Стертый символ должен быть установлен на 128. Декодированное сообщение может содержать ошибки.

num_encoded_bits должен содержать длину, закодированную в *bit*.
Это значение не обязательно должно быть кратным 8. Однако оно должно быть кратно inv_rate, использованному для создания instance conv.

Эта function записывает результат в файл msg, который должен быть достаточно большим, чтобы вместить декодированное сообщение. Хороший консервативный размер для этого buffer — это количество закодированных bit, умноженное на скорость кода, например для кода тарифа 1/2  разделите на 2. Затем это значение следует преобразовать в byte, чтобы найти правильную длину сообщения.

Эта function возвращает количество byte, записанных в msg. В случае неудачи возвращается -1.

**Нативный результат:** `ssize_t`.

**Форма вызова [`correct_convolutional_decode_soft`](../code.lm2#L295):**

```lm2
code\channel\libcorrect\correct_convolutional_decode_soft(input_conv input_encoded input_num_encoded_bits input_msg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [decode.c:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fdecode.c&lang=ru#line-309)

Источник: [correct.h:102](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L102) · [correct.h:123](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L123)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: correct_convolutional_decode_soft](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L123)


<a id="method-capi_b1249244e2976ccc"></a>
## `correct_convolutional_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conv` | `@correct_convolutional` | Экземпляр свёрточного кода с частотой/порядком, порождающими полиномами и состоянием кодера/декодера Витерби. † |

```c
void correct_convolutional_destroy ( correct_convolutional * conv )
```

correct_convolutional_destroy освобождает все ресурсы, связанные с конв. Этот pointer не следует использовать для дальнейших вызовов после вызова уничтожения.

**Нативный результат:** `void`.

**Форма вызова [`correct_convolutional_destroy`](../code.lm2#L522):**

```lm2
code\channel\libcorrect\correct_convolutional_destroy(input_conv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [convolutional.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fconvolutional.c&lang=ru#line-56)

Источник: [correct.h:47](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L47) · [correct.h:51](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L51)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: correct_convolutional_destroy](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L51)


<a id="method-capi_128e6e0a854da17b"></a>
## `correct_convolutional_encode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conv` | `@correct_convolutional` | Экземпляр свёрточного кода с частотой/порядком, порождающими полиномами и состоянием кодера/декодера Витерби. † |
| `msg` | `const_uint8_t_ptr` | Некодированные байты сообщения для защиты свёрточным кодом. † |
| `msg_len` | `size_t` | Длина или размер данных, на которые ссылается `msg`. † |
| `encoded` | `@uint8_t` | Буфер упакованных кодовых битов, включая завершение кода. † |

**Тип результата LMX:** `size_t`.

```c
size_t correct_convolutional_encode ( correct_convolutional * conv , const uint8_t * msg , size_t msg_len , uint8_t * encoded )
```

correct_convolutional_encode использует данный instance conv для кодирования блока данных и записи его в закодированный. Длина закодированного значения должна быть достаточно длинной, чтобы вместить результирующую закодированную длину, которую можно вычислить, вызвав correct_convolutional_encode_len. Однако эту длину сначала следует преобразовать в byte, поскольку эта function возвращает длину в bit.

Эта function возвращает количество bit, записанных в закодированные. Если это число не кратно 8, то оно занимает дополнительный byte.

сдвиг старшего bit каждый раз, один byte за раз регистр сдвига занимает последний bit справа, сдвигает влево поли записывается в том же порядке, просто & сообщение mask с поли

предположим, что закодированная длина достаточно велика?

**Нативный результат:** `size_t`.

**Форма вызова [`correct_convolutional_encode`](../code.lm2#L276):**

```lm2
code\channel\libcorrect\correct_convolutional_encode(input_conv input_msg input_msg_len input_encoded)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [encode.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fencode.c&lang=ru#line-14)

Источник: [encode.c:9](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/src/convolutional/encode.c#L9) · [correct.h:62](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L62) · [correct.h:73](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L73)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: correct_convolutional_encode](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L73)


<a id="method-capi_7417b0b7eb49a01f"></a>
## `correct_convolutional_encode_len`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conv` | `@correct_convolutional` | Экземпляр свёрточного кода с частотой/порядком, порождающими полиномами и состоянием кодера/декодера Витерби. † |
| `msg_len` | `size_t` | Длина входного сообщения в байтах; возвращаемая кодовая длина измеряется в битах. † |

**Тип результата LMX:** `size_t`.

```c
size_t correct_convolutional_encode_len ( correct_convolutional * conv , size_t msg_len )
```

correct_convolutional_encode_len возвращает количество *bit* в msg_len заданного размера в *byte*. Чтобы преобразовать полученную длину в byte, сохраните результат длины по модулю 8. Если оно не равно нулю, то длина в byte равна длине/8 + 1. . Если оно равно нулю, то длина равна просто длине/8.

**Нативный результат:** `size_t`.

**Форма вызова [`correct_convolutional_encode_len`](../code.lm2#L310):**

```lm2
code\channel\libcorrect\correct_convolutional_encode_len(input_conv input_msg_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [encode.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fencode.c&lang=ru#line-3)

Источник: [correct.h:53](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L53) · [correct.h:60](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L60)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: correct_convolutional_encode_len](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L60)


<a id="method-capi_3679d2f31b1c9741"></a>
## `correct_convolutional_sse_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rate` | `size_t` | Число закодированных выходных битов на входной бит; скорость кода равна обратной величине. † |
| `order` | `size_t` | Длина ограничения свёрточного кода, определяющая память кодера и размер решётки. † |
| `poly` | `@const_correct_convolutional_polynomial_t` | По одному порождающему полиному на каждый кодовый бит, выдаваемый для входного бита. † |

**Тип результата LMX:** `@correct_convolutional_sse`.

```c
correct_convolutional_sse * correct_convolutional_sse_create ( size_t rate , size_t order , const correct_convolutional_polynomial_t * poly )
```

SSE версии сверточного кодера/декодера libcorrect. Эти instance не следует использовать с function, отличными от sse, а instance, отличные от sse, не следует использовать с function sse.

**Нативный результат:** `correct_convolutional_sse *`.

**Форма вызова [`correct_convolutional_sse_create`](../code.lm2#L461):**

```lm2
code\channel\libcorrect\correct_convolutional_sse_create(input_rate input_order input_poly)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [correct-sse.h:8](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L8) · [correct-sse.h:13](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L13)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: correct_convolutional_sse_create](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L13)


<a id="method-capi_62ba1c366a2693ac"></a>
## `correct_convolutional_sse_decode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conv` | `@correct_convolutional_sse` | Экземпляр свёрточного кода с частотой/порядком, порождающими полиномами и состоянием кодера/декодера Витерби. † |
| `encoded` | `const_uint8_t_ptr` | Упакованные кодовые биты для декодирования по решётке Витерби. † |
| `num_encoded_bits` | `size_t` | Число закодированных битов, кратное обратной скорости кода; мягкий вход содержит один байт достоверности на бит. † |
| `msg` | `@uint8_t` | Буфер восстановленных байтов сообщения. † |

**Тип результата LMX:** `native_ssize_t`.

```c
ssize_t correct_convolutional_sse_decode ( correct_convolutional_sse * conv , const uint8_t * encoded , size_t num_encoded_bits , uint8_t * msg )
```

**Нативный результат:** `ssize_t`.

**Форма вызова [`correct_convolutional_sse_decode`](../code.lm2#L326):**

```lm2
code\channel\libcorrect\correct_convolutional_sse_decode(input_conv input_encoded input_num_encoded_bits input_msg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [correct-sse.h:23](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L23)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: correct_convolutional_sse_decode](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L23)


<a id="method-capi_6c101c1e93ca8fc8"></a>
## `correct_convolutional_sse_decode_soft`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conv` | `@correct_convolutional_sse` | Экземпляр свёрточного кода с частотой/порядком, порождающими полиномами и состоянием кодера/декодера Витерби. † |
| `encoded` | `@const_correct_convolutional_soft_t` | Значения мягких решений: 0 означает бит 0, 255 — бит 1, 128 — стёртый или неопределённый бит. † |
| `num_encoded_bits` | `size_t` | Число закодированных битов, кратное обратной скорости кода; мягкий вход содержит один байт достоверности на бит. † |
| `msg` | `@uint8_t` | Буфер восстановленных байтов сообщения. † |

**Тип результата LMX:** `native_ssize_t`.

```c
ssize_t correct_convolutional_sse_decode_soft ( correct_convolutional_sse * conv , const correct_convolutional_soft_t * encoded , size_t num_encoded_bits , uint8_t * msg )
```

**Нативный результат:** `ssize_t`.

**Форма вызова [`correct_convolutional_sse_decode_soft`](../code.lm2#L357):**

```lm2
code\channel\libcorrect\correct_convolutional_sse_decode_soft(input_conv input_encoded input_num_encoded_bits input_msg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [correct-sse.h:26](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L26)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: correct_convolutional_sse_decode_soft](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L26)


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

**Форма вызова [`correct_convolutional_sse_destroy`](../code.lm2#L531):**

```lm2
code\channel\libcorrect\correct_convolutional_sse_destroy(input_conv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [correct-sse.h:16](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L16)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: correct_convolutional_sse_destroy](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L16)


<a id="method-capi_dac08bc78825b8dd"></a>
## `correct_convolutional_sse_encode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `conv` | `@correct_convolutional_sse` | Экземпляр свёрточного кода с частотой/порядком, порождающими полиномами и состоянием кодера/декодера Витерби. † |
| `msg` | `const_uint8_t_ptr` | Некодированные байты сообщения для защиты свёрточным кодом. † |
| `msg_len` | `size_t` | Длина или размер данных, на которые ссылается `msg`. † |
| `encoded` | `@uint8_t` | Буфер упакованных кодовых битов, включая завершение кода. † |

**Тип результата LMX:** `size_t`.

```c
size_t correct_convolutional_sse_encode ( correct_convolutional_sse * conv , const uint8_t * msg , size_t msg_len , uint8_t * encoded )
```

**Нативный результат:** `size_t`.

**Форма вызова [`correct_convolutional_sse_encode`](../code.lm2#L341):**

```lm2
code\channel\libcorrect\correct_convolutional_sse_encode(input_conv input_msg input_msg_len input_encoded)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [correct-sse.h:20](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L20)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: correct_convolutional_sse_encode](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L20)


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

**Форма вызова [`correct_convolutional_sse_encode_len`](../code.lm2#L369):**

```lm2
code\channel\libcorrect\correct_convolutional_sse_encode_len(input_conv input_msg_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [correct-sse.h:18](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L18)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: correct_convolutional_sse_encode_len](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L18)


<a id="method-capi_97379cf98839f8c8"></a>
## `correct_reed_solomon_create`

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

correct_reed_solomon_create выделяет и инициализирует кодер/декодер для данного кода коррекции ошибок Рида-Соломона. Размер блока должен составлять 255 byte с 8-битовыми символами.

Этот блок может восстанавливать поврежденные byte. Он может обрабатывать до num_roots/2 byte, поврежденных, и при этом восстанавливать закодированную payload. Однако использование большего количества num_roots добавляет больше накладных расходов на четность и существенно увеличивает время вычислений для декодирования.

primitive_polynomial должно быть одним из заданных значений в этом файле. Разумные значения для first_consecutive_root и generator_root_gap — 1 и 1. Не все комбинации значений создают действительные коды.

**Нативный результат:** `correct_reed_solomon *`.

**Форма вызова [`correct_reed_solomon_create`](../code.lm2#L479):**

```lm2
code\channel\libcorrect\correct_reed_solomon_create(input_primitive_polynomial input_first_consecutive_root input_generator_root_gap input_num_roots)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [reed-solomon.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Freed-solomon%2Freed-solomon.c&lang=ru#line-14)

Источник: [correct.h:183](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L183) · [correct.h:198](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L198)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: correct_reed_solomon_create](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L198)


<a id="method-capi_bb61b7190aef74af"></a>
## `correct_reed_solomon_decode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rs` | `@correct_reed_solomon` | Экземпляр кода Рида–Соломона с таблицами конечного поля, корнями генератора и состоянием чётности/исправления. † |
| `encoded` | `const_uint8_t_ptr` | Принятое кодовое слово с полезными и проверочными байтами, возможно с ошибками. † |
| `encoded_length` | `size_t` | Длина или размер данных, на которые ссылается `encoded`. † |
| `msg` | `@uint8_t` | Буфер исправленных полезных байтов. † |

**Тип результата LMX:** `native_ssize_t`.

```c
ssize_t correct_reed_solomon_decode ( correct_reed_solomon * rs , const uint8_t * encoded , size_t encoded_length , uint8_t * msg )
```

correct_reed_solomon_decode использует instance rs для декодирования payload из блока, содержащего byte payload и четности. Эта function может восстановиться, несмотря на повреждение некоторых byte.

В большинстве случаев, если блок слишком поврежден, эта function вернет -1 и не выполнит декодирование. Возможно, но маловероятно, что payload, записанные в msg, будут содержать ошибки, когда эта function возвращает положительное значение.

msg должно быть достаточно длинным, чтобы содержать декодированную payload для этого закодированного блока.

Эта function возвращает положительное количество byte, записанных в msg, если оно декодировано, или -1, если произошла ошибка.

**Нативный результат:** `ssize_t`.

**Форма вызова [`correct_reed_solomon_decode`](../code.lm2#L411):**

```lm2
code\channel\libcorrect\correct_reed_solomon_decode(input_rs input_encoded input_encoded_length input_msg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [decode.c:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Freed-solomon%2Fdecode.c&lang=ru#line-299)

Источник: [correct.h:220](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L220) · [correct.h:235](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L235)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: correct_reed_solomon_decode](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L235)


<a id="method-capi_4e1e5b57421ba93e"></a>
## `correct_reed_solomon_decode_with_erasures`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rs` | `@correct_reed_solomon` | Экземпляр кода Рида–Соломона с таблицами конечного поля, корнями генератора и состоянием чётности/исправления. † |
| `encoded` | `const_uint8_t_ptr` | Принятое кодовое слово с полезными и проверочными байтами, возможно с ошибками. † |
| `encoded_length` | `size_t` | Длина или размер данных, на которые ссылается `encoded`. † |
| `erasure_locations` | `const_uint8_t_ptr` | Позиции известных стёртых символов в предоставленном кодовом блоке. † |
| `erasure_length` | `size_t` | Число позиций известных стёртых символов. † |
| `msg` | `@uint8_t` | Буфер исправленных полезных байтов. † |

**Тип результата LMX:** `native_ssize_t`.

```c
ssize_t correct_reed_solomon_decode_with_erasures ( correct_reed_solomon * rs , const uint8_t * encoded , size_t encoded_length , const uint8_t * erasure_locations , size_t erasure_length , uint8_t * msg )
```

correct_reed_solomon_decode_with_erasures использует instance rs для декодирования payload из блока, содержащего byte payload и четности. Кроме того, пользователь может предоставить index byte, которые предположительно повреждены. Эта информация об удалении обычно предоставляется демодулирующим или приемным устройством. Эта function может восстанавливаться с некоторыми дополнительными ошибками помимо стираний.

Для успешного декодирования количество (num_erasures + 2*num_errors)  должно быть меньше num_roots.

erasure_locations ) должно содержать элементы erasure_length.
erasure_length не должен превышать количество byte четности, закодированных в этом блоке.

В большинстве случаев, если блок слишком поврежден, эта function вернет -1 и не выполнит декодирование. Возможно, но маловероятно, что payload, записанные в msg, будут содержать ошибки, когда эта function возвращает положительное значение.

msg должно быть достаточно длинным, чтобы содержать декодированную payload для этого закодированного блока.

Эта function возвращает положительное количество byte, записанных в msg, если оно декодировалось, или -1, если произошла ошибка.

**Нативный результат:** `ssize_t`.

**Форма вызова [`correct_reed_solomon_decode_with_erasures`](../code.lm2#L393):**

```lm2
code\channel\libcorrect\correct_reed_solomon_decode_with_erasures(input_rs input_encoded input_encoded_length input_erasure_locations input_erasure_length input_msg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [decode.c:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Freed-solomon%2Fdecode.c&lang=ru#line-381)

Источник: [correct.h:238](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L238) · [correct.h:265](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L265)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: correct_reed_solomon_decode_with_erasures](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L265)


<a id="method-capi_b72530ca8e8be5f3"></a>
## `correct_reed_solomon_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rs` | `@correct_reed_solomon` | Экземпляр кода Рида–Соломона с таблицами конечного поля, корнями генератора и состоянием чётности/исправления. † |

```c
void correct_reed_solomon_destroy ( correct_reed_solomon * rs )
```

correct_reed_solomon_destroy освобождает ресурсы, связанные с rs. Этот pointer не следует использовать ни для каких function после этого вызова.

**Нативный результат:** `void`.

**Форма вызова [`correct_reed_solomon_destroy`](../code.lm2#L542):**

```lm2
code\channel\libcorrect\correct_reed_solomon_destroy(input_rs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [reed-solomon.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Freed-solomon%2Freed-solomon.c&lang=ru#line-37)

Источник: [correct.h:270](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L270) · [correct.h:274](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L274)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: correct_reed_solomon_destroy](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L274)


<a id="method-capi_320400d09ffa620f"></a>
## `correct_reed_solomon_encode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rs` | `@correct_reed_solomon` | Экземпляр кода Рида–Соломона с таблицами конечного поля, корнями генератора и состоянием чётности/исправления. † |
| `msg` | `const_uint8_t_ptr` | Байты полезного сообщения для добавления проверочных символов Рида–Соломона. † |
| `msg_length` | `size_t` | Длина или размер данных, на которые ссылается `msg`. † |
| `encoded` | `@uint8_t` | Буфер полезных байтов с последующими проверочными символами Рида–Соломона. † |

**Тип результата LMX:** `native_ssize_t`.

```c
ssize_t correct_reed_solomon_encode ( correct_reed_solomon * rs , const uint8_t * msg , size_t msg_length , uint8_t * encoded )
```

correct_reed_solomon_encode использует instance rs для кодирования информации о четности в блок данных. msg_length не должен превышать размер payload для одного блока, например не более 223 для (255, 223) code. Более короткие блоки будут закодированы с виртуальным заполнением, где дополнение не создается.

закодированная длина должна быть не менее msg_length + длина четности в byte

Допустимо, чтобы сообщение и закодировано были одним и тем же pointer. В этом случае byte четности будут записаны после окончания byte сообщения.

Эта function возвращает количество записанных в закодированные byte.

**Нативный результат:** `ssize_t`.

**Форма вызова [`correct_reed_solomon_encode`](../code.lm2#L429):**

```lm2
code\channel\libcorrect\correct_reed_solomon_encode(input_rs input_msg input_msg_length input_encoded)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [encode.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Freed-solomon%2Fencode.c&lang=ru#line-3)

Источник: [correct.h:203](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L203) · [correct.h:217](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L217)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: correct_reed_solomon_encode](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L217)


<a id="method-capi_054767d4a3f7c150"></a>
## `create_viterbi27`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `num_decoded_bits` | `int` | Ожидаемое число декодированных битов для выделения выходного буфера оболочки. † |

**Тип результата LMX:** `@`.

```c
void * create_viterbi27 ( int num_decoded_bits )
```

Сверточные method

Курс 1/2, k = 7

**Нативный результат:** `void *`.

**Форма вызова [`create_viterbi27`](../code.lm2#L66):**

```lm2
code\channel\libcorrect\create_viterbi27(input_num_decoded_bits)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fec_shim.c:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-162)

Источник: [fec_shim.c:161](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/src/fec_shim.c#L161) · [fec_shim.h:39](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L39) · [fec_shim.h:40](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L40)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: create_viterbi27](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L40)


<a id="method-capi_5c6d0b1cc6364c3d"></a>
## `create_viterbi29`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `num_decoded_bits` | `int` | Ожидаемое число декодированных битов для выделения выходного буфера оболочки. † |

**Тип результата LMX:** `@`.

```c
void * create_viterbi29 ( int num_decoded_bits )
```

Курс 1/2, k = 9

**Нативный результат:** `void *`.

**Форма вызова [`create_viterbi29`](../code.lm2#L72):**

```lm2
code\channel\libcorrect\create_viterbi29(input_num_decoded_bits)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fec_shim.c:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-186)

Источник: [fec_shim.c:185](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/src/fec_shim.c#L185) · [fec_shim.h:46](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L46)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: create_viterbi29](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L46)


<a id="method-capi_90329349fc535a03"></a>
## `create_viterbi39`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `num_decoded_bits` | `int` | Ожидаемое число декодированных битов для выделения выходного буфера оболочки. † |

**Тип результата LMX:** `@`.

```c
void * create_viterbi39 ( int num_decoded_bits )
```

Курс 1/3, k = 9

**Нативный результат:** `void *`.

**Форма вызова [`create_viterbi39`](../code.lm2#L78):**

```lm2
code\channel\libcorrect\create_viterbi39(input_num_decoded_bits)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fec_shim.c:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-210)

Источник: [fec_shim.c:209](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/src/fec_shim.c#L209) · [fec_shim.h:52](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L52)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: create_viterbi39](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L52)


<a id="method-capi_5919f728de22d7df"></a>
## `create_viterbi615`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `num_decoded_bits` | `int` | Ожидаемое число декодированных битов для выделения выходного буфера оболочки. † |

**Тип результата LMX:** `@`.

```c
void * create_viterbi615 ( int num_decoded_bits )
```

Курс 1/6, k = 15

**Нативный результат:** `void *`.

**Форма вызова [`create_viterbi615`](../code.lm2#L84):**

```lm2
code\channel\libcorrect\create_viterbi615(input_num_decoded_bits)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fec_shim.c:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-234)

Источник: [fec_shim.c:233](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/src/fec_shim.c#L233) · [fec_shim.h:58](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L58)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: create_viterbi615](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L58)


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

**Форма вызова [`decode_rs_char`](../code.lm2#L198):**

```lm2
code\channel\libcorrect\decode_rs_char(input_rs input_block input_erasure_locations input_num_erasures)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fec_shim.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-51)

Источник: [fec_shim.h:13](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L13)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: decode_rs_char](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L13)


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

**Форма вызова [`delete_viterbi27`](../code.lm2#L496):**

```lm2
code\channel\libcorrect\delete_viterbi27(input_vit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fec_shim.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-166)

Источник: [fec_shim.h:44](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L44)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: delete_viterbi27](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L44)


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

**Форма вызова [`delete_viterbi29`](../code.lm2#L501):**

```lm2
code\channel\libcorrect\delete_viterbi29(input_vit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fec_shim.c:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-190)

Источник: [fec_shim.h:50](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L50)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: delete_viterbi29](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L50)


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

**Форма вызова [`delete_viterbi39`](../code.lm2#L506):**

```lm2
code\channel\libcorrect\delete_viterbi39(input_vit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fec_shim.c:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-214)

Источник: [fec_shim.h:56](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L56)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: delete_viterbi39](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L56)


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

**Форма вызова [`delete_viterbi615`](../code.lm2#L511):**

```lm2
code\channel\libcorrect\delete_viterbi615(input_vit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fec_shim.c:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-238)

Источник: [fec_shim.h:62](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L62)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: delete_viterbi615](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L62)


<a id="method-capi_8dc624226f7b146c"></a>
## `encode_rs_char`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rs` | `@` | Оболочка совместимости с экземпляром Рида–Соломона, размерами укороченных блоков, дополнением и рабочими буферами. † |
| `msg` | `const_uchar_ptr` | Байты полезного сообщения для добавления проверочных символов Рида–Соломона. † |
| `parity` | `@uchar` | Буфер только для сформированных проверочных символов. † |

```c
void encode_rs_char ( void * rs , const unsigned char * msg , unsigned char * parity )
```

**Нативный результат:** `void`.

**Форма вызова [`encode_rs_char`](../code.lm2#L118):**

```lm2
code\channel\libcorrect\encode_rs_char(input_rs input_msg input_parity)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fec_shim.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-45)

Источник: [fec_shim.h:12](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L12)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: encode_rs_char](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L12)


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

**Форма вызова [`free_rs_char`](../code.lm2#L488):**

```lm2
code\channel\libcorrect\free_rs_char(input_rs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fec_shim.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-37)

Источник: [fec_shim.h:11](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L11)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: free_rs_char](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L11)


<a id="method-capi_2368c531b6f44f28"></a>
## `init_rs_char`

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

Рид-Соломон

**Нативный результат:** `void *`.

**Форма вызова [`init_rs_char`](../code.lm2#L105):**

```lm2
code\channel\libcorrect\init_rs_char(input_symbol_size input_primitive_polynomial input_first_consecutive_root input_root_gap input_number_roots input_pad)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fec_shim.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-16)

Источник: [fec_shim.h:8](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L8) · [fec_shim.h:9](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L9)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: init_rs_char](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L9)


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

**Форма вызова [`init_viterbi27`](../code.lm2#L130):**

```lm2
code\channel\libcorrect\init_viterbi27(input_vit input__mystery)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fec_shim.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-168)

Источник: [fec_shim.h:41](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L41) · [fec_shim.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L168) · [fec_shim.c:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L192) · [fec_shim.c:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L216) · [fec_shim.c:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L240) · [fec_shim.c:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L179) · [fec_shim.c:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L203) · [fec_shim.c:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L227) · [fec_shim.c:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L251)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: init_viterbi27](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L41)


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

**Форма вызова [`init_viterbi29`](../code.lm2#L136):**

```lm2
code\channel\libcorrect\init_viterbi29(input_vit input__mystery)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fec_shim.c:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-192)

Источник: [fec_shim.h:47](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L47) · [fec_shim.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L168) · [fec_shim.c:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L192) · [fec_shim.c:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L216) · [fec_shim.c:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L240) · [fec_shim.c:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L179) · [fec_shim.c:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L203) · [fec_shim.c:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L227) · [fec_shim.c:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L251)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: init_viterbi29](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L47)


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

**Форма вызова [`init_viterbi39`](../code.lm2#L142):**

```lm2
code\channel\libcorrect\init_viterbi39(input_vit input__mystery)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fec_shim.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-216)

Источник: [fec_shim.h:53](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L53) · [fec_shim.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L168) · [fec_shim.c:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L192) · [fec_shim.c:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L216) · [fec_shim.c:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L240) · [fec_shim.c:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L179) · [fec_shim.c:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L203) · [fec_shim.c:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L227) · [fec_shim.c:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L251)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: init_viterbi39](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L53)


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

**Форма вызова [`init_viterbi615`](../code.lm2#L148):**

```lm2
code\channel\libcorrect\init_viterbi615(input_vit input__mystery)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fec_shim.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-240)

Источник: [fec_shim.h:59](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L59) · [fec_shim.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L168) · [fec_shim.c:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L192) · [fec_shim.c:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L216) · [fec_shim.c:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L240) · [fec_shim.c:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L179) · [fec_shim.c:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L203) · [fec_shim.c:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L227) · [fec_shim.c:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L251)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: init_viterbi615](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L59)


<a id="method-capi_3a3fdd65c233230c"></a>
## `parity`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `uint` | Битовое слово для вычисления чётности числа установленных битов. † |

**Тип результата LMX:** `int`.

```c
static inline int parity ( unsigned int x )
```

Разное другое

**Нативный результат:** `int`.

**Пример LMX:**

```lm2
code\channel\libcorrect\parity(7)
```

Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 1. Пример не запускался (NOT_RUN).

**Форма вызова [`parity`](../code.lm2#L553):**

```lm2
code\channel\libcorrect\parity(input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [fec_shim.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=ru#line-65)

Источник: [fec_shim.h:64](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L64) · [fec_shim.h:65](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L65)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: parity](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L65)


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

**Форма вызова [`update_viterbi27_blk`](../code.lm2#L162):**

```lm2
code\channel\libcorrect\update_viterbi27_blk(input_vit input_encoded_soft input_n_encoded_groups)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fec_shim.c:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-173)

Источник: [fec_shim.h:42](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L42)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: update_viterbi27_blk](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L42)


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

**Форма вызова [`update_viterbi29_blk`](../code.lm2#L169):**

```lm2
code\channel\libcorrect\update_viterbi29_blk(input_vit input_encoded_soft input_n_encoded_groups)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fec_shim.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-197)

Источник: [fec_shim.h:48](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L48)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: update_viterbi29_blk](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L48)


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

**Форма вызова [`update_viterbi39_blk`](../code.lm2#L176):**

```lm2
code\channel\libcorrect\update_viterbi39_blk(input_vit input_encoded_soft input_n_encoded_groups)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fec_shim.c:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-221)

Источник: [fec_shim.h:54](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L54)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: update_viterbi39_blk](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L54)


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

**Форма вызова [`update_viterbi615_blk`](../code.lm2#L183):**

```lm2
code\channel\libcorrect\update_viterbi615_blk(input_vit input_encoded_soft input_n_encoded_groups)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [fec_shim.c:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=ru#line-245)

Источник: [fec_shim.h:60](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L60)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Корректирующий код](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D1%80%D1%80%D0%B5%D0%BA%D1%82%D0%B8%D1%80%D1%83%D1%8E%D1%89%D0%B8%D0%B9_%D0%BA%D0%BE%D0%B4) · [Репозиторий: libcorrect: update_viterbi615_blk](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L60)
