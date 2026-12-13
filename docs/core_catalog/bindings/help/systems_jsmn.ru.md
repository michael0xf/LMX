# systems:jsmn — справка по методам

Закреплённая версия исходников: `v1.1.0`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `jsmn_parse`

Подготовим разборщик через `jsmn_init`. Объект `{"a":1}` занимает семь байтов. Выделим три записи для описания частей этого объекта.

```lm2
ReadJsonObject:
    @document\json\jsmn\jsmn_parser: parser
    const: @char: json
    @document\json\jsmn\jsmntok_t: tokens
    return: int
    run:
        const: size_t: length := 7
        const: uint: capacity := 3
        return: document\json\jsmn\jsmn_parse(parser json length tokens capacity)
```

Результат 3 показывает, что места хватило для самого объекта, ключа `a` и числа 1. Границы частей указывают на исходный текст, поэтому сохраним его до конца чтения.

[`jsmn_parse`](#method-capi_b68087f984a35ebb)

## Практические примеры

- [Продолжить разбор неполного JSON](#scenario-data_jsmn_incremental)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_9ce7ca0b18ad1db1"></a>
## `jsmn_init`

Создайте parser JSON для array token.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@jsmn_parser` | Состояние поэтапного выделения токенов JSON. † |

```c
JSMN_API void jsmn_init ( jsmn_parser * parser )
```

**Нативный результат:** `void`.

**Форма вызова [`jsmn_init`](../document.lm2#L66065):**

```lm2
document\json\jsmn\jsmn_init(input_parser)
```

**Реализация в заголовке:** [jsmn.h:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjsmn%2Fjsmn.h&lang=ru#line-456) · [Адаптер LMX: document.lm2:66060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66060)

Источник: [jsmn.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjsmn%2Fjsmn.h&lang=ru#line-89) · [Адаптер LMX: document.lm2:66060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66060) · [jsmn.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjsmn%2Fjsmn.h&lang=ru#line-92) · [Адаптер LMX: document.lm2:66060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66060)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jsmn.h:92 (jsmn: jsmn_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjsmn%2Fjsmn.h&lang=ru#line-92) · [Адаптер LMX: document.lm2:66060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66060)


<a id="method-capi_b68087f984a35ebb"></a>
## `jsmn_parse`

Запустите parser JSON. Он анализирует string данных JSON и формирует array token, каждый из которых описывает один object JSON.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@jsmn_parser` | Состояние поэтапного выделения токенов JSON. † |
| `js` | `const: @char` | Исходные байты JSON для извлечения границ токенов. † |
| `len` | `const: size_t` | Число доступных байтов исходного JSON. † |
| `tokens` | `@jsmntok_t` | Токен JSON, описывающий значение и его положение во входном тексте. † |
| `num_tokens` | `const: uint` | Количество элементов `tokens`. † |

**Тип результата LMX:** `int`.

```c
JSMN_API int jsmn_parse ( jsmn_parser * parser , const char * js , const size_t len , jsmntok_t * tokens , const unsigned int num_tokens )
```

**Нативный результат:** `int`.

**Форма вызова [`jsmn_parse`](../document.lm2#L66055):**

```lm2
document\json\jsmn\jsmn_parse(input_parser input_js input_len input_tokens input_num_tokens)
```

**Реализация в заголовке:** [jsmn.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjsmn%2Fjsmn.h&lang=ru#line-265) · [Адаптер LMX: document.lm2:66041](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66041)

Источник: [jsmn.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjsmn%2Fjsmn.h&lang=ru#line-94) · [Адаптер LMX: document.lm2:66041](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66041) · [jsmn.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjsmn%2Fjsmn.h&lang=ru#line-99) · [Адаптер LMX: document.lm2:66041](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66041)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Синтаксический анализ](https://ru.wikipedia.org/wiki/%D0%A1%D0%B8%D0%BD%D1%82%D0%B0%D0%BA%D1%81%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B0%D0%BD%D0%B0%D0%BB%D0%B8%D0%B7) · [Википедия: JSON](https://ru.wikipedia.org/wiki/JSON) · [Исходник C: jsmn.h:99 (jsmn: jsmn_parse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fjsmn%2Fjsmn.h&lang=ru#line-99) · [Адаптер LMX: document.lm2:66041](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-66041)

<a id="scenario-data_jsmn_incremental"></a>
**Продолжить разбор неполного JSON**

Передадим парсеру только начальную часть документа. Он сообщит, что ввод ещё не завершён; сохраним его состояние и повторим вызов с полной строкой, начинающейся с тех же байтов.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/document.lm2"
include: "../bindings/extensions/jsmn.lm2"

JsmnIncremental:
    return: int
    run:
        []char: inputBytes := "{\"ok\":true,\"n\":7}\0"
        const: @char: input := @inputBytes[0]
        document\json\jsmn\jsmn_parser: parser
        @document\json\jsmn\jsmntok_t: tokens := Standard\malloc(8 * sizeof(document\json\jsmn\jsmntok_t))
        Standard\assert(tokens != 0)
        document\json\jsmn_init(@parser)
        Standard\assert(document\json\jsmn_parse(@parser, input, 10, tokens, 8) = JsmnNative\JSMN_ERROR_PART())
        int: count := document\json\jsmn_parse(@parser, input, Standard\strlen(input), tokens, 8)
        Standard\assert(count = 5)
        Standard\free(tokens)
        Standard\assert(count = 5)
        Standard\puts("incomplete -> complete: 5 tokens")
        return: 0
```

Первый вызов возвращает JSMN_ERROR_PART, второй — пять токенов полного объекта. Токены описывают участки исходной строки, поэтому и строка, и их буфер живут до конца разбора.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_jsmn_incremental.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_jsmn_incremental.lm3&lang=ru&ref=main#line-1)
