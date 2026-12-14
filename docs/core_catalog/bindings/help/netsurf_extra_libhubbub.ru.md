# netsurf_extra:libhubbub — справка по методам

Закреплённая версия исходников: `0.3.8`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `hubbub_parser_completed`

Передадим разборщику HTML фрагмент `<p>LMX</p>` в UTF-8. После последней порции сообщим о конце документа. Обработчик сохраняет события и возвращает `HUBBUB_OK`.

```lm2
FinishParagraph:
    parser :@document\html\libhubbub\hubbub_parser
    return: document\html\libhubbub\hubbub_error
    run:
        return: document\html\libhubbub\hubbub_parser_completed(parser)
```

Функция возвращает 0, обработчик получает одно событие конца файла. Теперь можно завершить обработку документа.

[`hubbub_parser_completed`](#method-capi_4cd886a8d69706ad)

## Практические примеры

- [Разобрать HTML-сущность на границе частей](#scenario-more_data_hubbub_chunks)

## Примеры вызовов

[`hubbub_parser_destroy`](#worked-capi_8d1840bcbefef2a3)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_17cca74c4d6d4e21"></a>
## `hubbub_error_to_string`

Преобразование значения ошибки гомона в string

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `error` | `hubbub_error` | error code для преобразования |

**Тип результата LMX:** `const: @char`.

```c
const char * hubbub_error_to_string ( hubbub_error error )
```

**Результат:** pointer на строковое представление ошибки или NULL, если неизвестно.

**Форма вызова [`hubbub_error_to_string`](../document.lm2#L61636):**

```lm2
document\html\libhubbub\hubbub_error_to_string(input_error)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Преобразование error code гомона в string

</details>

**Реализация C:** [errors.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Futils%2Ferrors.c&lang=ru#line-18)

Источник: [errors.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Futils%2Ferrors.c&lang=ru#line-12) · [errors.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Ferrors.h&lang=ru#line-34) · [Адаптер LMX: document.lm2:61629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-61629) · [errors.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Ferrors.h&lang=ru#line-35) · [Адаптер LMX: document.lm2:61629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-61629)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Исходник C: errors.h:35 (libhubbub: hubbub_error_to_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Ferrors.h&lang=ru#line-35) · [Адаптер LMX: document.lm2:61629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-61629)


<a id="method-capi_4cd886a8d69706ad"></a>
## `hubbub_parser_completed`

Сообщите parser, что последний фрагмент данных был проанализирован.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@hubbub_parser` | parser для информирования |

**Тип результата LMX:** `hubbub_error`.

```c
hubbub_error hubbub_parser_completed ( hubbub_parser * parser )
```

**Результат:** HUBBUB_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`hubbub_parser_completed`](../document.lm2#L61720):**

```lm2
document\html\libhubbub\hubbub_parser_completed(input_parser)
```

**Реализация C:** [parser.c:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=ru#line-279)

Источник: [parser.c:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=ru#line-273) · [parser.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=ru#line-98) · [Адаптер LMX: document.lm2:61713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-61713) · [parser.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=ru#line-99) · [Адаптер LMX: document.lm2:61713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-61713)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Исходник C: parser.h:99 (libhubbub: hubbub_parser_completed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=ru#line-99) · [Адаптер LMX: document.lm2:61713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-61713)


<a id="method-capi_86a323297ca71ae4"></a>
## `hubbub_parser_create`

Создать анализатор шума

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enc` | `const: @char` | Кодировка исходного документа или NULL для автоматического определения. |
| `fix_enc` | `native_bool` | Разрешить исправление кодировки, если ею часто злоупотребляют. |
| `parser` | `@@hubbub_parser` | pointer на местоположение для получения instance parser |

**Тип результата LMX:** `hubbub_error`.

```c
hubbub_error hubbub_parser_create ( const char * enc , bool fix_enc , hubbub_parser * * parser )
```

**Результат:** HUBBUB_OK в случае успеха, HUBBUB_BADPARM в случае неверных parameter, HUBBUB_NOMEM в случае нехватки memory, HUBBUB_BADENCODING, если `enc` не поддерживается.

**Форма вызова [`hubbub_parser_create`](../document.lm2#L61653):**

```lm2
document\html\libhubbub\hubbub_parser_create(input_enc input_fix_enc input_parser)
```

**Реализация C:** [parser.c:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=ru#line-41)

Источник: [parser.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=ru#line-30) · [parser.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=ru#line-66) · [Адаптер LMX: document.lm2:61641](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-61641) · [parser.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=ru#line-67) · [Адаптер LMX: document.lm2:61641](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-61641)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Исходник C: parser.h:67 (libhubbub: hubbub_parser_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=ru#line-67) · [Адаптер LMX: document.lm2:61641](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-61641)


<a id="method-capi_8d1840bcbefef2a3"></a>
## `hubbub_parser_destroy`

Уничтожить parser гомона

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@hubbub_parser` | instance parser для уничтожения |

**Тип результата LMX:** `hubbub_error`.

```c
hubbub_error hubbub_parser_destroy ( hubbub_parser * parser )
```

**Результат:** HUBBUB_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`hubbub_parser_destroy`](../document.lm2#L61727):**

```lm2
document\html\libhubbub\hubbub_parser_destroy(input_parser)
```

<a id="worked-capi_8d1840bcbefef2a3"></a>
**Пример на LMX · `hubbub_parser_destroy`**

Соберём входные данные для `hubbub_parser_destroy` в одном описании метода.

```lm2
ReadHubbubParserDestroy:
    parser :@document\html\libhubbub\hubbub_parser
    return: document\html\libhubbub\hubbub_error
    run:
        return: document\html\libhubbub\hubbub_parser_destroy(parser)
```

При вызове `run` получим значение типа `hubbub_error`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [parser.c:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=ru#line-102)

Источник: [parser.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=ru#line-96) · [parser.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=ru#line-69) · [Адаптер LMX: document.lm2:61713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-61713) · [parser.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=ru#line-70) · [Адаптер LMX: document.lm2:61713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-61713)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Исходник C: parser.h:70 (libhubbub: hubbub_parser_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=ru#line-70) · [Адаптер LMX: document.lm2:61713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-61713)


<a id="method-capi_08a5921e4bfab31c"></a>
## `hubbub_parser_insert_chunk`

Вставьте фрагмент данных во input stream parser шума.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@hubbub_parser` | instance parser для использования |
| `data` | `const: @uint8_t` | Данные для анализа (закодированные во входной кодировке) |
| `len` | `size_t` | Длина данных в byte |

**Тип результата LMX:** `hubbub_error`.

```c
hubbub_error hubbub_parser_insert_chunk ( hubbub_parser * parser , const uint8_t * data , size_t len )
```

**Результат:** HUBBUB_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`hubbub_parser_insert_chunk`](../document.lm2#L61669):**

```lm2
document\html\libhubbub\hubbub_parser_insert_chunk(input_parser input_data input_len)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эти данные закодированы во входной кодировке

Вставляет заданные данные во input stream, готовые к анализу, но не вызывает никакой дополнительной обработки входных данных. Это полезно, чтобы позволить callback Hubub добавлять вычисленные данные к входным данным.

Вставьте фрагмент данных во input stream parser шума.

Вставляет заданные данные во input stream, готовые к анализу, но не вызывает никакой дополнительной обработки входных данных. Это полезно, чтобы позволить callback Hubub добавлять вычисленные данные к входным данным.

</details>

**Реализация C:** [parser.c:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=ru#line-218)

Источник: [parser.c:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=ru#line-206) · [parser.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=ru#line-82) · [Адаптер LMX: document.lm2:61658](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-61658) · [parser.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=ru#line-96) · [Адаптер LMX: document.lm2:61658](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-61658)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Исходник C: parser.h:96 (libhubbub: hubbub_parser_insert_chunk)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=ru#line-96) · [Адаптер LMX: document.lm2:61658](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-61658)


<a id="method-capi_23415260c32947c8"></a>
## `hubbub_parser_parse_chunk`

Эти данные закодированы во входной кодировке

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@hubbub_parser` | instance parser для использования |
| `data` | `const: @uint8_t` | Данные для анализа (закодированные во входной кодировке) |
| `len` | `size_t` | Длина данных в byte |

**Тип результата LMX:** `hubbub_error`.

```c
hubbub_error hubbub_parser_parse_chunk ( hubbub_parser * parser , const uint8_t * data , size_t len )
```

**Результат:** HUBBUB_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`hubbub_parser_parse_chunk`](../document.lm2#L61678):**

```lm2
document\html\libhubbub\hubbub_parser_parse_chunk(input_parser input_data input_len)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Передать фрагмент данных в анализатор шума для анализа.

</details>

**Реализация C:** [parser.c:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=ru#line-235)

Источник: [parser.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=ru#line-227) · [parser.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=ru#line-78) · [Адаптер LMX: document.lm2:61658](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-61658) · [parser.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=ru#line-79) · [Адаптер LMX: document.lm2:61658](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-61658)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Исходник C: parser.h:79 (libhubbub: hubbub_parser_parse_chunk)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=ru#line-79) · [Адаптер LMX: document.lm2:61658](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-61658)

<a id="scenario-more_data_hubbub_chunks"></a>
**Разобрать HTML-сущность на границе частей**

Передадим HTML двумя частями, разделив запись &amp; посередине. Обработчик токенов собирает текст и считает начальные и конечные теги.

```lm3
include: "../bindings/document.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/netsurf_extra_libhubbub.lm2"

HubbubChunks:
    return: int
    run:
        parser :@document\html\libhubbub\hubbub_parser
        options :document\html\libhubbub\hubbub_parser_optparams
        HubbubNative\Tokens: output
        Standard\memset(@output, 0, sizeof(output))
        Standard\assert(document\html\hubbub_parser_create("UTF-8", true, @parser) = HubbubNative\HUBBUB_OK())
        options\token_handler\handler := HubbubNative\tokenCallback()
        options\token_handler\pw := @output
        Standard\assert(document\html\hubbub_parser_setopt(parser, HubbubNative\HUBBUB_PARSER_TOKEN_HANDLER(), @options) = HubbubNative\HUBBUB_OK())
        Standard\assert(document\html\hubbub_parser_parse_chunk(parser, (cast: (const: @uint8_t) "<p>A&am"), 7) = HubbubNative\HUBBUB_OK())
        Standard\assert(document\html\hubbub_parser_parse_chunk(parser, (cast: (const: @uint8_t) "p;B</p>"), 7) = HubbubNative\HUBBUB_OK())
        Standard\assert(document\html\hubbub_parser_completed(parser) = HubbubNative\HUBBUB_OK())
        Standard\assert(output\starts = 1 && output\ends = 1 && Standard\strcmp(@(output\text[0]), "A&B") = 0)
        Standard\assert(document\html\hubbub_parser_destroy(parser) = HubbubNative\HUBBUB_OK())
        Standard\puts("HTML tokens: 1 start, 1 end, text A&B")
        return: 0
```

После явного завершения потока получаем текст A&B, один открывающий и один закрывающий тег. Буфер результата принадлежит вызывающей стороне, состояние парсера освобождается отдельно.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_hubbub_chunks.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_hubbub_chunks.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_e2784a553a9c62f1"></a>
## `hubbub_parser_read_charset`

Прочитать кодировку документа

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@hubbub_parser` | instance parser для запроса |
| `source` | `@hubbub_charset_source` | pointer на местоположение для получения источника кодировки |

**Тип результата LMX:** `const: @char`.

```c
const char * hubbub_parser_read_charset ( hubbub_parser * parser , hubbub_charset_source * source )
```

**Результат:** pointer на имя набора символов (постоянный; не освобождать) или NULL, если неизвестно.

**Форма вызова [`hubbub_parser_read_charset`](../document.lm2#L61708):**

```lm2
document\html\libhubbub\hubbub_parser_read_charset(input_parser input_source)
```

**Реализация C:** [parser.c:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=ru#line-305)

Источник: [parser.c:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=ru#line-298) · [parser.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=ru#line-101) · [Адаптер LMX: document.lm2:61699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-61699) · [parser.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=ru#line-102) · [Адаптер LMX: document.lm2:61699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-61699)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Исходник C: parser.h:102 (libhubbub: hubbub_parser_read_charset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=ru#line-102) · [Адаптер LMX: document.lm2:61699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-61699)


<a id="method-capi_53e6c2b008cdd53d"></a>
## `hubbub_parser_setopt`

Настройка parser хаба

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@hubbub_parser` | instance parser для настройки |
| `type` | `hubbub_parser_opttype` | Возможность установки |
| `params` | `@hubbub_parser_optparams` | parameter, специфичные для опции |

**Тип результата LMX:** `hubbub_error`.

```c
hubbub_error hubbub_parser_setopt ( hubbub_parser * parser , hubbub_parser_opttype type , hubbub_parser_optparams * params )
```

**Результат:** HUBBUB_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`hubbub_parser_setopt`](../document.lm2#L61694):**

```lm2
document\html\libhubbub\hubbub_parser_setopt(input_parser input_type input_params)
```

**Реализация C:** [parser.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=ru#line-126)

Источник: [parser.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=ru#line-118) · [parser.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=ru#line-72) · [Адаптер LMX: document.lm2:61683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-61683) · [parser.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=ru#line-73) · [Адаптер LMX: document.lm2:61683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-61683)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Исходник C: parser.h:73 (libhubbub: hubbub_parser_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Finclude%2Fhubbub%2Fparser.h&lang=ru#line-73) · [Адаптер LMX: document.lm2:61683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-61683)
