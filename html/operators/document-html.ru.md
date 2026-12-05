# Документы HTML

Документы HTML — библиотеки Hubbub и libxml2.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\html`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Hubbub | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libhubbub.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L73655) | Пошаговая токенизация и построение HTML-дерева с настройками парсера и синхронными обработчиками. |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L73828) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

## Содержание

- [Разбор HTML](#purpose-parsing)
- [Вывод HTML](#purpose-serialization)
- [Дерево, элементы и свойства](#purpose-tree)

<a id="purpose-parsing"></a>
## Разбор HTML

HTML разбирают целиком или порциями через контекст. libxml2 строит дерево либо вызывает SAX-обработчики; Hubbub предоставляет собственный поток событий HTML.

### Создание и настройка парсера

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `parser` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `filename`, `size`, `enc`, `options`, `buffer`, `chunk`, `encoding` | Файл/URI, дескриптор или порция исходных байтов с длиной. Encoding задаёт кодировку, options — режим разбора; terminate завершает push-поток. |
| `sax`, `user_data`, `userData` | SAX и I/O-обработчики с пользовательским состоянием. Err/warn/serror получают диагностику; ioread/ioclose обслуживают открытый источник. |

- [`document\html\htmlCreateFileParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L75157)
- [`document\html\htmlCreateMemoryParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L75158)
- [`document\html\htmlCreatePushParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L75159)
- [`document\html\htmlCtxtReset`](../../docs/core_catalog/bindings/document.lm2#L75166)
- [`document\html\htmlCtxtSetOptions`](../../docs/core_catalog/bindings/document.lm2#L75167)
- [`document\html\htmlCtxtUseOptions`](../../docs/core_catalog/bindings/document.lm2#L75168)
- [`document\html\htmlFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L75180)
- [`document\html\htmlNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L75189)
- [`document\html\htmlNewSAXParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L75190)
- [`document\html\hubbub_parser_create`](../../docs/core_catalog/bindings/document.lm2#L75219)
- [`document\html\hubbub_parser_destroy`](../../docs/core_catalog/bindings/document.lm2#L75220)
- [`document\html\hubbub_parser_read_charset`](../../docs/core_catalog/bindings/document.lm2#L75223)
- [`document\html\hubbub_parser_setopt`](../../docs/core_catalog/bindings/document.lm2#L75224)

### Разбор документа и порций

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `cur`, `parser` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `encoding`, `options`, `URL`, `filename`, `size`, `fd`, `buffer`, `len` | Файл/URI, дескриптор или порция исходных байтов с длиной. Encoding задаёт кодировку, options — режим разбора; terminate завершает push-поток. |
| `sax`, `ioread`, `ioclose`, `ioctx`, `userData` | SAX и I/O-обработчики с пользовательским состоянием. Err/warn/serror получают диагностику; ioread/ioclose обслуживают открытый источник. |

- [`document\html\htmlCtxtParseDocument`](../../docs/core_catalog/bindings/document.lm2#L75160)
- [`document\html\htmlCtxtReadDoc`](../../docs/core_catalog/bindings/document.lm2#L75161)
- [`document\html\htmlCtxtReadFd`](../../docs/core_catalog/bindings/document.lm2#L75162)
- [`document\html\htmlCtxtReadFile`](../../docs/core_catalog/bindings/document.lm2#L75163)
- [`document\html\htmlCtxtReadIO`](../../docs/core_catalog/bindings/document.lm2#L75164)
- [`document\html\htmlCtxtReadMemory`](../../docs/core_catalog/bindings/document.lm2#L75165)
- [`document\html\htmlParseChunk`](../../docs/core_catalog/bindings/document.lm2#L75198)
- [`document\html\htmlParseDoc`](../../docs/core_catalog/bindings/document.lm2#L75199)
- [`document\html\htmlParseDocument`](../../docs/core_catalog/bindings/document.lm2#L75200)
- [`document\html\htmlParseElement`](../../docs/core_catalog/bindings/document.lm2#L75201)
- [`document\html\htmlParseFile`](../../docs/core_catalog/bindings/document.lm2#L75203)
- [`document\html\htmlReadDoc`](../../docs/core_catalog/bindings/document.lm2#L75204)
- [`document\html\htmlReadFd`](../../docs/core_catalog/bindings/document.lm2#L75205)
- [`document\html\htmlReadFile`](../../docs/core_catalog/bindings/document.lm2#L75206)
- [`document\html\htmlReadIO`](../../docs/core_catalog/bindings/document.lm2#L75207)
- [`document\html\htmlReadMemory`](../../docs/core_catalog/bindings/document.lm2#L75208)
- [`document\html\htmlSAXParseDoc`](../../docs/core_catalog/bindings/document.lm2#L75209)
- [`document\html\htmlSAXParseFile`](../../docs/core_catalog/bindings/document.lm2#L75210)
- [`document\html\hubbub_parser_completed`](../../docs/core_catalog/bindings/document.lm2#L75218)
- [`document\html\hubbub_parser_insert_chunk`](../../docs/core_catalog/bindings/document.lm2#L75221) — Вставить блок данных во входной поток парсера hubbub.
- [`document\html\hubbub_parser_parse_chunk`](../../docs/core_catalog/bindings/document.lm2#L75222)

<a id="example-capi_4cd886a8d69706ad"></a>
#### Пример: `document\html\hubbub_parser_completed`

Завершение разбора <p>LMX</p> с получением ровно одного токена EOF.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: document\html\libhubbub\prepared\hubbub_parser_completed(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `parser` | Живой UTF-8-парсер hubbub с допустимым обработчиком токенов, установленным через `HUBBUB_PARSER_TOKEN_HANDLER`, после успешной передачи точных байтов `<p>LMX</p>`. Завершение ещё не вызывалось. |

Условия примера:

- Синхронный обработчик немедленно записывает данные токена и возвращает `HUBBUB_OK`; заимствованные указатели сохраняются только на время их допустимого использования внутри callback.
- Требуется чтение порядкового значения `hubbub_error`. Парсер и состояние обработчика должны оставаться живыми; после проверок уничтожьте парсер.

В проверке примера ожидается: `0`.

[Пример на LMX](../../docs/core_catalog/bindings/netsurf_extra_libhubbub.help.lmx#L54) · [Тест на LMX](../../docs/core_catalog/bindings/netsurf_extra_libhubbub.help.lmx#L85)

### Элементы, атрибуты и символьные ссылки

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `doc`, `elem` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `arg1`, `arg2`, `name`, `elem`, `doc`, `out`, `outlen`, `in` | Имена элемента/атрибута для проверки HTML-модели либо текст для преобразования сущностей. Inlen/outlen ограничивают вход/выход и возвращают обработанные размеры в конвертерах. |

- [`document\html\htmlAttrAllowed`](../../docs/core_catalog/bindings/document.lm2#L75155)
- [`document\html\htmlAutoCloseTag`](../../docs/core_catalog/bindings/document.lm2#L75156)
- [`document\html\htmlElementAllowedHere`](../../docs/core_catalog/bindings/document.lm2#L75175)
- [`document\html\htmlElementStatusHere`](../../docs/core_catalog/bindings/document.lm2#L75176)
- [`document\html\htmlEncodeEntities`](../../docs/core_catalog/bindings/document.lm2#L75177)
- [`document\html\htmlEntityLookup`](../../docs/core_catalog/bindings/document.lm2#L75178)
- [`document\html\htmlEntityValueLookup`](../../docs/core_catalog/bindings/document.lm2#L75179)
- [`document\html\htmlHandleOmittedElem`](../../docs/core_catalog/bindings/document.lm2#L75182)
- [`document\html\htmlInitAutoClose`](../../docs/core_catalog/bindings/document.lm2#L75183)
- [`document\html\htmlIsAutoClosed`](../../docs/core_catalog/bindings/document.lm2#L75184)
- [`document\html\htmlIsScriptAttribute`](../../docs/core_catalog/bindings/document.lm2#L75186)
- [`document\html\htmlNodeStatus`](../../docs/core_catalog/bindings/document.lm2#L75196)
- [`document\html\htmlParseCharRef`](../../docs/core_catalog/bindings/document.lm2#L75197)
- [`document\html\htmlParseEntityRef`](../../docs/core_catalog/bindings/document.lm2#L75202)
- [`document\html\htmlTagLookup`](../../docs/core_catalog/bindings/document.lm2#L75215)
- [`document\html\htmlUTF8ToHtml`](../../docs/core_catalog/bindings/document.lm2#L75216)

<a id="purpose-serialization"></a>
## Вывод HTML

Сериализация записывает документ или узел в память, файл либо выходной поток. Форматирование и кодировка выбираются отдельно от содержимого дерева.

| Аргументы | Назначение и использование |
| --- | --- |
| `cur`, `doc` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `encoding`, `buf`, `format`, `filename`, `mem`, `size`, `f` | Назначение сериализации: файл, поток или получаемый буфер с длиной. Encoding/format/options задают запись, depth — начальный уровень вывода узла. |

- [`document\html\htmlDocContentDumpFormatOutput`](../../docs/core_catalog/bindings/document.lm2#L75170)
- [`document\html\htmlDocContentDumpOutput`](../../docs/core_catalog/bindings/document.lm2#L75171)
- [`document\html\htmlDocDump`](../../docs/core_catalog/bindings/document.lm2#L75172)
- [`document\html\htmlDocDumpMemory`](../../docs/core_catalog/bindings/document.lm2#L75173)
- [`document\html\htmlDocDumpMemoryFormat`](../../docs/core_catalog/bindings/document.lm2#L75174)
- [`document\html\htmlNodeDump`](../../docs/core_catalog/bindings/document.lm2#L75191)
- [`document\html\htmlNodeDumpFile`](../../docs/core_catalog/bindings/document.lm2#L75192)
- [`document\html\htmlNodeDumpFileFormat`](../../docs/core_catalog/bindings/document.lm2#L75193)
- [`document\html\htmlNodeDumpFormatOutput`](../../docs/core_catalog/bindings/document.lm2#L75194)
- [`document\html\htmlNodeDumpOutput`](../../docs/core_catalog/bindings/document.lm2#L75195)
- [`document\html\htmlSaveFile`](../../docs/core_catalog/bindings/document.lm2#L75211)
- [`document\html\htmlSaveFileEnc`](../../docs/core_catalog/bindings/document.lm2#L75212)
- [`document\html\htmlSaveFileFormat`](../../docs/core_catalog/bindings/document.lm2#L75213)

<a id="purpose-tree"></a>
## Дерево, элементы и свойства

Документ хранит структуру HTML и сведения о кодировке. Вспомогательные проверки распознают свойства тегов и атрибутов; обработчик ошибок сообщает результат разбора.

| Аргументы | Назначение и использование |
| --- | --- |
| `doc` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `URI`, `ExternalID`, `name`, `encoding`, `error` | Идентификаторы документа/DTD, кодировка и код HTML-ошибки для диагностического текста. |

- [`document\html\htmlDefaultSAXHandlerInit`](../../docs/core_catalog/bindings/document.lm2#L75169)
- [`document\html\htmlGetMetaEncoding`](../../docs/core_catalog/bindings/document.lm2#L75181)
- [`document\html\htmlIsBooleanAttr`](../../docs/core_catalog/bindings/document.lm2#L75185)
- [`document\html\htmlNewDoc`](../../docs/core_catalog/bindings/document.lm2#L75187)
- [`document\html\htmlNewDocNoDtD`](../../docs/core_catalog/bindings/document.lm2#L75188)
- [`document\html\htmlSetMetaEncoding`](../../docs/core_catalog/bindings/document.lm2#L75214)
- [`document\html\hubbub_error_to_string`](../../docs/core_catalog/bindings/document.lm2#L75217)

[Все группы операторов](../operators.ru.md)
