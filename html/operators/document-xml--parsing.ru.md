# Разбор XML и SAX

Разбор XML и SAX — библиотеки Apache APR-util и libxml2.

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\xml`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L107081) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L107336) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

<a id="purpose-parsing"></a>
## Разбор XML и SAX

XML можно разобрать из файла, памяти или потока. Контекст хранит состояние разбора; push-вариант принимает порции, SAX сообщает события, а tree-вариант возвращает документ.

### Создание и настройка парсера

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `parser`, `ctx`, `cur`, `vctxt`, `node` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `enc`, `options`, `size`, `len`, `encoding`, `filename`, `URL`, `fd` | Файл/URI, дескриптор или порция исходных байтов с длиной. Encoding задаёт кодировку, options — режим разбора; terminate завершает push-поток. |
| `sax`, `ioread`, `ioclose`, `ioctx`, `user_data`, `userData`, `handler` | SAX и I/O-обработчики с пользовательским состоянием. Err/warn/serror получают диагностику; ioread/ioclose обслуживают открытый источник. |

- [`document\xml\xml_parser_convert_doc`](../../docs/core_catalog/bindings/document.lm2#L107187) — Преобразовать разобранное дерево в EBCDIC.
- [`document\xml\xml_parser_create`](../../docs/core_catalog/bindings/document.lm2#L107208) — Создать парсер XML.
- [`document\xml\xml_parser_done`](../../docs/core_catalog/bindings/document.lm2#L107198) — Завершить разбор и вернуть результат.
- [`document\xml\xml_parser_feed`](../../docs/core_catalog/bindings/document.lm2#L107119) — Передать входные данные парсеру.
- [`document\xml\xml_parser_geterror`](../../docs/core_catalog/bindings/document.lm2#L107131) — Получить дополнительные сведения об ошибке парсера.
- [`document\xml\xmlAllocParserInputBuffer`](../../docs/core_catalog/bindings/document.lm2#L110888)
- [`document\xml\xmlClearParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L111902)
- [`document\xml\xmlCreateDocParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L112818)
- [`document\xml\xmlCreateFileParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L113653)
- [`document\xml\xmlCreateIOParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L110155)
- [`document\xml\xmlCreateMemoryParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L107541)
- [`document\xml\xmlCreatePushParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L110359)
- [`document\xml\xmlCreateURLParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L107731)
- [`document\xml\xmlCtxtErrMemory`](../../docs/core_catalog/bindings/document.lm2#L111907)
- [`document\xml\xmlCtxtGetDict`](../../docs/core_catalog/bindings/document.lm2#L111922)
- [`document\xml\xmlCtxtGetDocTypeDecl`](../../docs/core_catalog/bindings/document.lm2#L112679)
- [`document\xml\xmlCtxtGetDocument`](../../docs/core_catalog/bindings/document.lm2#L111927)
- [`document\xml\xmlCtxtGetInputPosition`](../../docs/core_catalog/bindings/document.lm2#L108198)
- [`document\xml\xmlCtxtGetInputWindow`](../../docs/core_catalog/bindings/document.lm2#L108182)
- [`document\xml\xmlCtxtGetLastError`](../../docs/core_catalog/bindings/document.lm2#L111655)
- [`document\xml\xmlCtxtGetNode`](../../docs/core_catalog/bindings/document.lm2#L111932)
- [`document\xml\xmlCtxtGetOptions`](../../docs/core_catalog/bindings/document.lm2#L111937)
- [`document\xml\xmlCtxtGetPrivate`](../../docs/core_catalog/bindings/document.lm2#L111942)
- [`document\xml\xmlCtxtGetSaxHandler`](../../docs/core_catalog/bindings/document.lm2#L111947)
- [`document\xml\xmlCtxtGetStandalone`](../../docs/core_catalog/bindings/document.lm2#L111952)
- [`document\xml\xmlCtxtGetStatus`](../../docs/core_catalog/bindings/document.lm2#L111957)
- [`document\xml\xmlCtxtGetUserData`](../../docs/core_catalog/bindings/document.lm2#L111962)
- [`document\xml\xmlCtxtGetVersion`](../../docs/core_catalog/bindings/document.lm2#L111972)
- [`document\xml\xmlCtxtIsHtml`](../../docs/core_catalog/bindings/document.lm2#L111977)
- [`document\xml\xmlCtxtIsInSubset`](../../docs/core_catalog/bindings/document.lm2#L111982)
- [`document\xml\xmlCtxtIsStopped`](../../docs/core_catalog/bindings/document.lm2#L111987)
- [`document\xml\xmlCtxtParseContent`](../../docs/core_catalog/bindings/document.lm2#L109722)
- [`document\xml\xmlCtxtParseDocument`](../../docs/core_catalog/bindings/document.lm2#L112596)
- [`document\xml\xmlCtxtPopInput`](../../docs/core_catalog/bindings/document.lm2#L111992)
- [`document\xml\xmlCtxtPushInput`](../../docs/core_catalog/bindings/document.lm2#L112601)
- [`document\xml\xmlCtxtReadDoc`](../../docs/core_catalog/bindings/document.lm2#L110097)
- [`document\xml\xmlCtxtReadFd`](../../docs/core_catalog/bindings/document.lm2#L108308)
- [`document\xml\xmlCtxtReadFile`](../../docs/core_catalog/bindings/document.lm2#L109709)
- [`document\xml\xmlCtxtReadIO`](../../docs/core_catalog/bindings/document.lm2#L108445)
- [`document\xml\xmlCtxtReadMemory`](../../docs/core_catalog/bindings/document.lm2#L109480)
- [`document\xml\xmlCtxtReset`](../../docs/core_catalog/bindings/document.lm2#L111997)
- [`document\xml\xmlCtxtResetLastError`](../../docs/core_catalog/bindings/document.lm2#L111660)
- [`document\xml\xmlCtxtResetPush`](../../docs/core_catalog/bindings/document.lm2#L109361)
- [`document\xml\xmlCtxtSetCharEncConvImpl`](../../docs/core_catalog/bindings/document.lm2#L108562)
- [`document\xml\xmlCtxtSetDict`](../../docs/core_catalog/bindings/document.lm2#L112253)
- [`document\xml\xmlCtxtSetErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L108545)
- [`document\xml\xmlCtxtSetMaxAmplification`](../../docs/core_catalog/bindings/document.lm2#L110611)
- [`document\xml\xmlCtxtSetOptions`](../../docs/core_catalog/bindings/document.lm2#L107644)
- [`document\xml\xmlCtxtSetPrivate`](../../docs/core_catalog/bindings/document.lm2#L112717)
- [`document\xml\xmlCtxtSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L108586)
- [`document\xml\xmlCtxtSetSaxHandler`](../../docs/core_catalog/bindings/document.lm2#L112751)
- [`document\xml\xmlCtxtUseOptions`](../../docs/core_catalog/bindings/document.lm2#L107649)
- [`document\xml\xmlFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L112007)
- [`document\xml\xmlFreeParserInputBuffer`](../../docs/core_catalog/bindings/document.lm2#L113999)
- [`document\xml\xmlInitGlobals`](../../docs/core_catalog/bindings/document.lm2#L116139)
- [`document\xml\xmlInitNodeInfoSeq`](../../docs/core_catalog/bindings/document.lm2#L115256)
- [`document\xml\xmlInitParser`](../../docs/core_catalog/bindings/document.lm2#L116141)
- [`document\xml\xmlInitParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L112012)
- [`document\xml\xmlInitThreads`](../../docs/core_catalog/bindings/document.lm2#L116143)
- [`document\xml\xmlNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L110732)
- [`document\xml\xmlNewSAXParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L115229)
- [`document\xml\xmlParserInputBufferCreateFd`](../../docs/core_catalog/bindings/document.lm2#L107364)
- [`document\xml\xmlParserInputBufferCreateFile`](../../docs/core_catalog/bindings/document.lm2#L108706)
- [`document\xml\xmlParserInputBufferCreateFilename`](../../docs/core_catalog/bindings/document.lm2#L108673)
- [`document\xml\xmlParserInputBufferCreateFilenameDefault`](../../docs/core_catalog/bindings/document.lm2#L110816)
- [`document\xml\xmlParserInputBufferCreateIO`](../../docs/core_catalog/bindings/document.lm2#L107460)
- [`document\xml\xmlParserInputBufferCreateMem`](../../docs/core_catalog/bindings/document.lm2#L108019)
- [`document\xml\xmlParserInputBufferCreateStatic`](../../docs/core_catalog/bindings/document.lm2#L108024)
- [`document\xml\xmlParserInputBufferGrow`](../../docs/core_catalog/bindings/document.lm2#L107785)
- [`document\xml\xmlParserInputBufferPush`](../../docs/core_catalog/bindings/document.lm2#L108061)
- [`document\xml\xmlParserInputBufferRead`](../../docs/core_catalog/bindings/document.lm2#L107790)
- [`document\xml\xmlParserInputGrow`](../../docs/core_catalog/bindings/document.lm2#L107795)
- [`document\xml\xmlParserInputRead`](../../docs/core_catalog/bindings/document.lm2#L107800)
- [`document\xml\xmlParserInputShrink`](../../docs/core_catalog/bindings/document.lm2#L114004)
- [`document\xml\xmlThrDefParserInputBufferCreateFilenameDefault`](../../docs/core_catalog/bindings/document.lm2#L110836)

### Разбор целого источника и порций

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `doc`, `cur`, `parser` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `URL`, `encoding`, `options`, `size`, `buffer`, `filename`, `fd`, `chunk` | Файл/URI, дескриптор или порция исходных байтов с длиной. Encoding задаёт кодировку, options — режим разбора; terminate завершает push-поток. |
| `sax`, `user_data`, `ioread`, `ioclose`, `ioctx` | SAX и I/O-обработчики с пользовательским состоянием. Err/warn/serror получают диагностику; ioread/ioclose обслуживают открытый источник. |

- [`document\xml\xml_parse_file`](../../docs/core_catalog/bindings/document.lm2#L107146) — Разобрать файл и получить xml_doc.
- [`document\xml\xmlParseBalancedChunkMemory`](../../docs/core_catalog/bindings/document.lm2#L110325)
- [`document\xml\xmlParseBalancedChunkMemoryRecover`](../../docs/core_catalog/bindings/document.lm2#L110001)
- [`document\xml\xmlParseChunk`](../../docs/core_catalog/bindings/document.lm2#L109269)
- [`document\xml\xmlParseDoc`](../../docs/core_catalog/bindings/document.lm2#L112888)
- [`document\xml\xmlParseDocTypeDecl`](../../docs/core_catalog/bindings/document.lm2#L112057)
- [`document\xml\xmlParseDocument`](../../docs/core_catalog/bindings/document.lm2#L112062)
- [`document\xml\xmlParseFile`](../../docs/core_catalog/bindings/document.lm2#L113703)
- [`document\xml\xmlParseMemory`](../../docs/core_catalog/bindings/document.lm2#L107546)
- [`document\xml\xmlReadDoc`](../../docs/core_catalog/bindings/document.lm2#L109735)
- [`document\xml\xmlReadFd`](../../docs/core_catalog/bindings/document.lm2#L107426)
- [`document\xml\xmlReadFile`](../../docs/core_catalog/bindings/document.lm2#L108825)
- [`document\xml\xmlReadIO`](../../docs/core_catalog/bindings/document.lm2#L107476)
- [`document\xml\xmlReadMemory`](../../docs/core_catalog/bindings/document.lm2#L108289)

### События SAX

| Аргументы | Назначение и использование |
| --- | --- |
| `ctx`, `cur`, `elem` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `filename`, `buffer`, `size`, `len`, `URI` | Файл/URI, дескриптор или порция исходных байтов с длиной. Encoding задаёт кодировку, options — режим разбора; terminate завершает push-поток. |
| `sax`, `user_data` | SAX и I/O-обработчики с пользовательским состоянием. Err/warn/serror получают диагностику; ioread/ioclose обслуживают открытый источник. |
| `name`, `data`, `len`, `localname`, `prefix`, `URI`, `publicId`, `systemId` | Данные синтаксического события: имя/namespace, текст и длина либо массив атрибутов/пространств имён с числом элементов. |

- [`document\xml\xmlDefaultSAXHandlerInit`](../../docs/core_catalog/bindings/document.lm2#L116133)
- [`document\xml\xmlSAX2AttributeDecl`](../../docs/core_catalog/bindings/document.lm2#L110018)
- [`document\xml\xmlSAX2CDataBlock`](../../docs/core_catalog/bindings/document.lm2#L108924)
- [`document\xml\xmlSAX2Characters`](../../docs/core_catalog/bindings/document.lm2#L108895)
- [`document\xml\xmlSAX2Comment`](../../docs/core_catalog/bindings/document.lm2#L111887)
- [`document\xml\xmlSAX2ElementDecl`](../../docs/core_catalog/bindings/document.lm2#L109509)
- [`document\xml\xmlSAX2EndDocument`](../../docs/core_catalog/bindings/document.lm2#L111700)
- [`document\xml\xmlSAX2EndElement`](../../docs/core_catalog/bindings/document.lm2#L111800)
- [`document\xml\xmlSAX2EndElementNs`](../../docs/core_catalog/bindings/document.lm2#L111789)
- [`document\xml\xmlSAX2ExternalSubset`](../../docs/core_catalog/bindings/document.lm2#L111828)
- [`document\xml\xmlSAX2GetColumnNumber`](../../docs/core_catalog/bindings/document.lm2#L111705)
- [`document\xml\xmlSAX2GetLineNumber`](../../docs/core_catalog/bindings/document.lm2#L111710)
- [`document\xml\xmlSAX2GetPublicId`](../../docs/core_catalog/bindings/document.lm2#L111715)
- [`document\xml\xmlSAX2GetSystemId`](../../docs/core_catalog/bindings/document.lm2#L111720)
- [`document\xml\xmlSAX2HasExternalSubset`](../../docs/core_catalog/bindings/document.lm2#L111725)
- [`document\xml\xmlSAX2HasInternalSubset`](../../docs/core_catalog/bindings/document.lm2#L111730)
- [`document\xml\xmlSAX2IgnorableWhitespace`](../../docs/core_catalog/bindings/document.lm2#L108900)
- [`document\xml\xmlSAX2InitDefaultSAXHandler`](../../docs/core_catalog/bindings/document.lm2#L107769)
- [`document\xml\xmlSAX2InitHtmlDefaultSAXHandler`](../../docs/core_catalog/bindings/document.lm2#L113989)
- [`document\xml\xmlSAX2InternalSubset`](../../docs/core_catalog/bindings/document.lm2#L111833)
- [`document\xml\xmlSAX2IsStandalone`](../../docs/core_catalog/bindings/document.lm2#L111735)
- [`document\xml\xmlSAX2ProcessingInstruction`](../../docs/core_catalog/bindings/document.lm2#L111876)
- [`document\xml\xmlSAX2Reference`](../../docs/core_catalog/bindings/document.lm2#L111815)
- [`document\xml\xmlSAX2SetDocumentLocator`](../../docs/core_catalog/bindings/document.lm2#L111776)
- [`document\xml\xmlSAX2StartDocument`](../../docs/core_catalog/bindings/document.lm2#L111740)
- [`document\xml\xmlSAX2StartElement`](../../docs/core_catalog/bindings/document.lm2#L111765)
- [`document\xml\xmlSAX2StartElementNs`](../../docs/core_catalog/bindings/document.lm2#L110344)
- [`document\xml\xmlSAXDefaultVersion`](../../docs/core_catalog/bindings/document.lm2#L116084)
- [`document\xml\xmlSAXParseDoc`](../../docs/core_catalog/bindings/document.lm2#L109197)
- [`document\xml\xmlSAXParseFile`](../../docs/core_catalog/bindings/document.lm2#L109209)
- [`document\xml\xmlSAXParseFileWithData`](../../docs/core_catalog/bindings/document.lm2#L109535)
- [`document\xml\xmlSAXParseMemory`](../../docs/core_catalog/bindings/document.lm2#L109282)
- [`document\xml\xmlSAXParseMemoryWithData`](../../docs/core_catalog/bindings/document.lm2#L109329)
- [`document\xml\xmlSAXUserParseFile`](../../docs/core_catalog/bindings/document.lm2#L115241)
- [`document\xml\xmlSAXUserParseMemory`](../../docs/core_catalog/bindings/document.lm2#L109818)
- [`document\xml\xmlSAXVersion`](../../docs/core_catalog/bindings/document.lm2#L107758)

### Разбор частей синтаксиса XML

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `node`, `ctx`, `cur` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `len`, `filename`, `options` | Файл/URI, дескриптор или порция исходных байтов с длиной. Encoding задаёт кодировку, options — режим разбора; terminate завершает push-поток. |
| `name`, `publicId`, `value`, `len`, `systemId`, `data` | Данные синтаксического события: имя/namespace, текст и длина либо массив атрибутов/пространств имён с числом элементов. |

- [`document\xml\xmlCurrentChar`](../../docs/core_catalog/bindings/document.lm2#L112642)
- [`document\xml\xmlNextChar`](../../docs/core_catalog/bindings/document.lm2#L112022)
- [`document\xml\xmlParseAttValue`](../../docs/core_catalog/bindings/document.lm2#L112027)
- [`document\xml\xmlParseAttribute`](../../docs/core_catalog/bindings/document.lm2#L112783)
- [`document\xml\xmlParseAttributeListDecl`](../../docs/core_catalog/bindings/document.lm2#L112032)
- [`document\xml\xmlParseAttributeType`](../../docs/core_catalog/bindings/document.lm2#L112762)
- [`document\xml\xmlParseCDSect`](../../docs/core_catalog/bindings/document.lm2#L112037)
- [`document\xml\xmlParseCharData`](../../docs/core_catalog/bindings/document.lm2#L107573)
- [`document\xml\xmlParseCharEncoding`](../../docs/core_catalog/bindings/document.lm2#L114246)
- [`document\xml\xmlParseCharRef`](../../docs/core_catalog/bindings/document.lm2#L112042)
- [`document\xml\xmlParseComment`](../../docs/core_catalog/bindings/document.lm2#L112047)
- [`document\xml\xmlParseContent`](../../docs/core_catalog/bindings/document.lm2#L112052)
- [`document\xml\xmlParseDefaultDecl`](../../docs/core_catalog/bindings/document.lm2#L112788)
- [`document\xml\xmlParseElement`](../../docs/core_catalog/bindings/document.lm2#L112067)
- [`document\xml\xmlParseElementChildrenContentDecl`](../../docs/core_catalog/bindings/document.lm2#L107617)
- [`document\xml\xmlParseElementContentDecl`](../../docs/core_catalog/bindings/document.lm2#L112666)
- [`document\xml\xmlParseElementDecl`](../../docs/core_catalog/bindings/document.lm2#L112072)
- [`document\xml\xmlParseElementMixedContentDecl`](../../docs/core_catalog/bindings/document.lm2#L107622)
- [`document\xml\xmlParseEncName`](../../docs/core_catalog/bindings/document.lm2#L112077)
- [`document\xml\xmlParseEncodingDecl`](../../docs/core_catalog/bindings/document.lm2#L112082)
- [`document\xml\xmlParseEndTag`](../../docs/core_catalog/bindings/document.lm2#L112087)
- [`document\xml\xmlParseEnumeratedType`](../../docs/core_catalog/bindings/document.lm2#L112767)
- [`document\xml\xmlParseEnumerationType`](../../docs/core_catalog/bindings/document.lm2#L112102)
- [`document\xml\xmlParseExtParsedEnt`](../../docs/core_catalog/bindings/document.lm2#L112107)
- [`document\xml\xmlParseExternalID`](../../docs/core_catalog/bindings/document.lm2#L108960)
- [`document\xml\xmlParseExternalSubset`](../../docs/core_catalog/bindings/document.lm2#L112729)
- [`document\xml\xmlParseInNodeContext`](../../docs/core_catalog/bindings/document.lm2#L109315)
- [`document\xml\xmlParseMarkupDecl`](../../docs/core_catalog/bindings/document.lm2#L112112)
- [`document\xml\xmlParseMisc`](../../docs/core_catalog/bindings/document.lm2#L112117)
- [`document\xml\xmlParseName`](../../docs/core_catalog/bindings/document.lm2#L112122)
- [`document\xml\xmlParseNmtoken`](../../docs/core_catalog/bindings/document.lm2#L112127)
- [`document\xml\xmlParsePEReference`](../../docs/core_catalog/bindings/document.lm2#L112142)
- [`document\xml\xmlParsePI`](../../docs/core_catalog/bindings/document.lm2#L112147)
- [`document\xml\xmlParsePITarget`](../../docs/core_catalog/bindings/document.lm2#L112152)
- [`document\xml\xmlParsePubidLiteral`](../../docs/core_catalog/bindings/document.lm2#L112157)
- [`document\xml\xmlParseReference`](../../docs/core_catalog/bindings/document.lm2#L112162)
- [`document\xml\xmlParseSDDecl`](../../docs/core_catalog/bindings/document.lm2#L112167)
- [`document\xml\xmlParseStartTag`](../../docs/core_catalog/bindings/document.lm2#L112172)
- [`document\xml\xmlParseSystemLiteral`](../../docs/core_catalog/bindings/document.lm2#L112177)
- [`document\xml\xmlParseTextDecl`](../../docs/core_catalog/bindings/document.lm2#L112182)
- [`document\xml\xmlParseURI`](../../docs/core_catalog/bindings/document.lm2#L115282)
- [`document\xml\xmlParseURIRaw`](../../docs/core_catalog/bindings/document.lm2#L107871)
- [`document\xml\xmlParseURIReference`](../../docs/core_catalog/bindings/document.lm2#L115611)
- [`document\xml\xmlParseURISafe`](../../docs/core_catalog/bindings/document.lm2#L115346)
- [`document\xml\xmlParseVersionInfo`](../../docs/core_catalog/bindings/document.lm2#L112187)
- [`document\xml\xmlParseVersionNum`](../../docs/core_catalog/bindings/document.lm2#L112192)
- [`document\xml\xmlParseXMLDecl`](../../docs/core_catalog/bindings/document.lm2#L112197)
- [`document\xml\xmlParserAddNodeInfo`](../../docs/core_catalog/bindings/document.lm2#L112585)
- [`document\xml\xmlParserError`](../../docs/core_catalog/bindings/document.lm2#L108758)
- [`document\xml\xmlParserFindNodeInfo`](../../docs/core_catalog/bindings/document.lm2#L112690)
- [`document\xml\xmlParserFindNodeInfoIndex`](../../docs/core_catalog/bindings/document.lm2#L115267)
- [`document\xml\xmlParserGetDirectory`](../../docs/core_catalog/bindings/document.lm2#L113708)
- [`document\xml\xmlParserHandlePEReference`](../../docs/core_catalog/bindings/document.lm2#L112202)
- [`document\xml\xmlParserPrintFileContext`](../../docs/core_catalog/bindings/document.lm2#L114019)
- [`document\xml\xmlParserPrintFileInfo`](../../docs/core_catalog/bindings/document.lm2#L114024)
- [`document\xml\xmlParserWarning`](../../docs/core_catalog/bindings/document.lm2#L108773)
- [`document\xml\xmlPopInput`](../../docs/core_catalog/bindings/document.lm2#L112207)
- [`document\xml\xmlPushInput`](../../docs/core_catalog/bindings/document.lm2#L112606)
- [`document\xml\xmlSkipBlankChars`](../../docs/core_catalog/bindings/document.lm2#L112227)
- [`document\xml\xmlStringCurrentChar`](../../docs/core_catalog/bindings/document.lm2#L112299)

### Кодировки, входные буферы и параметры

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `cur` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `filename`, `buffer`, `size`, `enc`, `fd`, `len`, `encoding` | Файл/URI, дескриптор или порция исходных байтов с длиной. Encoding задаёт кодировку, options — режим разбора; terminate завершает push-поток. |
| `handler` | SAX и I/O-обработчики с пользовательским состоянием. Err/warn/serror получают диагностику; ioread/ioclose обслуживают открытый источник. |
| `flags`, `input`, `out`, `handler`, `size`, `enc`, `len`, `encoding` | Входной буфер, преобразователь кодировки и настройки парсера. Flags/feature выбирают возможность, limit задаёт соответствующий предел обработки. |

- [`document\xml\xmlByteConsumed`](../../docs/core_catalog/bindings/document.lm2#L111897)
- [`document\xml\xmlCheckLanguageID`](../../docs/core_catalog/bindings/document.lm2#L114173)
- [`document\xml\xmlCheckThreadLocalStorage`](../../docs/core_catalog/bindings/document.lm2#L116097)
- [`document\xml\xmlCleanupGlobals`](../../docs/core_catalog/bindings/document.lm2#L116121)
- [`document\xml\xmlCleanupParser`](../../docs/core_catalog/bindings/document.lm2#L116129)
- [`document\xml\xmlCleanupThreads`](../../docs/core_catalog/bindings/document.lm2#L116131)
- [`document\xml\xmlClearNodeInfoSeq`](../../docs/core_catalog/bindings/document.lm2#L115251)
- [`document\xml\xmlCopyChar`](../../docs/core_catalog/bindings/document.lm2#L107412)
- [`document\xml\xmlCopyCharMultiByte`](../../docs/core_catalog/bindings/document.lm2#L107822)
- [`document\xml\xmlDOMWrapFreeCtxt`](../../docs/core_catalog/bindings/document.lm2#L112002)
- [`document\xml\xmlDOMWrapNewCtxt`](../../docs/core_catalog/bindings/document.lm2#L110697)
- [`document\xml\xmlDllMain`](../../docs/core_catalog/bindings/document.lm2#L110572)
- [`document\xml\xmlFreeInputStream`](../../docs/core_catalog/bindings/document.lm2#L114014)
- [`document\xml\xmlFreeMutex`](../../docs/core_catalog/bindings/document.lm2#L115527)
- [`document\xml\xmlFreeRMutex`](../../docs/core_catalog/bindings/document.lm2#L115532)
- [`document\xml\xmlHasFeature`](../../docs/core_catalog/bindings/document.lm2#L110908)
- [`document\xml\xmlInputSetEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L114046)
- [`document\xml\xmlIsLetter`](../../docs/core_catalog/bindings/document.lm2#L116033)
- [`document\xml\xmlKeepBlanksDefault`](../../docs/core_catalog/bindings/document.lm2#L116072)
- [`document\xml\xmlLineNumbersDefault`](../../docs/core_catalog/bindings/document.lm2#L116074)
- [`document\xml\xmlLockLibrary`](../../docs/core_catalog/bindings/document.lm2#L116147)
- [`document\xml\xmlMutexLock`](../../docs/core_catalog/bindings/document.lm2#L115537)
- [`document\xml\xmlMutexUnlock`](../../docs/core_catalog/bindings/document.lm2#L115542)
- [`document\xml\xmlNewIOInputStream`](../../docs/core_catalog/bindings/document.lm2#L109589)
- [`document\xml\xmlNewInputFromFd`](../../docs/core_catalog/bindings/document.lm2#L108036)
- [`document\xml\xmlNewInputFromFile`](../../docs/core_catalog/bindings/document.lm2#L112552)
- [`document\xml\xmlNewInputFromIO`](../../docs/core_catalog/bindings/document.lm2#L108428)
- [`document\xml\xmlNewInputFromMemory`](../../docs/core_catalog/bindings/document.lm2#L110477)
- [`document\xml\xmlNewInputFromString`](../../docs/core_catalog/bindings/document.lm2#L109625)
- [`document\xml\xmlNewInputFromUrl`](../../docs/core_catalog/bindings/document.lm2#L108745)
- [`document\xml\xmlNewInputStream`](../../docs/core_catalog/bindings/document.lm2#L112017)
- [`document\xml\xmlNewMutex`](../../docs/core_catalog/bindings/document.lm2#L110727)
- [`document\xml\xmlNewRMutex`](../../docs/core_catalog/bindings/document.lm2#L110737)
- [`document\xml\xmlNewStringInputStream`](../../docs/core_catalog/bindings/document.lm2#L112264)
- [`document\xml\xmlPedanticParserDefault`](../../docs/core_catalog/bindings/document.lm2#L116076)
- [`document\xml\xmlRMutexLock`](../../docs/core_catalog/bindings/document.lm2#L115547)
- [`document\xml\xmlRMutexUnlock`](../../docs/core_catalog/bindings/document.lm2#L115552)
- [`document\xml\xmlRecoverDoc`](../../docs/core_catalog/bindings/document.lm2#L112893)
- [`document\xml\xmlRecoverFile`](../../docs/core_catalog/bindings/document.lm2#L113713)
- [`document\xml\xmlRecoverMemory`](../../docs/core_catalog/bindings/document.lm2#L107551)
- [`document\xml\xmlRelaxParserSetFlag`](../../docs/core_catalog/bindings/document.lm2#L107595)
- [`document\xml\xmlRelaxParserSetIncLImit`](../../docs/core_catalog/bindings/document.lm2#L107633)
- [`document\xml\xmlSetupParserForBuffer`](../../docs/core_catalog/bindings/document.lm2#L112276)
- [`document\xml\xmlSplitQName`](../../docs/core_catalog/bindings/document.lm2#L112654)
- [`document\xml\xmlStopParser`](../../docs/core_catalog/bindings/document.lm2#L112232)
- [`document\xml\xmlSwitchEncoding`](../../docs/core_catalog/bindings/document.lm2#L108695)
- [`document\xml\xmlSwitchEncodingName`](../../docs/core_catalog/bindings/document.lm2#L112525)
- [`document\xml\xmlSwitchInputEncoding`](../../docs/core_catalog/bindings/document.lm2#L112618)
- [`document\xml\xmlSwitchToEncoding`](../../docs/core_catalog/bindings/document.lm2#L112563)
- [`document\xml\xmlThrDefGetWarningsDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L116052)
- [`document\xml\xmlThrDefKeepBlanksDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L116056)
- [`document\xml\xmlThrDefLineNumbersDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L116058)
- [`document\xml\xmlThrDefPedanticParserDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L116062)
- [`document\xml\xmlUnlockLibrary`](../../docs/core_catalog/bindings/document.lm2#L116163)

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)
