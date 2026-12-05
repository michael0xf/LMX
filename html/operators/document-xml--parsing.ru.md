# Разбор XML и SAX

Разбор XML и SAX — библиотеки Apache APR-util и libxml2.

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\xml`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

<a id="purpose-parsing"></a>
## Разбор XML и SAX

XML можно разобрать из файла, памяти или потока. Контекст хранит состояние разбора; push-вариант принимает порции, SAX сообщает события, а tree-вариант возвращает документ.

### Создание и настройка парсера

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `parser`, `ctx`, `cur`, `vctxt`, `node` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `enc`, `options`, `size`, `len`, `encoding`, `filename`, `URL`, `fd` | Файл/URI, дескриптор или порция исходных байтов с длиной. Encoding задаёт кодировку, options — режим разбора; terminate завершает push-поток. |
| `sax`, `ioread`, `ioclose`, `ioctx`, `user_data`, `userData`, `handler` | SAX и I/O-обработчики с пользовательским состоянием. Err/warn/serror получают диагностику; ioread/ioclose обслуживают открытый источник. |

- [`document\xml\apr_xml_parser_convert_doc`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L7086) — Преобразовать разобранное дерево в EBCDIC.
- [`document\xml\apr_xml_parser_create`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L7100) — Создать парсер XML.
- [`document\xml\apr_xml_parser_done`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L7112) — Завершить разбор и вернуть результат.
- [`document\xml\apr_xml_parser_feed`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L7125) — Передать входные данные парсеру.
- [`document\xml\apr_xml_parser_geterror`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L7139) — Получить дополнительные сведения об ошибке парсера.
- [`document\xml\xmlAllocParserInputBuffer`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L13474)
- [`document\xml\xmlClearParserCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14658)
- [`document\xml\xmlCreateDocParserCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14923)
- [`document\xml\xmlCreateFileParserCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14972)
- [`document\xml\xmlCreateIOParserCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14984)
- [`document\xml\xmlCreateMemoryParserCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15016)
- [`document\xml\xmlCreatePushParserCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15029)
- [`document\xml\xmlCreateURLParserCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15056)
- [`document\xml\xmlCtxtErrMemory`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15069)
- [`document\xml\xmlCtxtGetDict`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15105)
- [`document\xml\xmlCtxtGetDocTypeDecl`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15117)
- [`document\xml\xmlCtxtGetDocument`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15132)
- [`document\xml\xmlCtxtGetInputPosition`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15144)
- [`document\xml\xmlCtxtGetInputWindow`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15161)
- [`document\xml\xmlCtxtGetLastError`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15177)
- [`document\xml\xmlCtxtGetNode`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15189)
- [`document\xml\xmlCtxtGetOptions`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15201)
- [`document\xml\xmlCtxtGetPrivate`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15213)
- [`document\xml\xmlCtxtGetSaxHandler`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15225)
- [`document\xml\xmlCtxtGetStandalone`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15237)
- [`document\xml\xmlCtxtGetStatus`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15249)
- [`document\xml\xmlCtxtGetUserData`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15261)
- [`document\xml\xmlCtxtGetVersion`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15285)
- [`document\xml\xmlCtxtIsHtml`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15297)
- [`document\xml\xmlCtxtIsInSubset`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15309)
- [`document\xml\xmlCtxtIsStopped`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15321)
- [`document\xml\xmlCtxtParseContent`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15333)
- [`document\xml\xmlCtxtParseDocument`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15348)
- [`document\xml\xmlCtxtPopInput`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15376)
- [`document\xml\xmlCtxtPushInput`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15388)
- [`document\xml\xmlCtxtReadDoc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15401)
- [`document\xml\xmlCtxtReadFd`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15417)
- [`document\xml\xmlCtxtReadFile`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15433)
- [`document\xml\xmlCtxtReadIO`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15448)
- [`document\xml\xmlCtxtReadMemory`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15466)
- [`document\xml\xmlCtxtReset`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15483)
- [`document\xml\xmlCtxtResetLastError`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15495)
- [`document\xml\xmlCtxtResetPush`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15507)
- [`document\xml\xmlCtxtSetCharEncConvImpl`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15536)
- [`document\xml\xmlCtxtSetDict`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15550)
- [`document\xml\xmlCtxtSetErrorHandler`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15563)
- [`document\xml\xmlCtxtSetMaxAmplification`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15577)
- [`document\xml\xmlCtxtSetOptions`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15590)
- [`document\xml\xmlCtxtSetPrivate`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15603)
- [`document\xml\xmlCtxtSetResourceLoader`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15616)
- [`document\xml\xmlCtxtSetSaxHandler`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15630)
- [`document\xml\xmlCtxtUseOptions`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15643)
- [`document\xml\xmlFreeParserCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16722)
- [`document\xml\xmlFreeParserInputBuffer`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16734)
- [`document\xml\xmlInitGlobals`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L11911)
- [`document\xml\xmlInitNodeInfoSeq`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17806)
- [`document\xml\xmlInitParser`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L11922)
- [`document\xml\xmlInitParserCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17818)
- [`document\xml\xmlInitThreads`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L11927)
- [`document\xml\xmlNewParserCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19290)
- [`document\xml\xmlNewSAXParserCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19339)
- [`document\xml\xmlParserInputBufferCreateFd`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20913)
- [`document\xml\xmlParserInputBufferCreateFile`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20926)
- [`document\xml\xmlParserInputBufferCreateFilename`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20939)
- [`document\xml\xmlParserInputBufferCreateFilenameDefault`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20952)
- [`document\xml\xmlParserInputBufferCreateIO`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20964)
- [`document\xml\xmlParserInputBufferCreateMem`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20979)
- [`document\xml\xmlParserInputBufferCreateStatic`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20993)
- [`document\xml\xmlParserInputBufferGrow`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21007)
- [`document\xml\xmlParserInputBufferPush`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21020)
- [`document\xml\xmlParserInputBufferRead`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21034)
- [`document\xml\xmlParserInputGrow`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21047)
- [`document\xml\xmlParserInputRead`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21060)
- [`document\xml\xmlParserInputShrink`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21073)
- [`document\xml\xmlThrDefParserInputBufferCreateFilenameDefault`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L26779)

### Разбор целого источника и порций

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `doc`, `cur`, `parser` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `URL`, `encoding`, `options`, `size`, `buffer`, `filename`, `fd`, `chunk` | Файл/URI, дескриптор или порция исходных байтов с длиной. Encoding задаёт кодировку, options — режим разбора; terminate завершает push-поток. |
| `sax`, `user_data`, `ioread`, `ioclose`, `ioctx` | SAX и I/O-обработчики с пользовательским состоянием. Err/warn/serror получают диагностику; ioread/ioclose обслуживают открытый источник. |

- [`document\xml\apr_xml_parse_file`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L7070) — Разобрать файл и получить xml_doc.
- [`document\xml\xmlParseBalancedChunkMemory`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20084)
- [`document\xml\xmlParseBalancedChunkMemoryRecover`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20101)
- [`document\xml\xmlParseChunk`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20180)
- [`document\xml\xmlParseDoc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20260)
- [`document\xml\xmlParseDocTypeDecl`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20272)
- [`document\xml\xmlParseDocument`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20284)
- [`document\xml\xmlParseFile`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20528)
- [`document\xml\xmlParseMemory`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20568)
- [`document\xml\xmlReadDoc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21341)
- [`document\xml\xmlReadFd`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21356)
- [`document\xml\xmlReadFile`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21371)
- [`document\xml\xmlReadIO`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21385)
- [`document\xml\xmlReadMemory`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21402)

### События SAX

| Аргументы | Назначение и использование |
| --- | --- |
| `ctx`, `cur`, `elem` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `filename`, `buffer`, `size`, `len`, `URI` | Файл/URI, дескриптор или порция исходных байтов с длиной. Encoding задаёт кодировку, options — режим разбора; terminate завершает push-поток. |
| `sax`, `user_data` | SAX и I/O-обработчики с пользовательским состоянием. Err/warn/serror получают диагностику; ioread/ioclose обслуживают открытый источник. |
| `name`, `data`, `len`, `localname`, `prefix`, `URI`, `publicId`, `systemId` | Данные синтаксического события: имя/namespace, текст и длина либо массив атрибутов/пространств имён с числом элементов. |

- [`document\xml\xmlDefaultSAXHandlerInit`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L11890)
- [`document\xml\xmlSAX2AttributeDecl`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22266)
- [`document\xml\xmlSAX2CDataBlock`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22284)
- [`document\xml\xmlSAX2Characters`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22298)
- [`document\xml\xmlSAX2Comment`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22312)
- [`document\xml\xmlSAX2ElementDecl`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22325)
- [`document\xml\xmlSAX2EndDocument`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22340)
- [`document\xml\xmlSAX2EndElement`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22352)
- [`document\xml\xmlSAX2EndElementNs`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22365)
- [`document\xml\xmlSAX2ExternalSubset`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22397)
- [`document\xml\xmlSAX2GetColumnNumber`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22412)
- [`document\xml\xmlSAX2GetLineNumber`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22437)
- [`document\xml\xmlSAX2GetPublicId`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22462)
- [`document\xml\xmlSAX2GetSystemId`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22474)
- [`document\xml\xmlSAX2HasExternalSubset`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22486)
- [`document\xml\xmlSAX2HasInternalSubset`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22498)
- [`document\xml\xmlSAX2IgnorableWhitespace`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22510)
- [`document\xml\xmlSAX2InitDefaultSAXHandler`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22524)
- [`document\xml\xmlSAX2InitHtmlDefaultSAXHandler`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22537)
- [`document\xml\xmlSAX2InternalSubset`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22549)
- [`document\xml\xmlSAX2IsStandalone`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22564)
- [`document\xml\xmlSAX2ProcessingInstruction`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22591)
- [`document\xml\xmlSAX2Reference`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22605)
- [`document\xml\xmlSAX2SetDocumentLocator`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22632)
- [`document\xml\xmlSAX2StartDocument`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22645)
- [`document\xml\xmlSAX2StartElement`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22657)
- [`document\xml\xmlSAX2StartElementNs`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22671)
- [`document\xml\xmlSAXDefaultVersion`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12114)
- [`document\xml\xmlSAXParseDoc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22721)
- [`document\xml\xmlSAXParseFile`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22748)
- [`document\xml\xmlSAXParseFileWithData`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22762)
- [`document\xml\xmlSAXParseMemory`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22777)
- [`document\xml\xmlSAXParseMemoryWithData`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22792)
- [`document\xml\xmlSAXUserParseFile`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22808)
- [`document\xml\xmlSAXUserParseMemory`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22822)
- [`document\xml\xmlSAXVersion`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22837)

### Разбор частей синтаксиса XML

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `node`, `ctx`, `cur` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `len`, `filename`, `options` | Файл/URI, дескриптор или порция исходных байтов с длиной. Encoding задаёт кодировку, options — режим разбора; terminate завершает push-поток. |
| `name`, `publicId`, `value`, `len`, `systemId`, `data` | Данные синтаксического события: имя/namespace, текст и длина либо массив атрибутов/пространств имён с числом элементов. |

- [`document\xml\xmlCurrentChar`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15683)
- [`document\xml\xmlNextChar`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19519)
- [`document\xml\xmlParseAttValue`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20034)
- [`document\xml\xmlParseAttribute`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20046)
- [`document\xml\xmlParseAttributeListDecl`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20059)
- [`document\xml\xmlParseAttributeType`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20071)
- [`document\xml\xmlParseCDSect`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20119)
- [`document\xml\xmlParseCharData`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20143)
- [`document\xml\xmlParseCharEncoding`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20156)
- [`document\xml\xmlParseCharRef`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20168)
- [`document\xml\xmlParseComment`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20195)
- [`document\xml\xmlParseContent`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20207)
- [`document\xml\xmlParseDefaultDecl`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20247)
- [`document\xml\xmlParseElement`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20296)
- [`document\xml\xmlParseElementChildrenContentDecl`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20308)
- [`document\xml\xmlParseElementContentDecl`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20321)
- [`document\xml\xmlParseElementDecl`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20335)
- [`document\xml\xmlParseElementMixedContentDecl`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20347)
- [`document\xml\xmlParseEncName`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20360)
- [`document\xml\xmlParseEncodingDecl`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20372)
- [`document\xml\xmlParseEndTag`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20384)
- [`document\xml\xmlParseEnumeratedType`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20445)
- [`document\xml\xmlParseEnumerationType`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20458)
- [`document\xml\xmlParseExtParsedEnt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20470)
- [`document\xml\xmlParseExternalID`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20500)
- [`document\xml\xmlParseExternalSubset`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20514)
- [`document\xml\xmlParseInNodeContext`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20540)
- [`document\xml\xmlParseMarkupDecl`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20556)
- [`document\xml\xmlParseMisc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20581)
- [`document\xml\xmlParseName`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20593)
- [`document\xml\xmlParseNmtoken`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20605)
- [`document\xml\xmlParsePEReference`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20641)
- [`document\xml\xmlParsePI`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20653)
- [`document\xml\xmlParsePITarget`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20665)
- [`document\xml\xmlParsePubidLiteral`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20677)
- [`document\xml\xmlParseReference`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20689)
- [`document\xml\xmlParseSDDecl`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20701)
- [`document\xml\xmlParseStartTag`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20713)
- [`document\xml\xmlParseSystemLiteral`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20725)
- [`document\xml\xmlParseTextDecl`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20737)
- [`document\xml\xmlParseURI`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20749)
- [`document\xml\xmlParseURIRaw`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20761)
- [`document\xml\xmlParseURIReference`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20774)
- [`document\xml\xmlParseURISafe`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20787)
- [`document\xml\xmlParseVersionInfo`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20800)
- [`document\xml\xmlParseVersionNum`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20812)
- [`document\xml\xmlParseXMLDecl`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20824)
- [`document\xml\xmlParserAddNodeInfo`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20836)
- [`document\xml\xmlParserError`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20849)
- [`document\xml\xmlParserFindNodeInfo`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20863)
- [`document\xml\xmlParserFindNodeInfoIndex`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20876)
- [`document\xml\xmlParserGetDirectory`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20889)
- [`document\xml\xmlParserHandlePEReference`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L20901)
- [`document\xml\xmlParserPrintFileContext`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21085)
- [`document\xml\xmlParserPrintFileInfo`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21097)
- [`document\xml\xmlParserWarning`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21137)
- [`document\xml\xmlPopInput`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21267)
- [`document\xml\xmlPushInput`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21304)
- [`document\xml\xmlSkipBlankChars`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24225)
- [`document\xml\xmlStringCurrentChar`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24519)

### Кодировки, входные буферы и параметры

| Аргументы | Назначение и использование |
| --- | --- |
| `ctxt`, `cur` | Контекст обработки, reader/writer либо документ/узел, к которому относится операция. Контекст сохраняет настройки и состояние между вызовами. |
| `filename`, `buffer`, `size`, `enc`, `fd`, `len`, `encoding` | Файл/URI, дескриптор или порция исходных байтов с длиной. Encoding задаёт кодировку, options — режим разбора; terminate завершает push-поток. |
| `handler` | SAX и I/O-обработчики с пользовательским состоянием. Err/warn/serror получают диагностику; ioread/ioclose обслуживают открытый источник. |
| `flags`, `input`, `out`, `handler`, `size`, `enc`, `len`, `encoding` | Входной буфер, преобразователь кодировки и настройки парсера. Flags/feature выбирают возможность, limit задаёт соответствующий предел обработки. |

- [`document\xml\xmlByteConsumed`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14160)
- [`document\xml\xmlCheckLanguageID`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14610)
- [`document\xml\xmlCheckThreadLocalStorage`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L11837)
- [`document\xml\xmlCleanupGlobals`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L11860)
- [`document\xml\xmlCleanupParser`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L11880)
- [`document\xml\xmlCleanupThreads`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L11885)
- [`document\xml\xmlClearNodeInfoSeq`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14646)
- [`document\xml\xmlCopyChar`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14694)
- [`document\xml\xmlCopyCharMultiByte`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L14708)
- [`document\xml\xmlDOMWrapFreeCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15732)
- [`document\xml\xmlDOMWrapNewCtxt`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L15744)
- [`document\xml\xmlDllMain`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16108)
- [`document\xml\xmlFreeInputStream`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16638)
- [`document\xml\xmlFreeMutex`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16650)
- [`document\xml\xmlFreeRMutex`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L16794)
- [`document\xml\xmlHasFeature`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17265)
- [`document\xml\xmlInputSetEncodingHandler`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L17830)
- [`document\xml\xmlIsLetter`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L11999)
- [`document\xml\xmlKeepBlanksDefault`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12015)
- [`document\xml\xmlLineNumbersDefault`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12023)
- [`document\xml\xmlLockLibrary`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12031)
- [`document\xml\xmlMutexLock`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18561)
- [`document\xml\xmlMutexUnlock`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L18573)
- [`document\xml\xmlNewIOInputStream`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19084)
- [`document\xml\xmlNewInputFromFd`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19098)
- [`document\xml\xmlNewInputFromFile`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19112)
- [`document\xml\xmlNewInputFromIO`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19125)
- [`document\xml\xmlNewInputFromMemory`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19141)
- [`document\xml\xmlNewInputFromString`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19156)
- [`document\xml\xmlNewInputFromUrl`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19170)
- [`document\xml\xmlNewInputStream`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19184)
- [`document\xml\xmlNewMutex`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19196)
- [`document\xml\xmlNewRMutex`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19315)
- [`document\xml\xmlNewStringInputStream`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L19352)
- [`document\xml\xmlPedanticParserDefault`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12063)
- [`document\xml\xmlRMutexLock`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21317)
- [`document\xml\xmlRMutexUnlock`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21329)
- [`document\xml\xmlRecoverDoc`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21630)
- [`document\xml\xmlRecoverFile`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21642)
- [`document\xml\xmlRecoverMemory`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L21654)
- [`document\xml\xmlRelaxParserSetFlag`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22177)
- [`document\xml\xmlRelaxParserSetIncLImit`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L22190)
- [`document\xml\xmlSetupParserForBuffer`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24211)
- [`document\xml\xmlSplitQName`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24252)
- [`document\xml\xmlStopParser`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24306)
- [`document\xml\xmlSwitchEncoding`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24703)
- [`document\xml\xmlSwitchEncodingName`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24716)
- [`document\xml\xmlSwitchInputEncoding`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24729)
- [`document\xml\xmlSwitchToEncoding`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L24743)
- [`document\xml\xmlThrDefGetWarningsDefaultValue`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12156)
- [`document\xml\xmlThrDefKeepBlanksDefaultValue`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12172)
- [`document\xml\xmlThrDefLineNumbersDefaultValue`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12180)
- [`document\xml\xmlThrDefPedanticParserDefaultValue`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12196)
- [`document\xml\xmlUnlockLibrary`](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3#L12220)

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)
