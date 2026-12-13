# netsurf_extra:libparserutils — справка по методам

Закреплённая версия исходников: `0.2.5`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `parserutils_charset_mibenum_from_name`

Нужно сопоставить написание `UTF-8` с числовым идентификатором кодировки. Передадим пять байтов имени.

```lm2
CharsetNumber:
    const: @char: alias
    return: uint16_t
    run:
        size_t: length := 5
        return: text\unicode\libparserutils\parserutils_charset_mibenum_from_name(alias length)
```

Результат 106 обозначает UTF-8 в реестре кодировок. Программа может сравнивать номера вместо вариантов написания имён.

[`parserutils_charset_mibenum_from_name`](#method-capi_3cad491b1a01facf)

## Практические примеры

- [Преобразовать кодовую точку UTF-8](#scenario-more_data_parserutils_utf8)

## Примеры вызовов

[`parserutils_charset_mibenum_to_name`](#worked-capi_6840abf2d887854c) · [`parserutils_vector_get_length`](#worked-capi_8c0aae38811a975b) · [`parserutils_vector_iterate`](#worked-capi_0682add936719ca5)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_d21de8e81c08d6f6"></a>
## `parserutils_buffer_append`

Добавить данные в buffer memory

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@parserutils_buffer` | buffer, к которому нужно добавить |
| `data` | `const: @uint8_t` | Данные для добавления |
| `len` | `size_t` | Длина добавляемых данных в byte. |

**Тип результата LMX:** `parserutils_error`.

```c
parserutils_error parserutils_buffer_append ( parserutils_buffer * buffer , const uint8_t * data , size_t len )
```

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_buffer_append`](../text.lm2#L10359):**

```lm2
text\unicode\libparserutils\parserutils_buffer_append(input_buffer input_data input_len)
```

**Реализация C:** [buffer.c:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=ru#line-120)

Источник: [buffer.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=ru#line-112) · [buffer.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fbuffer.h&lang=ru#line-31) · [Адаптер LMX: text.lm2:10348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10348)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Исходник C: buffer.h:31 (libparserutils: parserutils_buffer_append)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fbuffer.h&lang=ru#line-31) · [Адаптер LMX: text.lm2:10348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10348)


<a id="method-capi_1e156a884096905a"></a>
## `parserutils_buffer_appendv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@parserutils_buffer` | buffer, к которому нужно добавить |
| `count` | `size_t` | Число data blocks, которые требуется добавить. |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `parserutils_error`.

```c
parserutils_error parserutils_buffer_appendv ( parserutils_buffer * buffer , size_t count , ... )
```

**Нативный результат:** `parserutils_error`.

**Форма вызова `parserutils_buffer_appendv`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [buffer.c:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=ru#line-144)

Источник: [buffer.h:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fbuffer.h&lang=ru#line-33) · [Описание LMX: netsurf_extra_libparserutils.lmx:46](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetsurf_extra_libparserutils.lmx&lang=ru#line-46) · [buffer.c:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=ru#line-139) · [buffer.c:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=ru#line-140)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Исходник C: buffer.h:33 (libparserutils: parserutils_buffer_appendv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fbuffer.h&lang=ru#line-33) · [Описание LMX: netsurf_extra_libparserutils.lmx:46](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetsurf_extra_libparserutils.lmx&lang=ru#line-46)


<a id="method-capi_a69a57eb940bae13"></a>
## `parserutils_buffer_create`

Создать buffer memory

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@@parserutils_buffer` | pointer на место для получения buffer memory |

**Тип результата LMX:** `parserutils_error`.

```c
parserutils_error parserutils_buffer_create ( parserutils_buffer * * buffer )
```

**Результат:** PARSERUTILS_OK при успехе, PARSERUTILS_BADPARM при неправильных parameter, PARSERUTILS_NOMEM при нехватке memory.

**Форма вызова [`parserutils_buffer_create`](../text.lm2#L10903):**

```lm2
text\unicode\libparserutils\parserutils_buffer_create(input_buffer)
```

**Реализация C:** [buffer.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=ru#line-23)

Источник: [buffer.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=ru#line-15) · [buffer.h:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fbuffer.h&lang=ru#line-28) · [Адаптер LMX: text.lm2:10896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10896)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Исходник C: buffer.h:28 (libparserutils: parserutils_buffer_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fbuffer.h&lang=ru#line-28) · [Адаптер LMX: text.lm2:10896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10896)


<a id="method-capi_b619cbe29f2671f5"></a>
## `parserutils_buffer_destroy`

Уничтожить buffer memory

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@parserutils_buffer` | buffer для уничтожения |

**Тип результата LMX:** `parserutils_error`.

```c
parserutils_error parserutils_buffer_destroy ( parserutils_buffer * buffer )
```

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_buffer_destroy`](../text.lm2#L10798):**

```lm2
text\unicode\libparserutils\parserutils_buffer_destroy(input_buffer)
```

**Реализация C:** [buffer.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=ru#line-55)

Источник: [buffer.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=ru#line-49) · [buffer.h:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fbuffer.h&lang=ru#line-29) · [Адаптер LMX: text.lm2:10791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10791)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Исходник C: buffer.h:29 (libparserutils: parserutils_buffer_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fbuffer.h&lang=ru#line-29) · [Адаптер LMX: text.lm2:10791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10791)


<a id="method-capi_10d0a5d1797e2861"></a>
## `parserutils_buffer_discard`

Отбросить раздел buffer memory

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@parserutils_buffer` | buffer, из которого удаляются данные |
| `offset` | `size_t` | offset в buffer начала раздела |
| `len` | `size_t` | Количество byte, которые нужно отбросить |

**Тип результата LMX:** `parserutils_error`.

```c
parserutils_error parserutils_buffer_discard ( parserutils_buffer * buffer , size_t offset , size_t len )
```

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_buffer_discard`](../text.lm2#L10392):**

```lm2
text\unicode\libparserutils\parserutils_buffer_discard(input_buffer input_offset input_len)
```

**Реализация C:** [buffer.c:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=ru#line-208)

Источник: [buffer.c:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=ru#line-200) · [buffer.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fbuffer.h&lang=ru#line-37) · [Адаптер LMX: text.lm2:10382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10382)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Исходник C: buffer.h:37 (libparserutils: parserutils_buffer_discard)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fbuffer.h&lang=ru#line-37) · [Адаптер LMX: text.lm2:10382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10382)


<a id="method-capi_cb8a4a9f70641602"></a>
## `parserutils_buffer_grow`

Расширить объем пространства, выделенного для buffer memory.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@parserutils_buffer` | buffer для расширения |

**Тип результата LMX:** `parserutils_error`.

```c
parserutils_error parserutils_buffer_grow ( parserutils_buffer * buffer )
```

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_buffer_grow`](../text.lm2#L10805):**

```lm2
text\unicode\libparserutils\parserutils_buffer_grow(input_buffer)
```

**Реализация C:** [buffer.c:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=ru#line-235)

Источник: [buffer.c:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=ru#line-229) · [buffer.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fbuffer.h&lang=ru#line-40) · [Адаптер LMX: text.lm2:10791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10791)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Исходник C: buffer.h:40 (libparserutils: parserutils_buffer_grow)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fbuffer.h&lang=ru#line-40) · [Адаптер LMX: text.lm2:10791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10791)


<a id="method-capi_acf24a41f17c67d9"></a>
## `parserutils_buffer_insert`

Вставка данных в buffer memory

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@parserutils_buffer` | buffer для вставки |
| `offset` | `size_t` | offset в buffer для вставки. |
| `data` | `const: @uint8_t` | Данные для вставки |
| `len` | `size_t` | Длина в byte данных для вставки. |

**Тип результата LMX:** `parserutils_error`.

```c
parserutils_error parserutils_buffer_insert ( parserutils_buffer * buffer , size_t offset , const uint8_t * data , size_t len )
```

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_buffer_insert`](../text.lm2#L10377):**

```lm2
text\unicode\libparserutils\parserutils_buffer_insert(input_buffer input_offset input_data input_len)
```

**Реализация C:** [buffer.c:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=ru#line-175)

Источник: [buffer.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=ru#line-166) · [buffer.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fbuffer.h&lang=ru#line-35) · [Адаптер LMX: text.lm2:10364](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10364)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Исходник C: buffer.h:35 (libparserutils: parserutils_buffer_insert)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fbuffer.h&lang=ru#line-35) · [Адаптер LMX: text.lm2:10364](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10364)


<a id="method-capi_93d408d1105e17fa"></a>
## `parserutils_buffer_randomise`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@parserutils_buffer` | Расширяемый буфер, память которого в отладочных сборках перемещается с сохранением содержимого для обнаружения устаревших указателей. † |

**Тип результата LMX:** `parserutils_error`.

```c
parserutils_error parserutils_buffer_randomise ( parserutils_buffer * buffer )
```

**Нативный результат:** `parserutils_error`.

**Форма вызова [`parserutils_buffer_randomise`](../text.lm2#L10811):**

```lm2
text\unicode\libparserutils\parserutils_buffer_randomise(input_buffer)
```

**Реализация C:** [buffer.c:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fbuffer.c&lang=ru#line-249)

Источник: [buffer.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fbuffer.h&lang=ru#line-42) · [Адаптер LMX: text.lm2:10791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10791)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Исходник C: buffer.h:42 (libparserutils: parserutils_buffer_randomise)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fbuffer.h&lang=ru#line-42) · [Адаптер LMX: text.lm2:10791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10791)


<a id="method-capi_04c781057d8334f5"></a>
## `parserutils_charset_codec_create`

Создайте кодек кодировки

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `charset` | `const: @char` | Целевая кодировка |
| `codec` | `@@parserutils_charset_codec` | pointer на место для получения instance кодека |

**Тип результата LMX:** `parserutils_error`.

```c
parserutils_error parserutils_charset_codec_create ( const char * charset , parserutils_charset_codec * * codec )
```

**Результат:** PARSERUTILS_OK при успехе, PARSERUTILS_BADPARM при неверных parameter, PARSERUTILS_NOMEM при нехватке memory, PARSERUTILS_BADENCODING при неподдерживаемой кодировке

**Форма вызова [`parserutils_charset_codec_create`](../text.lm2#L10120):**

```lm2
text\unicode\libparserutils\parserutils_charset_codec_create(input_charset input_codec)
```

**Реализация C:** [codec.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=ru#line-38)

Источник: [codec.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=ru#line-28) · [codec.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Fcodec.h&lang=ru#line-91) · [Адаптер LMX: text.lm2:10110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10110) · [codec.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Fcodec.h&lang=ru#line-92) · [Адаптер LMX: text.lm2:10110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10110)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_c049d180df59dd7c"></a>
## `parserutils_charset_codec_decode`

Декодируйте фрагмент данных в кодировке кодека в UCS-4.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `codec` | `@parserutils_charset_codec` | Кодек, который нужно использовать |
| `source` | `const: @@uint8_t` | pointer на pointer на исходные данные |
| `sourcelen` | `@size_t` | pointer на длину (в byte) исходных данных |
| `dest` | `@@uint8_t` | pointer на pointer на output buffer |
| `destlen` | `@size_t` | pointer на длину (в byte) output buffer |

**Тип результата LMX:** `parserutils_error`.

```c
parserutils_error parserutils_charset_codec_decode ( parserutils_charset_codec * codec , const uint8_t * * source , size_t * sourcelen , uint8_t * * dest , size_t * destlen )
```

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

source, sourcelen, dest и destlen будут соответствующим образом обновлены при выходе

Вызовите это с исходной длиной 0, чтобы очистить все buffer.

**Форма вызова [`parserutils_charset_codec_decode`](../text.lm2#L10413):**

```lm2
text\unicode\libparserutils\parserutils_charset_codec_decode(input_codec input_source input_sourcelen input_dest input_destlen)
```

**Реализация C:** [codec.c:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=ru#line-163)

Источник: [codec.c:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=ru#line-149) · [codec.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Fcodec.h&lang=ru#line-110) · [Адаптер LMX: text.lm2:10397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10397) · [codec.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Fcodec.h&lang=ru#line-111) · [Адаптер LMX: text.lm2:10397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10397)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_debcb3d5f7419d5a"></a>
## `parserutils_charset_codec_destroy`

Уничтожить кодек кодировки

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `codec` | `@parserutils_charset_codec` | Кодек для уничтожения |

**Тип результата LMX:** `parserutils_error`.

```c
parserutils_error parserutils_charset_codec_destroy ( parserutils_charset_codec * codec )
```

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_charset_codec_destroy`](../text.lm2#L10823):**

```lm2
text\unicode\libparserutils\parserutils_charset_codec_destroy(input_codec)
```

**Реализация C:** [codec.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=ru#line-86)

Источник: [codec.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=ru#line-80) · [codec.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Fcodec.h&lang=ru#line-94) · [Адаптер LMX: text.lm2:10816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10816) · [codec.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Fcodec.h&lang=ru#line-95) · [Адаптер LMX: text.lm2:10816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10816)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_7bd8f79ee87a27f5"></a>
## `parserutils_charset_codec_encode`

Закодируйте фрагмент данных UCS-4  в кодировку кодека.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `codec` | `@parserutils_charset_codec` | Кодек, который нужно использовать |
| `source` | `const: @@uint8_t` | pointer на pointer на исходные данные |
| `sourcelen` | `@size_t` | pointer на длину (в byte) исходных данных |
| `dest` | `@@uint8_t` | pointer на pointer на output buffer |
| `destlen` | `@size_t` | pointer на длину (в byte) output buffer |

**Тип результата LMX:** `parserutils_error`.

```c
parserutils_error parserutils_charset_codec_encode ( parserutils_charset_codec * codec , const uint8_t * * source , size_t * sourcelen , uint8_t * * dest , size_t * destlen )
```

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

source, sourcelen, dest и destlen будут соответствующим образом обновлены при выходе

**Форма вызова [`parserutils_charset_codec_encode`](../text.lm2#L10425):**

```lm2
text\unicode\libparserutils\parserutils_charset_codec_encode(input_codec input_source input_sourcelen input_dest input_destlen)
```

**Реализация C:** [codec.c:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=ru#line-136)

Источник: [codec.c:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=ru#line-124) · [codec.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Fcodec.h&lang=ru#line-104) · [Адаптер LMX: text.lm2:10397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10397) · [codec.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Fcodec.h&lang=ru#line-105) · [Адаптер LMX: text.lm2:10397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10397)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_4ddda6200d64308c"></a>
## `parserutils_charset_codec_reset`

Сбросить кодек кодировки

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `codec` | `@parserutils_charset_codec` | Кодек для сброса |

**Тип результата LMX:** `parserutils_error`.

```c
parserutils_error parserutils_charset_codec_reset ( parserutils_charset_codec * codec )
```

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_charset_codec_reset`](../text.lm2#L10830):**

```lm2
text\unicode\libparserutils\parserutils_charset_codec_reset(input_codec)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Очистить состояние кодировки кодека кодировки

</details>

**Реализация C:** [codec.c:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=ru#line-182)

Источник: [codec.c:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=ru#line-176) · [codec.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Fcodec.h&lang=ru#line-116) · [Адаптер LMX: text.lm2:10816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10816) · [codec.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Fcodec.h&lang=ru#line-117) · [Адаптер LMX: text.lm2:10816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10816)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_ef302159dd710cef"></a>
## `parserutils_charset_codec_setopt`

Настройте кодек кодировки

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `codec` | `@parserutils_charset_codec` | Кодек для настройки |
| `type` | `parserutils_charset_codec_opttype` | type опции кодека для настройки |
| `params` | `@parserutils_charset_codec_optparams` | parameter, специфичные для опции |

**Тип результата LMX:** `parserutils_error`.

```c
parserutils_error parserutils_charset_codec_setopt ( parserutils_charset_codec * codec , parserutils_charset_codec_opttype type , parserutils_charset_codec_optparams * params )
```

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_charset_codec_setopt`](../text.lm2#L10441):**

```lm2
text\unicode\libparserutils\parserutils_charset_codec_setopt(input_codec input_type input_params)
```

**Реализация C:** [codec.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=ru#line-107)

Источник: [codec.c:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fcodec.c&lang=ru#line-99) · [codec.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Fcodec.h&lang=ru#line-98) · [Адаптер LMX: text.lm2:10430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10430) · [codec.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Fcodec.h&lang=ru#line-99) · [Адаптер LMX: text.lm2:10430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10430)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_3cad491b1a01facf"></a>
## `parserutils_charset_mibenum_from_name`

Преобразование псевдонима кодировки в значение перечисления MIB.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `alias` | `const: @char` | Псевдоним для поиска |
| `len` | `size_t` | Длина string псевдонима |

**Тип результата LMX:** `uint16_t`.

```c
uint16_t parserutils_charset_mibenum_from_name ( const char * alias , size_t len )
```

**Результат:** Значение перечисления MIB или 0, если не найдено.

**Форма вызова [`parserutils_charset_mibenum_from_name`](../text.lm2#L10134):**

```lm2
text\unicode\libparserutils\parserutils_charset_mibenum_from_name(input_alias input_len)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Получите значение перечисления MIB, присвоенное имени кодировки.

</details>

**Реализация C:** [aliases.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Faliases.c&lang=ru#line-107)

Источник: [aliases.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Faliases.c&lang=ru#line-100) · [mibenum.h:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Fmibenum.h&lang=ru#line-22) · [Адаптер LMX: text.lm2:10125](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10125) · [mibenum.h:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Fmibenum.h&lang=ru#line-23) · [Адаптер LMX: text.lm2:10125](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10125)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_cdf1f7738e4412c0"></a>
## `parserutils_charset_mibenum_is_unicode`

Определите, представляет ли значение перечисления MIB вариант Юникода.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mibenum` | `uint16_t` | Перечисление MIB, которое следует учитывать. |

**Тип результата LMX:** `native_bool`.

```c
bool parserutils_charset_mibenum_is_unicode ( uint16_t mibenum )
```

**Результат:** true, если вариант Unicode, и false в противном случае

**Форма вызова [`parserutils_charset_mibenum_is_unicode`](../text.lm2#L10926):**

```lm2
text\unicode\libparserutils\parserutils_charset_mibenum_is_unicode(input_mibenum)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Определить, является ли parserutils_charset Unicode

</details>

**Реализация C:** [aliases.c:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Faliases.c&lang=ru#line-147)

Источник: [aliases.c:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Faliases.c&lang=ru#line-141) · [mibenum.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Fmibenum.h&lang=ru#line-26) · [Адаптер LMX: text.lm2:10919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10919) · [mibenum.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Fmibenum.h&lang=ru#line-27) · [Адаптер LMX: text.lm2:10919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10919)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_6840abf2d887854c"></a>
## `parserutils_charset_mibenum_to_name`

Преобразование значения перечисления MIB в псевдоним кодировки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mibenum` | `uint16_t` | Значение перечисления MIB |

**Тип результата LMX:** `const: @char`.

```c
const char * parserutils_charset_mibenum_to_name ( uint16_t mibenum )
```

**Результат:** pointer на каноническое имя или NULL, если не найден.

**Форма вызова [`parserutils_charset_mibenum_to_name`](../text.lm2#L10915):**

```lm2
text\unicode\libparserutils\parserutils_charset_mibenum_to_name(input_mibenum)
```

<a id="worked-capi_6840abf2d887854c"></a>
**Пример на LMX · `parserutils_charset_mibenum_to_name`**

Сохраним адрес, возвращённый `parserutils_charset_mibenum_to_name`, и проверим его перед обращением к данным.

```lm2
const: @char: address := text\unicode\libparserutils\parserutils_charset_mibenum_to_name(mibenum)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

<details>
<summary>Подробности из документации библиотеки</summary>

Получите каноническое имя кодировки из перечисления MIB.

</details>

**Реализация C:** [aliases.c:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Faliases.c&lang=ru#line-127)

Источник: [aliases.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Faliases.c&lang=ru#line-121) · [mibenum.h:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Fmibenum.h&lang=ru#line-24) · [Адаптер LMX: text.lm2:10908](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10908) · [mibenum.h:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Fmibenum.h&lang=ru#line-25) · [Адаптер LMX: text.lm2:10908](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10908)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_93f153b163b8b053"></a>
## `parserutils_charset_utf16_char_byte_length`

Вычислить длину (в byte) символа UTF-16 .

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @uint8_t` | pointer на начало символа |
| `len` | `@size_t` | pointer на местоположение для получения длины |

**Тип результата LMX:** `parserutils_error`.

```c
parserutils_error parserutils_charset_utf16_char_byte_length ( const uint8_t * s , size_t * len )
```

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_charset_utf16_char_byte_length`](../text.lm2#L10182):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf16_char_byte_length(input_s input_len)
```

**Реализация C:** [utf16.c:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=ru#line-133)

Источник: [utf16.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=ru#line-126) · [utf16.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Futf16.h&lang=ru#line-31) · [Адаптер LMX: text.lm2:10173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10173)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-16](https://ru.wikipedia.org/wiki/UTF-16) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_26c262fad9d07c2d"></a>
## `parserutils_charset_utf16_from_ucs4`

Преобразование одного символа UCS-4  в последовательность UTF-16 .

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ucs4` | `uint32_t` | Символ для обработки (0 <= c <= 0x7FFFFFFF) (порядок байтов хоста) |
| `s` | `@uint8_t` | pointer на output buffer длиной 4 byte |
| `len` | `@size_t` | pointer на местоположение для получения длины многобайтовой последовательности |

**Тип результата LMX:** `parserutils_error`.

```c
parserutils_error parserutils_charset_utf16_from_ucs4 ( uint32_t ucs4 , uint8_t * s , size_t * len )
```

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_charset_utf16_from_ucs4`](../text.lm2#L10666):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf16_from_ucs4(input_ucs4 input_s input_len)
```

**Реализация C:** [utf16.c:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=ru#line-70)

Источник: [utf16.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=ru#line-62) · [utf16.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Futf16.h&lang=ru#line-26) · [Адаптер LMX: text.lm2:10655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10655)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-16](https://ru.wikipedia.org/wiki/UTF-16) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_4dea5386af0e80ae"></a>
## `parserutils_charset_utf16_length`

Вычислить длину (в символах) ограниченной string UTF-16

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @uint8_t` | string |
| `max` | `size_t` | Максимальная длина |
| `len` | `@size_t` | pointer на местоположение для получения длины string |

**Тип результата LMX:** `parserutils_error`.

```c
parserutils_error parserutils_charset_utf16_length ( const uint8_t * s , size_t max , size_t * len )
```

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_charset_utf16_length`](../text.lm2#L10206):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf16_length(input_s input_max input_len)
```

**Реализация C:** [utf16.c:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=ru#line-102)

Источник: [utf16.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=ru#line-94) · [utf16.h:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Futf16.h&lang=ru#line-29) · [Адаптер LMX: text.lm2:10195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10195)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-16](https://ru.wikipedia.org/wiki/UTF-16) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_160b021ed14ce03c"></a>
## `parserutils_charset_utf16_next`

Найти следующую легальную string UTF-16 char in.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @uint8_t` | string (предполагается допустимой) |
| `len` | `uint32_t` | Максимальное offset в string |
| `off` | `uint32_t` | offset в string, с которой она начинается |
| `nextoff` | `@uint32_t` | pointer на место для получения offset первого byte следующего допустимого символа |

**Тип результата LMX:** `parserutils_error`.

```c
parserutils_error parserutils_charset_utf16_next ( const uint8_t * s , uint32_t len , uint32_t off , uint32_t * nextoff )
```

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_charset_utf16_next`](../text.lm2#L10285):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf16_next(input_s input_len input_off input_nextoff)
```

**Реализация C:** [utf16.c:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=ru#line-186)

Источник: [utf16.c:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=ru#line-176) · [utf16.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Futf16.h&lang=ru#line-36) · [Адаптер LMX: text.lm2:10273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10273)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-16](https://ru.wikipedia.org/wiki/UTF-16) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_0452c044155478b6"></a>
## `parserutils_charset_utf16_next_paranoid`

Найти следующую легальную string UTF-16 char in.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @uint8_t` | string (предположительно имеет сомнительную достоверность) |
| `len` | `uint32_t` | Максимальное offset в string |
| `off` | `uint32_t` | offset в string, с которой она начинается |
| `nextoff` | `@uint32_t` | pointer на место для получения offset первого byte следующего допустимого символа |

**Тип результата LMX:** `parserutils_error`.

```c
parserutils_error parserutils_charset_utf16_next_paranoid ( const uint8_t * s , uint32_t len , uint32_t off , uint32_t * nextoff )
```

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_charset_utf16_next_paranoid`](../text.lm2#L10295):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf16_next_paranoid(input_s input_len input_off input_nextoff)
```

**Реализация C:** [utf16.c:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=ru#line-214)

Источник: [utf16.c:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=ru#line-204) · [utf16.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Futf16.h&lang=ru#line-39) · [Адаптер LMX: text.lm2:10273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10273)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-16](https://ru.wikipedia.org/wiki/UTF-16) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_d47d8579e47d8dd3"></a>
## `parserutils_charset_utf16_prev`

Найти предыдущую легальную string UTF-16 char in.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @uint8_t` | string |
| `off` | `uint32_t` | offset в string, с которой она начинается |
| `prevoff` | `@uint32_t` | pointer на место для получения offset первого byte предыдущего допустимого символа. |

**Тип результата LMX:** `parserutils_error`.

```c
parserutils_error parserutils_charset_utf16_prev ( const uint8_t * s , uint32_t off , uint32_t * prevoff )
```

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_charset_utf16_prev`](../text.lm2#L10259):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf16_prev(input_s input_off input_prevoff)
```

**Реализация C:** [utf16.c:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=ru#line-158)

Источник: [utf16.c:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=ru#line-149) · [utf16.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Futf16.h&lang=ru#line-34) · [Адаптер LMX: text.lm2:10248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10248)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-16](https://ru.wikipedia.org/wiki/UTF-16) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_f463b7e3aae915c8"></a>
## `parserutils_charset_utf16_to_ucs4`

Преобразование последовательности UTF-16  в один символ UCS-4 .

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @uint8_t` | Последовательность обработки |
| `len` | `size_t` | Длина последовательности в byte |
| `ucs4` | `@uint32_t` | pointer на местоположение для получения символа UCS-4  (порядок байтов хоста) |
| `clen` | `@size_t` | pointer на место для получения байтовой длины последовательности UTF-16 |

**Тип результата LMX:** `parserutils_error`.

```c
parserutils_error parserutils_charset_utf16_to_ucs4 ( const uint8_t * s , size_t len , uint32_t * ucs4 , size_t * clen )
```

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_charset_utf16_to_ucs4`](../text.lm2#L10233):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf16_to_ucs4(input_s input_len input_ucs4 input_clen)
```

**Реализация C:** [utf16.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=ru#line-27)

Источник: [utf16.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf16.c&lang=ru#line-18) · [utf16.h:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Futf16.h&lang=ru#line-24) · [Адаптер LMX: text.lm2:10220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10220)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-16](https://ru.wikipedia.org/wiki/UTF-16) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_1463e704c4b4154e"></a>
## `parserutils_charset_utf8_char_byte_length`

Вычислить длину (в byte) символа UTF-8 .

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @uint8_t` | pointer на начало символа |
| `len` | `@size_t` | pointer на местоположение для получения длины |

**Тип результата LMX:** `parserutils_error`.

```c
parserutils_error parserutils_charset_utf8_char_byte_length ( const uint8_t * s , size_t * len )
```

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_charset_utf8_char_byte_length`](../text.lm2#L10190):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf8_char_byte_length(input_s input_len)
```

**Реализация C:** [utf8.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=ru#line-107)

Источник: [utf8.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=ru#line-100) · [utf8.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Futf8.h&lang=ru#line-31) · [Адаптер LMX: text.lm2:10173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10173)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_adc30cec288227d4"></a>
## `parserutils_charset_utf8_from_ucs4`

Преобразование одного символа UCS-4  в многобайтовую последовательность UTF-8 .

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ucs4` | `uint32_t` | Символ для обработки (0 <= c <= 0x7FFFFFFF) (порядок байтов хоста) |
| `s` | `@@uint8_t` | pointer на pointer на output buffer, обновляемый при выходе |
| `len` | `@size_t` | pointer на длину output buffer в byte, обновляемый при выходе |

**Тип результата LMX:** `parserutils_error`.

```c
parserutils_error parserutils_charset_utf8_from_ucs4 ( uint32_t ucs4 , uint8_t * * s , size_t * len )
```

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_charset_utf8_from_ucs4`](../text.lm2#L10650):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf8_from_ucs4(input_ucs4 input_s input_len)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Кодирование значений UCS вне плоскости UTF-16  было удалено из RFC3629. Однако эта function соответствует RFC2279.

</details>

**Реализация C:** [utf8.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=ru#line-72)

Источник: [utf8.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=ru#line-61) · [utf8.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Futf8.h&lang=ru#line-26) · [Адаптер LMX: text.lm2:10639](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10639)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_2dff577fc7fcdab5"></a>
## `parserutils_charset_utf8_length`

Вычислить длину (в символах) ограниченной string UTF-8

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @uint8_t` | string |
| `max` | `size_t` | Максимальная длина |
| `len` | `@size_t` | pointer на местоположение для получения длины string |

**Тип результата LMX:** `parserutils_error`.

```c
parserutils_error parserutils_charset_utf8_length ( const uint8_t * s , size_t max , size_t * len )
```

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_charset_utf8_length`](../text.lm2#L10215):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf8_length(input_s input_max input_len)
```

**Реализация C:** [utf8.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=ru#line-90)

Источник: [utf8.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=ru#line-82) · [utf8.h:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Futf8.h&lang=ru#line-29) · [Адаптер LMX: text.lm2:10195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10195)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_2ae203aaf4047d5e"></a>
## `parserutils_charset_utf8_next`

Найти следующую легальную string UTF-8 char in.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @uint8_t` | string (предполагается допустимой) |
| `len` | `uint32_t` | Максимальное offset в string |
| `off` | `uint32_t` | offset в string, с которой она начинается |
| `nextoff` | `@uint32_t` | pointer на место для получения offset первого byte следующего допустимого символа |

**Тип результата LMX:** `parserutils_error`.

```c
parserutils_error parserutils_charset_utf8_next ( const uint8_t * s , uint32_t len , uint32_t off , uint32_t * nextoff )
```

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_charset_utf8_next`](../text.lm2#L10305):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf8_next(input_s input_len input_off input_nextoff)
```

**Реализация C:** [utf8.c:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=ru#line-146)

Источник: [utf8.c:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=ru#line-136) · [utf8.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Futf8.h&lang=ru#line-36) · [Адаптер LMX: text.lm2:10273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10273)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_8dd06372deeb00e9"></a>
## `parserutils_charset_utf8_next_paranoid`

Найти следующую легальную string UTF-8 char in.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @uint8_t` | string (предположительно имеет сомнительную достоверность) |
| `len` | `uint32_t` | Максимальное offset в string |
| `off` | `uint32_t` | offset в string, с которой она начинается |
| `nextoff` | `@uint32_t` | pointer на место для получения offset первого byte следующего допустимого символа |

**Тип результата LMX:** `parserutils_error`.

```c
parserutils_error parserutils_charset_utf8_next_paranoid ( const uint8_t * s , uint32_t len , uint32_t off , uint32_t * nextoff )
```

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_charset_utf8_next_paranoid`](../text.lm2#L10315):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf8_next_paranoid(input_s input_len input_off input_nextoff)
```

**Реализация C:** [utf8.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=ru#line-166)

Источник: [utf8.c:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=ru#line-156) · [utf8.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Futf8.h&lang=ru#line-39) · [Адаптер LMX: text.lm2:10273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10273)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_a13930b2a05273c6"></a>
## `parserutils_charset_utf8_prev`

Найти предыдущую легальную string UTF-8 char in.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @uint8_t` | string |
| `off` | `uint32_t` | offset в string, с которой она начинается |
| `prevoff` | `@uint32_t` | pointer на место для получения offset первого byte предыдущего допустимого символа. |

**Тип результата LMX:** `parserutils_error`.

```c
parserutils_error parserutils_charset_utf8_prev ( const uint8_t * s , uint32_t off , uint32_t * prevoff )
```

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_charset_utf8_prev`](../text.lm2#L10268):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf8_prev(input_s input_off input_prevoff)
```

**Реализация C:** [utf8.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=ru#line-126)

Источник: [utf8.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=ru#line-117) · [utf8.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Futf8.h&lang=ru#line-34) · [Адаптер LMX: text.lm2:10248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10248)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_cd9cb5717e85bcd9"></a>
## `parserutils_charset_utf8_to_ucs4`

Преобразование многобайтовой последовательности UTF-8  в один символ UCS-4 .

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @uint8_t` | Последовательность обработки |
| `len` | `size_t` | Длина последовательности |
| `ucs4` | `@uint32_t` | pointer на местоположение для получения символа UCS-4  (порядок байтов хоста) |
| `clen` | `@size_t` | pointer на место для получения байтовой длины последовательности UTF-8 |

**Тип результата LMX:** `parserutils_error`.

```c
parserutils_error parserutils_charset_utf8_to_ucs4 ( const uint8_t * s , size_t len , uint32_t * ucs4 , size_t * clen )
```

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_charset_utf8_to_ucs4`](../text.lm2#L10243):**

```lm2
text\unicode\libparserutils\parserutils_charset_utf8_to_ucs4(input_s input_len input_ucs4 input_clen)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Кодирование значений UCS вне плоскости UTF-16  было удалено из RFC3629. Однако эта function соответствует RFC2279.

</details>

**Реализация C:** [utf8.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=ru#line-51)

Источник: [utf8.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Fcharset%2Fencodings%2Futf8.c&lang=ru#line-39) · [utf8.h:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Fcharset%2Futf8.h&lang=ru#line-24) · [Адаптер LMX: text.lm2:10220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10220)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: UTF-8](https://ru.wikipedia.org/wiki/UTF-8) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)

<a id="scenario-more_data_parserutils_utf8"></a>
**Преобразовать кодовую точку UTF-8**

Декодируем двухбайтовую букву λ в номер кодовой точки Unicode U+03BB и запишем её обратно в UTF-8. Длина в байтах здесь отличается от числа букв.

```lm3
include: "../bindings/text.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/netsurf_extra_libparserutils.lm2"

ParserutilsUtf8:
    return: int
    run:
        [2]uint8_t: input := [0xce, 0xbb]
        [4]uint8_t: output
        uint32_t: codepoint := 0
        size_t: length := 0
        Standard\assert(text\unicode\parserutils_charset_utf8_to_ucs4(@input[0], 2, @codepoint, @length) = ParserutilsNative\PARSERUTILS_OK())
        Standard\assert(codepoint = 0x03bb && length = 2)
        @uint8_t: cursor := @output[0]
        length := 4
        Standard\assert(text\unicode\parserutils_charset_utf8_from_ucs4(codepoint, @cursor, @length) = ParserutilsNative\PARSERUTILS_OK())
        Standard\assert(cursor = @output[2])
        Standard\assert(length = 2 && Standard\memcmp(@input[0], @output[0], 2) = 0)
        Standard\assert(text\unicode\parserutils_charset_utf8_to_ucs4(@input[0], 1, @codepoint, @length) = ParserutilsNative\PARSERUTILS_NEEDDATA())
        Standard\puts("UTF-8 lambda: U+03BB, 2 bytes; truncation detected")
        return: 0
```

Оба направления используют два байта. Усечённая однобайтовая последовательность возвращает NEEDDATA: парсеру нужен оставшийся байт.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_parserutils_utf8.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_parserutils_utf8.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_99e3cf4a3252993f"></a>
## `parserutils_error_from_string`

Преобразование string в значение ошибки parserutils

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const: @char` | string, содержащая имя ошибки |
| `len` | `size_t` | Длина string (byte) |

**Тип результата LMX:** `parserutils_error`.

```c
parserutils_error parserutils_error_from_string ( const char * str , size_t len )
```

**Результат:** error code или PARSERUTILS_OK, если неизвестен.

**Форма вызова [`parserutils_error_from_string`](../text.lm2#L10147):**

```lm2
text\unicode\libparserutils\parserutils_error_from_string(input_str input_len)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Преобразование строкового представления имени ошибки в error code parserutils.

</details>

**Реализация C:** [errors.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Ferrors.c&lang=ru#line-59)

Источник: [errors.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Ferrors.c&lang=ru#line-52) · [errors.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Ferrors.h&lang=ru#line-32) · [Адаптер LMX: text.lm2:10138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10138) · [errors.h:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Ferrors.h&lang=ru#line-33) · [Адаптер LMX: text.lm2:10138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10138)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_63e55d793af8587b"></a>
## `parserutils_error_to_string`

Преобразование значения ошибки parserutils в string

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `error` | `parserutils_error` | error code для преобразования |

**Тип результата LMX:** `const: @char`.

```c
const char * parserutils_error_to_string ( parserutils_error error )
```

**Результат:** pointer на строковое представление ошибки или NULL, если неизвестно.

**Форма вызова [`parserutils_error_to_string`](../text.lm2#L10750):**

```lm2
text\unicode\libparserutils\parserutils_error_to_string(input_error)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Преобразование error code parserutils в string

</details>

**Реализация C:** [errors.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Ferrors.c&lang=ru#line-18)

Источник: [errors.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Ferrors.c&lang=ru#line-12) · [errors.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Ferrors.h&lang=ru#line-30) · [Адаптер LMX: text.lm2:10743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10743) · [errors.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Ferrors.h&lang=ru#line-31) · [Адаптер LMX: text.lm2:10743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10743)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_2c34957c0bb6eecd"></a>
## `parserutils_inputstream_advance`

Переместить текущую позицию stream

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@parserutils_inputstream` | stream, позицию которого продвигать |
| `bytes` | `size_t` | Количество byte для продвижения |

```c
static inline void parserutils_inputstream_advance ( parserutils_inputstream * stream , size_t bytes )
```

**Нативный результат:** `void`.

**Форма вызова [`parserutils_inputstream_advance`](../text.lm2#L10510):**

```lm2
text\unicode\libparserutils\parserutils_inputstream_advance(input_stream input_bytes)
```

**Реализация в заголовке:** [inputstream.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=ru#line-151) · [Адаптер LMX: text.lm2:10503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10503)

Источник: [inputstream.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=ru#line-145) · [Адаптер LMX: text.lm2:10503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10503) · [inputstream.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=ru#line-151) · [Адаптер LMX: text.lm2:10503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10503)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Исходник C: inputstream.h:151 (libparserutils: parserutils_inputstream_advance)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=ru#line-151) · [Адаптер LMX: text.lm2:10503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10503)


<a id="method-capi_7942889af8a252d3"></a>
## `parserutils_inputstream_append`

Добавить данные во input stream

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@parserutils_inputstream` | input stream для добавления данных |
| `data` | `const: @uint8_t` | Данные для добавления (в кодировке документа) или NULL для flag EOF. |
| `len` | `size_t` | Длина данных в byte |

**Тип результата LMX:** `parserutils_error`.

```c
parserutils_error parserutils_inputstream_append ( parserutils_inputstream * stream , const uint8_t * data , size_t len )
```

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_inputstream_append`](../text.lm2#L10475):**

```lm2
text\unicode\libparserutils\parserutils_inputstream_append(input_stream input_data input_len)
```

**Реализация C:** [inputstream.c:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=ru#line-169)

Источник: [inputstream.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=ru#line-161) · [inputstream.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=ru#line-56) · [Адаптер LMX: text.lm2:10464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10464) · [inputstream.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=ru#line-57) · [Адаптер LMX: text.lm2:10464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10464)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Исходник C: inputstream.h:57 (libparserutils: parserutils_inputstream_append)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=ru#line-57) · [Адаптер LMX: text.lm2:10464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10464)


<a id="method-capi_b0ea4f7728cf491e"></a>
## `parserutils_inputstream_change_charset`

Изменить кодировку документа

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@parserutils_inputstream` | input stream для изменения |
| `enc` | `const: @char` | Имя кодировки |
| `source` | `uint32_t` | Идентификатор источника кодировки |

**Тип результата LMX:** `parserutils_error`.

```c
parserutils_error parserutils_inputstream_change_charset ( parserutils_inputstream * stream , const char * enc , uint32_t source )
```

**Результат:** PARSERUTILS_OK в случае успеха, PARSERUTILS_BADPARM в случае неверных parameter, PARSERUTILS_INVALID, если вызывается после чтения данных из stream, PARSERUTILS_BADENCODING, если кодировка не поддерживается, PARSERUTILS_NOMEM в случае исчерпания memory.

**Форма вызова [`parserutils_inputstream_change_charset`](../text.lm2#L10459):**

```lm2
text\unicode\libparserutils\parserutils_inputstream_change_charset(input_stream input_enc input_source)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Измените исходную кодировку input stream

</details>

**Реализация C:** [inputstream.c:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=ru#line-321)

Источник: [inputstream.c:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=ru#line-309) · [inputstream.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=ru#line-174) · [Адаптер LMX: text.lm2:10446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10446) · [inputstream.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=ru#line-175) · [Адаптер LMX: text.lm2:10446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10446)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Исходник C: inputstream.h:175 (libparserutils: parserutils_inputstream_change_charset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=ru#line-175) · [Адаптер LMX: text.lm2:10446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10446)


<a id="method-capi_4df13508fa7c1813"></a>
## `parserutils_inputstream_create`

Создать input stream

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enc` | `const: @char` | Кодировка документа или NULL для автоматического определения |
| `encsrc` | `uint32_t` | Значение источника кодирования, если указано, или 0. |
| `csdetect` | `parserutils_charset_detect_func` | function определения кодировки или NULL |
| `stream` | `@@parserutils_inputstream` | pointer на место для получения instance stream |

**Тип результата LMX:** `parserutils_error`.

```c
parserutils_error parserutils_inputstream_create ( const char * enc , uint32_t encsrc , parserutils_charset_detect_func csdetect , parserutils_inputstream * * stream )
```

**Результат:** PARSERUTILS_OK при успехе, PARSERUTILS_BADPARM при неверных parameter, PARSERUTILS_NOMEM при нехватке memory, PARSERUTILS_BADENCODING при неподдерживаемой кодировке

Значение 0 определяется как источник кодирования с самым низким приоритетом (т. е. резервная кодировка по умолчанию). Помимо этого, никакая дальнейшая интерпретация источника кодирования не производится.

**Форма вызова [`parserutils_inputstream_create`](../text.lm2#L10168):**

```lm2
text\unicode\libparserutils\parserutils_inputstream_create(input_enc input_encsrc input_csdetect input_stream)
```

**Реализация C:** [inputstream.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=ru#line-59)

Источник: [inputstream.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=ru#line-43) · [inputstream.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=ru#line-48) · [Адаптер LMX: text.lm2:10152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10152) · [inputstream.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=ru#line-49) · [Адаптер LMX: text.lm2:10152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10152)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Исходник C: inputstream.h:49 (libparserutils: parserutils_inputstream_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=ru#line-49) · [Адаптер LMX: text.lm2:10152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10152)


<a id="method-capi_9cf443765e870cef"></a>
## `parserutils_inputstream_destroy`

Уничтожить input stream

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@parserutils_inputstream` | input stream для уничтожения |

**Тип результата LMX:** `parserutils_error`.

```c
parserutils_error parserutils_inputstream_destroy ( parserutils_inputstream * stream )
```

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_inputstream_destroy`](../text.lm2#L10842):**

```lm2
text\unicode\libparserutils\parserutils_inputstream_destroy(input_stream)
```

**Реализация C:** [inputstream.c:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=ru#line-144)

Источник: [inputstream.c:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=ru#line-138) · [inputstream.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=ru#line-52) · [Адаптер LMX: text.lm2:10835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10835) · [inputstream.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=ru#line-53) · [Адаптер LMX: text.lm2:10835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10835)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Исходник C: inputstream.h:53 (libparserutils: parserutils_inputstream_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=ru#line-53) · [Адаптер LMX: text.lm2:10835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10835)


<a id="method-capi_935aadb691a208c5"></a>
## `parserutils_inputstream_insert`

Вставить данные в stream в текущем местоположении

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@parserutils_inputstream` | input stream для вставки в |
| `data` | `const: @uint8_t` | Данные для вставки (UTF-8 encoded) |
| `len` | `size_t` | Длина данных в byte |

**Тип результата LMX:** `parserutils_error`.

```c
parserutils_error parserutils_inputstream_insert ( parserutils_inputstream * stream , const uint8_t * data , size_t len )
```

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_inputstream_insert`](../text.lm2#L10484):**

```lm2
text\unicode\libparserutils\parserutils_inputstream_insert(input_stream input_data input_len)
```

**Реализация C:** [inputstream.c:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=ru#line-195)

Источник: [inputstream.c:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=ru#line-187) · [inputstream.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=ru#line-60) · [Адаптер LMX: text.lm2:10464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10464) · [inputstream.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=ru#line-61) · [Адаптер LMX: text.lm2:10464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10464)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Исходник C: inputstream.h:61 (libparserutils: parserutils_inputstream_insert)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=ru#line-61) · [Адаптер LMX: text.lm2:10464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10464)


<a id="method-capi_4a25dca357aa3913"></a>
## `parserutils_inputstream_peek`

Посмотрите на символ в stream, который начинается со offset byte от курсора.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@parserutils_inputstream` | Стрим для просмотра |
| `offset` | `size_t` | Байтовое offset начала символа |
| `ptr` | `const: @@uint8_t` | pointer на местоположение для получения pointer на символьные данные |
| `length` | `@size_t` | pointer на место для получения длины символа (в byte) |

**Тип результата LMX:** `parserutils_error`.

```c
static inline parserutils_error parserutils_inputstream_peek ( parserutils_inputstream * stream , size_t offset , const uint8_t * * ptr , size_t * length )
```

**Результат:** PARSERUTILS_OK — при успехе,
_NEEDDATA — при достижении конца доступных входных данных,
_EOF — при достижении конца всех входных данных,
_BADENCODING — если входные данные невозможно декодировать,
_NOMEM — при нехватке memory,
_BADPARM — при неверных parameter.

После того как курсор stream пройдёт символ, на который указывает результат этого вызова (то есть parserutils_inputstream_advance передвинет курсор за этот символ), действительность данных по возвращённому pointer больше не гарантируется. Поэтому разыменовывать pointer после того, как курсор прошёл соответствующие данные, — ошибка.

**Форма вызова [`parserutils_inputstream_peek`](../text.lm2#L10533):**

```lm2
text\unicode\libparserutils\parserutils_inputstream_peek(input_stream input_offset input_ptr input_length)
```

**Реализация в заголовке:** [inputstream.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=ru#line-91) · [Адаптер LMX: text.lm2:10515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10515)

Источник: [inputstream.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=ru#line-70) · [Адаптер LMX: text.lm2:10515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10515) · [inputstream.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=ru#line-91) · [Адаптер LMX: text.lm2:10515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10515)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Исходник C: inputstream.h:91 (libparserutils: parserutils_inputstream_peek)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=ru#line-91) · [Адаптер LMX: text.lm2:10515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10515)


<a id="method-capi_b79a2aa160f8aa4c"></a>
## `parserutils_inputstream_peek_slow`

Медленная форма css_inputstream_peek.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@parserutils_inputstream` | Стрим для просмотра |
| `offset` | `size_t` | Байтовое offset начала символа |
| `ptr` | `const: @@uint8_t` | pointer на местоположение для получения pointer на символьные данные |
| `length` | `@size_t` | pointer на место для получения длины символа (в byte) |

**Тип результата LMX:** `parserutils_error`.

```c
parserutils_error parserutils_inputstream_peek_slow ( parserutils_inputstream * stream , size_t offset , const uint8_t * * ptr , size_t * length )
```

**Результат:** PARSERUTILS_OK — при успехе,
_NEEDDATA — при достижении конца доступных входных данных,
_EOF — при достижении конца всех входных данных,
_BADENCODING — если входные данные невозможно декодировать,
_NOMEM — при нехватке memory,
_BADPARM — при неверных parameter.

После того как курсор stream пройдёт символ, на который указывает результат этого вызова (то есть parserutils_inputstream_advance передвинет курсор за этот символ), действительность данных по возвращённому pointer больше не гарантируется. Поэтому разыменовывать pointer после того, как курсор прошёл соответствующие данные, — ошибка.

**Форма вызова [`parserutils_inputstream_peek_slow`](../text.lm2#L10548):**

```lm2
text\unicode\libparserutils\parserutils_inputstream_peek_slow(input_stream input_offset input_ptr input_length)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Посмотрите на символ в stream, который начинается со offset byte от курсора (медленная версия).

</details>

**Реализация C:** [inputstream.c:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=ru#line-232)

Источник: [inputstream.c:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=ru#line-211) · [inputstream.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=ru#line-65) · [Адаптер LMX: text.lm2:10515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10515) · [inputstream.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=ru#line-66) · [Адаптер LMX: text.lm2:10515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10515)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Исходник C: inputstream.h:66 (libparserutils: parserutils_inputstream_peek_slow)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=ru#line-66) · [Адаптер LMX: text.lm2:10515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10515)


<a id="method-capi_b4999d551a756095"></a>
## `parserutils_inputstream_read_charset`

Прочитать кодировку документа

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stream` | `@parserutils_inputstream` | input stream для запроса |
| `source` | `@uint32_t` | pointer на местоположение для получения идентификатора источника кодировки |

**Тип результата LMX:** `const: @char`.

```c
const char * parserutils_inputstream_read_charset ( parserutils_inputstream * stream , uint32_t * source )
```

**Результат:** pointer на имя кодировки (постоянный; не освобождать)

**Форма вызова [`parserutils_inputstream_read_charset`](../text.lm2#L10498):**

```lm2
text\unicode\libparserutils\parserutils_inputstream_read_charset(input_stream input_source)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Прочитайте исходную кодировку input stream.

</details>

**Реализация C:** [inputstream.c:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=ru#line-292)

Источник: [inputstream.c:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Finput%2Finputstream.c&lang=ru#line-285) · [inputstream.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=ru#line-171) · [Адаптер LMX: text.lm2:10489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10489) · [inputstream.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=ru#line-172) · [Адаптер LMX: text.lm2:10489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10489)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Исходник C: inputstream.h:172 (libparserutils: parserutils_inputstream_read_charset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Finput%2Finputstream.h&lang=ru#line-172) · [Адаптер LMX: text.lm2:10489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10489)


<a id="method-capi_9ff3080f9aa1aa5d"></a>
## `parserutils_stack_create`

Создать stack

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `item_size` | `size_t` | Длина в byte элемента в stack |
| `chunk_size` | `size_t` | Количество слотов stack в чанке |
| `stack` | `@@parserutils_stack` | pointer на место для получения instance stack |

**Тип результата LMX:** `parserutils_error`.

```c
parserutils_error parserutils_stack_create ( size_t item_size , size_t chunk_size , parserutils_stack * * stack )
```

**Результат:** PARSERUTILS_OK при успехе, PARSERUTILS_BADPARM при неправильных parameter PARSERUTILS_NOMEM при нехватке memory

**Форма вызова [`parserutils_stack_create`](../text.lm2#L10619):**

```lm2
text\unicode\libparserutils\parserutils_stack_create(input_item_size input_chunk_size input_stack)
```

**Реализация C:** [stack.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fstack.c&lang=ru#line-35)

Источник: [stack.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fstack.c&lang=ru#line-25) · [stack.h:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fstack.h&lang=ru#line-24) · [Адаптер LMX: text.lm2:10609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10609)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_ef8677069caf987b"></a>
## `parserutils_stack_destroy`

Уничтожить instance stack

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stack` | `@parserutils_stack` | stack, который нужно уничтожить |

**Тип результата LMX:** `parserutils_error`.

```c
parserutils_error parserutils_stack_destroy ( parserutils_stack * stack )
```

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_stack_destroy`](../text.lm2#L10854):**

```lm2
text\unicode\libparserutils\parserutils_stack_destroy(input_stack)
```

**Реализация C:** [stack.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fstack.c&lang=ru#line-69)

Источник: [stack.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fstack.c&lang=ru#line-63) · [stack.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fstack.h&lang=ru#line-26) · [Адаптер LMX: text.lm2:10847](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10847)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_911edf4d67cb15ec"></a>
## `parserutils_stack_get_current`

Получить pointer на текущий элемент в stack

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stack` | `@parserutils_stack` | stack для проверки |

**Тип результата LMX:** `@`.

```c
void * parserutils_stack_get_current ( parserutils_stack * stack )
```

**Результат:** pointer на элемент в stack или NULL, если его нет.

**Форма вызова [`parserutils_stack_get_current`](../text.lm2#L10865):**

```lm2
text\unicode\libparserutils\parserutils_stack_get_current(input_stack)
```

**Реализация C:** [stack.c:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fstack.c&lang=ru#line-151)

Источник: [stack.c:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fstack.c&lang=ru#line-145) · [stack.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fstack.h&lang=ru#line-32) · [Адаптер LMX: text.lm2:10858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10858)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_62acb99751c38669"></a>
## `parserutils_stack_pop`

Вытащить элемент из stack

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stack` | `@parserutils_stack` | stack, из которого нужно извлечь |
| `item` | `@` | pointer на место для получения выскочившего предмета или NULL |

**Тип результата LMX:** `parserutils_error`.

```c
parserutils_error parserutils_stack_pop ( parserutils_stack * stack , void * item )
```

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_stack_pop`](../text.lm2#L10576):**

```lm2
text\unicode\libparserutils\parserutils_stack_pop(input_stack input_item)
```

**Реализация C:** [stack.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fstack.c&lang=ru#line-126)

Источник: [stack.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fstack.c&lang=ru#line-119) · [stack.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fstack.h&lang=ru#line-30) · [Адаптер LMX: text.lm2:10567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10567)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_8ab6e302a470f631"></a>
## `parserutils_stack_push`

Поместите элемент в stack

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stack` | `@parserutils_stack` | stack, в который нужно вставить |
| `item` | `const: @` | Элемент, который нужно нажать |

**Тип результата LMX:** `parserutils_error`.

```c
parserutils_error parserutils_stack_push ( parserutils_stack * stack , const void * item )
```

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_stack_push`](../text.lm2#L10562):**

```lm2
text\unicode\libparserutils\parserutils_stack_push(input_stack input_item)
```

**Реализация C:** [stack.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fstack.c&lang=ru#line-87)

Источник: [stack.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fstack.c&lang=ru#line-80) · [stack.h:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fstack.h&lang=ru#line-28) · [Адаптер LMX: text.lm2:10553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10553)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Репозиторий: libparserutils](https://github.com/netsurf-browser/libparserutils)


<a id="method-capi_711ead8bf76592cd"></a>
## `parserutils_vector_append`

Добавить элемент в вектор

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vector` | `@parserutils_vector` | Вектор, к которому нужно добавить |
| `item` | `@` | Элемент для добавления |

**Тип результата LMX:** `parserutils_error`.

```c
parserutils_error parserutils_vector_append ( parserutils_vector * vector , void * item )
```

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_vector_append`](../text.lm2#L10590):**

```lm2
text\unicode\libparserutils\parserutils_vector_append(input_vector input_item)
```

**Реализация C:** [vector.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=ru#line-87)

Источник: [vector.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=ru#line-80) · [vector.h:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fvector.h&lang=ru#line-28) · [Адаптер LMX: text.lm2:10581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10581)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Исходник C: vector.h:28 (libparserutils: parserutils_vector_append)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fvector.h&lang=ru#line-28) · [Адаптер LMX: text.lm2:10581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10581)


<a id="method-capi_184c390952db5836"></a>
## `parserutils_vector_clear`

Очистить вектор

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vector` | `@parserutils_vector` | Вектор для очистки |

**Тип результата LMX:** `parserutils_error`.

```c
parserutils_error parserutils_vector_clear ( parserutils_vector * vector )
```

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_vector_clear`](../text.lm2#L10877):**

```lm2
text\unicode\libparserutils\parserutils_vector_clear(input_vector)
```

**Реализация C:** [vector.c:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=ru#line-136)

Источник: [vector.c:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=ru#line-130) · [vector.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fvector.h&lang=ru#line-30) · [Адаптер LMX: text.lm2:10870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10870)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Исходник C: vector.h:30 (libparserutils: parserutils_vector_clear)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fvector.h&lang=ru#line-30) · [Адаптер LMX: text.lm2:10870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10870)


<a id="method-capi_08a182e582fef122"></a>
## `parserutils_vector_create`

Создать вектор

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `item_size` | `size_t` | Длина в byte элемента вектора |
| `chunk_size` | `size_t` | Количество векторных слотов в фрагменте |
| `vector` | `@@parserutils_vector` | pointer на местоположение для получения instance вектора |

**Тип результата LMX:** `parserutils_error`.

```c
parserutils_error parserutils_vector_create ( size_t item_size , size_t chunk_size , parserutils_vector * * vector )
```

**Результат:** PARSERUTILS_OK при успехе, PARSERUTILS_BADPARM при неверных parameter, PARSERUTILS_NOMEM при нехватке memory

**Форма вызова [`parserutils_vector_create`](../text.lm2#L10634):**

```lm2
text\unicode\libparserutils\parserutils_vector_create(input_item_size input_chunk_size input_vector)
```

**Реализация C:** [vector.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=ru#line-35)

Источник: [vector.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=ru#line-25) · [vector.h:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fvector.h&lang=ru#line-24) · [Адаптер LMX: text.lm2:10624](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10624)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Исходник C: vector.h:24 (libparserutils: parserutils_vector_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fvector.h&lang=ru#line-24) · [Адаптер LMX: text.lm2:10624](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10624)


<a id="method-capi_74e0c63baae83f74"></a>
## `parserutils_vector_destroy`

Уничтожить instance вектора

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vector` | `@parserutils_vector` | Вектор разрушения |

**Тип результата LMX:** `parserutils_error`.

```c
parserutils_error parserutils_vector_destroy ( parserutils_vector * vector )
```

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_vector_destroy`](../text.lm2#L10884):**

```lm2
text\unicode\libparserutils\parserutils_vector_destroy(input_vector)
```

**Реализация C:** [vector.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=ru#line-69)

Источник: [vector.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=ru#line-63) · [vector.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fvector.h&lang=ru#line-26) · [Адаптер LMX: text.lm2:10870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10870)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Исходник C: vector.h:26 (libparserutils: parserutils_vector_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fvector.h&lang=ru#line-26) · [Адаптер LMX: text.lm2:10870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10870)


<a id="method-capi_8c0aae38811a975b"></a>
## `parserutils_vector_get_length`

Получите длину (в элементах) вектора.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vector` | `@parserutils_vector` | Вектор для допроса. |
| `length` | `@size_t` | pointer на местоположение для получения информации о длине. |

**Тип результата LMX:** `parserutils_error`.

```c
parserutils_error parserutils_vector_get_length ( parserutils_vector * vector , size_t * length )
```

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_vector_get_length`](../text.lm2#L10604):**

```lm2
text\unicode\libparserutils\parserutils_vector_get_length(input_vector input_length)
```

<a id="worked-capi_8c0aae38811a975b"></a>
**Пример на LMX · `parserutils_vector_get_length`**

Соберём входные данные для `parserutils_vector_get_length` в одном описании метода.

```lm2
ReadParserutilsVectorGetLength:
    @text\unicode\libparserutils\parserutils_vector: vector
    @size_t: length
    return: text\unicode\libparserutils\parserutils_error
    run:
        return: text\unicode\libparserutils\parserutils_vector_get_length(vector length)
```

При вызове `run` получим значение типа `parserutils_error`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [vector.c:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=ru#line-175)

Источник: [vector.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=ru#line-168) · [vector.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fvector.h&lang=ru#line-32) · [Адаптер LMX: text.lm2:10595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10595)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Исходник C: vector.h:32 (libparserutils: parserutils_vector_get_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fvector.h&lang=ru#line-32) · [Адаптер LMX: text.lm2:10595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10595)


<a id="method-capi_0682add936719ca5"></a>
## `parserutils_vector_iterate`

Перебрать вектор

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vector` | `const: @parserutils_vector` | Вектор для перебора |
| `ctx` | `@int32_t` | pointer на integer, которое iterator будет использовать в качестве context. |

**Тип результата LMX:** `const: @`.

```c
const void * parserutils_vector_iterate ( const parserutils_vector * vector , int32_t * ctx )
```

**Результат:** pointer на текущий элемент или NULL, если его больше нет.

**Форма вызова [`parserutils_vector_iterate`](../text.lm2#L10343):**

```lm2
text\unicode\libparserutils\parserutils_vector_iterate(input_vector input_ctx)
```

<a id="worked-capi_0682add936719ca5"></a>
**Пример на LMX · `parserutils_vector_iterate`**

Сохраним адрес, возвращённый `parserutils_vector_iterate`, и проверим его перед обращением к данным.

```lm2
const: @: address := text\unicode\libparserutils\parserutils_vector_iterate(vector ctx)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. Чтобы начать итерацию, значение, указанное `ctx`, должно быть равно нулю.

</details>

**Реализация C:** [vector.c:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=ru#line-198)

Источник: [vector.c:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=ru#line-189) · [vector.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fvector.h&lang=ru#line-34) · [Адаптер LMX: text.lm2:10334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10334)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Исходник C: vector.h:34 (libparserutils: parserutils_vector_iterate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fvector.h&lang=ru#line-34) · [Адаптер LMX: text.lm2:10334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10334)


<a id="method-capi_ab370ec5422c0da5"></a>
## `parserutils_vector_peek`

Просмотр элемента в векторе

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vector` | `const: @parserutils_vector` | Вектор для перебора |
| `ctx` | `int32_t` | integer, которое iterator будет использовать в качестве context. |

**Тип результата LMX:** `const: @`.

```c
const void * parserutils_vector_peek ( const parserutils_vector * vector , int32_t ctx )
```

**Результат:** pointer на элемент или NULL, если его больше нет.

**Форма вызова [`parserutils_vector_peek`](../text.lm2#L10329):**

```lm2
text\unicode\libparserutils\parserutils_vector_peek(input_vector input_ctx)
```

**Реализация C:** [vector.c:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=ru#line-223)

Источник: [vector.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=ru#line-216) · [vector.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fvector.h&lang=ru#line-36) · [Адаптер LMX: text.lm2:10320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10320)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Исходник C: vector.h:36 (libparserutils: parserutils_vector_peek)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fvector.h&lang=ru#line-36) · [Адаптер LMX: text.lm2:10320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10320)


<a id="method-capi_185e653fa767d1be"></a>
## `parserutils_vector_remove_last`

Удалить последний элемент из вектора

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vector` | `@parserutils_vector` | Вектор, из которого нужно удалить |

**Тип результата LMX:** `parserutils_error`.

```c
parserutils_error parserutils_vector_remove_last ( parserutils_vector * vector )
```

**Результат:** PARSERUTILS_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`parserutils_vector_remove_last`](../text.lm2#L10891):**

```lm2
text\unicode\libparserutils\parserutils_vector_remove_last(input_vector)
```

**Реализация C:** [vector.c:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=ru#line-155)

Источник: [vector.c:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Fsrc%2Futils%2Fvector.c&lang=ru#line-149) · [vector.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fvector.h&lang=ru#line-31) · [Адаптер LMX: text.lm2:10870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10870)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Юникод](https://ru.wikipedia.org/wiki/%D0%AE%D0%BD%D0%B8%D0%BA%D0%BE%D0%B4) · [Исходник C: vector.h:31 (libparserutils: parserutils_vector_remove_last)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibparserutils%2Finclude%2Fparserutils%2Futils%2Fvector.h&lang=ru#line-31) · [Адаптер LMX: text.lm2:10870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-10870)
