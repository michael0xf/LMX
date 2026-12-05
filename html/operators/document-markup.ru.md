# Разметка документов

Разметка документов — библиотеки Expat, ezXML, Gumbo, MD4C и yxml.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\markup`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| ezXML | [Справка](../../docs/core_catalog/bindings/documents_ezxml.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L81416) | Разбор XML в деревья с заимствованными строками атрибутов и текста. |
| Gumbo | [Справка](../../docs/core_catalog/bindings/documents_gumbo.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L81827) | Разбор HTML5 и операции над ограниченными строками и векторами. |
| MD4C | [Справка](../../docs/core_catalog/bindings/documents_md4c.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L82083) | Разбор Markdown через синхронные обработчики блоков, фрагментов и текста. |
| yxml | [Справка](../../docs/core_catalog/bindings/documents_yxml.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L82140) | Побайтовый разбор XML с парсером и стеком в памяти вызывающего. |
| Expat | [Справка](../../docs/core_catalog/bindings/xlsxio_expat.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L79775) | Потоковый разбор XML: обработчики получают элементы с атрибутами и текст. |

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

- [`document\markup\XML_ExternalEntityParserCreate`](../../docs/core_catalog/bindings/document.lm2#L82240)
- [`document\markup\XML_Parse`](../../docs/core_catalog/bindings/document.lm2#L82266)
- [`document\markup\XML_Parse64`](../../docs/core_catalog/bindings/document.lm2#L82267)
- [`document\markup\XML_ParseBuffer`](../../docs/core_catalog/bindings/document.lm2#L82268)
- [`document\markup\XML_ParseBuffer64`](../../docs/core_catalog/bindings/document.lm2#L82269)
- [`document\markup\XML_ParserCreate`](../../docs/core_catalog/bindings/document.lm2#L82270)
- [`document\markup\XML_ParserCreateNS`](../../docs/core_catalog/bindings/document.lm2#L82271)
- [`document\markup\XML_ParserCreate_MM`](../../docs/core_catalog/bindings/document.lm2#L82272)
- [`document\markup\XML_ParserFree`](../../docs/core_catalog/bindings/document.lm2#L82273)
- [`document\markup\XML_ParserReset`](../../docs/core_catalog/bindings/document.lm2#L82274)
- [`document\markup\XML_ResumeParser`](../../docs/core_catalog/bindings/document.lm2#L82275)
- [`document\markup\XML_SetReparseDeferralEnabled`](../../docs/core_catalog/bindings/document.lm2#L82308)
- [`document\markup\XML_SetUnparsedEntityDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L82316)
- [`document\markup\XML_StopParser`](../../docs/core_catalog/bindings/document.lm2#L82319)
- [`document\markup\XML_UseParserAsHandlerArg`](../../docs/core_catalog/bindings/document.lm2#L82321)
- [`document\markup\ezxml_parse_fd`](../../docs/core_catalog/bindings/document.lm2#L82332)
- [`document\markup\ezxml_parse_file`](../../docs/core_catalog/bindings/document.lm2#L82333)
- [`document\markup\ezxml_parse_fp`](../../docs/core_catalog/bindings/document.lm2#L82334)
- [`document\markup\ezxml_parse_str`](../../docs/core_catalog/bindings/document.lm2#L82335)
- [`document\markup\gumbo_parse`](../../docs/core_catalog/bindings/document.lm2#L82345) — Разобрать буфер текста UTF-8 в дерево GumboNode.
- [`document\markup\gumbo_parse_with_options`](../../docs/core_catalog/bindings/document.lm2#L82346) — Выполнить `gumbo_parse` с явно заданными параметрами, буфером и длиной.
- [`document\markup\md_parse`](../../docs/core_catalog/bindings/document.lm2#L82354)
- [`document\markup\yxml_parse`](../../docs/core_catalog/bindings/document.lm2#L82357)

<a id="example-capi_30bf1b1fd3228f1f"></a>
### Пример: `document\markup\md_parse`

Разбор трёхбайтового заголовка Markdown # H с callbacks, принимающими каждое событие.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: document\markup\md4c\prepared\md_parse(request := activeRequest)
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

[Пример на LMX](../../docs/core_catalog/bindings/documents_md4c.help.lmx#L65) · [Тест на LMX](../../docs/core_catalog/bindings/documents_md4c.help.lmx#L101)

<a id="purpose-nodes"></a>
## Узлы и обход

Дерево ezXML позволяет найти дочерний элемент или добавить новый. Expat сообщает объявления атрибутов обработчику и предоставляет описание возможностей парсера.

| Аргументы | Назначение и использование |
| --- | --- |
| `xml`, `parser` | Парсер или разобранный документ выбранной библиотеки. Options задаёт конфигурацию Gumbo; её же используют при освобождении output. |
| `name`, `off` | Имя/значение элемента или атрибута ezXML, индекс одноимённого ребёнка и место вставки; off задаёт позицию текста при вставке. |

- [`document\markup\XML_GetFeatureList`](../../docs/core_catalog/bindings/document.lm2#L82254)
- [`document\markup\XML_SetAttlistDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L82278)
- [`document\markup\ezxml_add_child`](../../docs/core_catalog/bindings/document.lm2#L82322)
- [`document\markup\ezxml_child`](../../docs/core_catalog/bindings/document.lm2#L82324)

<a id="purpose-rendering"></a>
## Обработчики, текст и позиции

Обработчики Expat получают события разбора, а запросы позиции и ошибок описывают состояние парсера. ezXML позволяет читать и изменять дерево и выводить XML; md_html преобразует Markdown в HTML.

### Обработчики событий и настройки парсера

| Аргументы | Назначение и использование |
| --- | --- |
| `parser` | Парсер или разобранный документ выбранной библиотеки. Options задаёт конфигурацию Gumbo; её же используют при освобождении output. |
| `handler`, `start`, `end`, `userData`, `encodingHandlerData`, `arg`, `encoding` | Callbacks событий и передаваемое им состояние, кодировка и разделитель namespace-имён Expat. Memsuite задаёт согласованные аллокаторы парсера. |
| `property`, `value`, `activationThresholdBytes`, `maximumAmplificationFactor`, `hash_salt`, `entropy`, `parsing`, `do_nst` | Свойство парсера и его значение, предел усиления данных, hash salt и настройки DTD/пространств имён. ThresholdBytes измеряется в байтах входа. |

- [`document\markup\XML_DefaultCurrent`](../../docs/core_catalog/bindings/document.lm2#L82236)
- [`document\markup\XML_SetAllocTrackerActivationThreshold`](../../docs/core_catalog/bindings/document.lm2#L82276)
- [`document\markup\XML_SetAllocTrackerMaximumAmplification`](../../docs/core_catalog/bindings/document.lm2#L82277)
- [`document\markup\XML_SetBase`](../../docs/core_catalog/bindings/document.lm2#L82279)
- [`document\markup\XML_SetBillionLaughsAttackProtectionActivationThreshold`](../../docs/core_catalog/bindings/document.lm2#L82280)
- [`document\markup\XML_SetBillionLaughsAttackProtectionMaximumAmplification`](../../docs/core_catalog/bindings/document.lm2#L82281)
- [`document\markup\XML_SetCdataSectionHandler`](../../docs/core_catalog/bindings/document.lm2#L82282)
- [`document\markup\XML_SetCharacterDataHandler`](../../docs/core_catalog/bindings/document.lm2#L82283)
- [`document\markup\XML_SetCommentHandler`](../../docs/core_catalog/bindings/document.lm2#L82284)
- [`document\markup\XML_SetDefaultHandler`](../../docs/core_catalog/bindings/document.lm2#L82285)
- [`document\markup\XML_SetDefaultHandlerExpand`](../../docs/core_catalog/bindings/document.lm2#L82286)
- [`document\markup\XML_SetDoctypeDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L82287)
- [`document\markup\XML_SetElementDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L82288)
- [`document\markup\XML_SetElementHandler`](../../docs/core_catalog/bindings/document.lm2#L82289)
- [`document\markup\XML_SetEncoding`](../../docs/core_catalog/bindings/document.lm2#L82290)
- [`document\markup\XML_SetEndCdataSectionHandler`](../../docs/core_catalog/bindings/document.lm2#L82291)
- [`document\markup\XML_SetEndDoctypeDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L82292)
- [`document\markup\XML_SetEndElementHandler`](../../docs/core_catalog/bindings/document.lm2#L82293)
- [`document\markup\XML_SetEndNamespaceDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L82294)
- [`document\markup\XML_SetEntityDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L82295)
- [`document\markup\XML_SetExternalEntityRefHandler`](../../docs/core_catalog/bindings/document.lm2#L82296)
- [`document\markup\XML_SetExternalEntityRefHandlerArg`](../../docs/core_catalog/bindings/document.lm2#L82297)
- [`document\markup\XML_SetHashSalt`](../../docs/core_catalog/bindings/document.lm2#L82298)
- [`document\markup\XML_SetHashSalt16Bytes`](../../docs/core_catalog/bindings/document.lm2#L82299)
- [`document\markup\XML_SetNamespaceDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L82300)
- [`document\markup\XML_SetNotStandaloneHandler`](../../docs/core_catalog/bindings/document.lm2#L82301)
- [`document\markup\XML_SetNotationDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L82302)
- [`document\markup\XML_SetParamEntityParsing`](../../docs/core_catalog/bindings/document.lm2#L82303)
- [`document\markup\XML_SetProcessingInstructionHandler`](../../docs/core_catalog/bindings/document.lm2#L82304)
- [`document\markup\XML_SetPropertyBool`](../../docs/core_catalog/bindings/document.lm2#L82305)
- [`document\markup\XML_SetPropertyDouble`](../../docs/core_catalog/bindings/document.lm2#L82306)
- [`document\markup\XML_SetPropertyUInt64`](../../docs/core_catalog/bindings/document.lm2#L82307)
- [`document\markup\XML_SetReturnNSTriplet`](../../docs/core_catalog/bindings/document.lm2#L82309)
- [`document\markup\XML_SetSkippedEntityHandler`](../../docs/core_catalog/bindings/document.lm2#L82310)
- [`document\markup\XML_SetStartCdataSectionHandler`](../../docs/core_catalog/bindings/document.lm2#L82311)
- [`document\markup\XML_SetStartDoctypeDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L82312)
- [`document\markup\XML_SetStartElementHandler`](../../docs/core_catalog/bindings/document.lm2#L82313)
- [`document\markup\XML_SetStartNamespaceDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L82314)
- [`document\markup\XML_SetUnknownEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L82315)
- [`document\markup\XML_SetUserData`](../../docs/core_catalog/bindings/document.lm2#L82317)
- [`document\markup\XML_SetXmlDeclHandler`](../../docs/core_catalog/bindings/document.lm2#L82318)
- [`document\markup\XML_UseForeignDTD`](../../docs/core_catalog/bindings/document.lm2#L82320)

### Позиции, ошибки и состояние разбора

| Аргументы | Назначение и использование |
| --- | --- |
| `parser` | Парсер или разобранный документ выбранной библиотеки. Options задаёт конфигурацию Gumbo; её же используют при освобождении output. |
| `code`, `status` | Код ошибки для текстового описания либо место для текущего XML_ParsingStatus. |

- [`document\markup\XML_ErrorString`](../../docs/core_catalog/bindings/document.lm2#L82237)
- [`document\markup\XML_ExpatVersion`](../../docs/core_catalog/bindings/document.lm2#L82238)
- [`document\markup\XML_ExpatVersionInfo`](../../docs/core_catalog/bindings/document.lm2#L82239)
- [`document\markup\XML_GetCurrentByteCount`](../../docs/core_catalog/bindings/document.lm2#L82245)
- [`document\markup\XML_GetCurrentByteCount64`](../../docs/core_catalog/bindings/document.lm2#L82246)
- [`document\markup\XML_GetCurrentByteIndex`](../../docs/core_catalog/bindings/document.lm2#L82247)
- [`document\markup\XML_GetCurrentByteIndex64`](../../docs/core_catalog/bindings/document.lm2#L82248)
- [`document\markup\XML_GetCurrentColumnNumber`](../../docs/core_catalog/bindings/document.lm2#L82249)
- [`document\markup\XML_GetCurrentColumnNumber64`](../../docs/core_catalog/bindings/document.lm2#L82250)
- [`document\markup\XML_GetCurrentLineNumber`](../../docs/core_catalog/bindings/document.lm2#L82251)
- [`document\markup\XML_GetCurrentLineNumber64`](../../docs/core_catalog/bindings/document.lm2#L82252)
- [`document\markup\XML_GetErrorCode`](../../docs/core_catalog/bindings/document.lm2#L82253)
- [`document\markup\XML_GetParsingStatus`](../../docs/core_catalog/bindings/document.lm2#L82258)

<a id="example-capi_34b7ef32abb4b031"></a>
#### Пример: `document\markup\XML_GetCurrentLineNumber64`

Разбор трёхстрочного XML-документа и чтение конечного номера строки с нумерацией от 1.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: document\markup\expat\prepared\XML_GetCurrentLineNumber64(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_parser` | Живой `XML_Parser` после успешного полного `XML_Parse` последовательности `<root>`, перевод строки, `<item/>`, перевод строки, `</root>`, без завершающего перевода строки. |

Условия примера:

- Проверьте успешность разбора и сохраняйте парсер живым. Используйте `XML_GetCurrentLineNumber64`.
- Пример владеет парсером и освобождает его через `XML_ParserFree` после запроса. Все callback завершаются во время разбора.

В проверке примера ожидается: `3`.

[Пример на LMX](../../docs/core_catalog/bindings/xlsxio_expat.help.lmx#L47) · [Тест на LMX](../../docs/core_catalog/bindings/xlsxio_expat.help.lmx#L63)

### Буферы и данные парсера

| Аргументы | Назначение и использование |
| --- | --- |
| `parser` | Парсер или разобранный документ выбранной библиотеки. Options задаёт конфигурацию Gumbo; её же используют при освобождении output. |
| `size`, `len` | Порция исходного текста и её длина в байтах; isFinal завершает поток Expat. MD4C передаёт готовые порции HTML в process_output с userdata. |
| `property`, `value`, `ptr`, `offset`, `model` | Память/модель содержимого, выделенная парсером, либо запрашиваемое свойство. Offset получает смещение текущего участка входного контекста. |

- [`document\markup\XML_FreeContentModel`](../../docs/core_catalog/bindings/document.lm2#L82241)
- [`document\markup\XML_GetBase`](../../docs/core_catalog/bindings/document.lm2#L82242)
- [`document\markup\XML_GetBuffer`](../../docs/core_catalog/bindings/document.lm2#L82243)
- [`document\markup\XML_GetBuffer64`](../../docs/core_catalog/bindings/document.lm2#L82244)
- [`document\markup\XML_GetIdAttributeIndex`](../../docs/core_catalog/bindings/document.lm2#L82255)
- [`document\markup\XML_GetInputContext`](../../docs/core_catalog/bindings/document.lm2#L82256)
- [`document\markup\XML_GetInputContext64`](../../docs/core_catalog/bindings/document.lm2#L82257)
- [`document\markup\XML_GetPropertyBool`](../../docs/core_catalog/bindings/document.lm2#L82259)
- [`document\markup\XML_GetPropertyDouble`](../../docs/core_catalog/bindings/document.lm2#L82260)
- [`document\markup\XML_GetPropertyUInt64`](../../docs/core_catalog/bindings/document.lm2#L82261)
- [`document\markup\XML_GetSpecifiedAttributeCount`](../../docs/core_catalog/bindings/document.lm2#L82262)
- [`document\markup\XML_MemFree`](../../docs/core_catalog/bindings/document.lm2#L82263)
- [`document\markup\XML_MemMalloc`](../../docs/core_catalog/bindings/document.lm2#L82264)
- [`document\markup\XML_MemRealloc`](../../docs/core_catalog/bindings/document.lm2#L82265)

### Текст, имена и операции над деревом

| Аргументы | Назначение и использование |
| --- | --- |
| `xml`, `x` | Парсер или разобранный документ выбранной библиотеки. Options задаёт конфигурацию Gumbo; её же используют при освобождении output. |
| `s`, `input`, `input_size`, `userdata`, `process_output` | Порция исходного текста и её длина в байтах; isFinal завершает поток Expat. MD4C передаёт готовые порции HTML в process_output с userdata. |
| `name`, `attr`, `value`, `txt`, `idx`, `off`, `dest`, `target` | Имя/значение элемента или атрибута ezXML, индекс одноимённого ребёнка и место вставки; off задаёт позицию текста при вставке. |

- [`document\markup\ezxml_attr`](../../docs/core_catalog/bindings/document.lm2#L82323)
- [`document\markup\ezxml_cut`](../../docs/core_catalog/bindings/document.lm2#L82325)
- [`document\markup\ezxml_error`](../../docs/core_catalog/bindings/document.lm2#L82326)
- [`document\markup\ezxml_free`](../../docs/core_catalog/bindings/document.lm2#L82327)
- [`document\markup\ezxml_get`](../../docs/core_catalog/bindings/document.lm2#L82328)
- [`document\markup\ezxml_idx`](../../docs/core_catalog/bindings/document.lm2#L82329)
- [`document\markup\ezxml_insert`](../../docs/core_catalog/bindings/document.lm2#L82330)
- [`document\markup\ezxml_new`](../../docs/core_catalog/bindings/document.lm2#L82331)
- [`document\markup\ezxml_pi`](../../docs/core_catalog/bindings/document.lm2#L82336)
- [`document\markup\ezxml_set_attr`](../../docs/core_catalog/bindings/document.lm2#L82337)
- [`document\markup\ezxml_set_flag`](../../docs/core_catalog/bindings/document.lm2#L82338)
- [`document\markup\ezxml_set_txt`](../../docs/core_catalog/bindings/document.lm2#L82339)
- [`document\markup\ezxml_toxml`](../../docs/core_catalog/bindings/document.lm2#L82340)
- [`document\markup\md_html`](../../docs/core_catalog/bindings/document.lm2#L82353)
- [`document\markup\yxml_eof`](../../docs/core_catalog/bindings/document.lm2#L82355)
- [`document\markup\yxml_init`](../../docs/core_catalog/bindings/document.lm2#L82356)
- [`document\markup\yxml_symlen`](../../docs/core_catalog/bindings/document.lm2#L82358)

<a id="example-capi_d40db43917262b03"></a>
#### Пример: `document\markup\ezxml_attr`

Поиск отсутствующего атрибута id у корня без атрибутов и значений по умолчанию из DTD.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: document\markup\ezxml\prepared\ezxml_attr(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `xml` | Живой корень `ezxml`, разобранный из точного доступного для записи XML-буфера `<root/>`. Буфер и корень должны оставаться живыми. |
| `attr` | `"id"` — Имя отсутствующего атрибута. |

В проверке примера ожидается: `1`.

[Пример на LMX](../../docs/core_catalog/bindings/documents_ezxml.help.lmx#L54) · [Тест на LMX](../../docs/core_catalog/bindings/documents_ezxml.help.lmx#L75)

<a id="example-capi_0a12629201f8dfec"></a>
#### Пример: `document\markup\yxml_symlen`

Измерение длины имени корневого элемента сразу после разбора <root>.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: document\markup\yxml\prepared\yxml_symlen(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `x` | Живой `yxml_t`, инициализированный со стеком, достаточным для документа, и остановленный сразу после события `YXML_ELEMSTART` для `<root>`. |
| `s` | Именно `x->elem` из этого события парсера, а не отдельно выделенная копия имени. |

Условия примера:

- Не продвигайте и не уничтожайте парсер до измерения этого заимствованного имени.

В проверке примера ожидается: `4`.

[Пример на LMX](../../docs/core_catalog/bindings/documents_yxml.help.lmx#L49) · [Тест на LMX](../../docs/core_catalog/bindings/documents_yxml.help.lmx#L65)

<a id="purpose-configuration"></a>
## Расширения, параметры и ресурсы

Gumbo различает исходное написание тега и нормализованное имя. Срезы строк указывают на байты исходника; результат разбора освобождают с теми настройками, с которыми он создавался.

| Аргументы | Назначение и использование |
| --- | --- |
| `options`, `output` | Парсер или разобранный документ выбранной библиотеки. Options задаёт конфигурацию Gumbo; её же используют при освобождении output. |
| `tagname`, `str1`, `str2`, `tag`, `name`, `attrs`, `text`, `length` | Имя тега/атрибута или строковый диапазон Gumbo. Вектор содержит элементы разобранного дерева; element выбирает искомое вхождение. |

- [`document\markup\gumbo_destroy_output`](../../docs/core_catalog/bindings/document.lm2#L82341) — Освободить память дерева разбора и ошибок парсера.
- [`document\markup\gumbo_get_attribute`](../../docs/core_catalog/bindings/document.lm2#L82342) — Найти атрибут с заданным именем в векторе `GumboAttribute` и вернуть его либо `NULL`, если атрибута нет.
- [`document\markup\gumbo_normalize_svg_tagname`](../../docs/core_catalog/bindings/document.lm2#L82343) — Исправить регистр имён элементов SVG, которые записываются не только строчными буквами.
- [`document\markup\gumbo_normalized_tagname`](../../docs/core_catalog/bindings/document.lm2#L82344)
- [`document\markup\gumbo_string_equals`](../../docs/core_catalog/bindings/document.lm2#L82347) — Сравнить два `GumboStringPiece`; вернуть `true` при равенстве, иначе `false`.
- [`document\markup\gumbo_string_equals_ignore_case`](../../docs/core_catalog/bindings/document.lm2#L82348) — Сравнить два `GumboStringPiece` без учёта регистра; вернуть `true` при равенстве, иначе `false`.
- [`document\markup\gumbo_tag_enum`](../../docs/core_catalog/bindings/document.lm2#L82349) — Преобразовать имя тега в значение перечисления, допуская прописной и смешанный регистр.
- [`document\markup\gumbo_tag_from_original_text`](../../docs/core_catalog/bindings/document.lm2#L82350) — Извлечь имя тега из `original_text` элемента или токена, убрав символы `</>` и атрибуты и обновив переданный `GumboStringPiece`.
- [`document\markup\gumbo_tagn_enum`](../../docs/core_catalog/bindings/document.lm2#L82351)
- [`document\markup\gumbo_vector_index_of`](../../docs/core_catalog/bindings/document.lm2#L82352)

<a id="example-capi_cafcbfab56552dae"></a>
### Пример: `document\markup\gumbo_string_equals`

Сравнение двух независимых трёхбайтовых срезов с содержимым abc.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: document\markup\gumbo\prepared\gumbo_string_equals(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `str1` | `GumboStringPiece` с длиной 3 и доступными для чтения байтами `abc`. |
| `str2` | Второй `GumboStringPiece` с длиной 3 и байтами `abc` в отдельно выделенной памяти. |

В проверке примера ожидается: `1`.

[Пример на LMX](../../docs/core_catalog/bindings/documents_gumbo.help.lmx#L48) · [Тест на LMX](../../docs/core_catalog/bindings/documents_gumbo.help.lmx#L64)

[Все группы операторов](../operators.ru.md)
