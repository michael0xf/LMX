# libxml2 — libxml/tree.h … libxml/uri.h

[Все группы операторов](../operators.ru.md) · [XML](document-xml.ru.md)

Группа: `document\xml`.

<a id="library-scientific-formats-libxml2"></a>
## libxml2

Разбор XML и изменение деревьев используют строки xmlChar, обычно с байтами UTF-8.

[Справка библиотеки](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3) · [Каталог операций](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `libxml/tree.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\xml\xmlAddChild`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1139) | `XMLPUBFUN xmlNode * xmlAddChild ( xmlNode * parent , xmlNode * cur )` |
| [`document\xml\xmlAddChildList`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1142) | `XMLPUBFUN xmlNode * xmlAddChildList ( xmlNode * parent , xmlNode * cur )` |
| [`document\xml\xmlAddNextSibling`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1154) | `XMLPUBFUN xmlNode * xmlAddNextSibling ( xmlNode * cur , xmlNode * elem )` |
| [`document\xml\xmlAddPrevSibling`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1148) | `XMLPUBFUN xmlNode * xmlAddPrevSibling ( xmlNode * cur , xmlNode * elem )` |
| [`document\xml\xmlAddSibling`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1151) | `XMLPUBFUN xmlNode * xmlAddSibling ( xmlNode * cur , xmlNode * elem )` |
| [`document\xml\xmlAttrSerializeTxtContent`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1310) | `XMLPUBFUN void xmlAttrSerializeTxtContent ( xmlBuffer * buf , xmlDoc * doc , xmlAttr * attr , const xmlChar * string )` |
| [`document\xml\xmlBufContent`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1564) | `XMLPUBFUN xmlChar * xmlBufContent ( const xmlBuf * buf )` |
| [`document\xml\xmlBufEnd`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1565) | `XMLPUBFUN xmlChar * xmlBufEnd ( xmlBuf * buf )` |
| [`document\xml\xmlBufGetNodeContent`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1272) | `XMLPUBFUN int xmlBufGetNodeContent ( xmlBuf * buf , const xmlNode * cur )` |
| [`document\xml\xmlBufNodeDump`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1366) | `XMLPUBFUN size_t xmlBufNodeDump ( xmlBuf * buf , xmlDoc * doc , xmlNode * cur , int level , int format )` |
| [`document\xml\xmlBufShrink`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1567) | `XMLPUBFUN size_t xmlBufShrink ( xmlBuf * buf , size_t len )` |
| [`document\xml\xmlBufUse`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1566) | `XMLPUBFUN size_t xmlBufUse ( xmlBuf * buf )` |
| [`document\xml\xmlBufferAdd`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1518) | `XMLPUBFUN int xmlBufferAdd ( xmlBuffer * buf , const xmlChar * str , int len )` |
| [`document\xml\xmlBufferAddHead`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1522) | `XMLPUBFUN int xmlBufferAddHead ( xmlBuffer * buf , const xmlChar * str , int len )` |
| [`document\xml\xmlBufferCCat`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1529) | `XMLPUBFUN int xmlBufferCCat ( xmlBuffer * buf , const char * str )` |
| [`document\xml\xmlBufferCat`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1526) | `XMLPUBFUN int xmlBufferCat ( xmlBuffer * buf , const xmlChar * str )` |
| [`document\xml\xmlBufferContent`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1542) | `XMLPUBFUN const xmlChar * xmlBufferContent ( const xmlBuffer * buf )` |
| [`document\xml\xmlBufferCreate`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1502) | `XMLPUBFUN xmlBuffer * xmlBufferCreate ( void )` |
| [`document\xml\xmlBufferCreateSize`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1504) | `XMLPUBFUN xmlBuffer * xmlBufferCreateSize ( size_t size )` |
| [`document\xml\xmlBufferCreateStatic`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1506) | `XMLPUBFUN xmlBuffer * xmlBufferCreateStatic ( void * mem , size_t size )` |
| [`document\xml\xmlBufferDetach`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1544) | `XMLPUBFUN xmlChar * xmlBufferDetach ( xmlBuffer * buf )` |
| [`document\xml\xmlBufferDump`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1515) | `XMLPUBFUN int xmlBufferDump ( FILE * file , xmlBuffer * buf )` |
| [`document\xml\xmlBufferEmpty`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1540) | `XMLPUBFUN void xmlBufferEmpty ( xmlBuffer * buf )` |
| [`document\xml\xmlBufferFree`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1513) | `XMLPUBFUN void xmlBufferFree ( xmlBuffer * buf )` |
| [`document\xml\xmlBufferGrow`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1537) | `XML_DEPRECATED XMLPUBFUN int xmlBufferGrow ( xmlBuffer * buf , unsigned int len )` |
| [`document\xml\xmlBufferLength`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1549) | `XMLPUBFUN int xmlBufferLength ( const xmlBuffer * buf )` |
| [`document\xml\xmlBufferResize`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1510) | `XML_DEPRECATED XMLPUBFUN int xmlBufferResize ( xmlBuffer * buf , unsigned int size )` |
| [`document\xml\xmlBufferSetAllocationScheme`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1546) | `XMLPUBFUN void xmlBufferSetAllocationScheme ( xmlBuffer * buf , xmlBufferAllocationScheme scheme )` |
| [`document\xml\xmlBufferShrink`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1533) | `XML_DEPRECATED XMLPUBFUN int xmlBufferShrink ( xmlBuffer * buf , unsigned int len )` |
| [`document\xml\xmlBufferWriteCHAR`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1551) | `XMLPUBFUN void xmlBufferWriteCHAR ( xmlBuffer * buf , const xmlChar * string )` |
| [`document\xml\xmlBufferWriteChar`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1554) | `XMLPUBFUN void xmlBufferWriteChar ( xmlBuffer * buf , const char * string )` |
| [`document\xml\xmlBufferWriteQuotedString`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1557) | `XMLPUBFUN void xmlBufferWriteQuotedString ( xmlBuffer * buf , const xmlChar * string )` |
| [`document\xml\xmlBuildQName`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L957) | `XMLPUBFUN xmlChar * xmlBuildQName ( const xmlChar * ncname , const xmlChar * prefix , xmlChar * memory , int len )` |
| [`document\xml\xmlChildElementCount`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1467) | `XMLPUBFUN unsigned long xmlChildElementCount ( xmlNode * parent )` |
| [`document\xml\xmlCopyDoc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1028) | `XMLPUBFUN xmlDoc * xmlCopyDoc ( xmlDoc * doc , int recursive )` |
| [`document\xml\xmlCopyDtd`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1026) | `XMLPUBFUN xmlDtd * xmlCopyDtd ( xmlDtd * dtd )` |
| [`document\xml\xmlCopyNamespace`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1198) | `XMLPUBFUN xmlNs * xmlCopyNamespace ( xmlNs * cur )` |
| [`document\xml\xmlCopyNamespaceList`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1200) | `XMLPUBFUN xmlNs * xmlCopyNamespaceList ( xmlNs * cur )` |
| [`document\xml\xmlCopyNode`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1089) | `XMLPUBFUN xmlNode * xmlCopyNode ( xmlNode * node , int recursive )` |
| [`document\xml\xmlCopyNodeList`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1099) | `XMLPUBFUN xmlNode * xmlCopyNodeList ( xmlNode * node )` |
| [`document\xml\xmlCopyProp`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1020) | `XMLPUBFUN xmlAttr * xmlCopyProp ( xmlNode * target , xmlAttr * cur )` |
| [`document\xml\xmlCopyPropList`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1023) | `XMLPUBFUN xmlAttr * xmlCopyPropList ( xmlNode * target , xmlAttr * cur )` |
| [`document\xml\xmlCreateIntSubset`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L972) | `XMLPUBFUN xmlDtd * xmlCreateIntSubset ( xmlDoc * doc , const xmlChar * name , const xmlChar * publicId , const xmlChar * systemId )` |
| [`document\xml\xmlDOMWrapAdoptNode`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1441) | `XMLPUBFUN int xmlDOMWrapAdoptNode ( xmlDOMWrapCtxt * ctxt , xmlDoc * sourceDoc , xmlNode * node , xmlDoc * destDoc , xmlNode * destParent , int options )` |
| [`document\xml\xmlDOMWrapCloneNode`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1453) | `XMLPUBFUN int xmlDOMWrapCloneNode ( xmlDOMWrapCtxt * ctxt , xmlDoc * sourceDoc , xmlNode * node , xmlNode * * clonedNode , xmlDoc * destDoc , xmlNode * destParent , int deep , int options )` |
| [`document\xml\xmlDOMWrapFreeCtxt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1435) | `XMLPUBFUN void xmlDOMWrapFreeCtxt ( xmlDOMWrapCtxt * ctxt )` |
| [`document\xml\xmlDOMWrapNewCtxt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1433) | `XMLPUBFUN xmlDOMWrapCtxt * xmlDOMWrapNewCtxt ( void )` |
| [`document\xml\xmlDOMWrapReconcileNamespaces`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1437) | `XMLPUBFUN int xmlDOMWrapReconcileNamespaces ( xmlDOMWrapCtxt * ctxt , xmlNode * elem , int options )` |
| [`document\xml\xmlDOMWrapRemoveNode`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1448) | `XMLPUBFUN int xmlDOMWrapRemoveNode ( xmlDOMWrapCtxt * ctxt , xmlDoc * doc , xmlNode * node , int options )` |
| [`document\xml\xmlDeregisterNodeDefault`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1482) | `XML_DEPRECATED XMLPUBFUN xmlDeregisterNodeFunc xmlDeregisterNodeDefault ( xmlDeregisterNodeFunc func )` |
| [`document\xml\xmlDocCopyNode`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1092) | `XMLPUBFUN xmlNode * xmlDocCopyNode ( xmlNode * node , xmlDoc * doc , int recursive )` |
| [`document\xml\xmlDocCopyNodeList`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1096) | `XMLPUBFUN xmlNode * xmlDocCopyNodeList ( xmlDoc * doc , xmlNode * node )` |
| [`document\xml\xmlDocDump`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1352) | `XMLPUBFUN int xmlDocDump ( FILE * f , xmlDoc * cur )` |
| [`document\xml\xmlDocDumpFormatMemory`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1328) | `XMLPUBFUN void xmlDocDumpFormatMemory ( xmlDoc * cur , xmlChar * * mem , int * size , int format )` |
| [`document\xml\xmlDocDumpFormatMemoryEnc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1342) | `XMLPUBFUN void xmlDocDumpFormatMemoryEnc ( xmlDoc * out_doc , xmlChar * * doc_txt_ptr , int * doc_txt_len , const char * txt_encoding , int format )` |
| [`document\xml\xmlDocDumpMemory`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1333) | `XMLPUBFUN void xmlDocDumpMemory ( xmlDoc * cur , xmlChar * * mem , int * size )` |
| [`document\xml\xmlDocDumpMemoryEnc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1337) | `XMLPUBFUN void xmlDocDumpMemoryEnc ( xmlDoc * out_doc , xmlChar * * doc_txt_ptr , int * doc_txt_len , const char * txt_encoding )` |
| [`document\xml\xmlDocFormatDump`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1348) | `XMLPUBFUN int xmlDocFormatDump ( FILE * f , xmlDoc * cur , int format )` |
| [`document\xml\xmlDocGetRootElement`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1121) | `XMLPUBFUN xmlNode * xmlDocGetRootElement ( const xmlDoc * doc )` |
| [`document\xml\xmlDocSetRootElement`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1133) | `XMLPUBFUN xmlNode * xmlDocSetRootElement ( xmlDoc * doc , xmlNode * root )` |
| [`document\xml\xmlElemDump`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1355) | `XMLPUBFUN void xmlElemDump ( FILE * f , xmlDoc * doc , xmlNode * cur )` |
| [`document\xml\xmlFirstElementChild`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1471) | `XMLPUBFUN xmlNode * xmlFirstElementChild ( xmlNode * parent )` |
| [`document\xml\xmlFreeDoc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L996) | `XMLPUBFUN void xmlFreeDoc ( xmlDoc * cur )` |
| [`document\xml\xmlFreeDtd`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L984) | `XMLPUBFUN void xmlFreeDtd ( xmlDtd * cur )` |
| [`document\xml\xmlFreeNode`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1168) | `XMLPUBFUN void xmlFreeNode ( xmlNode * cur )` |
| [`document\xml\xmlFreeNodeList`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1166) | `XMLPUBFUN void xmlFreeNodeList ( xmlNode * cur )` |
| [`document\xml\xmlFreeNs`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L990) | `XMLPUBFUN void xmlFreeNs ( xmlNs * cur )` |
| [`document\xml\xmlFreeNsList`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L992) | `XMLPUBFUN void xmlFreeNsList ( xmlNs * cur )` |
| [`document\xml\xmlFreeProp`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1018) | `XMLPUBFUN void xmlFreeProp ( xmlAttr * cur )` |
| [`document\xml\xmlFreePropList`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1016) | `XMLPUBFUN void xmlFreePropList ( xmlAttr * cur )` |
| [`document\xml\xmlGetBufferAllocationScheme`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1499) | `XML_DEPRECATED XMLPUBFUN xmlBufferAllocationScheme xmlGetBufferAllocationScheme ( void )` |
| [`document\xml\xmlGetCompressMode`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1424) | `XML_DEPRECATED XMLPUBFUN int xmlGetCompressMode ( void )` |
| [`document\xml\xmlGetDocCompressMode`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1418) | `XMLPUBFUN int xmlGetDocCompressMode ( const xmlDoc * doc )` |
| [`document\xml\xmlGetIntSubset`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L982) | `XMLPUBFUN xmlDtd * xmlGetIntSubset ( const xmlDoc * doc )` |
| [`document\xml\xmlGetLastChild`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1123) | `XMLPUBFUN xmlNode * xmlGetLastChild ( const xmlNode * parent )` |
| [`document\xml\xmlGetLineNo`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1117) | `XMLPUBFUN long xmlGetLineNo ( const xmlNode * node )` |
| [`document\xml\xmlGetNoNsProp`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1220) | `XMLPUBFUN xmlChar * xmlGetNoNsProp ( const xmlNode * node , const xmlChar * name )` |
| [`document\xml\xmlGetNodePath`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1119) | `XMLPUBFUN xmlChar * xmlGetNodePath ( const xmlNode * node )` |
| [`document\xml\xmlGetNsList`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1191) | `XMLPUBFUN xmlNs * * xmlGetNsList ( const xmlDoc * doc , const xmlNode * node )` |
| [`document\xml\xmlGetNsListSafe`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1187) | `XMLPUBFUN int xmlGetNsListSafe ( const xmlDoc * doc , const xmlNode * node , xmlNs * * * out )` |
| [`document\xml\xmlGetNsProp`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1233) | `XMLPUBFUN xmlChar * xmlGetNsProp ( const xmlNode * node , const xmlChar * name , const xmlChar * nameSpace )` |
| [`document\xml\xmlGetProp`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1223) | `XMLPUBFUN xmlChar * xmlGetProp ( const xmlNode * node , const xmlChar * name )` |
| [`document\xml\xmlHasNsProp`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1229) | `XMLPUBFUN xmlAttr * xmlHasNsProp ( const xmlNode * node , const xmlChar * name , const xmlChar * nameSpace )` |
| [`document\xml\xmlHasProp`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1226) | `XMLPUBFUN xmlAttr * xmlHasProp ( const xmlNode * node , const xmlChar * name )` |
| [`document\xml\xmlIsBlankNode`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1127) | `XMLPUBFUN int xmlIsBlankNode ( const xmlNode * node )` |
| [`document\xml\xmlIsXHTML`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1411) | `XMLPUBFUN int xmlIsXHTML ( const xmlChar * systemID , const xmlChar * publicID )` |
| [`document\xml\xmlLastElementChild`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1473) | `XMLPUBFUN xmlNode * xmlLastElementChild ( xmlNode * parent )` |
| [`document\xml\xmlNewCDataBlock`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1079) | `XMLPUBFUN xmlNode * xmlNewCDataBlock ( xmlDoc * doc , const xmlChar * content , int len )` |
| [`document\xml\xmlNewCharRef`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1083) | `XMLPUBFUN xmlNode * xmlNewCharRef ( xmlDoc * doc , const xmlChar * name )` |
| [`document\xml\xmlNewChild`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1050) | `XMLPUBFUN xmlNode * xmlNewChild ( xmlNode * parent , xmlNs * ns , const xmlChar * name , const xmlChar * content )` |
| [`document\xml\xmlNewComment`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1077) | `XMLPUBFUN xmlNode * xmlNewComment ( const xmlChar * content )` |
| [`document\xml\xmlNewDoc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L994) | `XMLPUBFUN xmlDoc * xmlNewDoc ( const xmlChar * version )` |
| [`document\xml\xmlNewDocComment`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1074) | `XMLPUBFUN xmlNode * xmlNewDocComment ( xmlDoc * doc , const xmlChar * content )` |
| [`document\xml\xmlNewDocFragment`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1111) | `XMLPUBFUN xmlNode * xmlNewDocFragment ( xmlDoc * doc )` |
| [`document\xml\xmlNewDocNode`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1034) | `XMLPUBFUN xmlNode * xmlNewDocNode ( xmlDoc * doc , xmlNs * ns , const xmlChar * name , const xmlChar * content )` |
| [`document\xml\xmlNewDocNodeEatName`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1039) | `XMLPUBFUN xmlNode * xmlNewDocNodeEatName ( xmlDoc * doc , xmlNs * ns , xmlChar * name , const xmlChar * content )` |
| [`document\xml\xmlNewDocPI`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1060) | `XMLPUBFUN xmlNode * xmlNewDocPI ( xmlDoc * doc , const xmlChar * name , const xmlChar * content )` |
| [`document\xml\xmlNewDocProp`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L998) | `XMLPUBFUN xmlAttr * xmlNewDocProp ( xmlDoc * doc , const xmlChar * name , const xmlChar * value )` |
| [`document\xml\xmlNewDocRawNode`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1106) | `XMLPUBFUN xmlNode * xmlNewDocRawNode ( xmlDoc * doc , xmlNs * ns , const xmlChar * name , const xmlChar * content )` |
| [`document\xml\xmlNewDocText`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1055) | `XMLPUBFUN xmlNode * xmlNewDocText ( const xmlDoc * doc , const xmlChar * content )` |
| [`document\xml\xmlNewDocTextLen`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1067) | `XMLPUBFUN xmlNode * xmlNewDocTextLen ( xmlDoc * doc , const xmlChar * content , int len )` |
| [`document\xml\xmlNewDtd`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L977) | `XMLPUBFUN xmlDtd * xmlNewDtd ( xmlDoc * doc , const xmlChar * name , const xmlChar * publicId , const xmlChar * systemId )` |
| [`document\xml\xmlNewNode`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1044) | `XMLPUBFUN xmlNode * xmlNewNode ( xmlNs * ns , const xmlChar * name )` |
| [`document\xml\xmlNewNodeEatName`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1047) | `XMLPUBFUN xmlNode * xmlNewNodeEatName ( xmlNs * ns , xmlChar * name )` |
| [`document\xml\xmlNewNs`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L986) | `XMLPUBFUN xmlNs * xmlNewNs ( xmlNode * node , const xmlChar * href , const xmlChar * prefix )` |
| [`document\xml\xmlNewNsProp`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1006) | `XMLPUBFUN xmlAttr * xmlNewNsProp ( xmlNode * node , xmlNs * ns , const xmlChar * name , const xmlChar * value )` |
| [`document\xml\xmlNewNsPropEatName`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1011) | `XMLPUBFUN xmlAttr * xmlNewNsPropEatName ( xmlNode * node , xmlNs * ns , xmlChar * name , const xmlChar * value )` |
| [`document\xml\xmlNewPI`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1064) | `XMLPUBFUN xmlNode * xmlNewPI ( const xmlChar * name , const xmlChar * content )` |
| [`document\xml\xmlNewProp`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1002) | `XMLPUBFUN xmlAttr * xmlNewProp ( xmlNode * node , const xmlChar * name , const xmlChar * value )` |
| [`document\xml\xmlNewReference`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1086) | `XMLPUBFUN xmlNode * xmlNewReference ( const xmlDoc * doc , const xmlChar * name )` |
| [`document\xml\xmlNewText`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1058) | `XMLPUBFUN xmlNode * xmlNewText ( const xmlChar * content )` |
| [`document\xml\xmlNewTextChild`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1101) | `XMLPUBFUN xmlNode * xmlNewTextChild ( xmlNode * parent , xmlNs * ns , const xmlChar * name , const xmlChar * content )` |
| [`document\xml\xmlNewTextLen`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1071) | `XMLPUBFUN xmlNode * xmlNewTextLen ( const xmlChar * content , int len )` |
| [`document\xml\xmlNextElementSibling`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1469) | `XMLPUBFUN xmlNode * xmlNextElementSibling ( xmlNode * node )` |
| [`document\xml\xmlNodeAddContent`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1259) | `XMLPUBFUN int xmlNodeAddContent ( xmlNode * cur , const xmlChar * content )` |
| [`document\xml\xmlNodeAddContentLen`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1262) | `XMLPUBFUN int xmlNodeAddContentLen ( xmlNode * cur , const xmlChar * content , int len )` |
| [`document\xml\xmlNodeBufGetContent`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1269) | `XMLPUBFUN int xmlNodeBufGetContent ( xmlBuffer * buffer , const xmlNode * cur )` |
| [`document\xml\xmlNodeDump`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1372) | `XMLPUBFUN int xmlNodeDump ( xmlBuffer * buf , xmlDoc * doc , xmlNode * cur , int level , int format )` |
| [`document\xml\xmlNodeDumpOutput`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1388) | `XMLPUBFUN void xmlNodeDumpOutput ( xmlOutputBuffer * buf , xmlDoc * doc , xmlNode * cur , int level , int format , const char * encoding )` |
| [`document\xml\xmlNodeGetAttrValue`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1215) | `XMLPUBFUN int xmlNodeGetAttrValue ( const xmlNode * node , const xmlChar * name , const xmlChar * nsUri , xmlChar * * out )` |
| [`document\xml\xmlNodeGetBase`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1290) | `XMLPUBFUN xmlChar * xmlNodeGetBase ( const xmlDoc * doc , const xmlNode * cur )` |
| [`document\xml\xmlNodeGetBaseSafe`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1286) | `XMLPUBFUN int xmlNodeGetBaseSafe ( const xmlDoc * doc , const xmlNode * cur , xmlChar * * baseOut )` |
| [`document\xml\xmlNodeGetContent`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1266) | `XMLPUBFUN xmlChar * xmlNodeGetContent ( const xmlNode * cur )` |
| [`document\xml\xmlNodeGetLang`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1276) | `XMLPUBFUN xmlChar * xmlNodeGetLang ( const xmlNode * cur )` |
| [`document\xml\xmlNodeGetSpacePreserve`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1278) | `XMLPUBFUN int xmlNodeGetSpacePreserve ( const xmlNode * cur )` |
| [`document\xml\xmlNodeIsText`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1125) | `XMLPUBFUN int xmlNodeIsText ( const xmlNode * node )` |
| [`document\xml\xmlNodeListGetRawString`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1248) | `XMLPUBFUN xmlChar * xmlNodeListGetRawString ( const xmlDoc * doc , const xmlNode * list , int inLine )` |
| [`document\xml\xmlNodeListGetString`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1244) | `XMLPUBFUN xmlChar * xmlNodeListGetString ( xmlDoc * doc , const xmlNode * list , int inLine )` |
| [`document\xml\xmlNodeSetBase`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1293) | `XMLPUBFUN int xmlNodeSetBase ( xmlNode * cur , const xmlChar * uri )` |
| [`document\xml\xmlNodeSetContent`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1252) | `XMLPUBFUN int xmlNodeSetContent ( xmlNode * cur , const xmlChar * content )` |
| [`document\xml\xmlNodeSetContentLen`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1255) | `XMLPUBFUN int xmlNodeSetContentLen ( xmlNode * cur , const xmlChar * content , int len )` |
| [`document\xml\xmlNodeSetLang`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1280) | `XMLPUBFUN int xmlNodeSetLang ( xmlNode * cur , const xmlChar * lang )` |
| [`document\xml\xmlNodeSetName`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1136) | `XMLPUBFUN void xmlNodeSetName ( xmlNode * cur , const xmlChar * name )` |
| [`document\xml\xmlNodeSetSpacePreserve`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1283) | `XMLPUBFUN int xmlNodeSetSpacePreserve ( xmlNode * cur , int val )` |
| [`document\xml\xmlPreviousElementSibling`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1475) | `XMLPUBFUN xmlNode * xmlPreviousElementSibling ( xmlNode * node )` |
| [`document\xml\xmlReconciliateNs`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1320) | `XMLPUBFUN int xmlReconciliateNs ( xmlDoc * doc , xmlNode * tree )` |
| [`document\xml\xmlRegisterNodeDefault`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1479) | `XML_DEPRECATED XMLPUBFUN xmlRegisterNodeFunc xmlRegisterNodeDefault ( xmlRegisterNodeFunc func )` |
| [`document\xml\xmlRemoveProp`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1300) | `XMLPUBFUN int xmlRemoveProp ( xmlAttr * cur )` |
| [`document\xml\xmlReplaceNode`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1145) | `XMLPUBFUN xmlNode * xmlReplaceNode ( xmlNode * old , xmlNode * cur )` |
| [`document\xml\xmlSaveFile`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1359) | `XMLPUBFUN int xmlSaveFile ( const char * filename , xmlDoc * cur )` |
| [`document\xml\xmlSaveFileEnc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1402) | `XMLPUBFUN int xmlSaveFileEnc ( const char * filename , xmlDoc * cur , const char * encoding )` |
| [`document\xml\xmlSaveFileTo`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1379) | `XMLPUBFUN int xmlSaveFileTo ( xmlOutputBuffer * buf , xmlDoc * cur , const char * encoding )` |
| [`document\xml\xmlSaveFormatFile`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1362) | `XMLPUBFUN int xmlSaveFormatFile ( const char * filename , xmlDoc * cur , int format )` |
| [`document\xml\xmlSaveFormatFileEnc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1396) | `XMLPUBFUN int xmlSaveFormatFileEnc ( const char * filename , xmlDoc * cur , const char * encoding , int format )` |
| [`document\xml\xmlSaveFormatFileTo`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1383) | `XMLPUBFUN int xmlSaveFormatFileTo ( xmlOutputBuffer * buf , xmlDoc * cur , const char * encoding , int format )` |
| [`document\xml\xmlSearchNs`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1179) | `XMLPUBFUN xmlNs * xmlSearchNs ( xmlDoc * doc , xmlNode * node , const xmlChar * nameSpace )` |
| [`document\xml\xmlSearchNsByHref`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1183) | `XMLPUBFUN xmlNs * xmlSearchNsByHref ( xmlDoc * doc , xmlNode * node , const xmlChar * href )` |
| [`document\xml\xmlSetBufferAllocationScheme`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1496) | `XML_DEPRECATED XMLPUBFUN void xmlSetBufferAllocationScheme ( xmlBufferAllocationScheme scheme )` |
| [`document\xml\xmlSetCompressMode`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1427) | `XML_DEPRECATED XMLPUBFUN void xmlSetCompressMode ( int mode )` |
| [`document\xml\xmlSetDocCompressMode`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1420) | `XMLPUBFUN void xmlSetDocCompressMode ( xmlDoc * doc , int mode )` |
| [`document\xml\xmlSetListDoc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1173) | `XMLPUBFUN int xmlSetListDoc ( xmlNode * list , xmlDoc * doc )` |
| [`document\xml\xmlSetNs`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1195) | `XMLPUBFUN void xmlSetNs ( xmlNode * node , xmlNs * ns )` |
| [`document\xml\xmlSetNsProp`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1210) | `XMLPUBFUN xmlAttr * xmlSetNsProp ( xmlNode * node , xmlNs * ns , const xmlChar * name , const xmlChar * value )` |
| [`document\xml\xmlSetProp`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1206) | `XMLPUBFUN xmlAttr * xmlSetProp ( xmlNode * node , const xmlChar * name , const xmlChar * value )` |
| [`document\xml\xmlSetTreeDoc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1170) | `XMLPUBFUN int xmlSetTreeDoc ( xmlNode * tree , xmlDoc * doc )` |
| [`document\xml\xmlSplitQName2`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L962) | `XMLPUBFUN xmlChar * xmlSplitQName2 ( const xmlChar * name , xmlChar * * prefix )` |
| [`document\xml\xmlSplitQName3`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L965) | `XMLPUBFUN const xmlChar * xmlSplitQName3 ( const xmlChar * name , int * len )` |
| [`document\xml\xmlStringGetNodeList`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1237) | `XMLPUBFUN xmlNode * xmlStringGetNodeList ( const xmlDoc * doc , const xmlChar * value )` |
| [`document\xml\xmlStringLenGetNodeList`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1240) | `XMLPUBFUN xmlNode * xmlStringLenGetNodeList ( const xmlDoc * doc , const xmlChar * value , int len )` |
| [`document\xml\xmlTextConcat`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1162) | `XMLPUBFUN int xmlTextConcat ( xmlNode * node , const xmlChar * content , int len )` |
| [`document\xml\xmlTextMerge`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1159) | `XMLPUBFUN xmlNode * xmlTextMerge ( xmlNode * first , xmlNode * second )` |
| [`document\xml\xmlThrDefDeregisterNodeDefault`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1488) | `XML_DEPRECATED XMLPUBFUN xmlDeregisterNodeFunc xmlThrDefDeregisterNodeDefault ( xmlDeregisterNodeFunc func )` |
| [`document\xml\xmlThrDefRegisterNodeDefault`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1485) | `XML_DEPRECATED XMLPUBFUN xmlRegisterNodeFunc xmlThrDefRegisterNodeDefault ( xmlRegisterNodeFunc func )` |
| [`document\xml\xmlUnlinkNode`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1157) | `XMLPUBFUN void xmlUnlinkNode ( xmlNode * cur )` |
| [`document\xml\xmlUnsetNsProp`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1302) | `XMLPUBFUN int xmlUnsetNsProp ( xmlNode * node , xmlNs * ns , const xmlChar * name )` |
| [`document\xml\xmlUnsetProp`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L1306) | `XMLPUBFUN int xmlUnsetProp ( xmlNode * node , const xmlChar * name )` |
| [`document\xml\xmlValidateNCName`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L943) | `XMLPUBFUN int xmlValidateNCName ( const xmlChar * value , int space )` |
| [`document\xml\xmlValidateNMToken`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L953) | `XMLPUBFUN int xmlValidateNMToken ( const xmlChar * value , int space )` |
| [`document\xml\xmlValidateName`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L950) | `XMLPUBFUN int xmlValidateName ( const xmlChar * value , int space )` |
| [`document\xml\xmlValidateQName`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/tree.h#L947) | `XMLPUBFUN int xmlValidateQName ( const xmlChar * value , int space )` |

#### `libxml/uri.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\xml\xmlBuildRelativeURI`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L66) | `XMLPUBFUN xmlChar * xmlBuildRelativeURI ( const xmlChar * URI , const xmlChar * base )` |
| [`document\xml\xmlBuildRelativeURISafe`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L62) | `XMLPUBFUN int xmlBuildRelativeURISafe ( const xmlChar * URI , const xmlChar * base , xmlChar * * out )` |
| [`document\xml\xmlBuildURI`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L59) | `XMLPUBFUN xmlChar * xmlBuildURI ( const xmlChar * URI , const xmlChar * base )` |
| [`document\xml\xmlBuildURISafe`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L55) | `XMLPUBFUN int xmlBuildURISafe ( const xmlChar * URI , const xmlChar * base , xmlChar * * out )` |
| [`document\xml\xmlCanonicPath`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L98) | `XMLPUBFUN xmlChar * xmlCanonicPath ( const xmlChar * path )` |
| [`document\xml\xmlCreateURI`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L53) | `XMLPUBFUN xmlURI * xmlCreateURI ( void )` |
| [`document\xml\xmlFreeURI`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L96) | `XMLPUBFUN void xmlFreeURI ( xmlURI * uri )` |
| [`document\xml\xmlNormalizeURIPath`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L92) | `XMLPUBFUN int xmlNormalizeURIPath ( char * path )` |
| [`document\xml\xmlParseURI`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L69) | `XMLPUBFUN xmlURI * xmlParseURI ( const char * str )` |
| [`document\xml\xmlParseURIRaw`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L74) | `XMLPUBFUN xmlURI * xmlParseURIRaw ( const char * str , int raw )` |
| [`document\xml\xmlParseURIReference`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L77) | `XMLPUBFUN int xmlParseURIReference ( xmlURI * uri , const char * str )` |
| [`document\xml\xmlParseURISafe`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L71) | `XMLPUBFUN int xmlParseURISafe ( const char * str , xmlURI * * uri )` |
| [`document\xml\xmlPathToURI`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L100) | `XMLPUBFUN xmlChar * xmlPathToURI ( const xmlChar * path )` |
| [`document\xml\xmlPrintURI`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L82) | `XMLPUBFUN void xmlPrintURI ( FILE * stream , xmlURI * uri )` |
| [`document\xml\xmlSaveUri`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L80) | `XMLPUBFUN xmlChar * xmlSaveUri ( xmlURI * uri )` |
| [`document\xml\xmlURIEscape`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L94) | `XMLPUBFUN xmlChar * xmlURIEscape ( const xmlChar * str )` |
| [`document\xml\xmlURIEscapeStr`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L85) | `XMLPUBFUN xmlChar * xmlURIEscapeStr ( const xmlChar * str , const xmlChar * list )` |
| [`document\xml\xmlURIUnescapeString`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/uri.h#L88) | `XMLPUBFUN char * xmlURIUnescapeString ( const char * str , int len , char * target )` |

[Все группы операторов](../operators.ru.md) · [XML](document-xml.ru.md)
