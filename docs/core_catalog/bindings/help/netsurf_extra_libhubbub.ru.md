# netsurf_extra:libhubbub — справка по методам

Закреплённая версия исходников: `0.3.8`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `hubbub_parser_completed`

Передадим разборщику HTML фрагмент `<p>LMX</p>` в UTF-8. После последней порции сообщим о конце документа. Обработчик сохраняет события и возвращает `HUBBUB_OK`.

```lm2
FinishParagraph:
    @document\html\libhubbub\hubbub_parser: parser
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

**Тип результата LMX:** `const_char_ptr`.

```c
const char * hubbub_error_to_string ( hubbub_error error )
```

**Результат:** pointer на строковое представление ошибки или NULL, если неизвестно.

**Форма вызова [`hubbub_error_to_string`](../document.lm2#L62168):**

```lm2
document\html\libhubbub\hubbub_error_to_string(input_error)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Преобразование error code гомона в string

</details>

**Реализация C:** [errors.c:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Futils%2Ferrors.c&lang=ru#line-18)

Источник: [errors.c:12](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/src/utils/errors.c#L12) · [errors.h:34](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/errors.h#L34) · [errors.h:35](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/errors.h#L35)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Репозиторий: libhubbub: hubbub_error_to_string](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/errors.h#L35)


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

**Форма вызова [`hubbub_parser_completed`](../document.lm2#L62282):**

```lm2
document\html\libhubbub\hubbub_parser_completed(input_parser)
```

**Реализация C:** [parser.c:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=ru#line-279)

Источник: [parser.c:273](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/src/parser.c#L273) · [parser.h:98](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L98) · [parser.h:99](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L99)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Репозиторий: libhubbub: hubbub_parser_completed](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L99)


<a id="method-capi_86a323297ca71ae4"></a>
## `hubbub_parser_create`

Создать анализатор шума

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enc` | `const_char_ptr` | Кодировка исходного документа или NULL для автоматического определения. |
| `fix_enc` | `native_bool` | Разрешить исправление кодировки, если ею часто злоупотребляют. |
| `parser` | `@@hubbub_parser` | pointer на местоположение для получения instance parser |

**Тип результата LMX:** `hubbub_error`.

```c
hubbub_error hubbub_parser_create ( const char * enc , bool fix_enc , hubbub_parser * * parser )
```

**Результат:** HUBBUB_OK в случае успеха, HUBBUB_BADPARM в случае неверных parameter, HUBBUB_NOMEM в случае нехватки memory, HUBBUB_BADENCODING, если `enc` не поддерживается.

**Форма вызова [`hubbub_parser_create`](../document.lm2#L62215):**

```lm2
document\html\libhubbub\hubbub_parser_create(input_enc input_fix_enc input_parser)
```

**Реализация C:** [parser.c:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=ru#line-41)

Источник: [parser.c:30](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/src/parser.c#L30) · [parser.h:66](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L66) · [parser.h:67](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L67)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Репозиторий: libhubbub: hubbub_parser_create](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L67)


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

**Форма вызова [`hubbub_parser_destroy`](../document.lm2#L62289):**

```lm2
document\html\libhubbub\hubbub_parser_destroy(input_parser)
```

<a id="worked-capi_8d1840bcbefef2a3"></a>
**Пример на LMX · `hubbub_parser_destroy`**

Соберём входные данные для `hubbub_parser_destroy` в одном описании метода.

```lm2
ReadHubbubParserDestroy:
    @document\html\libhubbub\hubbub_parser: parser
    return: document\html\libhubbub\hubbub_error
    run:
        return: document\html\libhubbub\hubbub_parser_destroy(parser)
```

При вызове `run` получим значение типа `hubbub_error`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [parser.c:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=ru#line-102)

Источник: [parser.c:96](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/src/parser.c#L96) · [parser.h:69](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L69) · [parser.h:70](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L70)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Репозиторий: libhubbub: hubbub_parser_destroy](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L70)


<a id="method-capi_08a5921e4bfab31c"></a>
## `hubbub_parser_insert_chunk`

Вставьте фрагмент данных во input stream parser шума.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@hubbub_parser` | instance parser для использования |
| `data` | `const_uint8_t_ptr` | Данные для анализа (закодированные во входной кодировке) |
| `len` | `size_t` | Длина данных в byte |

**Тип результата LMX:** `hubbub_error`.

```c
hubbub_error hubbub_parser_insert_chunk ( hubbub_parser * parser , const uint8_t * data , size_t len )
```

**Результат:** HUBBUB_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`hubbub_parser_insert_chunk`](../document.lm2#L62231):**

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

Источник: [parser.c:206](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/src/parser.c#L206) · [parser.h:82](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L82) · [parser.h:96](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L96)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Репозиторий: libhubbub: hubbub_parser_insert_chunk](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L96)


<a id="method-capi_23415260c32947c8"></a>
## `hubbub_parser_parse_chunk`

Эти данные закодированы во входной кодировке

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@hubbub_parser` | instance parser для использования |
| `data` | `const_uint8_t_ptr` | Данные для анализа (закодированные во входной кодировке) |
| `len` | `size_t` | Длина данных в byte |

**Тип результата LMX:** `hubbub_error`.

```c
hubbub_error hubbub_parser_parse_chunk ( hubbub_parser * parser , const uint8_t * data , size_t len )
```

**Результат:** HUBBUB_OK в случае успеха, в противном случае соответствующая ошибка.

**Форма вызова [`hubbub_parser_parse_chunk`](../document.lm2#L62240):**

```lm2
document\html\libhubbub\hubbub_parser_parse_chunk(input_parser input_data input_len)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Передать фрагмент данных в анализатор шума для анализа.

</details>

**Реализация C:** [parser.c:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=ru#line-235)

Источник: [parser.c:227](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/src/parser.c#L227) · [parser.h:78](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L78) · [parser.h:79](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L79)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Репозиторий: libhubbub: hubbub_parser_parse_chunk](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L79)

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
        @document\html\libhubbub\hubbub_parser: parser
        document\html\libhubbub\hubbub_parser_optparams: options
        HubbubNative\Tokens: output
        Standard\memset(@output, 0, sizeof(output))
        Standard\assert(document\html\hubbub_parser_create("UTF-8", true, @parser) = HubbubNative\HUBBUB_OK())
        options\token_handler\handler := HubbubNative\tokenCallback()
        options\token_handler\pw := @output
        Standard\assert(document\html\hubbub_parser_setopt(parser, HubbubNative\HUBBUB_PARSER_TOKEN_HANDLER(), @options) = HubbubNative\HUBBUB_OK())
        Standard\assert(document\html\hubbub_parser_parse_chunk(parser, (cast: (const_uint8_t_ptr) "<p>A&am"), 7) = HubbubNative\HUBBUB_OK())
        Standard\assert(document\html\hubbub_parser_parse_chunk(parser, (cast: (const_uint8_t_ptr) "p;B</p>"), 7) = HubbubNative\HUBBUB_OK())
        Standard\assert(document\html\hubbub_parser_completed(parser) = HubbubNative\HUBBUB_OK())
        Standard\assert(output\starts = 1 && output\ends = 1 && Standard\strcmp(@output\text[0], "A&B") = 0)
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

**Тип результата LMX:** `const_char_ptr`.

```c
const char * hubbub_parser_read_charset ( hubbub_parser * parser , hubbub_charset_source * source )
```

**Результат:** pointer на имя набора символов (постоянный; не освобождать) или NULL, если неизвестно.

**Форма вызова [`hubbub_parser_read_charset`](../document.lm2#L62270):**

```lm2
document\html\libhubbub\hubbub_parser_read_charset(input_parser input_source)
```

**Реализация C:** [parser.c:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=ru#line-305)

Источник: [parser.c:298](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/src/parser.c#L298) · [parser.h:101](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L101) · [parser.h:102](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L102)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Репозиторий: libhubbub: hubbub_parser_read_charset](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L102)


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

**Форма вызова [`hubbub_parser_setopt`](../document.lm2#L62256):**

```lm2
document\html\libhubbub\hubbub_parser_setopt(input_parser input_type input_params)
```

**Реализация C:** [parser.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibhubbub%2Fsrc%2Fparser.c&lang=ru#line-126)

Источник: [parser.c:118](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/src/parser.c#L118) · [parser.h:72](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L72) · [parser.h:73](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L73)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: HTML](https://ru.wikipedia.org/wiki/HTML) · [Репозиторий: libhubbub: hubbub_parser_setopt](https://github.com/netsurf-browser/libhubbub/blob/68989e60c786f1ee490db95c44769c368d135262/include/hubbub/parser.h#L73)
