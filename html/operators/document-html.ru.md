# Документы HTML

Документы HTML — библиотеки Hubbub и libxml2.

[Все группы операторов](../operators.ru.md)

Группа: `document\html`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Hubbub | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libhubbub.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/netsurf_extra_libhubbub.lm3) | Пошаговая токенизация и построение HTML-дерева с настройками парсера и синхронными обработчиками. |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

## Содержание

- [Разбор HTML](#purpose-parsing)
- [Вывод HTML](#purpose-serialization)
- [Дерево, элементы и свойства](#purpose-tree)

<a id="purpose-parsing"></a>
## Разбор HTML

HTML разбирают целиком или порциями через контекст. libxml2 строит дерево либо вызывает SAX-обработчики; Hubbub предоставляет собственный поток событий HTML.

### Создание и настройка парсера

- `document\html\htmlCreateFileParserCtxt`
- `document\html\htmlCreateMemoryParserCtxt`
- `document\html\htmlCreatePushParserCtxt`
- `document\html\htmlCtxtReset`
- `document\html\htmlCtxtSetOptions`
- `document\html\htmlCtxtUseOptions`
- `document\html\htmlFreeParserCtxt`
- `document\html\htmlNewParserCtxt`
- `document\html\htmlNewSAXParserCtxt`
- `document\html\hubbub_parser_create`
- `document\html\hubbub_parser_destroy`
- `document\html\hubbub_parser_read_charset`
- `document\html\hubbub_parser_setopt`

### Разбор документа и порций

- `document\html\htmlCtxtParseDocument`
- `document\html\htmlCtxtReadDoc`
- `document\html\htmlCtxtReadFd`
- `document\html\htmlCtxtReadFile`
- `document\html\htmlCtxtReadIO`
- `document\html\htmlCtxtReadMemory`
- `document\html\htmlParseChunk`
- `document\html\htmlParseDoc`
- `document\html\htmlParseDocument`
- `document\html\htmlParseElement`
- `document\html\htmlParseFile`
- `document\html\htmlReadDoc`
- `document\html\htmlReadFd`
- `document\html\htmlReadFile`
- `document\html\htmlReadIO`
- `document\html\htmlReadMemory`
- `document\html\htmlSAXParseDoc`
- `document\html\htmlSAXParseFile`
- `document\html\hubbub_parser_completed`
- `document\html\hubbub_parser_insert_chunk` — Вставить блок данных во входной поток парсера hubbub.
- `document\html\hubbub_parser_parse_chunk`

<a id="example-capi_4cd886a8d69706ad"></a>
#### Пример: `document\html\hubbub_parser_completed`

Завершение разбора <p>LMX</p> с получением ровно одного токена EOF.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_netsurf_extra_libhubbub\capi_4cd886a8d69706ad(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `parser` | Живой UTF-8-парсер hubbub с допустимым обработчиком токенов, установленным через `HUBBUB_PARSER_TOKEN_HANDLER`, после успешной передачи точных байтов `<p>LMX</p>`. Завершение ещё не вызывалось. |

Условия примера:

- Синхронный обработчик немедленно записывает данные токена и возвращает `HUBBUB_OK`; заимствованные указатели сохраняются только на время их допустимого использования внутри callback.
- Требуется чтение порядкового значения `hubbub_error`. Парсер и состояние обработчика должны оставаться живыми; после проверок уничтожьте парсер.

В проверке примера ожидается: `0`.

[Пример на LMX](../../docs/core_catalog/bindings/netsurf_extra_libhubbub.help.lmx#L52) · [Тест на LMX](../../docs/core_catalog/bindings/netsurf_extra_libhubbub.help.lmx#L84)

### Элементы, атрибуты и символьные ссылки

- `document\html\htmlAttrAllowed`
- `document\html\htmlAutoCloseTag`
- `document\html\htmlElementAllowedHere`
- `document\html\htmlElementStatusHere`
- `document\html\htmlEncodeEntities`
- `document\html\htmlEntityLookup`
- `document\html\htmlEntityValueLookup`
- `document\html\htmlHandleOmittedElem`
- `document\html\htmlInitAutoClose`
- `document\html\htmlIsAutoClosed`
- `document\html\htmlIsScriptAttribute`
- `document\html\htmlNodeStatus`
- `document\html\htmlParseCharRef`
- `document\html\htmlParseEntityRef`
- `document\html\htmlTagLookup`
- `document\html\htmlUTF8ToHtml`

<a id="purpose-serialization"></a>
## Вывод HTML

Сериализация записывает документ или узел в память, файл либо выходной поток. Форматирование и кодировка выбираются отдельно от содержимого дерева.

- `document\html\htmlDocContentDumpFormatOutput`
- `document\html\htmlDocContentDumpOutput`
- `document\html\htmlDocDump`
- `document\html\htmlDocDumpMemory`
- `document\html\htmlDocDumpMemoryFormat`
- `document\html\htmlNodeDump`
- `document\html\htmlNodeDumpFile`
- `document\html\htmlNodeDumpFileFormat`
- `document\html\htmlNodeDumpFormatOutput`
- `document\html\htmlNodeDumpOutput`
- `document\html\htmlSaveFile`
- `document\html\htmlSaveFileEnc`
- `document\html\htmlSaveFileFormat`

<a id="purpose-tree"></a>
## Дерево, элементы и свойства

Документ хранит структуру HTML и сведения о кодировке. Вспомогательные проверки распознают свойства тегов и атрибутов; обработчик ошибок сообщает результат разбора.

- `document\html\htmlDefaultSAXHandlerInit`
- `document\html\htmlGetMetaEncoding`
- `document\html\htmlIsBooleanAttr`
- `document\html\htmlNewDoc`
- `document\html\htmlNewDocNoDtD`
- `document\html\htmlSetMetaEncoding`
- `document\html\hubbub_error_to_string`

[Все группы операторов](../operators.ru.md)
