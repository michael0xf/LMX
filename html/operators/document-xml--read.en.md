# Streaming input

Streaming input — the libxml2 library.

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)

Group: `document\xml`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libxml2 | [Help](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3) | XML parsing, creation and editing, XPath queries and document validation. |

<a id="purpose-read"></a>
## Streaming input

TextReader advances through XML nodes. Check Read's result before inspecting node type, name, value and attributes; reader state determines which data is available.

### Creating and releasing readers

- `document\xml\xmlFreeTextReader`
- `document\xml\xmlNewTextReader`
- `document\xml\xmlNewTextReaderFilename`
- `document\xml\xmlReaderForDoc`
- `document\xml\xmlReaderForFd`
- `document\xml\xmlReaderForFile`
- `document\xml\xmlReaderForIO`
- `document\xml\xmlReaderForMemory`
- `document\xml\xmlReaderNewDoc`
- `document\xml\xmlReaderNewFd`
- `document\xml\xmlReaderNewFile`
- `document\xml\xmlReaderNewIO`
- `document\xml\xmlReaderNewMemory`
- `document\xml\xmlReaderNewWalker`
- `document\xml\xmlReaderWalker`
- `document\xml\xmlTextReaderClose`
- `document\xml\xmlTextReaderSetup`

### Advancing and attributes

- `document\xml\xmlTextReaderExpand`
- `document\xml\xmlTextReaderGetAttribute`
- `document\xml\xmlTextReaderGetAttributeNo`
- `document\xml\xmlTextReaderGetAttributeNs`
- `document\xml\xmlTextReaderLookupNamespace`
- `document\xml\xmlTextReaderMoveToAttribute`
- `document\xml\xmlTextReaderMoveToAttributeNo`
- `document\xml\xmlTextReaderMoveToAttributeNs`
- `document\xml\xmlTextReaderMoveToElement`
- `document\xml\xmlTextReaderMoveToFirstAttribute`
- `document\xml\xmlTextReaderMoveToNextAttribute`
- `document\xml\xmlTextReaderNext`
- `document\xml\xmlTextReaderNextSibling`
- `document\xml\xmlTextReaderPreserve`
- `document\xml\xmlTextReaderRead`

### Current-node information

- `document\xml\xmlTextReaderAttributeCount`
- `document\xml\xmlTextReaderBaseUri`
- `document\xml\xmlTextReaderByteConsumed`
- `document\xml\xmlTextReaderConstBaseUri`
- `document\xml\xmlTextReaderConstEncoding`
- `document\xml\xmlTextReaderConstLocalName`
- `document\xml\xmlTextReaderConstName`
- `document\xml\xmlTextReaderConstNamespaceUri`
- `document\xml\xmlTextReaderConstPrefix`
- `document\xml\xmlTextReaderConstString`
- `document\xml\xmlTextReaderConstValue`
- `document\xml\xmlTextReaderConstXmlLang`
- `document\xml\xmlTextReaderConstXmlVersion`
- `document\xml\xmlTextReaderCurrentDoc`
- `document\xml\xmlTextReaderCurrentNode`
- `document\xml\xmlTextReaderDepth`
- `document\xml\xmlTextReaderGetErrorHandler`
- `document\xml\xmlTextReaderGetLastError`
- `document\xml\xmlTextReaderGetParserColumnNumber`
- `document\xml\xmlTextReaderGetParserLineNumber`
- `document\xml\xmlTextReaderGetParserProp`
- `document\xml\xmlTextReaderGetRemainder`
- `document\xml\xmlTextReaderHasAttributes`
- `document\xml\xmlTextReaderHasValue`
- `document\xml\xmlTextReaderIsDefault`
- `document\xml\xmlTextReaderIsEmptyElement`
- `document\xml\xmlTextReaderIsNamespaceDecl`
- `document\xml\xmlTextReaderLocalName`
- `document\xml\xmlTextReaderLocatorBaseURI`
- `document\xml\xmlTextReaderLocatorLineNumber`
- `document\xml\xmlTextReaderName`
- `document\xml\xmlTextReaderNamespaceUri`
- `document\xml\xmlTextReaderNodeType`
- `document\xml\xmlTextReaderNormalization`
- `document\xml\xmlTextReaderPrefix`
- `document\xml\xmlTextReaderQuoteChar`
- `document\xml\xmlTextReaderReadAttributeValue`
- `document\xml\xmlTextReaderReadInnerXml`
- `document\xml\xmlTextReaderReadOuterXml`
- `document\xml\xmlTextReaderReadState`
- `document\xml\xmlTextReaderReadString`
- `document\xml\xmlTextReaderRelaxNGSetSchema`
- `document\xml\xmlTextReaderSetErrorHandler`
- `document\xml\xmlTextReaderSetMaxAmplification`
- `document\xml\xmlTextReaderSetParserProp`
- `document\xml\xmlTextReaderSetResourceLoader`
- `document\xml\xmlTextReaderSetSchema`
- `document\xml\xmlTextReaderSetStructuredErrorHandler`
- `document\xml\xmlTextReaderStandalone`
- `document\xml\xmlTextReaderValue`
- `document\xml\xmlTextReaderXmlLang`

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)
