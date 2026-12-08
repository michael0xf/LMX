# core_helpers:ryu — справка по методам

Закреплённая версия исходников: `pinned snapshot 2026-02-09 (upstream CMake version 2.0)`. Лицензия: Apache-2.0.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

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

**Форма вызова [`d2exp`](../text.lm2#L8178):**

```lm2
text\ryu\d2exp(input_d input_precision)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [d2fixed.c:814](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2fixed.c&lang=ru#line-814)

Источник: [ryu.h:40](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L40)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: ryu: d2exp](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L40)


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

**Форма вызова [`d2exp_buffered`](../text.lm2#L8217):**

```lm2
text\ryu\d2exp_buffered(input_d input_precision input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [d2fixed.c:809](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2fixed.c&lang=ru#line-809)

Источник: [ryu.h:39](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L39)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: ryu: d2exp_buffered](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L39)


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

**Форма вызова [`d2exp_buffered_n`](../text.lm2#L8198):**

```lm2
text\ryu\d2exp_buffered_n(input_d input_precision input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [d2fixed.c:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2fixed.c&lang=ru#line-566)

Источник: [ryu.h:38](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L38)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Показательная функция](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D0%BA%D0%B0%D0%B7%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: ryu: d2exp_buffered_n](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L38)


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

**Форма вызова [`d2fixed`](../text.lm2#L8184):**

```lm2
text\ryu\d2fixed(input_d input_precision)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [d2fixed.c:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2fixed.c&lang=ru#line-557)

Источник: [ryu.h:36](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L36)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: ryu: d2fixed](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L36)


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

**Форма вызова [`d2fixed_buffered`](../text.lm2#L8224):**

```lm2
text\ryu\d2fixed_buffered(input_d input_precision input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [d2fixed.c:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2fixed.c&lang=ru#line-552)

Источник: [ryu.h:35](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L35)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: ryu: d2fixed_buffered](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L35)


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

**Форма вызова [`d2fixed_buffered_n`](../text.lm2#L8205):**

```lm2
text\ryu\d2fixed_buffered_n(input_d input_precision input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [d2fixed.c:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2fixed.c&lang=ru#line-358)

Источник: [ryu.h:34](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L34)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: ryu: d2fixed_buffered_n](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L34)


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

**Форма вызова [`d2s`](../text.lm2#L8134):**

```lm2
text\ryu\d2s(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [d2s.c:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2s.c&lang=ru#line-505)

Источник: [ryu.h:28](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L28)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: ryu: d2s](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L28)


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

**Форма вызова [`d2s_buffered`](../text.lm2#L8166):**

```lm2
text\ryu\d2s_buffered(input_f input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [d2s.c:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2s.c&lang=ru#line-498)

Источник: [ryu.h:27](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L27)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: ryu: d2s_buffered](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L27)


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

**Форма вызова [`d2s_buffered_n`](../text.lm2#L8156):**

```lm2
text\ryu\d2s_buffered_n(input_f input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [d2s.c:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Fd2s.c&lang=ru#line-454)

Источник: [ryu.h:26](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L26)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: ryu: d2s_buffered_n](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L26)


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

**Форма вызова [`f2s`](../text.lm2#L8144):**

```lm2
text\ryu\f2s(input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f2s.c:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Ff2s.c&lang=ru#line-341)

Источник: [ryu.h:32](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L32)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: ryu: f2s](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L32)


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

**Форма вызова [`f2s_buffered`](../text.lm2#L8246):**

```lm2
text\ryu\f2s_buffered(input_f input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f2s.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Ff2s.c&lang=ru#line-334)

Источник: [ryu.h:31](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L31)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: ryu: f2s_buffered](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L31)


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

**Форма вызова [`f2s_buffered_n`](../text.lm2#L8236):**

```lm2
text\ryu\f2s_buffered_n(input_f input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [f2s.c:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fryu%2Fryu%2Ff2s.c&lang=ru#line-308)

Источник: [ryu.h:30](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L30)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Число с плавающей запятой](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%BE_%D1%81_%D0%BF%D0%BB%D0%B0%D0%B2%D0%B0%D1%8E%D1%89%D0%B5%D0%B9_%D0%B7%D0%B0%D0%BF%D1%8F%D1%82%D0%BE%D0%B9) · [Репозиторий: ryu: f2s_buffered_n](https://github.com/ulfjack/ryu/blob/4c0618b0e44f7ef027ebae05d2cc7812048f7c8f/ryu/ryu.h#L30)
