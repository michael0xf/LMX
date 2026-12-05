# Разбор XML и SAX

Разбор XML и SAX — библиотеки Apache APR-util и libxml2.

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\xml`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L118823) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L119102) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

<a id="purpose-parsing"></a>
## Разбор XML и SAX

XML можно разобрать из файла, памяти или потока. Контекст хранит состояние разбора; push-вариант принимает порции, SAX сообщает события, а tree-вариант возвращает документ.

### Создание и настройка парсера

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `parser`, `ctx`, `cur`, `vctxt`, `node` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `enc`, `options`, `size`, `len`, `encoding`, `filename`, `URL`, `fd` | Файл/URI, дескриптор или порция исходных байтов с длиной. Encoding задаёт кодировку, options — режим разбора; terminate завершает push-поток. |
| `sax`, `ioread`, `ioclose`, `ioctx`, `user_data`, `userData`, `handler` | SAX и I/O-обработчики с пользовательским состоянием. Err/warn/serror получают диагностику; ioread/ioclose обслуживают открытый источник. |

- [`document\xml\xml_parser_convert_doc`](../../docs/core_catalog/bindings/document.lm2#L139681) — Преобразовать разобранное дерево в EBCDIC.
- [`document\xml\xml_parser_create`](../../docs/core_catalog/bindings/document.lm2#L139682) — Создать парсер XML.
- [`document\xml\xml_parser_done`](../../docs/core_catalog/bindings/document.lm2#L139683) — Завершить разбор и вернуть результат.
- [`document\xml\xml_parser_feed`](../../docs/core_catalog/bindings/document.lm2#L139684) — Передать входные данные парсеру.
- [`document\xml\xml_parser_geterror`](../../docs/core_catalog/bindings/document.lm2#L139685) — Получить дополнительные сведения об ошибке парсера.
- [`document\xml\xmlAllocParserInputBuffer`](../../docs/core_catalog/bindings/document.lm2#L138645)
- [`document\xml\xmlClearParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L138746)
- [`document\xml\xmlCreateDocParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L138767)
- [`document\xml\xmlCreateFileParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L138771)
- [`document\xml\xmlCreateIOParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L138772)
- [`document\xml\xmlCreateMemoryParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L138774)
- [`document\xml\xmlCreatePushParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L138775)
- [`document\xml\xmlCreateURLParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L138777)
- [`document\xml\xmlCtxtErrMemory`](../../docs/core_catalog/bindings/document.lm2#L138778)
- [`document\xml\xmlCtxtGetDict`](../../docs/core_catalog/bindings/document.lm2#L138781)
- [`document\xml\xmlCtxtGetDocTypeDecl`](../../docs/core_catalog/bindings/document.lm2#L138782)
- [`document\xml\xmlCtxtGetDocument`](../../docs/core_catalog/bindings/document.lm2#L138783)
- [`document\xml\xmlCtxtGetInputPosition`](../../docs/core_catalog/bindings/document.lm2#L138784)
- [`document\xml\xmlCtxtGetInputWindow`](../../docs/core_catalog/bindings/document.lm2#L138785)
- [`document\xml\xmlCtxtGetLastError`](../../docs/core_catalog/bindings/document.lm2#L138786)
- [`document\xml\xmlCtxtGetNode`](../../docs/core_catalog/bindings/document.lm2#L138787)
- [`document\xml\xmlCtxtGetOptions`](../../docs/core_catalog/bindings/document.lm2#L138788)
- [`document\xml\xmlCtxtGetPrivate`](../../docs/core_catalog/bindings/document.lm2#L138789)
- [`document\xml\xmlCtxtGetSaxHandler`](../../docs/core_catalog/bindings/document.lm2#L138790)
- [`document\xml\xmlCtxtGetStandalone`](../../docs/core_catalog/bindings/document.lm2#L138791)
- [`document\xml\xmlCtxtGetStatus`](../../docs/core_catalog/bindings/document.lm2#L138792)
- [`document\xml\xmlCtxtGetUserData`](../../docs/core_catalog/bindings/document.lm2#L138793)
- [`document\xml\xmlCtxtGetVersion`](../../docs/core_catalog/bindings/document.lm2#L138795)
- [`document\xml\xmlCtxtIsHtml`](../../docs/core_catalog/bindings/document.lm2#L138796)
- [`document\xml\xmlCtxtIsInSubset`](../../docs/core_catalog/bindings/document.lm2#L138797)
- [`document\xml\xmlCtxtIsStopped`](../../docs/core_catalog/bindings/document.lm2#L138798)
- [`document\xml\xmlCtxtParseContent`](../../docs/core_catalog/bindings/document.lm2#L138799)
- [`document\xml\xmlCtxtParseDocument`](../../docs/core_catalog/bindings/document.lm2#L138800)
- [`document\xml\xmlCtxtPopInput`](../../docs/core_catalog/bindings/document.lm2#L138802)
- [`document\xml\xmlCtxtPushInput`](../../docs/core_catalog/bindings/document.lm2#L138803)
- [`document\xml\xmlCtxtReadDoc`](../../docs/core_catalog/bindings/document.lm2#L138804)
- [`document\xml\xmlCtxtReadFd`](../../docs/core_catalog/bindings/document.lm2#L138805)
- [`document\xml\xmlCtxtReadFile`](../../docs/core_catalog/bindings/document.lm2#L138806)
- [`document\xml\xmlCtxtReadIO`](../../docs/core_catalog/bindings/document.lm2#L138807)
- [`document\xml\xmlCtxtReadMemory`](../../docs/core_catalog/bindings/document.lm2#L138808)
- [`document\xml\xmlCtxtReset`](../../docs/core_catalog/bindings/document.lm2#L138809)
- [`document\xml\xmlCtxtResetLastError`](../../docs/core_catalog/bindings/document.lm2#L138810)
- [`document\xml\xmlCtxtResetPush`](../../docs/core_catalog/bindings/document.lm2#L138811)
- [`document\xml\xmlCtxtSetCharEncConvImpl`](../../docs/core_catalog/bindings/document.lm2#L138813)
- [`document\xml\xmlCtxtSetDict`](../../docs/core_catalog/bindings/document.lm2#L138814)
- [`document\xml\xmlCtxtSetErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L138815)
- [`document\xml\xmlCtxtSetMaxAmplification`](../../docs/core_catalog/bindings/document.lm2#L138816)
- [`document\xml\xmlCtxtSetOptions`](../../docs/core_catalog/bindings/document.lm2#L138817)
- [`document\xml\xmlCtxtSetPrivate`](../../docs/core_catalog/bindings/document.lm2#L138818)
- [`document\xml\xmlCtxtSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L138819)
- [`document\xml\xmlCtxtSetSaxHandler`](../../docs/core_catalog/bindings/document.lm2#L138820)
- [`document\xml\xmlCtxtUseOptions`](../../docs/core_catalog/bindings/document.lm2#L138821)
- [`document\xml\xmlFreeParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L138906)
- [`document\xml\xmlFreeParserInputBuffer`](../../docs/core_catalog/bindings/document.lm2#L138907)
- [`document\xml\xmlInitGlobals`](../../docs/core_catalog/bindings/document.lm2#L138989)
- [`document\xml\xmlInitNodeInfoSeq`](../../docs/core_catalog/bindings/document.lm2#L138991)
- [`document\xml\xmlInitParser`](../../docs/core_catalog/bindings/document.lm2#L138992)
- [`document\xml\xmlInitParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L138993)
- [`document\xml\xmlInitThreads`](../../docs/core_catalog/bindings/document.lm2#L138994)
- [`document\xml\xmlNewParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L139125)
- [`document\xml\xmlNewSAXParserCtxt`](../../docs/core_catalog/bindings/document.lm2#L139129)
- [`document\xml\xmlParserInputBufferCreateFd`](../../docs/core_catalog/bindings/document.lm2#L139251)
- [`document\xml\xmlParserInputBufferCreateFile`](../../docs/core_catalog/bindings/document.lm2#L139252)
- [`document\xml\xmlParserInputBufferCreateFilename`](../../docs/core_catalog/bindings/document.lm2#L139253)
- [`document\xml\xmlParserInputBufferCreateFilenameDefault`](../../docs/core_catalog/bindings/document.lm2#L139254)
- [`document\xml\xmlParserInputBufferCreateIO`](../../docs/core_catalog/bindings/document.lm2#L139255)
- [`document\xml\xmlParserInputBufferCreateMem`](../../docs/core_catalog/bindings/document.lm2#L139256)
- [`document\xml\xmlParserInputBufferCreateStatic`](../../docs/core_catalog/bindings/document.lm2#L139257)
- [`document\xml\xmlParserInputBufferGrow`](../../docs/core_catalog/bindings/document.lm2#L139258)
- [`document\xml\xmlParserInputBufferPush`](../../docs/core_catalog/bindings/document.lm2#L139259)
- [`document\xml\xmlParserInputBufferRead`](../../docs/core_catalog/bindings/document.lm2#L139260)
- [`document\xml\xmlParserInputGrow`](../../docs/core_catalog/bindings/document.lm2#L139261)
- [`document\xml\xmlParserInputRead`](../../docs/core_catalog/bindings/document.lm2#L139262)
- [`document\xml\xmlParserInputShrink`](../../docs/core_catalog/bindings/document.lm2#L139263)
- [`document\xml\xmlThrDefParserInputBufferCreateFilenameDefault`](../../docs/core_catalog/bindings/document.lm2#L139609)

### Разбор целого источника и порций

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `doc`, `cur`, `parser` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `URL`, `encoding`, `options`, `size`, `buffer`, `filename`, `fd`, `chunk` | Файл/URI, дескриптор или порция исходных байтов с длиной. Encoding задаёт кодировку, options — режим разбора; terminate завершает push-поток. |
| `sax`, `user_data`, `ioread`, `ioclose`, `ioctx` | SAX и I/O-обработчики с пользовательским состоянием. Err/warn/serror получают диагностику; ioread/ioclose обслуживают открытый источник. |

- [`document\xml\xml_parse_file`](../../docs/core_catalog/bindings/document.lm2#L139680) — Разобрать файл и получить xml_doc.
- [`document\xml\xmlParseBalancedChunkMemory`](../../docs/core_catalog/bindings/document.lm2#L139186)
- [`document\xml\xmlParseBalancedChunkMemoryRecover`](../../docs/core_catalog/bindings/document.lm2#L139187)
- [`document\xml\xmlParseChunk`](../../docs/core_catalog/bindings/document.lm2#L139193)
- [`document\xml\xmlParseDoc`](../../docs/core_catalog/bindings/document.lm2#L139199)
- [`document\xml\xmlParseDocTypeDecl`](../../docs/core_catalog/bindings/document.lm2#L139200)
- [`document\xml\xmlParseDocument`](../../docs/core_catalog/bindings/document.lm2#L139201)
- [`document\xml\xmlParseFile`](../../docs/core_catalog/bindings/document.lm2#L139220)
- [`document\xml\xmlParseMemory`](../../docs/core_catalog/bindings/document.lm2#L139223)
- [`document\xml\xmlReadDoc`](../../docs/core_catalog/bindings/document.lm2#L139287)
- [`document\xml\xmlReadFd`](../../docs/core_catalog/bindings/document.lm2#L139288)
- [`document\xml\xmlReadFile`](../../docs/core_catalog/bindings/document.lm2#L139289)
- [`document\xml\xmlReadIO`](../../docs/core_catalog/bindings/document.lm2#L139290)
- [`document\xml\xmlReadMemory`](../../docs/core_catalog/bindings/document.lm2#L139291)

### События SAX

| Аргументы | Назначение и использование |
| --- | --- |
| `ctx`, `cur`, `elem` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `filename`, `buffer`, `size`, `len`, `URI` | Файл/URI, дескриптор или порция исходных байтов с длиной. Encoding задаёт кодировку, options — режим разбора; terminate завершает push-поток. |
| `sax`, `user_data` | SAX и I/O-обработчики с пользовательским состоянием. Err/warn/serror получают диагностику; ioread/ioclose обслуживают открытый источник. |
| `name`, `data`, `len`, `localname`, `prefix`, `URI`, `publicId`, `systemId` | Данные синтаксического события: имя/namespace, текст и длина либо массив атрибутов/пространств имён с числом элементов. |

- [`document\xml\xmlDefaultSAXHandlerInit`](../../docs/core_catalog/bindings/document.lm2#L138842)
- [`document\xml\xmlSAX2AttributeDecl`](../../docs/core_catalog/bindings/document.lm2#L139335)
- [`document\xml\xmlSAX2CDataBlock`](../../docs/core_catalog/bindings/document.lm2#L139336)
- [`document\xml\xmlSAX2Characters`](../../docs/core_catalog/bindings/document.lm2#L139337)
- [`document\xml\xmlSAX2Comment`](../../docs/core_catalog/bindings/document.lm2#L139338)
- [`document\xml\xmlSAX2ElementDecl`](../../docs/core_catalog/bindings/document.lm2#L139339)
- [`document\xml\xmlSAX2EndDocument`](../../docs/core_catalog/bindings/document.lm2#L139340)
- [`document\xml\xmlSAX2EndElement`](../../docs/core_catalog/bindings/document.lm2#L139341)
- [`document\xml\xmlSAX2EndElementNs`](../../docs/core_catalog/bindings/document.lm2#L139342)
- [`document\xml\xmlSAX2ExternalSubset`](../../docs/core_catalog/bindings/document.lm2#L139344)
- [`document\xml\xmlSAX2GetColumnNumber`](../../docs/core_catalog/bindings/document.lm2#L139345)
- [`document\xml\xmlSAX2GetLineNumber`](../../docs/core_catalog/bindings/document.lm2#L139347)
- [`document\xml\xmlSAX2GetPublicId`](../../docs/core_catalog/bindings/document.lm2#L139349)
- [`document\xml\xmlSAX2GetSystemId`](../../docs/core_catalog/bindings/document.lm2#L139350)
- [`document\xml\xmlSAX2HasExternalSubset`](../../docs/core_catalog/bindings/document.lm2#L139351)
- [`document\xml\xmlSAX2HasInternalSubset`](../../docs/core_catalog/bindings/document.lm2#L139352)
- [`document\xml\xmlSAX2IgnorableWhitespace`](../../docs/core_catalog/bindings/document.lm2#L139353)
- [`document\xml\xmlSAX2InitDefaultSAXHandler`](../../docs/core_catalog/bindings/document.lm2#L139354)
- [`document\xml\xmlSAX2InitHtmlDefaultSAXHandler`](../../docs/core_catalog/bindings/document.lm2#L139355)
- [`document\xml\xmlSAX2InternalSubset`](../../docs/core_catalog/bindings/document.lm2#L139356)
- [`document\xml\xmlSAX2IsStandalone`](../../docs/core_catalog/bindings/document.lm2#L139357)
- [`document\xml\xmlSAX2ProcessingInstruction`](../../docs/core_catalog/bindings/document.lm2#L139359)
- [`document\xml\xmlSAX2Reference`](../../docs/core_catalog/bindings/document.lm2#L139360)
- [`document\xml\xmlSAX2SetDocumentLocator`](../../docs/core_catalog/bindings/document.lm2#L139362)
- [`document\xml\xmlSAX2StartDocument`](../../docs/core_catalog/bindings/document.lm2#L139363)
- [`document\xml\xmlSAX2StartElement`](../../docs/core_catalog/bindings/document.lm2#L139364)
- [`document\xml\xmlSAX2StartElementNs`](../../docs/core_catalog/bindings/document.lm2#L139365)
- [`document\xml\xmlSAXDefaultVersion`](../../docs/core_catalog/bindings/document.lm2#L139367)
- [`document\xml\xmlSAXParseDoc`](../../docs/core_catalog/bindings/document.lm2#L139369)
- [`document\xml\xmlSAXParseFile`](../../docs/core_catalog/bindings/document.lm2#L139371)
- [`document\xml\xmlSAXParseFileWithData`](../../docs/core_catalog/bindings/document.lm2#L139372)
- [`document\xml\xmlSAXParseMemory`](../../docs/core_catalog/bindings/document.lm2#L139373)
- [`document\xml\xmlSAXParseMemoryWithData`](../../docs/core_catalog/bindings/document.lm2#L139374)
- [`document\xml\xmlSAXUserParseFile`](../../docs/core_catalog/bindings/document.lm2#L139375)
- [`document\xml\xmlSAXUserParseMemory`](../../docs/core_catalog/bindings/document.lm2#L139376)
- [`document\xml\xmlSAXVersion`](../../docs/core_catalog/bindings/document.lm2#L139377)

### Разбор частей синтаксиса XML

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `node`, `ctx`, `cur` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `len`, `filename`, `options` | Файл/URI, дескриптор или порция исходных байтов с длиной. Encoding задаёт кодировку, options — режим разбора; terminate завершает push-поток. |
| `name`, `publicId`, `value`, `len`, `systemId`, `data` | Данные синтаксического события: имя/namespace, текст и длина либо массив атрибутов/пространств имён с числом элементов. |

- [`document\xml\xmlCurrentChar`](../../docs/core_catalog/bindings/document.lm2#L138824)
- [`document\xml\xmlNextChar`](../../docs/core_catalog/bindings/document.lm2#L139143)
- [`document\xml\xmlParseAttValue`](../../docs/core_catalog/bindings/document.lm2#L139182)
- [`document\xml\xmlParseAttribute`](../../docs/core_catalog/bindings/document.lm2#L139183)
- [`document\xml\xmlParseAttributeListDecl`](../../docs/core_catalog/bindings/document.lm2#L139184)
- [`document\xml\xmlParseAttributeType`](../../docs/core_catalog/bindings/document.lm2#L139185)
- [`document\xml\xmlParseCDSect`](../../docs/core_catalog/bindings/document.lm2#L139188)
- [`document\xml\xmlParseCharData`](../../docs/core_catalog/bindings/document.lm2#L139190)
- [`document\xml\xmlParseCharEncoding`](../../docs/core_catalog/bindings/document.lm2#L139191)
- [`document\xml\xmlParseCharRef`](../../docs/core_catalog/bindings/document.lm2#L139192)
- [`document\xml\xmlParseComment`](../../docs/core_catalog/bindings/document.lm2#L139194)
- [`document\xml\xmlParseContent`](../../docs/core_catalog/bindings/document.lm2#L139195)
- [`document\xml\xmlParseDefaultDecl`](../../docs/core_catalog/bindings/document.lm2#L139198)
- [`document\xml\xmlParseElement`](../../docs/core_catalog/bindings/document.lm2#L139202)
- [`document\xml\xmlParseElementChildrenContentDecl`](../../docs/core_catalog/bindings/document.lm2#L139203)
- [`document\xml\xmlParseElementContentDecl`](../../docs/core_catalog/bindings/document.lm2#L139204)
- [`document\xml\xmlParseElementDecl`](../../docs/core_catalog/bindings/document.lm2#L139205)
- [`document\xml\xmlParseElementMixedContentDecl`](../../docs/core_catalog/bindings/document.lm2#L139206)
- [`document\xml\xmlParseEncName`](../../docs/core_catalog/bindings/document.lm2#L139207)
- [`document\xml\xmlParseEncodingDecl`](../../docs/core_catalog/bindings/document.lm2#L139208)
- [`document\xml\xmlParseEndTag`](../../docs/core_catalog/bindings/document.lm2#L139209)
- [`document\xml\xmlParseEnumeratedType`](../../docs/core_catalog/bindings/document.lm2#L139214)
- [`document\xml\xmlParseEnumerationType`](../../docs/core_catalog/bindings/document.lm2#L139215)
- [`document\xml\xmlParseExtParsedEnt`](../../docs/core_catalog/bindings/document.lm2#L139216)
- [`document\xml\xmlParseExternalID`](../../docs/core_catalog/bindings/document.lm2#L139218)
- [`document\xml\xmlParseExternalSubset`](../../docs/core_catalog/bindings/document.lm2#L139219)
- [`document\xml\xmlParseInNodeContext`](../../docs/core_catalog/bindings/document.lm2#L139221)
- [`document\xml\xmlParseMarkupDecl`](../../docs/core_catalog/bindings/document.lm2#L139222)
- [`document\xml\xmlParseMisc`](../../docs/core_catalog/bindings/document.lm2#L139224)
- [`document\xml\xmlParseName`](../../docs/core_catalog/bindings/document.lm2#L139225)
- [`document\xml\xmlParseNmtoken`](../../docs/core_catalog/bindings/document.lm2#L139226)
- [`document\xml\xmlParsePEReference`](../../docs/core_catalog/bindings/document.lm2#L139229)
- [`document\xml\xmlParsePI`](../../docs/core_catalog/bindings/document.lm2#L139230)
- [`document\xml\xmlParsePITarget`](../../docs/core_catalog/bindings/document.lm2#L139231)
- [`document\xml\xmlParsePubidLiteral`](../../docs/core_catalog/bindings/document.lm2#L139232)
- [`document\xml\xmlParseReference`](../../docs/core_catalog/bindings/document.lm2#L139233)
- [`document\xml\xmlParseSDDecl`](../../docs/core_catalog/bindings/document.lm2#L139234)
- [`document\xml\xmlParseStartTag`](../../docs/core_catalog/bindings/document.lm2#L139235)
- [`document\xml\xmlParseSystemLiteral`](../../docs/core_catalog/bindings/document.lm2#L139236)
- [`document\xml\xmlParseTextDecl`](../../docs/core_catalog/bindings/document.lm2#L139237)
- [`document\xml\xmlParseURI`](../../docs/core_catalog/bindings/document.lm2#L139238)
- [`document\xml\xmlParseURIRaw`](../../docs/core_catalog/bindings/document.lm2#L139239)
- [`document\xml\xmlParseURIReference`](../../docs/core_catalog/bindings/document.lm2#L139240)
- [`document\xml\xmlParseURISafe`](../../docs/core_catalog/bindings/document.lm2#L139241)
- [`document\xml\xmlParseVersionInfo`](../../docs/core_catalog/bindings/document.lm2#L139242)
- [`document\xml\xmlParseVersionNum`](../../docs/core_catalog/bindings/document.lm2#L139243)
- [`document\xml\xmlParseXMLDecl`](../../docs/core_catalog/bindings/document.lm2#L139244)
- [`document\xml\xmlParserAddNodeInfo`](../../docs/core_catalog/bindings/document.lm2#L139245)
- [`document\xml\xmlParserError`](../../docs/core_catalog/bindings/document.lm2#L139246)
- [`document\xml\xmlParserFindNodeInfo`](../../docs/core_catalog/bindings/document.lm2#L139247)
- [`document\xml\xmlParserFindNodeInfoIndex`](../../docs/core_catalog/bindings/document.lm2#L139248)
- [`document\xml\xmlParserGetDirectory`](../../docs/core_catalog/bindings/document.lm2#L139249)
- [`document\xml\xmlParserHandlePEReference`](../../docs/core_catalog/bindings/document.lm2#L139250)
- [`document\xml\xmlParserPrintFileContext`](../../docs/core_catalog/bindings/document.lm2#L139264)
- [`document\xml\xmlParserPrintFileInfo`](../../docs/core_catalog/bindings/document.lm2#L139265)
- [`document\xml\xmlParserWarning`](../../docs/core_catalog/bindings/document.lm2#L139268)
- [`document\xml\xmlPopInput`](../../docs/core_catalog/bindings/document.lm2#L139279)
- [`document\xml\xmlPushInput`](../../docs/core_catalog/bindings/document.lm2#L139284)
- [`document\xml\xmlSkipBlankChars`](../../docs/core_catalog/bindings/document.lm2#L139411)
- [`document\xml\xmlStringCurrentChar`](../../docs/core_catalog/bindings/document.lm2#L139433)

### Кодировки, входные буферы и параметры

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `cur` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `filename`, `buffer`, `size`, `enc`, `fd`, `len`, `encoding` | Файл/URI, дескриптор или порция исходных байтов с длиной. Encoding задаёт кодировку, options — режим разбора; terminate завершает push-поток. |
| `handler` | SAX и I/O-обработчики с пользовательским состоянием. Err/warn/serror получают диагностику; ioread/ioclose обслуживают открытый источник. |
| `flags`, `input`, `out`, `handler`, `size`, `enc`, `len`, `encoding` | Входной буфер, преобразователь кодировки и настройки парсера. Flags/feature выбирают возможность, limit задаёт соответствующий предел обработки. |

- [`document\xml\xmlByteConsumed`](../../docs/core_catalog/bindings/document.lm2#L138695)
- [`document\xml\xmlCheckLanguageID`](../../docs/core_catalog/bindings/document.lm2#L138732)
- [`document\xml\xmlCheckThreadLocalStorage`](../../docs/core_catalog/bindings/document.lm2#L138733)
- [`document\xml\xmlCleanupGlobals`](../../docs/core_catalog/bindings/document.lm2#L138739)
- [`document\xml\xmlCleanupParser`](../../docs/core_catalog/bindings/document.lm2#L138743)
- [`document\xml\xmlCleanupThreads`](../../docs/core_catalog/bindings/document.lm2#L138744)
- [`document\xml\xmlClearNodeInfoSeq`](../../docs/core_catalog/bindings/document.lm2#L138745)
- [`document\xml\xmlCopyChar`](../../docs/core_catalog/bindings/document.lm2#L138749)
- [`document\xml\xmlCopyCharMultiByte`](../../docs/core_catalog/bindings/document.lm2#L138750)
- [`document\xml\xmlDOMWrapFreeCtxt`](../../docs/core_catalog/bindings/document.lm2#L138827)
- [`document\xml\xmlDOMWrapNewCtxt`](../../docs/core_catalog/bindings/document.lm2#L138828)
- [`document\xml\xmlDllMain`](../../docs/core_catalog/bindings/document.lm2#L138858)
- [`document\xml\xmlFreeInputStream`](../../docs/core_catalog/bindings/document.lm2#L138899)
- [`document\xml\xmlFreeMutex`](../../docs/core_catalog/bindings/document.lm2#L138900)
- [`document\xml\xmlFreeRMutex`](../../docs/core_catalog/bindings/document.lm2#L138912)
- [`document\xml\xmlHasFeature`](../../docs/core_catalog/bindings/document.lm2#L138950)
- [`document\xml\xmlInputSetEncodingHandler`](../../docs/core_catalog/bindings/document.lm2#L138997)
- [`document\xml\xmlIsLetter`](../../docs/core_catalog/bindings/document.lm2#L139007)
- [`document\xml\xmlKeepBlanksDefault`](../../docs/core_catalog/bindings/document.lm2#L139013)
- [`document\xml\xmlLineNumbersDefault`](../../docs/core_catalog/bindings/document.lm2#L139015)
- [`document\xml\xmlLockLibrary`](../../docs/core_catalog/bindings/document.lm2#L139047)
- [`document\xml\xmlMutexLock`](../../docs/core_catalog/bindings/document.lm2#L139069)
- [`document\xml\xmlMutexUnlock`](../../docs/core_catalog/bindings/document.lm2#L139070)
- [`document\xml\xmlNewIOInputStream`](../../docs/core_catalog/bindings/document.lm2#L139110)
- [`document\xml\xmlNewInputFromFd`](../../docs/core_catalog/bindings/document.lm2#L139111)
- [`document\xml\xmlNewInputFromFile`](../../docs/core_catalog/bindings/document.lm2#L139112)
- [`document\xml\xmlNewInputFromIO`](../../docs/core_catalog/bindings/document.lm2#L139113)
- [`document\xml\xmlNewInputFromMemory`](../../docs/core_catalog/bindings/document.lm2#L139114)
- [`document\xml\xmlNewInputFromString`](../../docs/core_catalog/bindings/document.lm2#L139115)
- [`document\xml\xmlNewInputFromUrl`](../../docs/core_catalog/bindings/document.lm2#L139116)
- [`document\xml\xmlNewInputStream`](../../docs/core_catalog/bindings/document.lm2#L139117)
- [`document\xml\xmlNewMutex`](../../docs/core_catalog/bindings/document.lm2#L139118)
- [`document\xml\xmlNewRMutex`](../../docs/core_catalog/bindings/document.lm2#L139127)
- [`document\xml\xmlNewStringInputStream`](../../docs/core_catalog/bindings/document.lm2#L139130)
- [`document\xml\xmlPedanticParserDefault`](../../docs/core_catalog/bindings/document.lm2#L139278)
- [`document\xml\xmlRMutexLock`](../../docs/core_catalog/bindings/document.lm2#L139285)
- [`document\xml\xmlRMutexUnlock`](../../docs/core_catalog/bindings/document.lm2#L139286)
- [`document\xml\xmlRecoverDoc`](../../docs/core_catalog/bindings/document.lm2#L139306)
- [`document\xml\xmlRecoverFile`](../../docs/core_catalog/bindings/document.lm2#L139307)
- [`document\xml\xmlRecoverMemory`](../../docs/core_catalog/bindings/document.lm2#L139308)
- [`document\xml\xmlRelaxParserSetFlag`](../../docs/core_catalog/bindings/document.lm2#L139327)
- [`document\xml\xmlRelaxParserSetIncLImit`](../../docs/core_catalog/bindings/document.lm2#L139328)
- [`document\xml\xmlSetupParserForBuffer`](../../docs/core_catalog/bindings/document.lm2#L139410)
- [`document\xml\xmlSplitQName`](../../docs/core_catalog/bindings/document.lm2#L139413)
- [`document\xml\xmlStopParser`](../../docs/core_catalog/bindings/document.lm2#L139417)
- [`document\xml\xmlSwitchEncoding`](../../docs/core_catalog/bindings/document.lm2#L139447)
- [`document\xml\xmlSwitchEncodingName`](../../docs/core_catalog/bindings/document.lm2#L139448)
- [`document\xml\xmlSwitchInputEncoding`](../../docs/core_catalog/bindings/document.lm2#L139449)
- [`document\xml\xmlSwitchToEncoding`](../../docs/core_catalog/bindings/document.lm2#L139450)
- [`document\xml\xmlThrDefGetWarningsDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L139603)
- [`document\xml\xmlThrDefKeepBlanksDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L139605)
- [`document\xml\xmlThrDefLineNumbersDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L139606)
- [`document\xml\xmlThrDefPedanticParserDefaultValue`](../../docs/core_catalog/bindings/document.lm2#L139610)
- [`document\xml\xmlUnlockLibrary`](../../docs/core_catalog/bindings/document.lm2#L139630)

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)
