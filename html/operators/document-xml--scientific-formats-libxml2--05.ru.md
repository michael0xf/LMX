# libxml2 — libxml/xmlreader.h … libxml/xpointer.h

[Все группы операторов](../operators.ru.md) · [XML](document-xml.ru.md)

Группа: `document\xml`.

<a id="library-scientific-formats-libxml2"></a>
## libxml2

Разбор XML и изменение деревьев используют строки xmlChar, обычно с байтами UTF-8.

[Справка библиотеки](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3) · [Каталог операций](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx)

### Пример

Подсчёт байтов NUL-терминированной строки café в UTF-8: 63 61 66 C3 A9.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_scientific_formats_libxml2\capi_de52a96810e94fae(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_str` | A readable xmlChar array containing 0x63,0x61,0x66,0xc3,0xa9,0x00. |

Условия примера:

- The input is borrowed and remains unchanged. This API counts bytes; it does not count Unicode scalar values.

В проверке примера ожидается: `5`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `libxml/xmlreader.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\xml\xmlFreeTextReader`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L129) | `XMLPUBFUN void xmlFreeTextReader ( xmlTextReader * reader )` |
| [`document\xml\xmlNewTextReader`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L123) | `XMLPUBFUN xmlTextReader * xmlNewTextReader ( xmlParserInputBuffer * input , const char * URI )` |
| [`document\xml\xmlNewTextReaderFilename`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L126) | `XMLPUBFUN xmlTextReader * xmlNewTextReaderFilename ( const char * URI )` |
| [`document\xml\xmlReaderForDoc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L342) | `XMLPUBFUN xmlTextReader * xmlReaderForDoc ( const xmlChar * cur , const char * URL , const char * encoding , int options )` |
| [`document\xml\xmlReaderForFd`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L357) | `XMLPUBFUN xmlTextReader * xmlReaderForFd ( int fd , const char * URL , const char * encoding , int options )` |
| [`document\xml\xmlReaderForFile`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L347) | `XMLPUBFUN xmlTextReader * xmlReaderForFile ( const char * filename , const char * encoding , int options )` |
| [`document\xml\xmlReaderForIO`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L362) | `XMLPUBFUN xmlTextReader * xmlReaderForIO ( xmlInputReadCallback ioread , xmlInputCloseCallback ioclose , void * ioctx , const char * URL , const char * encoding , int options )` |
| [`document\xml\xmlReaderForMemory`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L351) | `XMLPUBFUN xmlTextReader * xmlReaderForMemory ( const char * buffer , int size , const char * URL , const char * encoding , int options )` |
| [`document\xml\xmlReaderNewDoc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L373) | `XMLPUBFUN int xmlReaderNewDoc ( xmlTextReader * reader , const xmlChar * cur , const char * URL , const char * encoding , int options )` |
| [`document\xml\xmlReaderNewFd`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L391) | `XMLPUBFUN int xmlReaderNewFd ( xmlTextReader * reader , int fd , const char * URL , const char * encoding , int options )` |
| [`document\xml\xmlReaderNewFile`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L379) | `XMLPUBFUN int xmlReaderNewFile ( xmlTextReader * reader , const char * filename , const char * encoding , int options )` |
| [`document\xml\xmlReaderNewIO`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L397) | `XMLPUBFUN int xmlReaderNewIO ( xmlTextReader * reader , xmlInputReadCallback ioread , xmlInputCloseCallback ioclose , void * ioctx , const char * URL , const char * encoding , int options )` |
| [`document\xml\xmlReaderNewMemory`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L384) | `XMLPUBFUN int xmlReaderNewMemory ( xmlTextReader * reader , const char * buffer , int size , const char * URL , const char * encoding , int options )` |
| [`document\xml\xmlReaderNewWalker`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L370) | `XMLPUBFUN int xmlReaderNewWalker ( xmlTextReader * reader , xmlDoc * doc )` |
| [`document\xml\xmlReaderWalker`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L340) | `XMLPUBFUN xmlTextReader * xmlReaderWalker ( xmlDoc * doc )` |
| [`document\xml\xmlTextReaderAttributeCount`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L164) | `XMLPUBFUN int xmlTextReaderAttributeCount ( xmlTextReader * reader )` |
| [`document\xml\xmlTextReaderBaseUri`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L207) | `XMLPUBFUN xmlChar * xmlTextReaderBaseUri ( xmlTextReader * reader )` |
| [`document\xml\xmlTextReaderByteConsumed`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L334) | `XMLPUBFUN long xmlTextReaderByteConsumed ( xmlTextReader * reader )` |
| [`document\xml\xmlTextReaderClose`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L225) | `XMLPUBFUN int xmlTextReaderClose ( xmlTextReader * reader )` |
| [`document\xml\xmlTextReaderConstBaseUri`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L185) | `XMLPUBFUN const xmlChar * xmlTextReaderConstBaseUri ( xmlTextReader * reader )` |
| [`document\xml\xmlTextReaderConstEncoding`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L260) | `XMLPUBFUN const xmlChar * xmlTextReaderConstEncoding ( xmlTextReader * reader )` |
| [`document\xml\xmlTextReaderConstLocalName`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L187) | `XMLPUBFUN const xmlChar * xmlTextReaderConstLocalName ( xmlTextReader * reader )` |
| [`document\xml\xmlTextReaderConstName`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L189) | `XMLPUBFUN const xmlChar * xmlTextReaderConstName ( xmlTextReader * reader )` |
| [`document\xml\xmlTextReaderConstNamespaceUri`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L191) | `XMLPUBFUN const xmlChar * xmlTextReaderConstNamespaceUri ( xmlTextReader * reader )` |
| [`document\xml\xmlTextReaderConstPrefix`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L193) | `XMLPUBFUN const xmlChar * xmlTextReaderConstPrefix ( xmlTextReader * reader )` |
| [`document\xml\xmlTextReaderConstString`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L197) | `XMLPUBFUN const xmlChar * xmlTextReaderConstString ( xmlTextReader * reader , const xmlChar * str )` |
| [`document\xml\xmlTextReaderConstValue`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L200) | `XMLPUBFUN const xmlChar * xmlTextReaderConstValue ( xmlTextReader * reader )` |
| [`document\xml\xmlTextReaderConstXmlLang`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L195) | `XMLPUBFUN const xmlChar * xmlTextReaderConstXmlLang ( xmlTextReader * reader )` |
| [`document\xml\xmlTextReaderConstXmlVersion`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L325) | `XMLPUBFUN const xmlChar * xmlTextReaderConstXmlVersion ( xmlTextReader * reader )` |
| [`document\xml\xmlTextReaderCurrentDoc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L290) | `XMLPUBFUN xmlDoc * xmlTextReaderCurrentDoc ( xmlTextReader * reader )` |
| [`document\xml\xmlTextReaderCurrentNode`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L273) | `XMLPUBFUN xmlNode * xmlTextReaderCurrentNode ( xmlTextReader * reader )` |
| [`document\xml\xmlTextReaderDepth`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L166) | `XMLPUBFUN int xmlTextReaderDepth ( xmlTextReader * reader )` |
| [`document\xml\xmlTextReaderExpand`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L292) | `XMLPUBFUN xmlNode * xmlTextReaderExpand ( xmlTextReader * reader )` |
| [`document\xml\xmlTextReaderGetAttribute`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L230) | `XMLPUBFUN xmlChar * xmlTextReaderGetAttribute ( xmlTextReader * reader , const xmlChar * name )` |
| [`document\xml\xmlTextReaderGetAttributeNo`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L227) | `XMLPUBFUN xmlChar * xmlTextReaderGetAttributeNo ( xmlTextReader * reader , int no )` |
| [`document\xml\xmlTextReaderGetAttributeNs`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L233) | `XMLPUBFUN xmlChar * xmlTextReaderGetAttributeNs ( xmlTextReader * reader , const xmlChar * localName , const xmlChar * namespaceURI )` |
| [`document\xml\xmlTextReaderGetErrorHandler`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L434) | `XMLPUBFUN void xmlTextReaderGetErrorHandler ( xmlTextReader * reader , xmlTextReaderErrorFunc * f , void * * arg )` |
| [`document\xml\xmlTextReaderGetLastError`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L139) | `XMLPUBFUN const xmlError * xmlTextReaderGetLastError ( xmlTextReader * reader )` |
| [`document\xml\xmlTextReaderGetParserColumnNumber`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L279) | `XMLPUBFUN int xmlTextReaderGetParserColumnNumber ( xmlTextReader * reader )` |
| [`document\xml\xmlTextReaderGetParserLineNumber`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L276) | `XMLPUBFUN int xmlTextReaderGetParserLineNumber ( xmlTextReader * reader )` |
| [`document\xml\xmlTextReaderGetParserProp`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L270) | `XMLPUBFUN int xmlTextReaderGetParserProp ( xmlTextReader * reader , int prop )` |
| [`document\xml\xmlTextReaderGetRemainder`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L237) | `XMLPUBFUN xmlParserInputBuffer * xmlTextReaderGetRemainder ( xmlTextReader * reader )` |
| [`document\xml\xmlTextReaderHasAttributes`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L168) | `XMLPUBFUN int xmlTextReaderHasAttributes ( xmlTextReader * reader )` |
| [`document\xml\xmlTextReaderHasValue`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L170) | `XMLPUBFUN int xmlTextReaderHasValue ( xmlTextReader * reader )` |
| [`document\xml\xmlTextReaderIsDefault`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L172) | `XMLPUBFUN int xmlTextReaderIsDefault ( xmlTextReader * reader )` |
| [`document\xml\xmlTextReaderIsEmptyElement`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L174) | `XMLPUBFUN int xmlTextReaderIsEmptyElement ( xmlTextReader * reader )` |
| [`document\xml\xmlTextReaderIsNamespaceDecl`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L182) | `XMLPUBFUN int xmlTextReaderIsNamespaceDecl ( xmlTextReader * reader )` |
| [`document\xml\xmlTextReaderIsValid`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L298) | `XMLPUBFUN int xmlTextReaderIsValid ( xmlTextReader * reader )` |
| [`document\xml\xmlTextReaderLocalName`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L209) | `XMLPUBFUN xmlChar * xmlTextReaderLocalName ( xmlTextReader * reader )` |
| [`document\xml\xmlTextReaderLocatorBaseURI`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L424) | `XMLPUBFUN xmlChar * xmlTextReaderLocatorBaseURI ( xmlTextReaderLocatorPtr locator )` |
| [`document\xml\xmlTextReaderLocatorLineNumber`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L422) | `XMLPUBFUN int xmlTextReaderLocatorLineNumber ( xmlTextReaderLocatorPtr locator )` |
| [`document\xml\xmlTextReaderLookupNamespace`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L239) | `XMLPUBFUN xmlChar * xmlTextReaderLookupNamespace ( xmlTextReader * reader , const xmlChar * prefix )` |
| [`document\xml\xmlTextReaderMoveToAttribute`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L245) | `XMLPUBFUN int xmlTextReaderMoveToAttribute ( xmlTextReader * reader , const xmlChar * name )` |
| [`document\xml\xmlTextReaderMoveToAttributeNo`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L242) | `XMLPUBFUN int xmlTextReaderMoveToAttributeNo ( xmlTextReader * reader , int no )` |
| [`document\xml\xmlTextReaderMoveToAttributeNs`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L248) | `XMLPUBFUN int xmlTextReaderMoveToAttributeNs ( xmlTextReader * reader , const xmlChar * localName , const xmlChar * namespaceURI )` |
| [`document\xml\xmlTextReaderMoveToElement`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L256) | `XMLPUBFUN int xmlTextReaderMoveToElement ( xmlTextReader * reader )` |
| [`document\xml\xmlTextReaderMoveToFirstAttribute`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L252) | `XMLPUBFUN int xmlTextReaderMoveToFirstAttribute ( xmlTextReader * reader )` |
| [`document\xml\xmlTextReaderMoveToNextAttribute`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L254) | `XMLPUBFUN int xmlTextReaderMoveToNextAttribute ( xmlTextReader * reader )` |
| [`document\xml\xmlTextReaderName`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L211) | `XMLPUBFUN xmlChar * xmlTextReaderName ( xmlTextReader * reader )` |
| [`document\xml\xmlTextReaderNamespaceUri`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L213) | `XMLPUBFUN xmlChar * xmlTextReaderNamespaceUri ( xmlTextReader * reader )` |
| [`document\xml\xmlTextReaderNext`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L294) | `XMLPUBFUN int xmlTextReaderNext ( xmlTextReader * reader )` |
| [`document\xml\xmlTextReaderNextSibling`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L296) | `XMLPUBFUN int xmlTextReaderNextSibling ( xmlTextReader * reader )` |
| [`document\xml\xmlTextReaderNodeType`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L176) | `XMLPUBFUN int xmlTextReaderNodeType ( xmlTextReader * reader )` |
| [`document\xml\xmlTextReaderNormalization`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L258) | `XMLPUBFUN int xmlTextReaderNormalization ( xmlTextReader * reader )` |
| [`document\xml\xmlTextReaderPrefix`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L215) | `XMLPUBFUN xmlChar * xmlTextReaderPrefix ( xmlTextReader * reader )` |
| [`document\xml\xmlTextReaderPreserve`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L282) | `XMLPUBFUN xmlNode * xmlTextReaderPreserve ( xmlTextReader * reader )` |
| [`document\xml\xmlTextReaderPreservePattern`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L285) | `XMLPUBFUN int xmlTextReaderPreservePattern ( xmlTextReader * reader , const xmlChar * pattern , const xmlChar * * namespaces )` |
| [`document\xml\xmlTextReaderQuoteChar`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L178) | `XMLPUBFUN int xmlTextReaderQuoteChar ( xmlTextReader * reader )` |
| [`document\xml\xmlTextReaderRead`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L145) | `XMLPUBFUN int xmlTextReaderRead ( xmlTextReader * reader )` |
| [`document\xml\xmlTextReaderReadAttributeValue`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L158) | `XMLPUBFUN int xmlTextReaderReadAttributeValue ( xmlTextReader * reader )` |
| [`document\xml\xmlTextReaderReadInnerXml`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L149) | `XMLPUBFUN xmlChar * xmlTextReaderReadInnerXml ( xmlTextReader * reader )` |
| [`document\xml\xmlTextReaderReadOuterXml`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L152) | `XMLPUBFUN xmlChar * xmlTextReaderReadOuterXml ( xmlTextReader * reader )` |
| [`document\xml\xmlTextReaderReadState`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L180) | `XMLPUBFUN int xmlTextReaderReadState ( xmlTextReader * reader )` |
| [`document\xml\xmlTextReaderReadString`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L156) | `XMLPUBFUN xmlChar * xmlTextReaderReadString ( xmlTextReader * reader )` |
| [`document\xml\xmlTextReaderRelaxNGSetSchema`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L309) | `XMLPUBFUN int xmlTextReaderRelaxNGSetSchema ( xmlTextReader * reader , xmlRelaxNG * schema )` |
| [`document\xml\xmlTextReaderRelaxNGValidate`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L301) | `XMLPUBFUN int xmlTextReaderRelaxNGValidate ( xmlTextReader * reader , const char * rng )` |
| [`document\xml\xmlTextReaderRelaxNGValidateCtxt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L304) | `XMLPUBFUN int xmlTextReaderRelaxNGValidateCtxt ( xmlTextReader * reader , xmlRelaxNGValidCtxt * ctxt , int options )` |
| [`document\xml\xmlTextReaderSchemaValidate`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L314) | `XMLPUBFUN int xmlTextReaderSchemaValidate ( xmlTextReader * reader , const char * xsd )` |
| [`document\xml\xmlTextReaderSchemaValidateCtxt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L317) | `XMLPUBFUN int xmlTextReaderSchemaValidateCtxt ( xmlTextReader * reader , xmlSchemaValidCtxt * ctxt , int options )` |
| [`document\xml\xmlTextReaderSetErrorHandler`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L426) | `XMLPUBFUN void xmlTextReaderSetErrorHandler ( xmlTextReader * reader , xmlTextReaderErrorFunc f , void * arg )` |
| [`document\xml\xmlTextReaderSetMaxAmplification`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L136) | `XMLPUBFUN void xmlTextReaderSetMaxAmplification ( xmlTextReader * reader , unsigned maxAmpl )` |
| [`document\xml\xmlTextReaderSetParserProp`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L266) | `XMLPUBFUN int xmlTextReaderSetParserProp ( xmlTextReader * reader , int prop , int value )` |
| [`document\xml\xmlTextReaderSetResourceLoader`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L439) | `XMLPUBFUN void xmlTextReaderSetResourceLoader ( xmlTextReader * reader , xmlResourceLoader loader , void * data )` |
| [`document\xml\xmlTextReaderSetSchema`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L321) | `XMLPUBFUN int xmlTextReaderSetSchema ( xmlTextReader * reader , xmlSchema * schema )` |
| [`document\xml\xmlTextReaderSetStructuredErrorHandler`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L430) | `XMLPUBFUN void xmlTextReaderSetStructuredErrorHandler ( xmlTextReader * reader , xmlStructuredErrorFunc f , void * arg )` |
| [`document\xml\xmlTextReaderSetup`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L132) | `XMLPUBFUN int xmlTextReaderSetup ( xmlTextReader * reader , xmlParserInputBuffer * input , const char * URL , const char * encoding , int options )` |
| [`document\xml\xmlTextReaderStandalone`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L327) | `XMLPUBFUN int xmlTextReaderStandalone ( xmlTextReader * reader )` |
| [`document\xml\xmlTextReaderValue`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L219) | `XMLPUBFUN xmlChar * xmlTextReaderValue ( xmlTextReader * reader )` |
| [`document\xml\xmlTextReaderXmlLang`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlreader.h#L217) | `XMLPUBFUN xmlChar * xmlTextReaderXmlLang ( xmlTextReader * reader )` |

#### `libxml/xmlregexp.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\xml\xmlRegExecErrInfo`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlregexp.h#L100) | `XML_DEPRECATED XMLPUBFUN int xmlRegExecErrInfo ( xmlRegExecCtxt * exec , const xmlChar * * string , int * nbval , int * nbneg , xmlChar * * values , int * terminal )` |
| [`document\xml\xmlRegExecNextValues`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlregexp.h#L93) | `XML_DEPRECATED XMLPUBFUN int xmlRegExecNextValues ( xmlRegExecCtxt * exec , int * nbval , int * nbneg , xmlChar * * values , int * terminal )` |
| [`document\xml\xmlRegExecPushString`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlregexp.h#L81) | `XML_DEPRECATED XMLPUBFUN int xmlRegExecPushString ( xmlRegExecCtxt * exec , const xmlChar * value , void * data )` |
| [`document\xml\xmlRegExecPushString2`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlregexp.h#L86) | `XML_DEPRECATED XMLPUBFUN int xmlRegExecPushString2 ( xmlRegExecCtxt * exec , const xmlChar * value , const xmlChar * value2 , void * data )` |
| [`document\xml\xmlRegFreeExecCtxt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlregexp.h#L78) | `XML_DEPRECATED XMLPUBFUN void xmlRegFreeExecCtxt ( xmlRegExecCtxt * exec )` |
| [`document\xml\xmlRegFreeRegexp`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlregexp.h#L44) | `XMLPUBFUN void xmlRegFreeRegexp ( xmlRegexp * regexp )` |
| [`document\xml\xmlRegNewExecCtxt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlregexp.h#L73) | `XML_DEPRECATED XMLPUBFUN xmlRegExecCtxt * xmlRegNewExecCtxt ( xmlRegexp * comp , xmlRegExecCallbacks callback , void * data )` |
| [`document\xml\xmlRegexpCompile`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlregexp.h#L43) | `XMLPUBFUN xmlRegexp * xmlRegexpCompile ( const xmlChar * regexp )` |
| [`document\xml\xmlRegexpExec`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlregexp.h#L46) | `XMLPUBFUN int xmlRegexpExec ( xmlRegexp * comp , const xmlChar * value )` |
| [`document\xml\xmlRegexpIsDeterminist`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlregexp.h#L53) | `XMLPUBFUN int xmlRegexpIsDeterminist ( xmlRegexp * comp )` |
| [`document\xml\xmlRegexpPrint`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlregexp.h#L50) | `XML_DEPRECATED XMLPUBFUN void xmlRegexpPrint ( FILE * output , xmlRegexp * regexp )` |

#### `libxml/xmlsave.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\xml\xmlSaveClose`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlsave.h#L124) | `XMLPUBFUN int xmlSaveClose ( xmlSaveCtxt * ctxt )` |
| [`document\xml\xmlSaveDoc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlsave.h#L115) | `XMLPUBFUN long xmlSaveDoc ( xmlSaveCtxt * ctxt , xmlDoc * doc )` |
| [`document\xml\xmlSaveFinish`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlsave.h#L126) | `XMLPUBFUN xmlParserErrors xmlSaveFinish ( xmlSaveCtxt * ctxt )` |
| [`document\xml\xmlSaveFlush`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlsave.h#L122) | `XMLPUBFUN int xmlSaveFlush ( xmlSaveCtxt * ctxt )` |
| [`document\xml\xmlSaveSetAttrEscape`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlsave.h#L136) | `XML_DEPRECATED XMLPUBFUN int xmlSaveSetAttrEscape ( xmlSaveCtxt * ctxt , xmlCharEncodingOutputFunc escape )` |
| [`document\xml\xmlSaveSetEscape`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlsave.h#L132) | `XML_DEPRECATED XMLPUBFUN int xmlSaveSetEscape ( xmlSaveCtxt * ctxt , xmlCharEncodingOutputFunc escape )` |
| [`document\xml\xmlSaveSetIndentString`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlsave.h#L128) | `XMLPUBFUN int xmlSaveSetIndentString ( xmlSaveCtxt * ctxt , const char * indent )` |
| [`document\xml\xmlSaveToBuffer`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlsave.h#L103) | `XMLPUBFUN xmlSaveCtxt * xmlSaveToBuffer ( xmlBuffer * buffer , const char * encoding , int options )` |
| [`document\xml\xmlSaveToFd`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlsave.h#L94) | `XMLPUBFUN xmlSaveCtxt * xmlSaveToFd ( int fd , const char * encoding , int options )` |
| [`document\xml\xmlSaveToFilename`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlsave.h#L98) | `XMLPUBFUN xmlSaveCtxt * xmlSaveToFilename ( const char * filename , const char * encoding , int options )` |
| [`document\xml\xmlSaveToIO`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlsave.h#L108) | `XMLPUBFUN xmlSaveCtxt * xmlSaveToIO ( xmlOutputWriteCallback iowrite , xmlOutputCloseCallback ioclose , void * ioctx , const char * encoding , int options )` |
| [`document\xml\xmlSaveTree`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlsave.h#L118) | `XMLPUBFUN long xmlSaveTree ( xmlSaveCtxt * ctxt , xmlNode * node )` |
| [`document\xml\xmlThrDefIndentTreeOutput`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlsave.h#L141) | `XML_DEPRECATED XMLPUBFUN int xmlThrDefIndentTreeOutput ( int v )` |
| [`document\xml\xmlThrDefSaveNoEmptyTags`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlsave.h#L147) | `XML_DEPRECATED XMLPUBFUN int xmlThrDefSaveNoEmptyTags ( int v )` |
| [`document\xml\xmlThrDefTreeIndentString`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlsave.h#L144) | `XML_DEPRECATED XMLPUBFUN const char * xmlThrDefTreeIndentString ( const char * v )` |

#### `libxml/xmlstring.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\xml\xmlCharStrdup`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L48) | `XMLPUBFUN xmlChar * xmlCharStrdup ( const char * cur )` |
| [`document\xml\xmlCharStrndup`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L45) | `XMLPUBFUN xmlChar * xmlCharStrndup ( const char * cur , int len )` |
| [`document\xml\xmlCheckUTF8`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L111) | `XMLPUBFUN int xmlCheckUTF8 ( const unsigned char * utf )` |
| [`document\xml\xmlGetUTF8Char`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L108) | `XMLPUBFUN int xmlGetUTF8Char ( const unsigned char * utf , int * len )` |
| [`document\xml\xmlStrEqual`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L77) | `XMLPUBFUN int xmlStrEqual ( const xmlChar * str1 , const xmlChar * str2 )` |
| [`document\xml\xmlStrPrintf`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L97) | `XMLPUBFUN int xmlStrPrintf ( xmlChar * buf , int len , const char * msg , ... ) LIBXML_ATTR_FORMAT ( 3 , 4 )` |
| [`document\xml\xmlStrQEqual`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L80) | `XMLPUBFUN int xmlStrQEqual ( const xmlChar * pref , const xmlChar * name , const xmlChar * str )` |
| [`document\xml\xmlStrVPrintf`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L102) | `XMLPUBFUN int xmlStrVPrintf ( xmlChar * buf , int len , const char * msg , va_list ap ) LIBXML_ATTR_FORMAT ( 3 , 0 )` |
| [`document\xml\xmlStrcasecmp`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L70) | `XMLPUBFUN int xmlStrcasecmp ( const xmlChar * str1 , const xmlChar * str2 )` |
| [`document\xml\xmlStrcasestr`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L60) | `XMLPUBFUN const xmlChar * xmlStrcasestr ( const xmlChar * str , const xmlChar * val )` |
| [`document\xml\xmlStrcat`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L86) | `XMLPUBFUN xmlChar * xmlStrcat ( xmlChar * cur , const xmlChar * add )` |
| [`document\xml\xmlStrchr`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L54) | `XMLPUBFUN const xmlChar * xmlStrchr ( const xmlChar * str , xmlChar val )` |
| [`document\xml\xmlStrcmp`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L63) | `XMLPUBFUN int xmlStrcmp ( const xmlChar * str1 , const xmlChar * str2 )` |
| [`document\xml\xmlStrdup`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L40) | `XMLPUBFUN xmlChar * xmlStrdup ( const xmlChar * cur )` |
| [`document\xml\xmlStrlen`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L84) | `XMLPUBFUN int xmlStrlen ( const xmlChar * str )` |
| [`document\xml\xmlStrncasecmp`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L73) | `XMLPUBFUN int xmlStrncasecmp ( const xmlChar * str1 , const xmlChar * str2 , int len )` |
| [`document\xml\xmlStrncat`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L89) | `XMLPUBFUN xmlChar * xmlStrncat ( xmlChar * cur , const xmlChar * add , int len )` |
| [`document\xml\xmlStrncatNew`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L93) | `XMLPUBFUN xmlChar * xmlStrncatNew ( const xmlChar * str1 , const xmlChar * str2 , int len )` |
| [`document\xml\xmlStrncmp`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L66) | `XMLPUBFUN int xmlStrncmp ( const xmlChar * str1 , const xmlChar * str2 , int len )` |
| [`document\xml\xmlStrndup`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L42) | `XMLPUBFUN xmlChar * xmlStrndup ( const xmlChar * cur , int len )` |
| [`document\xml\xmlStrstr`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L57) | `XMLPUBFUN const xmlChar * xmlStrstr ( const xmlChar * str , const xmlChar * val )` |
| [`document\xml\xmlStrsub`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L50) | `XMLPUBFUN xmlChar * xmlStrsub ( const xmlChar * str , int start , int len )` |
| [`document\xml\xmlUTF8Charcmp`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L133) | `XMLPUBFUN int xmlUTF8Charcmp ( const xmlChar * utf1 , const xmlChar * utf2 )` |
| [`document\xml\xmlUTF8Size`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L131) | `XMLPUBFUN int xmlUTF8Size ( const xmlChar * utf )` |
| [`document\xml\xmlUTF8Strlen`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L129) | `XMLPUBFUN int xmlUTF8Strlen ( const xmlChar * utf )` |
| [`document\xml\xmlUTF8Strloc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L122) | `XMLPUBFUN int xmlUTF8Strloc ( const xmlChar * utf , const xmlChar * utfchar )` |
| [`document\xml\xmlUTF8Strndup`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L116) | `XMLPUBFUN xmlChar * xmlUTF8Strndup ( const xmlChar * utf , int len )` |
| [`document\xml\xmlUTF8Strpos`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L119) | `XMLPUBFUN const xmlChar * xmlUTF8Strpos ( const xmlChar * utf , int pos )` |
| [`document\xml\xmlUTF8Strsize`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L113) | `XMLPUBFUN int xmlUTF8Strsize ( const xmlChar * utf , int len )` |
| [`document\xml\xmlUTF8Strsub`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlstring.h#L125) | `XMLPUBFUN xmlChar * xmlUTF8Strsub ( const xmlChar * utf , int start , int len )` |

#### `libxml/xmlwriter.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\xml\xmlFreeTextWriter`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L49) | `XMLPUBFUN void xmlFreeTextWriter ( xmlTextWriter * writer )` |
| [`document\xml\xmlNewTextWriter`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L37) | `XMLPUBFUN xmlTextWriter * xmlNewTextWriter ( xmlOutputBuffer * out )` |
| [`document\xml\xmlNewTextWriterDoc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L45) | `XMLPUBFUN xmlTextWriter * xmlNewTextWriterDoc ( xmlDoc * * doc , int compression )` |
| [`document\xml\xmlNewTextWriterFilename`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L39) | `XMLPUBFUN xmlTextWriter * xmlNewTextWriterFilename ( const char * uri , int compression )` |
| [`document\xml\xmlNewTextWriterMemory`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L41) | `XMLPUBFUN xmlTextWriter * xmlNewTextWriterMemory ( xmlBuffer * buf , int compression )` |
| [`document\xml\xmlNewTextWriterPushParser`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L43) | `XMLPUBFUN xmlTextWriter * xmlNewTextWriterPushParser ( xmlParserCtxt * ctxt , int compression )` |
| [`document\xml\xmlNewTextWriterTree`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L47) | `XMLPUBFUN xmlTextWriter * xmlNewTextWriterTree ( xmlDoc * doc , xmlNode * node , int compression )` |
| [`document\xml\xmlTextWriterClose`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L481) | `XMLPUBFUN int xmlTextWriterClose ( xmlTextWriter * writer )` |
| [`document\xml\xmlTextWriterEndAttribute`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L200) | `XMLPUBFUN int xmlTextWriterEndAttribute ( xmlTextWriter * writer )` |
| [`document\xml\xmlTextWriterEndCDATA`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L283) | `XMLPUBFUN int xmlTextWriterEndCDATA ( xmlTextWriter * writer )` |
| [`document\xml\xmlTextWriterEndComment`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L72) | `XMLPUBFUN int xmlTextWriterEndComment ( xmlTextWriter * writer )` |
| [`document\xml\xmlTextWriterEndDTD`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L308) | `XMLPUBFUN int xmlTextWriterEndDTD ( xmlTextWriter * writer )` |
| [`document\xml\xmlTextWriterEndDTDAttlist`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L375) | `XMLPUBFUN int xmlTextWriterEndDTDAttlist ( xmlTextWriter * writer )` |
| [`document\xml\xmlTextWriterEndDTDElement`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L345) | `XMLPUBFUN int xmlTextWriterEndDTDElement ( xmlTextWriter * writer )` |
| [`document\xml\xmlTextWriterEndDTDEntity`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L405) | `XMLPUBFUN int xmlTextWriterEndDTDEntity ( xmlTextWriter * writer )` |
| [`document\xml\xmlTextWriterEndDocument`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L64) | `XMLPUBFUN int xmlTextWriterEndDocument ( xmlTextWriter * writer )` |
| [`document\xml\xmlTextWriterEndElement`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L100) | `XMLPUBFUN int xmlTextWriterEndElement ( xmlTextWriter * writer )` |
| [`document\xml\xmlTextWriterEndPI`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L254) | `XMLPUBFUN int xmlTextWriterEndPI ( xmlTextWriter * writer )` |
| [`document\xml\xmlTextWriterFlush`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L480) | `XMLPUBFUN int xmlTextWriterFlush ( xmlTextWriter * writer )` |
| [`document\xml\xmlTextWriterFullEndElement`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L101) | `XMLPUBFUN int xmlTextWriterFullEndElement ( xmlTextWriter * writer )` |
| [`document\xml\xmlTextWriterSetIndent`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L468) | `XMLPUBFUN int xmlTextWriterSetIndent ( xmlTextWriter * writer , int indent )` |
| [`document\xml\xmlTextWriterSetIndentString`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L470) | `XMLPUBFUN int xmlTextWriterSetIndentString ( xmlTextWriter * writer , const xmlChar * str )` |
| [`document\xml\xmlTextWriterSetQuoteChar`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L474) | `XMLPUBFUN int xmlTextWriterSetQuoteChar ( xmlTextWriter * writer , xmlChar quotechar )` |
| [`document\xml\xmlTextWriterStartAttribute`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L190) | `XMLPUBFUN int xmlTextWriterStartAttribute ( xmlTextWriter * writer , const xmlChar * name )` |
| [`document\xml\xmlTextWriterStartAttributeNS`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L192) | `XMLPUBFUN int xmlTextWriterStartAttributeNS ( xmlTextWriter * writer , const xmlChar * prefix , const xmlChar * name , const xmlChar * namespaceURI )` |
| [`document\xml\xmlTextWriterStartCDATA`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L282) | `XMLPUBFUN int xmlTextWriterStartCDATA ( xmlTextWriter * writer )` |
| [`document\xml\xmlTextWriterStartComment`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L70) | `XMLPUBFUN int xmlTextWriterStartComment ( xmlTextWriter * writer )` |
| [`document\xml\xmlTextWriterStartDTD`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L304) | `XMLPUBFUN int xmlTextWriterStartDTD ( xmlTextWriter * writer , const xmlChar * name , const xmlChar * pubid , const xmlChar * sysid )` |
| [`document\xml\xmlTextWriterStartDTDAttlist`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L373) | `XMLPUBFUN int xmlTextWriterStartDTDAttlist ( xmlTextWriter * writer , const xmlChar * name )` |
| [`document\xml\xmlTextWriterStartDTDElement`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L343) | `XMLPUBFUN int xmlTextWriterStartDTDElement ( xmlTextWriter * writer , const xmlChar * name )` |
| [`document\xml\xmlTextWriterStartDTDEntity`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L403) | `XMLPUBFUN int xmlTextWriterStartDTDEntity ( xmlTextWriter * writer , int pe , const xmlChar * name )` |
| [`document\xml\xmlTextWriterStartDocument`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L60) | `XMLPUBFUN int xmlTextWriterStartDocument ( xmlTextWriter * writer , const char * version , const char * encoding , const char * standalone )` |
| [`document\xml\xmlTextWriterStartElement`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L91) | `XMLPUBFUN int xmlTextWriterStartElement ( xmlTextWriter * writer , const xmlChar * name )` |
| [`document\xml\xmlTextWriterStartElementNS`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L93) | `XMLPUBFUN int xmlTextWriterStartElementNS ( xmlTextWriter * writer , const xmlChar * prefix , const xmlChar * name , const xmlChar * namespaceURI )` |
| [`document\xml\xmlTextWriterStartPI`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L252) | `XMLPUBFUN int xmlTextWriterStartPI ( xmlTextWriter * writer , const xmlChar * target )` |
| [`document\xml\xmlTextWriterWriteAttribute`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L217) | `XMLPUBFUN int xmlTextWriterWriteAttribute ( xmlTextWriter * writer , const xmlChar * name , const xmlChar * content )` |
| [`document\xml\xmlTextWriterWriteAttributeNS`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L237) | `XMLPUBFUN int xmlTextWriterWriteAttributeNS ( xmlTextWriter * writer , const xmlChar * prefix , const xmlChar * name , const xmlChar * namespaceURI , const xmlChar * content )` |
| [`document\xml\xmlTextWriterWriteBase64`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L179) | `XMLPUBFUN int xmlTextWriterWriteBase64 ( xmlTextWriter * writer , const char * data , int start , int len )` |
| [`document\xml\xmlTextWriterWriteBinHex`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L182) | `XMLPUBFUN int xmlTextWriterWriteBinHex ( xmlTextWriter * writer , const char * data , int start , int len )` |
| [`document\xml\xmlTextWriterWriteCDATA`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L297) | `XMLPUBFUN int xmlTextWriterWriteCDATA ( xmlTextWriter * writer , const xmlChar * content )` |
| [`document\xml\xmlTextWriterWriteComment`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L82) | `XMLPUBFUN int xmlTextWriterWriteComment ( xmlTextWriter * writer , const xmlChar * content )` |
| [`document\xml\xmlTextWriterWriteDTD`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L328) | `XMLPUBFUN int xmlTextWriterWriteDTD ( xmlTextWriter * writer , const xmlChar * name , const xmlChar * pubid , const xmlChar * sysid , const xmlChar * subset )` |
| [`document\xml\xmlTextWriterWriteDTDAttlist`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L392) | `XMLPUBFUN int xmlTextWriterWriteDTDAttlist ( xmlTextWriter * writer , const xmlChar * name , const xmlChar * content )` |
| [`document\xml\xmlTextWriterWriteDTDElement`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L362) | `XMLPUBFUN int xmlTextWriterWriteDTDElement ( xmlTextWriter * writer , const xmlChar * name , const xmlChar * content )` |
| [`document\xml\xmlTextWriterWriteDTDEntity`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L443) | `XMLPUBFUN int xmlTextWriterWriteDTDEntity ( xmlTextWriter * writer , int pe , const xmlChar * name , const xmlChar * pubid , const xmlChar * sysid , const xmlChar * ndataid , const xmlChar * content )` |
| [`document\xml\xmlTextWriterWriteDTDExternalEntity`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L430) | `XMLPUBFUN int xmlTextWriterWriteDTDExternalEntity ( xmlTextWriter * writer , int pe , const xmlChar * name , const xmlChar * pubid , const xmlChar * sysid , const xmlChar * ndataid )` |
| [`document\xml\xmlTextWriterWriteDTDExternalEntityContents`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L437) | `XMLPUBFUN int xmlTextWriterWriteDTDExternalEntityContents ( xmlTextWriter * writer , const xmlChar * pubid , const xmlChar * sysid , const xmlChar * ndataid )` |
| [`document\xml\xmlTextWriterWriteDTDInternalEntity`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L425) | `XMLPUBFUN int xmlTextWriterWriteDTDInternalEntity ( xmlTextWriter * writer , int pe , const xmlChar * name , const xmlChar * content )` |
| [`document\xml\xmlTextWriterWriteDTDNotation`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L459) | `XMLPUBFUN int xmlTextWriterWriteDTDNotation ( xmlTextWriter * writer , const xmlChar * name , const xmlChar * pubid , const xmlChar * sysid )` |
| [`document\xml\xmlTextWriterWriteElement`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L118) | `XMLPUBFUN int xmlTextWriterWriteElement ( xmlTextWriter * writer , const xmlChar * name , const xmlChar * content )` |
| [`document\xml\xmlTextWriterWriteElementNS`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L138) | `XMLPUBFUN int xmlTextWriterWriteElementNS ( xmlTextWriter * writer , const xmlChar * prefix , const xmlChar * name , const xmlChar * namespaceURI , const xmlChar * content )` |
| [`document\xml\xmlTextWriterWriteFormatAttribute`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L207) | `XMLPUBFUN int xmlTextWriterWriteFormatAttribute ( xmlTextWriter * writer , const xmlChar * name , const char * format , ... ) LIBXML_ATTR_FORMAT ( 3 , 4 )` |
| [`document\xml\xmlTextWriterWriteFormatAttributeNS`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L223) | `XMLPUBFUN int xmlTextWriterWriteFormatAttributeNS ( xmlTextWriter * writer , const xmlChar * prefix , const xmlChar * name , const xmlChar * namespaceURI , const char * format , ... ) LIBXML_ATTR_FORMAT ( 5 , 6 )` |
| [`document\xml\xmlTextWriterWriteFormatCDATA`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L289) | `XMLPUBFUN int xmlTextWriterWriteFormatCDATA ( xmlTextWriter * writer , const char * format , ... ) LIBXML_ATTR_FORMAT ( 2 , 3 )` |
| [`document\xml\xmlTextWriterWriteFormatComment`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L74) | `XMLPUBFUN int xmlTextWriterWriteFormatComment ( xmlTextWriter * writer , const char * format , ... ) LIBXML_ATTR_FORMAT ( 2 , 3 )` |
| [`document\xml\xmlTextWriterWriteFormatDTD`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L314) | `XMLPUBFUN int xmlTextWriterWriteFormatDTD ( xmlTextWriter * writer , const xmlChar * name , const xmlChar * pubid , const xmlChar * sysid , const char * format , ... ) LIBXML_ATTR_FORMAT ( 5 , 6 )` |
| [`document\xml\xmlTextWriterWriteFormatDTDAttlist`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L382) | `XMLPUBFUN int xmlTextWriterWriteFormatDTDAttlist ( xmlTextWriter * writer , const xmlChar * name , const char * format , ... ) LIBXML_ATTR_FORMAT ( 3 , 4 )` |
| [`document\xml\xmlTextWriterWriteFormatDTDElement`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L352) | `XMLPUBFUN int xmlTextWriterWriteFormatDTDElement ( xmlTextWriter * writer , const xmlChar * name , const char * format , ... ) LIBXML_ATTR_FORMAT ( 3 , 4 )` |
| [`document\xml\xmlTextWriterWriteFormatDTDInternalEntity`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L412) | `XMLPUBFUN int xmlTextWriterWriteFormatDTDInternalEntity ( xmlTextWriter * writer , int pe , const xmlChar * name , const char * format , ... ) LIBXML_ATTR_FORMAT ( 4 , 5 )` |
| [`document\xml\xmlTextWriterWriteFormatElement`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L108) | `XMLPUBFUN int xmlTextWriterWriteFormatElement ( xmlTextWriter * writer , const xmlChar * name , const char * format , ... ) LIBXML_ATTR_FORMAT ( 3 , 4 )` |
| [`document\xml\xmlTextWriterWriteFormatElementNS`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L124) | `XMLPUBFUN int xmlTextWriterWriteFormatElementNS ( xmlTextWriter * writer , const xmlChar * prefix , const xmlChar * name , const xmlChar * namespaceURI , const char * format , ... ) LIBXML_ATTR_FORMAT ( 5 , 6 )` |
| [`document\xml\xmlTextWriterWriteFormatPI`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L260) | `XMLPUBFUN int xmlTextWriterWriteFormatPI ( xmlTextWriter * writer , const xmlChar * target , const char * format , ... ) LIBXML_ATTR_FORMAT ( 3 , 4 )` |
| [`document\xml\xmlTextWriterWriteFormatRaw`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L152) | `XMLPUBFUN int xmlTextWriterWriteFormatRaw ( xmlTextWriter * writer , const char * format , ... ) LIBXML_ATTR_FORMAT ( 2 , 3 )` |
| [`document\xml\xmlTextWriterWriteFormatString`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L165) | `XMLPUBFUN int xmlTextWriterWriteFormatString ( xmlTextWriter * writer , const char * format , ... ) LIBXML_ATTR_FORMAT ( 2 , 3 )` |
| [`document\xml\xmlTextWriterWritePI`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L270) | `XMLPUBFUN int xmlTextWriterWritePI ( xmlTextWriter * writer , const xmlChar * target , const xmlChar * content )` |
| [`document\xml\xmlTextWriterWriteRaw`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L163) | `XMLPUBFUN int xmlTextWriterWriteRaw ( xmlTextWriter * writer , const xmlChar * content )` |
| [`document\xml\xmlTextWriterWriteRawLen`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L160) | `XMLPUBFUN int xmlTextWriterWriteRawLen ( xmlTextWriter * writer , const xmlChar * content , int len )` |
| [`document\xml\xmlTextWriterWriteString`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L176) | `XMLPUBFUN int xmlTextWriterWriteString ( xmlTextWriter * writer , const xmlChar * content )` |
| [`document\xml\xmlTextWriterWriteVFormatAttribute`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L212) | `XMLPUBFUN int xmlTextWriterWriteVFormatAttribute ( xmlTextWriter * writer , const xmlChar * name , const char * format , va_list argptr ) LIBXML_ATTR_FORMAT ( 3 , 0 )` |
| [`document\xml\xmlTextWriterWriteVFormatAttributeNS`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L230) | `XMLPUBFUN int xmlTextWriterWriteVFormatAttributeNS ( xmlTextWriter * writer , const xmlChar * prefix , const xmlChar * name , const xmlChar * namespaceURI , const char * format , va_list argptr ) LIBXML_ATTR_FORMAT ( 5 , 0 )` |
| [`document\xml\xmlTextWriterWriteVFormatCDATA`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L293) | `XMLPUBFUN int xmlTextWriterWriteVFormatCDATA ( xmlTextWriter * writer , const char * format , va_list argptr ) LIBXML_ATTR_FORMAT ( 2 , 0 )` |
| [`document\xml\xmlTextWriterWriteVFormatComment`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L78) | `XMLPUBFUN int xmlTextWriterWriteVFormatComment ( xmlTextWriter * writer , const char * format , va_list argptr ) LIBXML_ATTR_FORMAT ( 2 , 0 )` |
| [`document\xml\xmlTextWriterWriteVFormatDTD`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L321) | `XMLPUBFUN int xmlTextWriterWriteVFormatDTD ( xmlTextWriter * writer , const xmlChar * name , const xmlChar * pubid , const xmlChar * sysid , const char * format , va_list argptr ) LIBXML_ATTR_FORMAT ( 5 , 0 )` |
| [`document\xml\xmlTextWriterWriteVFormatDTDAttlist`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L387) | `XMLPUBFUN int xmlTextWriterWriteVFormatDTDAttlist ( xmlTextWriter * writer , const xmlChar * name , const char * format , va_list argptr ) LIBXML_ATTR_FORMAT ( 3 , 0 )` |
| [`document\xml\xmlTextWriterWriteVFormatDTDElement`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L357) | `XMLPUBFUN int xmlTextWriterWriteVFormatDTDElement ( xmlTextWriter * writer , const xmlChar * name , const char * format , va_list argptr ) LIBXML_ATTR_FORMAT ( 3 , 0 )` |
| [`document\xml\xmlTextWriterWriteVFormatDTDInternalEntity`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L418) | `XMLPUBFUN int xmlTextWriterWriteVFormatDTDInternalEntity ( xmlTextWriter * writer , int pe , const xmlChar * name , const char * format , va_list argptr ) LIBXML_ATTR_FORMAT ( 4 , 0 )` |
| [`document\xml\xmlTextWriterWriteVFormatElement`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L113) | `XMLPUBFUN int xmlTextWriterWriteVFormatElement ( xmlTextWriter * writer , const xmlChar * name , const char * format , va_list argptr ) LIBXML_ATTR_FORMAT ( 3 , 0 )` |
| [`document\xml\xmlTextWriterWriteVFormatElementNS`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L131) | `XMLPUBFUN int xmlTextWriterWriteVFormatElementNS ( xmlTextWriter * writer , const xmlChar * prefix , const xmlChar * name , const xmlChar * namespaceURI , const char * format , va_list argptr ) LIBXML_ATTR_FORMAT ( 5 , 0 )` |
| [`document\xml\xmlTextWriterWriteVFormatPI`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L265) | `XMLPUBFUN int xmlTextWriterWriteVFormatPI ( xmlTextWriter * writer , const xmlChar * target , const char * format , va_list argptr ) LIBXML_ATTR_FORMAT ( 3 , 0 )` |
| [`document\xml\xmlTextWriterWriteVFormatRaw`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L156) | `XMLPUBFUN int xmlTextWriterWriteVFormatRaw ( xmlTextWriter * writer , const char * format , va_list argptr ) LIBXML_ATTR_FORMAT ( 2 , 0 )` |
| [`document\xml\xmlTextWriterWriteVFormatString`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlwriter.h#L170) | `XMLPUBFUN int xmlTextWriterWriteVFormatString ( xmlTextWriter * writer , const char * format , va_list argptr ) LIBXML_ATTR_FORMAT ( 2 , 0 )` |

#### `libxml/xpointer.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\xml\xmlXPtrEval`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpointer.h#L44) | `XMLPUBFUN xmlXPathObject * xmlXPtrEval ( const xmlChar * str , xmlXPathContext * ctx )` |
| [`document\xml\xmlXPtrNewContext`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xpointer.h#L40) | `XML_DEPRECATED XMLPUBFUN xmlXPathContext * xmlXPtrNewContext ( xmlDoc * doc , xmlNode * here , xmlNode * origin )` |

[Все группы операторов](../operators.ru.md) · [XML](document-xml.ru.md)
