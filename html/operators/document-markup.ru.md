# Разметка документов

Разметка документов — библиотеки Expat, ezXML, Gumbo, MD4C и yxml.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

| Аргументы | Назначение и использование |
| --- | --- |
| `parser`, `context`, `options` | Парсер или разобранный документ выбранной библиотеки. Options задаёт конфигурацию Gumbo; её же используют при освобождении output. |
| `len`, `isFinal`, `s`, `buffer`, `text`, `size`, `buffer_length`, `userdata` | Порция исходного текста и её длина в байтах; isFinal завершает поток Expat. MD4C передаёт готовые порции HTML в process_output с userdata. |
| `encoding`, `namespaceSeparator`, `handler`, `memsuite` | Callbacks событий и передаваемое им состояние, кодировка и разделитель namespace-имён Expat. Memsuite задаёт согласованные аллокаторы парсера. |

- [`document\markup\XML_ExternalEntityParserCreate`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L829)
- [`document\markup\XML_Parse`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1160)
- [`document\markup\XML_Parse64`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1175)
- [`document\markup\XML_ParseBuffer`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1190)
- [`document\markup\XML_ParseBuffer64`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1204)
- [`document\markup\XML_ParserCreate`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1218)
- [`document\markup\XML_ParserCreateNS`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1230)
- [`document\markup\XML_ParserCreate_MM`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1243)
- [`document\markup\XML_ParserFree`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1257)
- [`document\markup\XML_ParserReset`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1269)
- [`document\markup\XML_ResumeParser`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1282)
- [`document\markup\XML_SetReparseDeferralEnabled`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1717)
- [`document\markup\XML_SetUnparsedEntityDeclHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1822)
- [`document\markup\XML_StopParser`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1861)
- [`document\markup\XML_UseParserAsHandlerArg`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1887)
- [`document\markup\ezxml_parse_fd`](../../docs/core_catalog/bindings/documents_ezxml.lm3#L308)
- [`document\markup\ezxml_parse_file`](../../docs/core_catalog/bindings/documents_ezxml.lm3#L320)
- [`document\markup\ezxml_parse_fp`](../../docs/core_catalog/bindings/documents_ezxml.lm3#L332)
- [`document\markup\ezxml_parse_str`](../../docs/core_catalog/bindings/documents_ezxml.lm3#L344)
- [`document\markup\gumbo_parse`](../../docs/core_catalog/bindings/documents_gumbo.lm3#L167) — Разобрать буфер текста UTF-8 в дерево GumboNode.
- [`document\markup\gumbo_parse_with_options`](../../docs/core_catalog/bindings/documents_gumbo.lm3#L179) — Выполнить `gumbo_parse` с явно заданными параметрами, буфером и длиной.
- [`document\markup\md_parse`](../../docs/core_catalog/bindings/documents_md4c.lm3#L44)
- [`document\markup\yxml_parse`](../../docs/core_catalog/bindings/documents_yxml.lm3#L71)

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

| Аргументы | Назначение и использование |
| --- | --- |
| `xml`, `parser` | Парсер или разобранный документ выбранной библиотеки. Options задаёт конфигурацию Gumbo; её же используют при освобождении output. |
| `name`, `off` | Имя/значение элемента или атрибута ezXML, индекс одноимённого ребёнка и место вставки; off задаёт позицию текста при вставке. |

- [`document\markup\XML_GetFeatureList`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1002)
- [`document\markup\XML_SetAttlistDeclHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1320)
- [`document\markup\ezxml_add_child`](../../docs/core_catalog/bindings/documents_ezxml.lm3#L180)
- [`document\markup\ezxml_child`](../../docs/core_catalog/bindings/documents_ezxml.lm3#L207)

<a id="purpose-rendering"></a>
## Обработчики, текст и позиции

Обработчики Expat получают события разбора, а запросы позиции и ошибок описывают состояние парсера. ezXML позволяет читать и изменять дерево и выводить XML; md_html преобразует Markdown в HTML.

### Обработчики событий и настройки парсера

| Аргументы | Назначение и использование |
| --- | --- |
| `parser` | Парсер или разобранный документ выбранной библиотеки. Options задаёт конфигурацию Gumbo; её же используют при освобождении output. |
| `handler`, `start`, `end`, `userData`, `encodingHandlerData`, `arg`, `encoding` | Callbacks событий и передаваемое им состояние, кодировка и разделитель namespace-имён Expat. Memsuite задаёт согласованные аллокаторы парсера. |
| `property`, `value`, `activationThresholdBytes`, `maximumAmplificationFactor`, `hash_salt`, `entropy`, `parsing`, `do_nst` | Свойство парсера и его значение, предел усиления данных, hash salt и настройки DTD/пространств имён. ThresholdBytes измеряется в байтах входа. |

- [`document\markup\XML_DefaultCurrent`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L783)
- [`document\markup\XML_SetAllocTrackerActivationThreshold`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1294)
- [`document\markup\XML_SetAllocTrackerMaximumAmplification`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1307)
- [`document\markup\XML_SetBase`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1333)
- [`document\markup\XML_SetBillionLaughsAttackProtectionActivationThreshold`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1346)
- [`document\markup\XML_SetBillionLaughsAttackProtectionMaximumAmplification`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1359)
- [`document\markup\XML_SetCdataSectionHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1372)
- [`document\markup\XML_SetCharacterDataHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1386)
- [`document\markup\XML_SetCommentHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1399)
- [`document\markup\XML_SetDefaultHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1412)
- [`document\markup\XML_SetDefaultHandlerExpand`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1425)
- [`document\markup\XML_SetDoctypeDeclHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1438)
- [`document\markup\XML_SetElementDeclHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1452)
- [`document\markup\XML_SetElementHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1465)
- [`document\markup\XML_SetEncoding`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1479)
- [`document\markup\XML_SetEndCdataSectionHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1492)
- [`document\markup\XML_SetEndDoctypeDeclHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1505)
- [`document\markup\XML_SetEndElementHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1518)
- [`document\markup\XML_SetEndNamespaceDeclHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1531)
- [`document\markup\XML_SetEntityDeclHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1544)
- [`document\markup\XML_SetExternalEntityRefHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1557)
- [`document\markup\XML_SetExternalEntityRefHandlerArg`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1570)
- [`document\markup\XML_SetHashSalt`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1583)
- [`document\markup\XML_SetHashSalt16Bytes`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1596)
- [`document\markup\XML_SetNamespaceDeclHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1609)
- [`document\markup\XML_SetNotStandaloneHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1623)
- [`document\markup\XML_SetNotationDeclHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1636)
- [`document\markup\XML_SetParamEntityParsing`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1649)
- [`document\markup\XML_SetProcessingInstructionHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1662)
- [`document\markup\XML_SetPropertyBool`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1675)
- [`document\markup\XML_SetPropertyDouble`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1689)
- [`document\markup\XML_SetPropertyUInt64`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1703)
- [`document\markup\XML_SetReturnNSTriplet`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1730)
- [`document\markup\XML_SetSkippedEntityHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1743)
- [`document\markup\XML_SetStartCdataSectionHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1756)
- [`document\markup\XML_SetStartDoctypeDeclHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1769)
- [`document\markup\XML_SetStartElementHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1782)
- [`document\markup\XML_SetStartNamespaceDeclHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1795)
- [`document\markup\XML_SetUnknownEncodingHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1808)
- [`document\markup\XML_SetUserData`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1835)
- [`document\markup\XML_SetXmlDeclHandler`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1848)
- [`document\markup\XML_UseForeignDTD`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1874)

### Позиции, ошибки и состояние разбора

| Аргументы | Назначение и использование |
| --- | --- |
| `parser` | Парсер или разобранный документ выбранной библиотеки. Options задаёт конфигурацию Gumbo; её же используют при освобождении output. |
| `code`, `status` | Код ошибки для текстового описания либо место для текущего XML_ParsingStatus. |

- [`document\markup\XML_ErrorString`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L795)
- [`document\markup\XML_ExpatVersion`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L807)
- [`document\markup\XML_ExpatVersionInfo`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L818)
- [`document\markup\XML_GetCurrentByteCount`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L894)
- [`document\markup\XML_GetCurrentByteCount64`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L906)
- [`document\markup\XML_GetCurrentByteIndex`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L918)
- [`document\markup\XML_GetCurrentByteIndex64`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L930)
- [`document\markup\XML_GetCurrentColumnNumber`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L942)
- [`document\markup\XML_GetCurrentColumnNumber64`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L954)
- [`document\markup\XML_GetCurrentLineNumber`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L966)
- [`document\markup\XML_GetCurrentLineNumber64`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L978)
- [`document\markup\XML_GetErrorCode`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L990)
- [`document\markup\XML_GetParsingStatus`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1053)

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

| Аргументы | Назначение и использование |
| --- | --- |
| `parser` | Парсер или разобранный документ выбранной библиотеки. Options задаёт конфигурацию Gumbo; её же используют при освобождении output. |
| `size`, `len` | Порция исходного текста и её длина в байтах; isFinal завершает поток Expat. MD4C передаёт готовые порции HTML в process_output с userdata. |
| `property`, `value`, `ptr`, `offset`, `model` | Память/модель содержимого, выделенная парсером, либо запрашиваемое свойство. Offset получает смещение текущего участка входного контекста. |

- [`document\markup\XML_FreeContentModel`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L843)
- [`document\markup\XML_GetBase`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L856)
- [`document\markup\XML_GetBuffer`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L868)
- [`document\markup\XML_GetBuffer64`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L881)
- [`document\markup\XML_GetIdAttributeIndex`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1013)
- [`document\markup\XML_GetInputContext`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1025)
- [`document\markup\XML_GetInputContext64`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1039)
- [`document\markup\XML_GetPropertyBool`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1066)
- [`document\markup\XML_GetPropertyDouble`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1080)
- [`document\markup\XML_GetPropertyUInt64`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1094)
- [`document\markup\XML_GetSpecifiedAttributeCount`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1108)
- [`document\markup\XML_MemFree`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1120)
- [`document\markup\XML_MemMalloc`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1133)
- [`document\markup\XML_MemRealloc`](../../docs/core_catalog/bindings/xlsxio_expat.lm3#L1146)

### Текст, имена и операции над деревом

| Аргументы | Назначение и использование |
| --- | --- |
| `xml`, `x` | Парсер или разобранный документ выбранной библиотеки. Options задаёт конфигурацию Gumbo; её же используют при освобождении output. |
| `s`, `input`, `input_size`, `userdata`, `process_output` | Порция исходного текста и её длина в байтах; isFinal завершает поток Expat. MD4C передаёт готовые порции HTML в process_output с userdata. |
| `name`, `attr`, `value`, `txt`, `idx`, `off`, `dest`, `target` | Имя/значение элемента или атрибута ezXML, индекс одноимённого ребёнка и место вставки; off задаёт позицию текста при вставке. |

- [`document\markup\ezxml_attr`](../../docs/core_catalog/bindings/documents_ezxml.lm3#L194)
- [`document\markup\ezxml_cut`](../../docs/core_catalog/bindings/documents_ezxml.lm3#L220)
- [`document\markup\ezxml_error`](../../docs/core_catalog/bindings/documents_ezxml.lm3#L232)
- [`document\markup\ezxml_free`](../../docs/core_catalog/bindings/documents_ezxml.lm3#L244)
- [`document\markup\ezxml_get`](../../docs/core_catalog/bindings/documents_ezxml.lm3#L256)
- [`document\markup\ezxml_idx`](../../docs/core_catalog/bindings/documents_ezxml.lm3#L269)
- [`document\markup\ezxml_insert`](../../docs/core_catalog/bindings/documents_ezxml.lm3#L282)
- [`document\markup\ezxml_new`](../../docs/core_catalog/bindings/documents_ezxml.lm3#L296)
- [`document\markup\ezxml_pi`](../../docs/core_catalog/bindings/documents_ezxml.lm3#L357)
- [`document\markup\ezxml_set_attr`](../../docs/core_catalog/bindings/documents_ezxml.lm3#L370)
- [`document\markup\ezxml_set_flag`](../../docs/core_catalog/bindings/documents_ezxml.lm3#L384)
- [`document\markup\ezxml_set_txt`](../../docs/core_catalog/bindings/documents_ezxml.lm3#L397)
- [`document\markup\ezxml_toxml`](../../docs/core_catalog/bindings/documents_ezxml.lm3#L410)
- [`document\markup\md_html`](../../docs/core_catalog/bindings/documents_md4c.lm3#L27)
- [`document\markup\yxml_eof`](../../docs/core_catalog/bindings/documents_yxml.lm3#L45)
- [`document\markup\yxml_init`](../../docs/core_catalog/bindings/documents_yxml.lm3#L57)
- [`document\markup\yxml_symlen`](../../docs/core_catalog/bindings/documents_yxml.lm3#L84)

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

| Аргументы | Назначение и использование |
| --- | --- |
| `options`, `output` | Парсер или разобранный документ выбранной библиотеки. Options задаёт конфигурацию Gumbo; её же используют при освобождении output. |
| `tagname`, `str1`, `str2`, `tag`, `name`, `attrs`, `text`, `length` | Имя тега/атрибута или строковый диапазон Gumbo. Вектор содержит элементы разобранного дерева; element выбирает искомое вхождение. |

- [`document\markup\gumbo_destroy_output`](../../docs/core_catalog/bindings/documents_gumbo.lm3#L117) — Освободить память дерева разбора и ошибок парсера.
- [`document\markup\gumbo_get_attribute`](../../docs/core_catalog/bindings/documents_gumbo.lm3#L130) — Найти атрибут с заданным именем в векторе `GumboAttribute` и вернуть его либо `NULL`, если атрибута нет.
- [`document\markup\gumbo_normalize_svg_tagname`](../../docs/core_catalog/bindings/documents_gumbo.lm3#L143) — Исправить регистр имён элементов SVG, которые записываются не только строчными буквами.
- [`document\markup\gumbo_normalized_tagname`](../../docs/core_catalog/bindings/documents_gumbo.lm3#L155)
- [`document\markup\gumbo_string_equals`](../../docs/core_catalog/bindings/documents_gumbo.lm3#L193) — Сравнить два `GumboStringPiece`; вернуть `true` при равенстве, иначе `false`.
- [`document\markup\gumbo_string_equals_ignore_case`](../../docs/core_catalog/bindings/documents_gumbo.lm3#L206) — Сравнить два `GumboStringPiece` без учёта регистра; вернуть `true` при равенстве, иначе `false`.
- [`document\markup\gumbo_tag_enum`](../../docs/core_catalog/bindings/documents_gumbo.lm3#L219) — Преобразовать имя тега в значение перечисления, допуская прописной и смешанный регистр.
- [`document\markup\gumbo_tag_from_original_text`](../../docs/core_catalog/bindings/documents_gumbo.lm3#L231) — Извлечь имя тега из `original_text` элемента или токена, убрав символы `</>` и атрибуты и обновив переданный `GumboStringPiece`.
- [`document\markup\gumbo_tagn_enum`](../../docs/core_catalog/bindings/documents_gumbo.lm3#L243)
- [`document\markup\gumbo_vector_index_of`](../../docs/core_catalog/bindings/documents_gumbo.lm3#L256)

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
