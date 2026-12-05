# Streaming input

Streaming input — the libxml2 library.

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\xml`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libxml2 | [Help](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L107336) | XML parsing, creation and editing, XPath queries and document validation. |

<a id="purpose-read"></a>
## Streaming input

TextReader advances through XML nodes. Check Read's result before inspecting node type, name, value and attributes; reader state determines which data is available.

### Creating and releasing readers

| Arguments | Meaning and use |
| --- | --- |
| `reader`, `doc`, `cur` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `encoding`, `options`, `URL`, `URI`, `filename`, `fd`, `buffer`, `size` | A file/URI, descriptor or source-byte chunk with its length. Encoding sets the encoding, options the parse mode, and terminate completes a push stream. |
| `ioread`, `ioclose`, `ioctx` | SAX and I/O callbacks with user state. Err/warn/serror receives diagnostics; ioread/ioclose services the opened source. |

- [`document\xml\xmlFreeTextReader`](../../docs/core_catalog/bindings/document.lm2#L114807)
- [`document\xml\xmlNewTextReader`](../../docs/core_catalog/bindings/document.lm2#L114035)
- [`document\xml\xmlNewTextReaderFilename`](../../docs/core_catalog/bindings/document.lm2#L110959)
- [`document\xml\xmlReaderForDoc`](../../docs/core_catalog/bindings/document.lm2#L109740)
- [`document\xml\xmlReaderForFd`](../../docs/core_catalog/bindings/document.lm2#L107431)
- [`document\xml\xmlReaderForFile`](../../docs/core_catalog/bindings/document.lm2#L109100)
- [`document\xml\xmlReaderForIO`](../../docs/core_catalog/bindings/document.lm2#L107481)
- [`document\xml\xmlReaderForMemory`](../../docs/core_catalog/bindings/document.lm2#L108294)
- [`document\xml\xmlReaderNewDoc`](../../docs/core_catalog/bindings/document.lm2#L110125)
- [`document\xml\xmlReaderNewFd`](../../docs/core_catalog/bindings/document.lm2#L108322)
- [`document\xml\xmlReaderNewFile`](../../docs/core_catalog/bindings/document.lm2#L109805)
- [`document\xml\xmlReaderNewIO`](../../docs/core_catalog/bindings/document.lm2#L108461)
- [`document\xml\xmlReaderNewMemory`](../../docs/core_catalog/bindings/document.lm2#L109495)
- [`document\xml\xmlReaderNewWalker`](../../docs/core_catalog/bindings/document.lm2#L115063)
- [`document\xml\xmlReaderWalker`](../../docs/core_catalog/bindings/document.lm2#L113090)
- [`document\xml\xmlTextReaderClose`](../../docs/core_catalog/bindings/document.lm2#L114827)
- [`document\xml\xmlTextReaderSetup`](../../docs/core_catalog/bindings/document.lm2#L110139)

### Advancing and attributes

| Arguments | Meaning and use |
| --- | --- |
| `reader` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `name`, `no`, `localName`, `namespaceURI`, `prefix` | An attribute name/number to which the reader moves. LocalName with namespaceURI selects a namespace-qualified name. |

- [`document\xml\xmlTextReaderExpand`](../../docs/core_catalog/bindings/document.lm2#L114892)
- [`document\xml\xmlTextReaderGetAttribute`](../../docs/core_catalog/bindings/document.lm2#L115103)
- [`document\xml\xmlTextReaderGetAttributeNo`](../../docs/core_catalog/bindings/document.lm2#L107844)
- [`document\xml\xmlTextReaderGetAttributeNs`](../../docs/core_catalog/bindings/document.lm2#L115087)
- [`document\xml\xmlTextReaderLookupNamespace`](../../docs/core_catalog/bindings/document.lm2#L115131)
- [`document\xml\xmlTextReaderMoveToAttribute`](../../docs/core_catalog/bindings/document.lm2#L115108)
- [`document\xml\xmlTextReaderMoveToAttributeNo`](../../docs/core_catalog/bindings/document.lm2#L107849)
- [`document\xml\xmlTextReaderMoveToAttributeNs`](../../docs/core_catalog/bindings/document.lm2#L115092)
- [`document\xml\xmlTextReaderMoveToElement`](../../docs/core_catalog/bindings/document.lm2#L114952)
- [`document\xml\xmlTextReaderMoveToFirstAttribute`](../../docs/core_catalog/bindings/document.lm2#L114957)
- [`document\xml\xmlTextReaderMoveToNextAttribute`](../../docs/core_catalog/bindings/document.lm2#L114962)
- [`document\xml\xmlTextReaderNext`](../../docs/core_catalog/bindings/document.lm2#L114977)
- [`document\xml\xmlTextReaderNextSibling`](../../docs/core_catalog/bindings/document.lm2#L114982)
- [`document\xml\xmlTextReaderPreserve`](../../docs/core_catalog/bindings/document.lm2#L115002)
- [`document\xml\xmlTextReaderRead`](../../docs/core_catalog/bindings/document.lm2#L115012)

### Current-node information

| Arguments | Meaning and use |
| --- | --- |
| `reader`, `schema` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `f`, `arg`, `prop`, `locator`, `schema`, `value`, `loader`, `data` | Reader property/value, validation schema or error/loading callback with state. Locator describes the current message’s location. |

- [`document\xml\xmlTextReaderAttributeCount`](../../docs/core_catalog/bindings/document.lm2#L114812)
- [`document\xml\xmlTextReaderBaseUri`](../../docs/core_catalog/bindings/document.lm2#L114817)
- [`document\xml\xmlTextReaderByteConsumed`](../../docs/core_catalog/bindings/document.lm2#L114822)
- [`document\xml\xmlTextReaderConstBaseUri`](../../docs/core_catalog/bindings/document.lm2#L114832)
- [`document\xml\xmlTextReaderConstEncoding`](../../docs/core_catalog/bindings/document.lm2#L114837)
- [`document\xml\xmlTextReaderConstLocalName`](../../docs/core_catalog/bindings/document.lm2#L114842)
- [`document\xml\xmlTextReaderConstName`](../../docs/core_catalog/bindings/document.lm2#L114847)
- [`document\xml\xmlTextReaderConstNamespaceUri`](../../docs/core_catalog/bindings/document.lm2#L114852)
- [`document\xml\xmlTextReaderConstPrefix`](../../docs/core_catalog/bindings/document.lm2#L114857)
- [`document\xml\xmlTextReaderConstString`](../../docs/core_catalog/bindings/document.lm2#L115169)
- [`document\xml\xmlTextReaderConstValue`](../../docs/core_catalog/bindings/document.lm2#L114862)
- [`document\xml\xmlTextReaderConstXmlLang`](../../docs/core_catalog/bindings/document.lm2#L114867)
- [`document\xml\xmlTextReaderConstXmlVersion`](../../docs/core_catalog/bindings/document.lm2#L114872)
- [`document\xml\xmlTextReaderCurrentDoc`](../../docs/core_catalog/bindings/document.lm2#L114877)
- [`document\xml\xmlTextReaderCurrentNode`](../../docs/core_catalog/bindings/document.lm2#L114882)
- [`document\xml\xmlTextReaderDepth`](../../docs/core_catalog/bindings/document.lm2#L114887)
- [`document\xml\xmlTextReaderGetErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L115075)
- [`document\xml\xmlTextReaderGetLastError`](../../docs/core_catalog/bindings/document.lm2#L114897)
- [`document\xml\xmlTextReaderGetParserColumnNumber`](../../docs/core_catalog/bindings/document.lm2#L114902)
- [`document\xml\xmlTextReaderGetParserLineNumber`](../../docs/core_catalog/bindings/document.lm2#L114907)
- [`document\xml\xmlTextReaderGetParserProp`](../../docs/core_catalog/bindings/document.lm2#L107860)
- [`document\xml\xmlTextReaderGetRemainder`](../../docs/core_catalog/bindings/document.lm2#L114912)
- [`document\xml\xmlTextReaderHasAttributes`](../../docs/core_catalog/bindings/document.lm2#L114917)
- [`document\xml\xmlTextReaderHasValue`](../../docs/core_catalog/bindings/document.lm2#L114922)
- [`document\xml\xmlTextReaderIsDefault`](../../docs/core_catalog/bindings/document.lm2#L114927)
- [`document\xml\xmlTextReaderIsEmptyElement`](../../docs/core_catalog/bindings/document.lm2#L114932)
- [`document\xml\xmlTextReaderIsNamespaceDecl`](../../docs/core_catalog/bindings/document.lm2#L114937)
- [`document\xml\xmlTextReaderLocalName`](../../docs/core_catalog/bindings/document.lm2#L114947)
- [`document\xml\xmlTextReaderLocatorBaseURI`](../../docs/core_catalog/bindings/document.lm2#L110918)
- [`document\xml\xmlTextReaderLocatorLineNumber`](../../docs/core_catalog/bindings/document.lm2#L110923)
- [`document\xml\xmlTextReaderName`](../../docs/core_catalog/bindings/document.lm2#L114967)
- [`document\xml\xmlTextReaderNamespaceUri`](../../docs/core_catalog/bindings/document.lm2#L114972)
- [`document\xml\xmlTextReaderNodeType`](../../docs/core_catalog/bindings/document.lm2#L114987)
- [`document\xml\xmlTextReaderNormalization`](../../docs/core_catalog/bindings/document.lm2#L114992)
- [`document\xml\xmlTextReaderPrefix`](../../docs/core_catalog/bindings/document.lm2#L114997)
- [`document\xml\xmlTextReaderQuoteChar`](../../docs/core_catalog/bindings/document.lm2#L115007)
- [`document\xml\xmlTextReaderReadAttributeValue`](../../docs/core_catalog/bindings/document.lm2#L115017)
- [`document\xml\xmlTextReaderReadInnerXml`](../../docs/core_catalog/bindings/document.lm2#L115022)
- [`document\xml\xmlTextReaderReadOuterXml`](../../docs/core_catalog/bindings/document.lm2#L115027)
- [`document\xml\xmlTextReaderReadState`](../../docs/core_catalog/bindings/document.lm2#L115032)
- [`document\xml\xmlTextReaderReadString`](../../docs/core_catalog/bindings/document.lm2#L115037)
- [`document\xml\xmlTextReaderRelaxNGSetSchema`](../../docs/core_catalog/bindings/document.lm2#L115153)
- [`document\xml\xmlTextReaderSetErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L108644)
- [`document\xml\xmlTextReaderSetMaxAmplification`](../../docs/core_catalog/bindings/document.lm2#L110622)
- [`document\xml\xmlTextReaderSetParserProp`](../../docs/core_catalog/bindings/document.lm2#L107982)
- [`document\xml\xmlTextReaderSetResourceLoader`](../../docs/core_catalog/bindings/document.lm2#L108661)
- [`document\xml\xmlTextReaderSetSchema`](../../docs/core_catalog/bindings/document.lm2#L115158)
- [`document\xml\xmlTextReaderSetStructuredErrorHandler`](../../docs/core_catalog/bindings/document.lm2#L108649)
- [`document\xml\xmlTextReaderStandalone`](../../docs/core_catalog/bindings/document.lm2#L115042)
- [`document\xml\xmlTextReaderValue`](../../docs/core_catalog/bindings/document.lm2#L115047)
- [`document\xml\xmlTextReaderXmlLang`](../../docs/core_catalog/bindings/document.lm2#L115052)

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)
