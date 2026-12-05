# libxml2 — libxml/valid.h … libxml/xmlmodule.h

[Все группы операторов](../operators.ru.md) · [XML](document-xml.ru.md)

Группа: `document\xml`.

<a id="library-scientific-formats-libxml2"></a>
## libxml2

Разбор XML и изменение деревьев используют строки xmlChar, обычно с байтами UTF-8.

[Справка библиотеки](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3) · [Каталог операций](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `libxml/valid.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\xml\xmlAddAttributeDecl`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L208) | `XMLPUBFUN xmlAttribute * xmlAddAttributeDecl ( xmlValidCtxt * ctxt , xmlDtd * dtd , const xmlChar * elem , const xmlChar * name , const xmlChar * ns , xmlAttributeType type , xmlAttributeDefault def , const xmlChar * defaultValue , xmlEnumeration * tree )` |
| [`document\xml\xmlAddElementDecl`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L173) | `XMLPUBFUN xmlElement * xmlAddElementDecl ( xmlValidCtxt * ctxt , xmlDtd * dtd , const xmlChar * name , xmlElementTypeVal type , xmlElementContent * content )` |
| [`document\xml\xmlAddID`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L239) | `XMLPUBFUN xmlID * xmlAddID ( xmlValidCtxt * ctxt , xmlDoc * doc , const xmlChar * value , xmlAttr * attr )` |
| [`document\xml\xmlAddIDSafe`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L236) | `XMLPUBFUN int xmlAddIDSafe ( xmlAttr * attr , const xmlChar * value )` |
| [`document\xml\xmlAddNotationDecl`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L111) | `XMLPUBFUN xmlNotation * xmlAddNotationDecl ( xmlValidCtxt * ctxt , xmlDtd * dtd , const xmlChar * name , const xmlChar * publicId , const xmlChar * systemId )` |
| [`document\xml\xmlAddRef`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L259) | `XML_DEPRECATED XMLPUBFUN xmlRef * xmlAddRef ( xmlValidCtxt * ctxt , xmlDoc * doc , const xmlChar * value , xmlAttr * attr )` |
| [`document\xml\xmlCopyAttributeTable`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L219) | `XML_DEPRECATED XMLPUBFUN xmlAttributeTable * xmlCopyAttributeTable ( xmlAttributeTable * table )` |
| [`document\xml\xmlCopyDocElementContent`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L151) | `XML_DEPRECATED XMLPUBFUN xmlElementContent * xmlCopyDocElementContent ( xmlDoc * doc , xmlElementContent * content )` |
| [`document\xml\xmlCopyElementContent`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L140) | `XML_DEPRECATED XMLPUBFUN xmlElementContent * xmlCopyElementContent ( xmlElementContent * content )` |
| [`document\xml\xmlCopyElementTable`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L180) | `XML_DEPRECATED XMLPUBFUN xmlElementTable * xmlCopyElementTable ( xmlElementTable * table )` |
| [`document\xml\xmlCopyEnumeration`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L204) | `XML_DEPRECATED XMLPUBFUN xmlEnumeration * xmlCopyEnumeration ( xmlEnumeration * cur )` |
| [`document\xml\xmlCopyNotationTable`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L118) | `XML_DEPRECATED XMLPUBFUN xmlNotationTable * xmlCopyNotationTable ( xmlNotationTable * table )` |
| [`document\xml\xmlCreateEnumeration`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L198) | `XML_DEPRECATED XMLPUBFUN xmlEnumeration * xmlCreateEnumeration ( const xmlChar * name )` |
| [`document\xml\xmlDumpAttributeDecl`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L230) | `XML_DEPRECATED XMLPUBFUN void xmlDumpAttributeDecl ( xmlBuffer * buf , xmlAttribute * attr )` |
| [`document\xml\xmlDumpAttributeTable`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L226) | `XML_DEPRECATED XMLPUBFUN void xmlDumpAttributeTable ( xmlBuffer * buf , xmlAttributeTable * table )` |
| [`document\xml\xmlDumpElementDecl`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L191) | `XML_DEPRECATED XMLPUBFUN void xmlDumpElementDecl ( xmlBuffer * buf , xmlElement * elem )` |
| [`document\xml\xmlDumpElementTable`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L187) | `XML_DEPRECATED XMLPUBFUN void xmlDumpElementTable ( xmlBuffer * buf , xmlElementTable * table )` |
| [`document\xml\xmlDumpNotationDecl`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L125) | `XML_DEPRECATED XMLPUBFUN void xmlDumpNotationDecl ( xmlBuffer * buf , xmlNotation * nota )` |
| [`document\xml\xmlDumpNotationTable`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L129) | `XMLPUBFUN void xmlDumpNotationTable ( xmlBuffer * buf , xmlNotationTable * table )` |
| [`document\xml\xmlFreeAttributeTable`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L222) | `XML_DEPRECATED XMLPUBFUN void xmlFreeAttributeTable ( xmlAttributeTable * table )` |
| [`document\xml\xmlFreeDocElementContent`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L155) | `XML_DEPRECATED XMLPUBFUN void xmlFreeDocElementContent ( xmlDoc * doc , xmlElementContent * cur )` |
| [`document\xml\xmlFreeElementContent`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L143) | `XML_DEPRECATED XMLPUBFUN void xmlFreeElementContent ( xmlElementContent * cur )` |
| [`document\xml\xmlFreeElementTable`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L183) | `XML_DEPRECATED XMLPUBFUN void xmlFreeElementTable ( xmlElementTable * table )` |
| [`document\xml\xmlFreeEnumeration`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L201) | `XMLPUBFUN void xmlFreeEnumeration ( xmlEnumeration * cur )` |
| [`document\xml\xmlFreeIDTable`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L244) | `XMLPUBFUN void xmlFreeIDTable ( xmlIDTable * table )` |
| [`document\xml\xmlFreeNotationTable`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L121) | `XML_DEPRECATED XMLPUBFUN void xmlFreeNotationTable ( xmlNotationTable * table )` |
| [`document\xml\xmlFreeRefTable`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L265) | `XML_DEPRECATED XMLPUBFUN void xmlFreeRefTable ( xmlRefTable * table )` |
| [`document\xml\xmlFreeValidCtxt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L288) | `XMLPUBFUN void xmlFreeValidCtxt ( xmlValidCtxt * )` |
| [`document\xml\xmlGetDtdAttrDesc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L377) | `XMLPUBFUN xmlAttribute * xmlGetDtdAttrDesc ( xmlDtd * dtd , const xmlChar * elem , const xmlChar * name )` |
| [`document\xml\xmlGetDtdElementDesc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L393) | `XMLPUBFUN xmlElement * xmlGetDtdElementDesc ( xmlDtd * dtd , const xmlChar * name )` |
| [`document\xml\xmlGetDtdNotationDesc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L386) | `XMLPUBFUN xmlNotation * xmlGetDtdNotationDesc ( xmlDtd * dtd , const xmlChar * name )` |
| [`document\xml\xmlGetDtdQAttrDesc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L381) | `XMLPUBFUN xmlAttribute * xmlGetDtdQAttrDesc ( xmlDtd * dtd , const xmlChar * elem , const xmlChar * name , const xmlChar * prefix )` |
| [`document\xml\xmlGetDtdQElementDesc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L389) | `XMLPUBFUN xmlElement * xmlGetDtdQElementDesc ( xmlDtd * dtd , const xmlChar * name , const xmlChar * prefix )` |
| [`document\xml\xmlGetID`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L246) | `XMLPUBFUN xmlAttr * xmlGetID ( xmlDoc * doc , const xmlChar * ID )` |
| [`document\xml\xmlGetRefs`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L277) | `XML_DEPRECATED XMLPUBFUN xmlList * xmlGetRefs ( xmlDoc * doc , const xmlChar * ID )` |
| [`document\xml\xmlIsID`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L249) | `XMLPUBFUN int xmlIsID ( xmlDoc * doc , xmlNode * elem , xmlAttr * attr )` |
| [`document\xml\xmlIsMixedElement`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L374) | `XML_DEPRECATED XMLPUBFUN int xmlIsMixedElement ( xmlDoc * doc , const xmlChar * name )` |
| [`document\xml\xmlIsRef`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L268) | `XML_DEPRECATED XMLPUBFUN int xmlIsRef ( xmlDoc * doc , xmlNode * elem , xmlAttr * attr )` |
| [`document\xml\xmlNewDocElementContent`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L146) | `XML_DEPRECATED XMLPUBFUN xmlElementContent * xmlNewDocElementContent ( xmlDoc * doc , const xmlChar * name , xmlElementContentType type )` |
| [`document\xml\xmlNewElementContent`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L136) | `XML_DEPRECATED XMLPUBFUN xmlElementContent * xmlNewElementContent ( const xmlChar * name , xmlElementContentType type )` |
| [`document\xml\xmlNewValidCtxt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L286) | `XMLPUBFUN xmlValidCtxt * xmlNewValidCtxt ( void )` |
| [`document\xml\xmlRemoveID`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L253) | `XMLPUBFUN int xmlRemoveID ( xmlDoc * doc , xmlAttr * attr )` |
| [`document\xml\xmlRemoveRef`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L273) | `XML_DEPRECATED XMLPUBFUN int xmlRemoveRef ( xmlDoc * doc , xmlAttr * attr )` |
| [`document\xml\xmlSnprintfElementContent`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L159) | `XML_DEPRECATED XMLPUBFUN void xmlSnprintfElementContent ( char * buf , int size , xmlElementContent * content , int englob )` |
| [`document\xml\xmlSprintfElementContent`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L166) | `XML_DEPRECATED XMLPUBFUN void xmlSprintfElementContent ( char * buf , xmlElementContent * content , int englob )` |
| [`document\xml\xmlValidBuildContentModel`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L425) | `XML_DEPRECATED XMLPUBFUN int xmlValidBuildContentModel ( xmlValidCtxt * ctxt , xmlElement * elem )` |
| [`document\xml\xmlValidCtxtNormalizeAttributeValue`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L307) | `XML_DEPRECATED XMLPUBFUN xmlChar * xmlValidCtxtNormalizeAttributeValue ( xmlValidCtxt * ctxt , xmlDoc * doc , xmlNode * elem , const xmlChar * name , const xmlChar * value )` |
| [`document\xml\xmlValidGetPotentialChildren`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L399) | `XMLPUBFUN int xmlValidGetPotentialChildren ( xmlElementContent * ctree , const xmlChar * * names , int * len , int max )` |
| [`document\xml\xmlValidGetValidElements`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L406) | `XMLPUBFUN int xmlValidGetValidElements ( xmlNode * prev , xmlNode * next , const xmlChar * * names , int max )` |
| [`document\xml\xmlValidNormalizeAttributeValue`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L301) | `XML_DEPRECATED XMLPUBFUN xmlChar * xmlValidNormalizeAttributeValue ( xmlDoc * doc , xmlNode * elem , const xmlChar * name , const xmlChar * value )` |
| [`document\xml\xmlValidateAttributeDecl`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L314) | `XML_DEPRECATED XMLPUBFUN int xmlValidateAttributeDecl ( xmlValidCtxt * ctxt , xmlDoc * doc , xmlAttribute * attr )` |
| [`document\xml\xmlValidateAttributeValue`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L319) | `XML_DEPRECATED XMLPUBFUN int xmlValidateAttributeValue ( xmlAttributeType type , const xmlChar * value )` |
| [`document\xml\xmlValidateDocument`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L335) | `XMLPUBFUN int xmlValidateDocument ( xmlValidCtxt * ctxt , xmlDoc * doc )` |
| [`document\xml\xmlValidateDocumentFinal`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L363) | `XML_DEPRECATED XMLPUBFUN int xmlValidateDocumentFinal ( xmlValidCtxt * ctxt , xmlDoc * doc )` |
| [`document\xml\xmlValidateDtd`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L327) | `XMLPUBFUN int xmlValidateDtd ( xmlValidCtxt * ctxt , xmlDoc * doc , xmlDtd * dtd )` |
| [`document\xml\xmlValidateDtdFinal`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L332) | `XML_DEPRECATED XMLPUBFUN int xmlValidateDtdFinal ( xmlValidCtxt * ctxt , xmlDoc * doc )` |
| [`document\xml\xmlValidateElement`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L338) | `XMLPUBFUN int xmlValidateElement ( xmlValidCtxt * ctxt , xmlDoc * doc , xmlNode * elem )` |
| [`document\xml\xmlValidateElementDecl`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L296) | `XML_DEPRECATED XMLPUBFUN int xmlValidateElementDecl ( xmlValidCtxt * ctxt , xmlDoc * doc , xmlElement * elem )` |
| [`document\xml\xmlValidateNameValue`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L411) | `XMLPUBFUN int xmlValidateNameValue ( const xmlChar * value )` |
| [`document\xml\xmlValidateNamesValue`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L413) | `XMLPUBFUN int xmlValidateNamesValue ( const xmlChar * value )` |
| [`document\xml\xmlValidateNmtokenValue`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L415) | `XMLPUBFUN int xmlValidateNmtokenValue ( const xmlChar * value )` |
| [`document\xml\xmlValidateNmtokensValue`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L417) | `XMLPUBFUN int xmlValidateNmtokensValue ( const xmlChar * value )` |
| [`document\xml\xmlValidateNotationDecl`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L323) | `XML_DEPRECATED XMLPUBFUN int xmlValidateNotationDecl ( xmlValidCtxt * ctxt , xmlDoc * doc , xmlNotation * nota )` |
| [`document\xml\xmlValidateNotationUse`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L367) | `XML_DEPRECATED XMLPUBFUN int xmlValidateNotationUse ( xmlValidCtxt * ctxt , xmlDoc * doc , const xmlChar * notationName )` |
| [`document\xml\xmlValidateOneAttribute`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L348) | `XML_DEPRECATED XMLPUBFUN int xmlValidateOneAttribute ( xmlValidCtxt * ctxt , xmlDoc * doc , xmlNode * elem , xmlAttr * attr , const xmlChar * value )` |
| [`document\xml\xmlValidateOneElement`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L343) | `XML_DEPRECATED XMLPUBFUN int xmlValidateOneElement ( xmlValidCtxt * ctxt , xmlDoc * doc , xmlNode * elem )` |
| [`document\xml\xmlValidateOneNamespace`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L355) | `XML_DEPRECATED XMLPUBFUN int xmlValidateOneNamespace ( xmlValidCtxt * ctxt , xmlDoc * doc , xmlNode * elem , const xmlChar * prefix , xmlNs * ns , const xmlChar * value )` |
| [`document\xml\xmlValidatePopElement`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L441) | `XML_DEPRECATED XMLPUBFUN int xmlValidatePopElement ( xmlValidCtxt * ctxt , xmlDoc * doc , xmlNode * elem , const xmlChar * qname )` |
| [`document\xml\xmlValidatePushCData`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L436) | `XML_DEPRECATED XMLPUBFUN int xmlValidatePushCData ( xmlValidCtxt * ctxt , const xmlChar * data , int len )` |
| [`document\xml\xmlValidatePushElement`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L430) | `XML_DEPRECATED XMLPUBFUN int xmlValidatePushElement ( xmlValidCtxt * ctxt , xmlDoc * doc , xmlNode * elem , const xmlChar * qname )` |
| [`document\xml\xmlValidateRoot`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/valid.h#L292) | `XML_DEPRECATED XMLPUBFUN int xmlValidateRoot ( xmlValidCtxt * ctxt , xmlDoc * doc )` |

#### `libxml/xinclude.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\xml\xmlXIncludeFreeContext`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L112) | `XMLPUBFUN void xmlXIncludeFreeContext ( xmlXIncludeCtxt * ctxt )` |
| [`document\xml\xmlXIncludeGetLastError`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L110) | `XMLPUBFUN int xmlXIncludeGetLastError ( xmlXIncludeCtxt * ctxt )` |
| [`document\xml\xmlXIncludeNewContext`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L97) | `XMLPUBFUN xmlXIncludeCtxt * xmlXIncludeNewContext ( xmlDoc * doc )` |
| [`document\xml\xmlXIncludeProcess`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L76) | `XMLPUBFUN int xmlXIncludeProcess ( xmlDoc * doc )` |
| [`document\xml\xmlXIncludeProcessFlags`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L78) | `XMLPUBFUN int xmlXIncludeProcessFlags ( xmlDoc * doc , int flags )` |
| [`document\xml\xmlXIncludeProcessFlagsData`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L81) | `XMLPUBFUN int xmlXIncludeProcessFlagsData ( xmlDoc * doc , int flags , void * data )` |
| [`document\xml\xmlXIncludeProcessNode`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L114) | `XMLPUBFUN int xmlXIncludeProcessNode ( xmlXIncludeCtxt * ctxt , xmlNode * tree )` |
| [`document\xml\xmlXIncludeProcessTree`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L89) | `XMLPUBFUN int xmlXIncludeProcessTree ( xmlNode * tree )` |
| [`document\xml\xmlXIncludeProcessTreeFlags`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L91) | `XMLPUBFUN int xmlXIncludeProcessTreeFlags ( xmlNode * tree , int flags )` |
| [`document\xml\xmlXIncludeProcessTreeFlagsData`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L85) | `XMLPUBFUN int xmlXIncludeProcessTreeFlagsData ( xmlNode * tree , int flags , void * data )` |
| [`document\xml\xmlXIncludeSetErrorHandler`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L102) | `XMLPUBFUN void xmlXIncludeSetErrorHandler ( xmlXIncludeCtxt * ctxt , xmlStructuredErrorFunc handler , void * data )` |
| [`document\xml\xmlXIncludeSetFlags`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L99) | `XMLPUBFUN int xmlXIncludeSetFlags ( xmlXIncludeCtxt * ctxt , int flags )` |
| [`document\xml\xmlXIncludeSetResourceLoader`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xinclude.h#L106) | `XMLPUBFUN void xmlXIncludeSetResourceLoader ( xmlXIncludeCtxt * ctxt , xmlResourceLoader loader , void * data )` |

#### `libxml/xlink.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\xml\xlinkGetDefaultDetect`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xlink.h#L168) | `XML_DEPRECATED XMLPUBFUN xlinkNodeDetectFunc xlinkGetDefaultDetect ( void )` |
| [`document\xml\xlinkGetDefaultHandler`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xlink.h#L178) | `XML_DEPRECATED XMLPUBFUN xlinkHandler * xlinkGetDefaultHandler ( void )` |
| [`document\xml\xlinkIsLink`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xlink.h#L188) | `XML_DEPRECATED XMLPUBFUN xlinkType xlinkIsLink ( xmlDoc * doc , xmlNode * node )` |
| [`document\xml\xlinkSetDefaultDetect`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xlink.h#L171) | `XML_DEPRECATED XMLPUBFUN void xlinkSetDefaultDetect ( xlinkNodeDetectFunc func )` |
| [`document\xml\xlinkSetDefaultHandler`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xlink.h#L181) | `XML_DEPRECATED XMLPUBFUN void xlinkSetDefaultHandler ( xlinkHandler * handler )` |

#### `libxml/xmlIO.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\xml\xmlAllocOutputBuffer`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L260) | `XMLPUBFUN xmlOutputBuffer * xmlAllocOutputBuffer ( xmlCharEncodingHandler * encoder )` |
| [`document\xml\xmlAllocParserInputBuffer`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L198) | `XMLPUBFUN xmlParserInputBuffer * xmlAllocParserInputBuffer ( xmlCharEncoding enc )` |
| [`document\xml\xmlCheckFilename`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L337) | `XML_DEPRECATED XMLPUBFUN int xmlCheckFilename ( const char * path )` |
| [`document\xml\xmlCheckHTTPInput`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L322) | `XML_DEPRECATED XMLPUBFUN xmlParserInput * xmlCheckHTTPInput ( xmlParserCtxt * ctxt , xmlParserInput * ret )` |
| [`document\xml\xmlCleanupInputCallbacks`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L190) | `XMLPUBFUN void xmlCleanupInputCallbacks ( void )` |
| [`document\xml\xmlCleanupOutputCallbacks`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L254) | `XMLPUBFUN void xmlCleanupOutputCallbacks ( void )` |
| [`document\xml\xmlFileClose`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L352) | `XML_DEPRECATED XMLPUBFUN int xmlFileClose ( void * context )` |
| [`document\xml\xmlFileMatch`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L341) | `XML_DEPRECATED XMLPUBFUN int xmlFileMatch ( const char * filename )` |
| [`document\xml\xmlFileOpen`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L344) | `XML_DEPRECATED XMLPUBFUN void * xmlFileOpen ( const char * filename )` |
| [`document\xml\xmlFileRead`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L347) | `XML_DEPRECATED XMLPUBFUN int xmlFileRead ( void * context , char * buffer , int len )` |
| [`document\xml\xmlFreeParserInputBuffer`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L235) | `XMLPUBFUN void xmlFreeParserInputBuffer ( xmlParserInputBuffer * in )` |
| [`document\xml\xmlIOHTTPClose`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L378) | `XML_DEPRECATED XMLPUBFUN int xmlIOHTTPClose ( void * context )` |
| [`document\xml\xmlIOHTTPMatch`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L358) | `XML_DEPRECATED XMLPUBFUN int xmlIOHTTPMatch ( const char * filename )` |
| [`document\xml\xmlIOHTTPOpen`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L361) | `XML_DEPRECATED XMLPUBFUN void * xmlIOHTTPOpen ( const char * filename )` |
| [`document\xml\xmlIOHTTPOpenW`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L368) | `XML_DEPRECATED XMLPUBFUN void * xmlIOHTTPOpenW ( const char * post_uri , int compression )` |
| [`document\xml\xmlIOHTTPRead`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L373) | `XML_DEPRECATED XMLPUBFUN int xmlIOHTTPRead ( void * context , char * buffer , int len )` |
| [`document\xml\xmlNoNetExternalEntityLoader`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L327) | `XML_DEPRECATED XMLPUBFUN xmlParserInput * xmlNoNetExternalEntityLoader ( const char * URL , const char * ID , xmlParserCtxt * ctxt )` |
| [`document\xml\xmlNormalizeWindowsPath`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L333) | `XML_DEPRECATED XMLPUBFUN xmlChar * xmlNormalizeWindowsPath ( const xmlChar * path )` |
| [`document\xml\xmlOutputBufferClose`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L306) | `XMLPUBFUN int xmlOutputBufferClose ( xmlOutputBuffer * out )` |
| [`document\xml\xmlOutputBufferCreateBuffer`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L272) | `XMLPUBFUN xmlOutputBuffer * xmlOutputBufferCreateBuffer ( xmlBuffer * buffer , xmlCharEncodingHandler * encoder )` |
| [`document\xml\xmlOutputBufferCreateFd`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L276) | `XMLPUBFUN xmlOutputBuffer * xmlOutputBufferCreateFd ( int fd , xmlCharEncodingHandler * encoder )` |
| [`document\xml\xmlOutputBufferCreateFile`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L268) | `XMLPUBFUN xmlOutputBuffer * xmlOutputBufferCreateFile ( FILE * file , xmlCharEncodingHandler * encoder )` |
| [`document\xml\xmlOutputBufferCreateFilename`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L263) | `XMLPUBFUN xmlOutputBuffer * xmlOutputBufferCreateFilename ( const char * URI , xmlCharEncodingHandler * encoder , int compression )` |
| [`document\xml\xmlOutputBufferCreateFilenameDefault`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L386) | `XMLPUBFUN xmlOutputBufferCreateFilenameFunc xmlOutputBufferCreateFilenameDefault ( xmlOutputBufferCreateFilenameFunc func )` |
| [`document\xml\xmlOutputBufferCreateIO`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L280) | `XMLPUBFUN xmlOutputBuffer * xmlOutputBufferCreateIO ( xmlOutputWriteCallback iowrite , xmlOutputCloseCallback ioclose , void * ioctx , xmlCharEncodingHandler * encoder )` |
| [`document\xml\xmlOutputBufferFlush`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L304) | `XMLPUBFUN int xmlOutputBufferFlush ( xmlOutputBuffer * out )` |
| [`document\xml\xmlOutputBufferGetContent`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L287) | `XMLPUBFUN const xmlChar * xmlOutputBufferGetContent ( xmlOutputBuffer * out )` |
| [`document\xml\xmlOutputBufferGetSize`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L289) | `XMLPUBFUN size_t xmlOutputBufferGetSize ( xmlOutputBuffer * out )` |
| [`document\xml\xmlOutputBufferWrite`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L292) | `XMLPUBFUN int xmlOutputBufferWrite ( xmlOutputBuffer * out , int len , const char * buf )` |
| [`document\xml\xmlOutputBufferWriteEscape`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L299) | `XMLPUBFUN int xmlOutputBufferWriteEscape ( xmlOutputBuffer * out , const xmlChar * str , xmlCharEncodingOutputFunc escaping )` |
| [`document\xml\xmlOutputBufferWriteString`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L296) | `XMLPUBFUN int xmlOutputBufferWriteString ( xmlOutputBuffer * out , const char * str )` |
| [`document\xml\xmlParserGetDirectory`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L237) | `XMLPUBFUN char * xmlParserGetDirectory ( const char * filename )` |
| [`document\xml\xmlParserInputBufferCreateFd`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L208) | `XMLPUBFUN xmlParserInputBuffer * xmlParserInputBufferCreateFd ( int fd , xmlCharEncoding enc )` |
| [`document\xml\xmlParserInputBufferCreateFile`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L205) | `XML_DEPRECATED XMLPUBFUN xmlParserInputBuffer * xmlParserInputBufferCreateFile ( FILE * file , xmlCharEncoding enc )` |
| [`document\xml\xmlParserInputBufferCreateFilename`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L201) | `XMLPUBFUN xmlParserInputBuffer * xmlParserInputBufferCreateFilename ( const char * URI , xmlCharEncoding enc )` |
| [`document\xml\xmlParserInputBufferCreateFilenameDefault`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L383) | `XMLPUBFUN xmlParserInputBufferCreateFilenameFunc xmlParserInputBufferCreateFilenameDefault ( xmlParserInputBufferCreateFilenameFunc func )` |
| [`document\xml\xmlParserInputBufferCreateIO`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L217) | `XMLPUBFUN xmlParserInputBuffer * xmlParserInputBufferCreateIO ( xmlInputReadCallback ioread , xmlInputCloseCallback ioclose , void * ioctx , xmlCharEncoding enc )` |
| [`document\xml\xmlParserInputBufferCreateMem`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L211) | `XMLPUBFUN xmlParserInputBuffer * xmlParserInputBufferCreateMem ( const char * mem , int size , xmlCharEncoding enc )` |
| [`document\xml\xmlParserInputBufferCreateStatic`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L214) | `XMLPUBFUN xmlParserInputBuffer * xmlParserInputBufferCreateStatic ( const char * mem , int size , xmlCharEncoding enc )` |
| [`document\xml\xmlParserInputBufferGrow`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L227) | `XML_DEPRECATED XMLPUBFUN int xmlParserInputBufferGrow ( xmlParserInputBuffer * in , int len )` |
| [`document\xml\xmlParserInputBufferPush`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L231) | `XML_DEPRECATED XMLPUBFUN int xmlParserInputBufferPush ( xmlParserInputBuffer * in , int len , const char * buf )` |
| [`document\xml\xmlParserInputBufferRead`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L223) | `XML_DEPRECATED XMLPUBFUN int xmlParserInputBufferRead ( xmlParserInputBuffer * in , int len )` |
| [`document\xml\xmlPopInputCallbacks`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L193) | `XMLPUBFUN int xmlPopInputCallbacks ( void )` |
| [`document\xml\xmlPopOutputCallbacks`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L256) | `XMLPUBFUN int xmlPopOutputCallbacks ( void )` |
| [`document\xml\xmlRegisterDefaultInputCallbacks`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L196) | `XMLPUBFUN void xmlRegisterDefaultInputCallbacks ( void )` |
| [`document\xml\xmlRegisterDefaultOutputCallbacks`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L258) | `XMLPUBFUN void xmlRegisterDefaultOutputCallbacks ( void )` |
| [`document\xml\xmlRegisterHTTPPostCallbacks`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L365) | `XML_DEPRECATED XMLPUBFUN void xmlRegisterHTTPPostCallbacks ( void )` |
| [`document\xml\xmlRegisterInputCallbacks`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L240) | `XMLPUBFUN int xmlRegisterInputCallbacks ( xmlInputMatchCallback matchFunc , xmlInputOpenCallback openFunc , xmlInputReadCallback readFunc , xmlInputCloseCallback closeFunc )` |
| [`document\xml\xmlRegisterOutputCallbacks`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L309) | `XMLPUBFUN int xmlRegisterOutputCallbacks ( xmlOutputMatchCallback matchFunc , xmlOutputOpenCallback openFunc , xmlOutputWriteCallback writeFunc , xmlOutputCloseCallback closeFunc )` |
| [`document\xml\xmlThrDefOutputBufferCreateFilenameDefault`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L390) | `XML_DEPRECATED XMLPUBFUN xmlOutputBufferCreateFilenameFunc xmlThrDefOutputBufferCreateFilenameDefault ( xmlOutputBufferCreateFilenameFunc func )` |
| [`document\xml\xmlThrDefParserInputBufferCreateFilenameDefault`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlIO.h#L394) | `XML_DEPRECATED XMLPUBFUN xmlParserInputBufferCreateFilenameFunc xmlThrDefParserInputBufferCreateFilenameDefault ( xmlParserInputBufferCreateFilenameFunc func )` |

#### `libxml/xmlautomata.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\xml\xmlAutomataCompile`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L153) | `XML_DEPRECATED XMLPUBFUN struct _xmlRegexp * xmlAutomataCompile ( xmlAutomata * am )` |
| [`document\xml\xmlAutomataGetInitState`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L52) | `XML_DEPRECATED XMLPUBFUN xmlAutomataState * xmlAutomataGetInitState ( xmlAutomata * am )` |
| [`document\xml\xmlAutomataIsDeterminist`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L156) | `XML_DEPRECATED XMLPUBFUN int xmlAutomataIsDeterminist ( xmlAutomata * am )` |
| [`document\xml\xmlAutomataNewAllTrans`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L124) | `XML_DEPRECATED XMLPUBFUN xmlAutomataState * xmlAutomataNewAllTrans ( xmlAutomata * am , xmlAutomataState * from , xmlAutomataState * to , int lax )` |
| [`document\xml\xmlAutomataNewCountTrans`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L86) | `XML_DEPRECATED XMLPUBFUN xmlAutomataState * xmlAutomataNewCountTrans ( xmlAutomata * am , xmlAutomataState * from , xmlAutomataState * to , const xmlChar * token , int min , int max , void * data )` |
| [`document\xml\xmlAutomataNewCountTrans2`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L95) | `XML_DEPRECATED XMLPUBFUN xmlAutomataState * xmlAutomataNewCountTrans2 ( xmlAutomata * am , xmlAutomataState * from , xmlAutomataState * to , const xmlChar * token , const xmlChar * token2 , int min , int max , void * data )` |
| [`document\xml\xmlAutomataNewCountedTrans`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L135) | `XML_DEPRECATED XMLPUBFUN xmlAutomataState * xmlAutomataNewCountedTrans ( xmlAutomata * am , xmlAutomataState * from , xmlAutomataState * to , int counter )` |
| [`document\xml\xmlAutomataNewCounter`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L147) | `XML_DEPRECATED XMLPUBFUN int xmlAutomataNewCounter ( xmlAutomata * am , int min , int max )` |
| [`document\xml\xmlAutomataNewCounterTrans`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L141) | `XML_DEPRECATED XMLPUBFUN xmlAutomataState * xmlAutomataNewCounterTrans ( xmlAutomata * am , xmlAutomataState * from , xmlAutomataState * to , int counter )` |
| [`document\xml\xmlAutomataNewEpsilon`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L130) | `XML_DEPRECATED XMLPUBFUN xmlAutomataState * xmlAutomataNewEpsilon ( xmlAutomata * am , xmlAutomataState * from , xmlAutomataState * to )` |
| [`document\xml\xmlAutomataNewNegTrans`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L77) | `XML_DEPRECATED XMLPUBFUN xmlAutomataState * xmlAutomataNewNegTrans ( xmlAutomata * am , xmlAutomataState * from , xmlAutomataState * to , const xmlChar * token , const xmlChar * token2 , void * data )` |
| [`document\xml\xmlAutomataNewOnceTrans`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L105) | `XML_DEPRECATED XMLPUBFUN xmlAutomataState * xmlAutomataNewOnceTrans ( xmlAutomata * am , xmlAutomataState * from , xmlAutomataState * to , const xmlChar * token , int min , int max , void * data )` |
| [`document\xml\xmlAutomataNewOnceTrans2`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L114) | `XML_DEPRECATED XMLPUBFUN xmlAutomataState * xmlAutomataNewOnceTrans2 ( xmlAutomata * am , xmlAutomataState * from , xmlAutomataState * to , const xmlChar * token , const xmlChar * token2 , int min , int max , void * data )` |
| [`document\xml\xmlAutomataNewState`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L59) | `XML_DEPRECATED XMLPUBFUN xmlAutomataState * xmlAutomataNewState ( xmlAutomata * am )` |
| [`document\xml\xmlAutomataNewTransition`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L62) | `XML_DEPRECATED XMLPUBFUN xmlAutomataState * xmlAutomataNewTransition ( xmlAutomata * am , xmlAutomataState * from , xmlAutomataState * to , const xmlChar * token , void * data )` |
| [`document\xml\xmlAutomataNewTransition2`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L69) | `XML_DEPRECATED XMLPUBFUN xmlAutomataState * xmlAutomataNewTransition2 ( xmlAutomata * am , xmlAutomataState * from , xmlAutomataState * to , const xmlChar * token , const xmlChar * token2 , void * data )` |
| [`document\xml\xmlAutomataSetFinalState`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L55) | `XML_DEPRECATED XMLPUBFUN int xmlAutomataSetFinalState ( xmlAutomata * am , xmlAutomataState * state )` |
| [`document\xml\xmlFreeAutomata`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L48) | `XML_DEPRECATED XMLPUBFUN void xmlFreeAutomata ( xmlAutomata * am )` |
| [`document\xml\xmlNewAutomata`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlautomata.h#L45) | `XML_DEPRECATED XMLPUBFUN xmlAutomata * xmlNewAutomata ( void )` |

#### `libxml/xmlerror.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\xml\xmlCopyError`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1059) | `XMLPUBFUN int xmlCopyError ( const xmlError * from , xmlError * to )` |
| [`document\xml\xmlCtxtGetLastError`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1053) | `XMLPUBFUN const xmlError * xmlCtxtGetLastError ( void * ctx )` |
| [`document\xml\xmlCtxtResetLastError`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1055) | `XMLPUBFUN void xmlCtxtResetLastError ( void * ctx )` |
| [`document\xml\xmlFormatError`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1041) | `XMLPUBFUN void xmlFormatError ( const xmlError * err , xmlGenericErrorFunc channel , void * data )` |
| [`document\xml\xmlGetLastError`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1049) | `XMLPUBFUN const xmlError * xmlGetLastError ( void )` |
| [`document\xml\xmlParserError`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1020) | `XMLPUBFUN void xmlParserError ( void * ctx , const char * msg , ... ) LIBXML_ATTR_FORMAT ( 2 , 3 )` |
| [`document\xml\xmlParserPrintFileContext`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1039) | `XMLPUBFUN void xmlParserPrintFileContext ( struct _xmlParserInput * input )` |
| [`document\xml\xmlParserPrintFileInfo`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1037) | `XMLPUBFUN void xmlParserPrintFileInfo ( struct _xmlParserInput * input )` |
| [`document\xml\xmlParserValidityError`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1028) | `XMLPUBFUN void xmlParserValidityError ( void * ctx , const char * msg , ... ) LIBXML_ATTR_FORMAT ( 2 , 3 )` |
| [`document\xml\xmlParserValidityWarning`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1032) | `XMLPUBFUN void xmlParserValidityWarning ( void * ctx , const char * msg , ... ) LIBXML_ATTR_FORMAT ( 2 , 3 )` |
| [`document\xml\xmlParserWarning`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1024) | `XMLPUBFUN void xmlParserWarning ( void * ctx , const char * msg , ... ) LIBXML_ATTR_FORMAT ( 2 , 3 )` |
| [`document\xml\xmlResetError`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1057) | `XMLPUBFUN void xmlResetError ( xmlError * err )` |
| [`document\xml\xmlResetLastError`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1051) | `XMLPUBFUN void xmlResetLastError ( void )` |
| [`document\xml\xmlSetGenericErrorFunc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1001) | `XMLPUBFUN void xmlSetGenericErrorFunc ( void * ctx , xmlGenericErrorFunc handler )` |
| [`document\xml\xmlSetStructuredErrorFunc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1004) | `XMLPUBFUN void xmlSetStructuredErrorFunc ( void * ctx , xmlStructuredErrorFunc handler )` |
| [`document\xml\xmlThrDefSetGenericErrorFunc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1009) | `XML_DEPRECATED XMLPUBFUN void xmlThrDefSetGenericErrorFunc ( void * ctx , xmlGenericErrorFunc handler )` |
| [`document\xml\xmlThrDefSetStructuredErrorFunc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlerror.h#L1013) | `XML_DEPRECATED XMLPUBFUN void xmlThrDefSetStructuredErrorFunc ( void * ctx , xmlStructuredErrorFunc handler )` |

#### `libxml/xmlexports.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\xml\xmlCheckVersion`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlexports.h#L90) | `XMLPUBFUN void xmlCheckVersion ( int version )` |

#### `libxml/xmlmemory.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\xml\xmlCleanupMemory`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L155) | `XML_DEPRECATED XMLPUBFUN void xmlCleanupMemory ( void )` |
| [`document\xml\xmlGcMemGet`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L137) | `XML_DEPRECATED XMLPUBFUN int xmlGcMemGet ( xmlFreeFunc * freeFunc , xmlMallocFunc * mallocFunc , xmlMallocFunc * mallocAtomicFunc , xmlReallocFunc * reallocFunc , xmlStrdupFunc * strdupFunc )` |
| [`document\xml\xmlGcMemSetup`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L130) | `XML_DEPRECATED XMLPUBFUN int xmlGcMemSetup ( xmlFreeFunc freeFunc , xmlMallocFunc mallocFunc , xmlMallocFunc mallocAtomicFunc , xmlReallocFunc reallocFunc , xmlStrdupFunc strdupFunc )` |
| [`document\xml\xmlInitMemory`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L148) | `XML_DEPRECATED XMLPUBFUN int xmlInitMemory ( void )` |
| [`document\xml\xmlMallocAtomicLoc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L193) | `XML_DEPRECATED XMLPUBFUN void * xmlMallocAtomicLoc ( size_t size , const char * file , int line ) LIBXML_ATTR_ALLOC_SIZE ( 1 )` |
| [`document\xml\xmlMallocLoc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L187) | `XML_DEPRECATED XMLPUBFUN void * xmlMallocLoc ( size_t size , const char * file , int line ) LIBXML_ATTR_ALLOC_SIZE ( 1 )` |
| [`document\xml\xmlMemBlocks`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L164) | `XMLPUBFUN int xmlMemBlocks ( void )` |
| [`document\xml\xmlMemDisplay`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L167) | `XML_DEPRECATED XMLPUBFUN void xmlMemDisplay ( FILE * fp )` |
| [`document\xml\xmlMemDisplayLast`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L170) | `XML_DEPRECATED XMLPUBFUN void xmlMemDisplayLast ( FILE * fp , long nbBytes )` |
| [`document\xml\xmlMemFree`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L182) | `XMLPUBFUN void xmlMemFree ( void * ptr )` |
| [`document\xml\xmlMemGet`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L124) | `XMLPUBFUN int xmlMemGet ( xmlFreeFunc * freeFunc , xmlMallocFunc * mallocFunc , xmlReallocFunc * reallocFunc , xmlStrdupFunc * strdupFunc )` |
| [`document\xml\xmlMemMalloc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L178) | `XMLPUBFUN void * xmlMemMalloc ( size_t size ) LIBXML_ATTR_ALLOC_SIZE ( 1 )` |
| [`document\xml\xmlMemRealloc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L180) | `XMLPUBFUN void * xmlMemRealloc ( void * ptr , size_t size )` |
| [`document\xml\xmlMemSetup`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L119) | `XMLPUBFUN int xmlMemSetup ( xmlFreeFunc freeFunc , xmlMallocFunc mallocFunc , xmlReallocFunc reallocFunc , xmlStrdupFunc strdupFunc )` |
| [`document\xml\xmlMemShow`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L173) | `XML_DEPRECATED XMLPUBFUN void xmlMemShow ( FILE * fp , int nr )` |
| [`document\xml\xmlMemSize`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L160) | `XMLPUBFUN size_t xmlMemSize ( void * ptr )` |
| [`document\xml\xmlMemStrdupLoc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L196) | `XML_DEPRECATED XMLPUBFUN char * xmlMemStrdupLoc ( const char * str , const char * file , int line )` |
| [`document\xml\xmlMemUsed`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L162) | `XMLPUBFUN int xmlMemUsed ( void )` |
| [`document\xml\xmlMemoryDump`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L176) | `XML_DEPRECATED XMLPUBFUN void xmlMemoryDump ( void )` |
| [`document\xml\xmlMemoryStrdup`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L184) | `XMLPUBFUN char * xmlMemoryStrdup ( const char * str )` |
| [`document\xml\xmlReallocLoc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmemory.h#L190) | `XML_DEPRECATED XMLPUBFUN void * xmlReallocLoc ( void * ptr , size_t size , const char * file , int line )` |

#### `libxml/xmlmodule.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\xml\xmlModuleClose`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmodule.h#L49) | `XML_DEPRECATED XMLPUBFUN int xmlModuleClose ( xmlModule * module )` |
| [`document\xml\xmlModuleFree`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmodule.h#L52) | `XML_DEPRECATED XMLPUBFUN int xmlModuleFree ( xmlModule * module )` |
| [`document\xml\xmlModuleOpen`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmodule.h#L40) | `XML_DEPRECATED XMLPUBFUN xmlModule * xmlModuleOpen ( const char * filename , int options )` |
| [`document\xml\xmlModuleSymbol`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlmodule.h#L44) | `XML_DEPRECATED XMLPUBFUN int xmlModuleSymbol ( xmlModule * module , const char * name , void * * result )` |

[Все группы операторов](../operators.ru.md) · [XML](document-xml.ru.md)
