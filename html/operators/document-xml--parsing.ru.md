# Разбор XML и SAX

Разбор XML и SAX — библиотеки Apache APR-util и libxml2.

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)

Группа: `document\xml`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| libxml2 | [Справка](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3) | Разбор, создание и изменение XML, поиск XPath и проверка документов. |

<a id="purpose-parsing"></a>
## Разбор XML и SAX

XML можно разобрать из файла, памяти или потока. Контекст хранит состояние разбора; push-вариант принимает порции, SAX сообщает события, а tree-вариант возвращает документ.

### Создание и настройка парсера

- `document\xml\apr_xml_parser_convert_doc` — Преобразовать разобранное дерево в EBCDIC.
- `document\xml\apr_xml_parser_create` — Создать парсер XML.
- `document\xml\apr_xml_parser_done` — Завершить разбор и вернуть результат.
- `document\xml\apr_xml_parser_feed` — Передать входные данные парсеру.
- `document\xml\apr_xml_parser_geterror` — Получить дополнительные сведения об ошибке парсера.
- `document\xml\xmlAllocParserInputBuffer`
- `document\xml\xmlClearParserCtxt`
- `document\xml\xmlCreateDocParserCtxt`
- `document\xml\xmlCreateFileParserCtxt`
- `document\xml\xmlCreateIOParserCtxt`
- `document\xml\xmlCreateMemoryParserCtxt`
- `document\xml\xmlCreatePushParserCtxt`
- `document\xml\xmlCreateURLParserCtxt`
- `document\xml\xmlCtxtErrMemory`
- `document\xml\xmlCtxtGetDict`
- `document\xml\xmlCtxtGetDocTypeDecl`
- `document\xml\xmlCtxtGetDocument`
- `document\xml\xmlCtxtGetInputPosition`
- `document\xml\xmlCtxtGetInputWindow`
- `document\xml\xmlCtxtGetLastError`
- `document\xml\xmlCtxtGetNode`
- `document\xml\xmlCtxtGetOptions`
- `document\xml\xmlCtxtGetPrivate`
- `document\xml\xmlCtxtGetSaxHandler`
- `document\xml\xmlCtxtGetStandalone`
- `document\xml\xmlCtxtGetStatus`
- `document\xml\xmlCtxtGetUserData`
- `document\xml\xmlCtxtGetVersion`
- `document\xml\xmlCtxtIsHtml`
- `document\xml\xmlCtxtIsInSubset`
- `document\xml\xmlCtxtIsStopped`
- `document\xml\xmlCtxtParseContent`
- `document\xml\xmlCtxtParseDocument`
- `document\xml\xmlCtxtPopInput`
- `document\xml\xmlCtxtPushInput`
- `document\xml\xmlCtxtReadDoc`
- `document\xml\xmlCtxtReadFd`
- `document\xml\xmlCtxtReadFile`
- `document\xml\xmlCtxtReadIO`
- `document\xml\xmlCtxtReadMemory`
- `document\xml\xmlCtxtReset`
- `document\xml\xmlCtxtResetLastError`
- `document\xml\xmlCtxtResetPush`
- `document\xml\xmlCtxtSetCharEncConvImpl`
- `document\xml\xmlCtxtSetDict`
- `document\xml\xmlCtxtSetErrorHandler`
- `document\xml\xmlCtxtSetMaxAmplification`
- `document\xml\xmlCtxtSetOptions`
- `document\xml\xmlCtxtSetPrivate`
- `document\xml\xmlCtxtSetResourceLoader`
- `document\xml\xmlCtxtSetSaxHandler`
- `document\xml\xmlCtxtUseOptions`
- `document\xml\xmlFreeParserCtxt`
- `document\xml\xmlFreeParserInputBuffer`
- `document\xml\xmlInitGlobals`
- `document\xml\xmlInitNodeInfoSeq`
- `document\xml\xmlInitParser`
- `document\xml\xmlInitParserCtxt`
- `document\xml\xmlInitThreads`
- `document\xml\xmlNewParserCtxt`
- `document\xml\xmlNewSAXParserCtxt`
- `document\xml\xmlParserInputBufferCreateFd`
- `document\xml\xmlParserInputBufferCreateFile`
- `document\xml\xmlParserInputBufferCreateFilename`
- `document\xml\xmlParserInputBufferCreateFilenameDefault`
- `document\xml\xmlParserInputBufferCreateIO`
- `document\xml\xmlParserInputBufferCreateMem`
- `document\xml\xmlParserInputBufferCreateStatic`
- `document\xml\xmlParserInputBufferGrow`
- `document\xml\xmlParserInputBufferPush`
- `document\xml\xmlParserInputBufferRead`
- `document\xml\xmlParserInputGrow`
- `document\xml\xmlParserInputRead`
- `document\xml\xmlParserInputShrink`
- `document\xml\xmlThrDefParserInputBufferCreateFilenameDefault`

### Разбор целого источника и порций

- `document\xml\apr_xml_parse_file` — Разобрать файл и получить xml_doc.
- `document\xml\xmlParseBalancedChunkMemory`
- `document\xml\xmlParseBalancedChunkMemoryRecover`
- `document\xml\xmlParseChunk`
- `document\xml\xmlParseDoc`
- `document\xml\xmlParseDocTypeDecl`
- `document\xml\xmlParseDocument`
- `document\xml\xmlParseFile`
- `document\xml\xmlParseMemory`
- `document\xml\xmlReadDoc`
- `document\xml\xmlReadFd`
- `document\xml\xmlReadFile`
- `document\xml\xmlReadIO`
- `document\xml\xmlReadMemory`

### События SAX

- `document\xml\xmlDefaultSAXHandlerInit`
- `document\xml\xmlSAX2AttributeDecl`
- `document\xml\xmlSAX2CDataBlock`
- `document\xml\xmlSAX2Characters`
- `document\xml\xmlSAX2Comment`
- `document\xml\xmlSAX2ElementDecl`
- `document\xml\xmlSAX2EndDocument`
- `document\xml\xmlSAX2EndElement`
- `document\xml\xmlSAX2EndElementNs`
- `document\xml\xmlSAX2ExternalSubset`
- `document\xml\xmlSAX2GetColumnNumber`
- `document\xml\xmlSAX2GetLineNumber`
- `document\xml\xmlSAX2GetPublicId`
- `document\xml\xmlSAX2GetSystemId`
- `document\xml\xmlSAX2HasExternalSubset`
- `document\xml\xmlSAX2HasInternalSubset`
- `document\xml\xmlSAX2IgnorableWhitespace`
- `document\xml\xmlSAX2InitDefaultSAXHandler`
- `document\xml\xmlSAX2InitHtmlDefaultSAXHandler`
- `document\xml\xmlSAX2InternalSubset`
- `document\xml\xmlSAX2IsStandalone`
- `document\xml\xmlSAX2ProcessingInstruction`
- `document\xml\xmlSAX2Reference`
- `document\xml\xmlSAX2SetDocumentLocator`
- `document\xml\xmlSAX2StartDocument`
- `document\xml\xmlSAX2StartElement`
- `document\xml\xmlSAX2StartElementNs`
- `document\xml\xmlSAXDefaultVersion`
- `document\xml\xmlSAXParseDoc`
- `document\xml\xmlSAXParseFile`
- `document\xml\xmlSAXParseFileWithData`
- `document\xml\xmlSAXParseMemory`
- `document\xml\xmlSAXParseMemoryWithData`
- `document\xml\xmlSAXUserParseFile`
- `document\xml\xmlSAXUserParseMemory`
- `document\xml\xmlSAXVersion`

### Разбор частей синтаксиса XML

- `document\xml\xmlCurrentChar`
- `document\xml\xmlNextChar`
- `document\xml\xmlParseAttValue`
- `document\xml\xmlParseAttribute`
- `document\xml\xmlParseAttributeListDecl`
- `document\xml\xmlParseAttributeType`
- `document\xml\xmlParseCDSect`
- `document\xml\xmlParseCharData`
- `document\xml\xmlParseCharEncoding`
- `document\xml\xmlParseCharRef`
- `document\xml\xmlParseComment`
- `document\xml\xmlParseContent`
- `document\xml\xmlParseDefaultDecl`
- `document\xml\xmlParseElement`
- `document\xml\xmlParseElementChildrenContentDecl`
- `document\xml\xmlParseElementContentDecl`
- `document\xml\xmlParseElementDecl`
- `document\xml\xmlParseElementMixedContentDecl`
- `document\xml\xmlParseEncName`
- `document\xml\xmlParseEncodingDecl`
- `document\xml\xmlParseEndTag`
- `document\xml\xmlParseEnumeratedType`
- `document\xml\xmlParseEnumerationType`
- `document\xml\xmlParseExtParsedEnt`
- `document\xml\xmlParseExternalID`
- `document\xml\xmlParseExternalSubset`
- `document\xml\xmlParseInNodeContext`
- `document\xml\xmlParseMarkupDecl`
- `document\xml\xmlParseMisc`
- `document\xml\xmlParseName`
- `document\xml\xmlParseNmtoken`
- `document\xml\xmlParsePEReference`
- `document\xml\xmlParsePI`
- `document\xml\xmlParsePITarget`
- `document\xml\xmlParsePubidLiteral`
- `document\xml\xmlParseReference`
- `document\xml\xmlParseSDDecl`
- `document\xml\xmlParseStartTag`
- `document\xml\xmlParseSystemLiteral`
- `document\xml\xmlParseTextDecl`
- `document\xml\xmlParseURI`
- `document\xml\xmlParseURIRaw`
- `document\xml\xmlParseURIReference`
- `document\xml\xmlParseURISafe`
- `document\xml\xmlParseVersionInfo`
- `document\xml\xmlParseVersionNum`
- `document\xml\xmlParseXMLDecl`
- `document\xml\xmlParserAddNodeInfo`
- `document\xml\xmlParserError`
- `document\xml\xmlParserFindNodeInfo`
- `document\xml\xmlParserFindNodeInfoIndex`
- `document\xml\xmlParserGetDirectory`
- `document\xml\xmlParserHandlePEReference`
- `document\xml\xmlParserPrintFileContext`
- `document\xml\xmlParserPrintFileInfo`
- `document\xml\xmlParserWarning`
- `document\xml\xmlPopInput`
- `document\xml\xmlPushInput`
- `document\xml\xmlSkipBlankChars`
- `document\xml\xmlStringCurrentChar`

### Кодировки, входные буферы и параметры

- `document\xml\xmlByteConsumed`
- `document\xml\xmlCheckLanguageID`
- `document\xml\xmlCheckThreadLocalStorage`
- `document\xml\xmlCleanupGlobals`
- `document\xml\xmlCleanupParser`
- `document\xml\xmlCleanupThreads`
- `document\xml\xmlClearNodeInfoSeq`
- `document\xml\xmlCopyChar`
- `document\xml\xmlCopyCharMultiByte`
- `document\xml\xmlDOMWrapFreeCtxt`
- `document\xml\xmlDOMWrapNewCtxt`
- `document\xml\xmlDllMain`
- `document\xml\xmlFreeInputStream`
- `document\xml\xmlFreeMutex`
- `document\xml\xmlFreeRMutex`
- `document\xml\xmlHasFeature`
- `document\xml\xmlInputSetEncodingHandler`
- `document\xml\xmlIsLetter`
- `document\xml\xmlKeepBlanksDefault`
- `document\xml\xmlLineNumbersDefault`
- `document\xml\xmlLockLibrary`
- `document\xml\xmlMutexLock`
- `document\xml\xmlMutexUnlock`
- `document\xml\xmlNewIOInputStream`
- `document\xml\xmlNewInputFromFd`
- `document\xml\xmlNewInputFromFile`
- `document\xml\xmlNewInputFromIO`
- `document\xml\xmlNewInputFromMemory`
- `document\xml\xmlNewInputFromString`
- `document\xml\xmlNewInputFromUrl`
- `document\xml\xmlNewInputStream`
- `document\xml\xmlNewMutex`
- `document\xml\xmlNewRMutex`
- `document\xml\xmlNewStringInputStream`
- `document\xml\xmlPedanticParserDefault`
- `document\xml\xmlRMutexLock`
- `document\xml\xmlRMutexUnlock`
- `document\xml\xmlRecoverDoc`
- `document\xml\xmlRecoverFile`
- `document\xml\xmlRecoverMemory`
- `document\xml\xmlRelaxParserSetFlag`
- `document\xml\xmlRelaxParserSetIncLImit`
- `document\xml\xmlSetupParserForBuffer`
- `document\xml\xmlSplitQName`
- `document\xml\xmlStopParser`
- `document\xml\xmlSwitchEncoding`
- `document\xml\xmlSwitchEncodingName`
- `document\xml\xmlSwitchInputEncoding`
- `document\xml\xmlSwitchToEncoding`
- `document\xml\xmlThrDefGetWarningsDefaultValue`
- `document\xml\xmlThrDefKeepBlanksDefaultValue`
- `document\xml\xmlThrDefLineNumbersDefaultValue`
- `document\xml\xmlThrDefPedanticParserDefaultValue`
- `document\xml\xmlUnlockLibrary`

[Все группы операторов](../operators.ru.md) · [Документы XML](document-xml.ru.md)
