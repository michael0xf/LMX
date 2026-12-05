# Разметка документов

Разметка документов — библиотеки Expat, ezXML, Gumbo, MD4C и yxml.

[Все группы операторов](../operators.ru.md)

Группа: `document\markup`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| ezXML | [Справка](../../docs/core_catalog/bindings/documents_ezxml.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/documents_ezxml.lm3) | Разбор XML в деревья с заимствованными строками атрибутов и текста. |
| Gumbo | [Справка](../../docs/core_catalog/bindings/documents_gumbo.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/documents_gumbo.lm3) | Разбор HTML5 и операции над ограниченными строками и векторами. |
| MD4C | [Справка](../../docs/core_catalog/bindings/documents_md4c.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/documents_md4c.lm3) | Разбор Markdown через синхронные обработчики блоков, фрагментов и текста. |
| yxml | [Справка](../../docs/core_catalog/bindings/documents_yxml.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/documents_yxml.lm3) | Побайтовый разбор XML с парсером и стеком в памяти вызывающего. |
| Expat | [Справка](../../docs/core_catalog/bindings/xlsxio_expat.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/xlsxio_expat.lm3) | Потоковый разбор XML: обработчики получают элементы с атрибутами и текст. |

## Содержание

- [Разбор разметки](#purpose-parsing)
- [Узлы и обход](#purpose-nodes)
- [Обработчики, текст и позиции](#purpose-rendering)
- [Расширения, параметры и ресурсы](#purpose-configuration)

<a id="purpose-parsing"></a>
## Разбор разметки

Expat и yxml разбирают XML, MD4C — Markdown, Gumbo — HTML. Потоковые обработчики получают события по мере чтения; интерфейсы, строящие дерево, возвращают отдельный объект документа.

- `document\markup\XML_ExternalEntityParserCreate`
- `document\markup\XML_Parse`
- `document\markup\XML_Parse64`
- `document\markup\XML_ParseBuffer`
- `document\markup\XML_ParseBuffer64`
- `document\markup\XML_ParserCreate`
- `document\markup\XML_ParserCreateNS`
- `document\markup\XML_ParserCreate_MM`
- `document\markup\XML_ParserFree`
- `document\markup\XML_ParserReset`
- `document\markup\XML_ResumeParser`
- `document\markup\XML_SetReparseDeferralEnabled`
- `document\markup\XML_SetUnparsedEntityDeclHandler`
- `document\markup\XML_StopParser`
- `document\markup\XML_UseParserAsHandlerArg`
- `document\markup\ezxml_parse_fd`
- `document\markup\ezxml_parse_file`
- `document\markup\ezxml_parse_fp`
- `document\markup\ezxml_parse_str`
- `document\markup\gumbo_parse` — Разобрать буфер текста UTF-8 в дерево GumboNode.
- `document\markup\gumbo_parse_with_options` — Выполнить `gumbo_parse` с явно заданными параметрами, буфером и длиной.
- `document\markup\md_parse`
- `document\markup\yxml_parse`

<a id="example-capi_30bf1b1fd3228f1f"></a>
### Пример: `document\markup\md_parse`

Разбор трёхбайтового заголовка Markdown # H с callbacks, принимающими каждое событие.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_documents_md4c\capi_30bf1b1fd3228f1f(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `text` | `"# H"` — Доступный для чтения исходный Markdown из трёх байтов. |
| `size` | `3` — Длина исходного текста в байтах. |
| `parser` | `MD_PARSER` с `abi_version = 0`, `flags = 0` и корректными синхронными callback, возвращающими 0 для каждого события. |
| `userdata` | Живой накопитель callback, записывающий события блоков, фрагментов и текста. |

Условия примера:

- Все необходимые callback должны быть зарегистрированы на всё время разбора. Они могут собирать события, но асинхронный Message не заменяет обязательный немедленный возврат кода состояния нативной функции.

В проверке примера ожидается: `0`.

[Пример на LMX](../../docs/core_catalog/bindings/documents_md4c.help.lmx#L63) · [Тест на LMX](../../docs/core_catalog/bindings/documents_md4c.help.lmx#L100)

<a id="purpose-nodes"></a>
## Узлы и обход

Дерево ezXML позволяет найти дочерний элемент или добавить новый. Expat сообщает объявления атрибутов обработчику и предоставляет описание возможностей парсера.

- `document\markup\XML_GetFeatureList`
- `document\markup\XML_SetAttlistDeclHandler`
- `document\markup\ezxml_add_child`
- `document\markup\ezxml_child`

<a id="purpose-rendering"></a>
## Обработчики, текст и позиции

Обработчики Expat получают события разбора, а запросы позиции и ошибок описывают состояние парсера. ezXML позволяет читать и изменять дерево и выводить XML; md_html преобразует Markdown в HTML.

### Обработчики событий и настройки парсера

- `document\markup\XML_DefaultCurrent`
- `document\markup\XML_SetAllocTrackerActivationThreshold`
- `document\markup\XML_SetAllocTrackerMaximumAmplification`
- `document\markup\XML_SetBase`
- `document\markup\XML_SetBillionLaughsAttackProtectionActivationThreshold`
- `document\markup\XML_SetBillionLaughsAttackProtectionMaximumAmplification`
- `document\markup\XML_SetCdataSectionHandler`
- `document\markup\XML_SetCharacterDataHandler`
- `document\markup\XML_SetCommentHandler`
- `document\markup\XML_SetDefaultHandler`
- `document\markup\XML_SetDefaultHandlerExpand`
- `document\markup\XML_SetDoctypeDeclHandler`
- `document\markup\XML_SetElementDeclHandler`
- `document\markup\XML_SetElementHandler`
- `document\markup\XML_SetEncoding`
- `document\markup\XML_SetEndCdataSectionHandler`
- `document\markup\XML_SetEndDoctypeDeclHandler`
- `document\markup\XML_SetEndElementHandler`
- `document\markup\XML_SetEndNamespaceDeclHandler`
- `document\markup\XML_SetEntityDeclHandler`
- `document\markup\XML_SetExternalEntityRefHandler`
- `document\markup\XML_SetExternalEntityRefHandlerArg`
- `document\markup\XML_SetHashSalt`
- `document\markup\XML_SetHashSalt16Bytes`
- `document\markup\XML_SetNamespaceDeclHandler`
- `document\markup\XML_SetNotStandaloneHandler`
- `document\markup\XML_SetNotationDeclHandler`
- `document\markup\XML_SetParamEntityParsing`
- `document\markup\XML_SetProcessingInstructionHandler`
- `document\markup\XML_SetPropertyBool`
- `document\markup\XML_SetPropertyDouble`
- `document\markup\XML_SetPropertyUInt64`
- `document\markup\XML_SetReturnNSTriplet`
- `document\markup\XML_SetSkippedEntityHandler`
- `document\markup\XML_SetStartCdataSectionHandler`
- `document\markup\XML_SetStartDoctypeDeclHandler`
- `document\markup\XML_SetStartElementHandler`
- `document\markup\XML_SetStartNamespaceDeclHandler`
- `document\markup\XML_SetUnknownEncodingHandler`
- `document\markup\XML_SetUserData`
- `document\markup\XML_SetXmlDeclHandler`
- `document\markup\XML_UseForeignDTD`

### Позиции, ошибки и состояние разбора

- `document\markup\XML_ErrorString`
- `document\markup\XML_ExpatVersion`
- `document\markup\XML_ExpatVersionInfo`
- `document\markup\XML_GetCurrentByteCount`
- `document\markup\XML_GetCurrentByteCount64`
- `document\markup\XML_GetCurrentByteIndex`
- `document\markup\XML_GetCurrentByteIndex64`
- `document\markup\XML_GetCurrentColumnNumber`
- `document\markup\XML_GetCurrentColumnNumber64`
- `document\markup\XML_GetCurrentLineNumber`
- `document\markup\XML_GetCurrentLineNumber64`
- `document\markup\XML_GetErrorCode`
- `document\markup\XML_GetParsingStatus`

<a id="example-capi_34b7ef32abb4b031"></a>
#### Пример: `document\markup\XML_GetCurrentLineNumber64`

Разбор трёхстрочного XML-документа и чтение конечного номера строки с нумерацией от 1.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_xlsxio_expat\capi_34b7ef32abb4b031(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_parser` | Живой `XML_Parser` после успешного полного `XML_Parse` последовательности `<root>`, перевод строки, `<item/>`, перевод строки, `</root>`, без завершающего перевода строки. |

Условия примера:

- Проверьте успешность разбора и сохраняйте парсер живым. Используйте `XML_GetCurrentLineNumber64`.
- Пример владеет парсером и освобождает его через `XML_ParserFree` после запроса. Все callback завершаются во время разбора.

В проверке примера ожидается: `3`.

[Пример на LMX](../../docs/core_catalog/bindings/xlsxio_expat.help.lmx#L45) · [Тест на LMX](../../docs/core_catalog/bindings/xlsxio_expat.help.lmx#L62)

### Буферы и данные парсера

- `document\markup\XML_FreeContentModel`
- `document\markup\XML_GetBase`
- `document\markup\XML_GetBuffer`
- `document\markup\XML_GetBuffer64`
- `document\markup\XML_GetIdAttributeIndex`
- `document\markup\XML_GetInputContext`
- `document\markup\XML_GetInputContext64`
- `document\markup\XML_GetPropertyBool`
- `document\markup\XML_GetPropertyDouble`
- `document\markup\XML_GetPropertyUInt64`
- `document\markup\XML_GetSpecifiedAttributeCount`
- `document\markup\XML_MemFree`
- `document\markup\XML_MemMalloc`
- `document\markup\XML_MemRealloc`

### Текст, имена и операции над деревом

- `document\markup\ezxml_attr`
- `document\markup\ezxml_cut`
- `document\markup\ezxml_error`
- `document\markup\ezxml_free`
- `document\markup\ezxml_get`
- `document\markup\ezxml_idx`
- `document\markup\ezxml_insert`
- `document\markup\ezxml_new`
- `document\markup\ezxml_pi`
- `document\markup\ezxml_set_attr`
- `document\markup\ezxml_set_flag`
- `document\markup\ezxml_set_txt`
- `document\markup\ezxml_toxml`
- `document\markup\md_html`
- `document\markup\yxml_eof`
- `document\markup\yxml_init`
- `document\markup\yxml_symlen`

<a id="example-capi_d40db43917262b03"></a>
#### Пример: `document\markup\ezxml_attr`

Поиск отсутствующего атрибута id у корня без атрибутов и значений по умолчанию из DTD.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_documents_ezxml\capi_d40db43917262b03(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `xml` | Живой корень `ezxml`, разобранный из точного доступного для записи XML-буфера `<root/>`. Буфер и корень должны оставаться живыми. |
| `attr` | `"id"` — Имя отсутствующего атрибута. |

В проверке примера ожидается: `1`.

[Пример на LMX](../../docs/core_catalog/bindings/documents_ezxml.help.lmx#L52) · [Тест на LMX](../../docs/core_catalog/bindings/documents_ezxml.help.lmx#L74)

<a id="example-capi_0a12629201f8dfec"></a>
#### Пример: `document\markup\yxml_symlen`

Измерение длины имени корневого элемента сразу после разбора <root>.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_documents_yxml\capi_0a12629201f8dfec(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `x` | Живой `yxml_t`, инициализированный со стеком, достаточным для документа, и остановленный сразу после события `YXML_ELEMSTART` для `<root>`. |
| `s` | Именно `x->elem` из этого события парсера, а не отдельно выделенная копия имени. |

Условия примера:

- Не продвигайте и не уничтожайте парсер до измерения этого заимствованного имени.

В проверке примера ожидается: `4`.

[Пример на LMX](../../docs/core_catalog/bindings/documents_yxml.help.lmx#L47) · [Тест на LMX](../../docs/core_catalog/bindings/documents_yxml.help.lmx#L64)

<a id="purpose-configuration"></a>
## Расширения, параметры и ресурсы

Gumbo различает исходное написание тега и нормализованное имя. Срезы строк указывают на байты исходника; результат разбора освобождают с теми настройками, с которыми он создавался.

- `document\markup\gumbo_destroy_output` — Освободить память дерева разбора и ошибок парсера.
- `document\markup\gumbo_get_attribute` — Найти атрибут с заданным именем в векторе `GumboAttribute` и вернуть его либо `NULL`, если атрибута нет.
- `document\markup\gumbo_normalize_svg_tagname` — Исправить регистр имён элементов SVG, которые записываются не только строчными буквами.
- `document\markup\gumbo_normalized_tagname`
- `document\markup\gumbo_string_equals` — Сравнить два `GumboStringPiece`; вернуть `true` при равенстве, иначе `false`.
- `document\markup\gumbo_string_equals_ignore_case` — Сравнить два `GumboStringPiece` без учёта регистра; вернуть `true` при равенстве, иначе `false`.
- `document\markup\gumbo_tag_enum` — Преобразовать имя тега в значение перечисления, допуская прописной и смешанный регистр.
- `document\markup\gumbo_tag_from_original_text` — Извлечь имя тега из `original_text` элемента или токена, убрав символы `</>` и атрибуты и обновив переданный `GumboStringPiece`.
- `document\markup\gumbo_tagn_enum`
- `document\markup\gumbo_vector_index_of`

<a id="example-capi_cafcbfab56552dae"></a>
### Пример: `document\markup\gumbo_string_equals`

Сравнение двух независимых трёхбайтовых срезов с содержимым abc.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_documents_gumbo\capi_cafcbfab56552dae(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `str1` | `GumboStringPiece` с длиной 3 и доступными для чтения байтами `abc`. |
| `str2` | Второй `GumboStringPiece` с длиной 3 и байтами `abc` в отдельно выделенной памяти. |

В проверке примера ожидается: `1`.

[Пример на LMX](../../docs/core_catalog/bindings/documents_gumbo.help.lmx#L46) · [Тест на LMX](../../docs/core_catalog/bindings/documents_gumbo.help.lmx#L63)

[Все группы операторов](../operators.ru.md)
