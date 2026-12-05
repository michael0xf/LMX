# libxml2 — libxml/parser.h … libxml/threads.h

[Все группы операторов](../operators.ru.md) · [XML](document-xml.ru.md)

Группа: `document\xml`.

<a id="library-scientific-formats-libxml2"></a>
## libxml2

Разбор XML и изменение деревьев используют строки xmlChar, обычно с байтами UTF-8.

[Справка библиотеки](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3) · [Каталог операций](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `libxml/parser.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\xml\xmlByteConsumed`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1685) | `XML_DEPRECATED XMLPUBFUN long xmlByteConsumed ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlCleanupGlobals`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1388) | `XML_DEPRECATED XMLPUBFUN void xmlCleanupGlobals ( void )` |
| [`document\xml\xmlCleanupParser`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1382) | `XMLPUBFUN void xmlCleanupParser ( void )` |
| [`document\xml\xmlClearNodeInfoSeq`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1660) | `XML_DEPRECATED XMLPUBFUN void xmlClearNodeInfoSeq ( xmlParserNodeInfoSeq * seq )` |
| [`document\xml\xmlClearParserCtxt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1601) | `XML_DEPRECATED XMLPUBFUN void xmlClearParserCtxt ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlCreateDocParserCtxt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1612) | `XMLPUBFUN xmlParserCtxt * xmlCreateDocParserCtxt ( const xmlChar * cur )` |
| [`document\xml\xmlCreateIOParserCtxt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1636) | `XMLPUBFUN xmlParserCtxt * xmlCreateIOParserCtxt ( xmlSAXHandler * sax , void * user_data , xmlInputReadCallback ioread , xmlInputCloseCallback ioclose , void * ioctx , xmlCharEncoding enc )` |
| [`document\xml\xmlCreatePushParserCtxt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1619) | `XMLPUBFUN xmlParserCtxt * xmlCreatePushParserCtxt ( xmlSAXHandler * sax , void * user_data , const char * chunk , int size , const char * filename )` |
| [`document\xml\xmlCtxtGetCatalogs`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1912) | `XMLPUBFUN void * xmlCtxtGetCatalogs ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlCtxtGetDeclaredEncoding`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1941) | `XMLPUBFUN const xmlChar * xmlCtxtGetDeclaredEncoding ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlCtxtGetDict`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1917) | `XMLPUBFUN xmlDict * xmlCtxtGetDict ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlCtxtGetDocTypeDecl`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1951) | `XMLPUBFUN int xmlCtxtGetDocTypeDecl ( xmlParserCtxt * ctxt , const xmlChar * * name , const xmlChar * * systemId , const xmlChar * * publicId )` |
| [`document\xml\xmlCtxtGetDocument`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1927) | `XMLPUBFUN xmlDoc * xmlCtxtGetDocument ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlCtxtGetInputPosition`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1956) | `XMLPUBFUN int xmlCtxtGetInputPosition ( xmlParserCtxt * ctxt , int inputIndex , const char * * filname , int * line , int * col , unsigned long * bytePos )` |
| [`document\xml\xmlCtxtGetInputWindow`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1963) | `XMLPUBFUN int xmlCtxtGetInputWindow ( xmlParserCtxt * ctxt , int inputIndex , const xmlChar * * startOut , int * sizeInOut , int * offsetOut )` |
| [`document\xml\xmlCtxtGetNode`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1949) | `XMLPUBFUN xmlNode * xmlCtxtGetNode ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlCtxtGetOptions`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1899) | `XMLPUBFUN int xmlCtxtGetOptions ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlCtxtGetPrivate`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1907) | `XMLPUBFUN void * xmlCtxtGetPrivate ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlCtxtGetSaxHandler`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1922) | `XMLPUBFUN xmlSAXHandler * xmlCtxtGetSaxHandler ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlCtxtGetStandalone`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1943) | `XMLPUBFUN int xmlCtxtGetStandalone ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlCtxtGetStatus`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1945) | `XMLPUBFUN xmlParserStatus xmlCtxtGetStatus ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlCtxtGetUserData`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1947) | `XMLPUBFUN void * xmlCtxtGetUserData ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlCtxtGetValidCtxt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1936) | `XMLPUBFUN xmlValidCtxt * xmlCtxtGetValidCtxt ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlCtxtGetVersion`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1939) | `XMLPUBFUN const xmlChar * xmlCtxtGetVersion ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlCtxtIsHtml`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1929) | `XMLPUBFUN int xmlCtxtIsHtml ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlCtxtIsInSubset`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1933) | `XMLPUBFUN int xmlCtxtIsInSubset ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlCtxtIsStopped`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1931) | `XMLPUBFUN int xmlCtxtIsStopped ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlCtxtParseContent`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L2014) | `XMLPUBFUN xmlNode * xmlCtxtParseContent ( xmlParserCtxt * ctxt , xmlParserInput * input , xmlNode * node , int hasTextDecl )` |
| [`document\xml\xmlCtxtParseDocument`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L2011) | `XMLPUBFUN xmlDoc * xmlCtxtParseDocument ( xmlParserCtxt * ctxt , xmlParserInput * input )` |
| [`document\xml\xmlCtxtParseDtd`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1525) | `XMLPUBFUN xmlDtd * xmlCtxtParseDtd ( xmlParserCtxt * ctxt , xmlParserInput * input , const xmlChar * publicId , const xmlChar * systemId )` |
| [`document\xml\xmlCtxtReadDoc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L2019) | `XMLPUBFUN xmlDoc * xmlCtxtReadDoc ( xmlParserCtxt * ctxt , const xmlChar * cur , const char * URL , const char * encoding , int options )` |
| [`document\xml\xmlCtxtReadFd`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L2037) | `XMLPUBFUN xmlDoc * xmlCtxtReadFd ( xmlParserCtxt * ctxt , int fd , const char * URL , const char * encoding , int options )` |
| [`document\xml\xmlCtxtReadFile`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L2025) | `XMLPUBFUN xmlDoc * xmlCtxtReadFile ( xmlParserCtxt * ctxt , const char * filename , const char * encoding , int options )` |
| [`document\xml\xmlCtxtReadIO`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L2043) | `XMLPUBFUN xmlDoc * xmlCtxtReadIO ( xmlParserCtxt * ctxt , xmlInputReadCallback ioread , xmlInputCloseCallback ioclose , void * ioctx , const char * URL , const char * encoding , int options )` |
| [`document\xml\xmlCtxtReadMemory`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L2030) | `XMLPUBFUN xmlDoc * xmlCtxtReadMemory ( xmlParserCtxt * ctxt , const char * buffer , int size , const char * URL , const char * encoding , int options )` |
| [`document\xml\xmlCtxtReset`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1891) | `XMLPUBFUN void xmlCtxtReset ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlCtxtResetPush`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1893) | `XMLPUBFUN int xmlCtxtResetPush ( xmlParserCtxt * ctxt , const char * chunk , int size , const char * filename , const char * encoding )` |
| [`document\xml\xmlCtxtSetCatalogs`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1914) | `XMLPUBFUN void xmlCtxtSetCatalogs ( xmlParserCtxt * ctxt , void * catalogs )` |
| [`document\xml\xmlCtxtSetCharEncConvImpl`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1977) | `XMLPUBFUN void xmlCtxtSetCharEncConvImpl ( xmlParserCtxt * ctxt , xmlCharEncConvImpl impl , void * vctxt )` |
| [`document\xml\xmlCtxtSetDict`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1919) | `XMLPUBFUN void xmlCtxtSetDict ( xmlParserCtxt * ctxt , xmlDict * )` |
| [`document\xml\xmlCtxtSetErrorHandler`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1969) | `XMLPUBFUN void xmlCtxtSetErrorHandler ( xmlParserCtxt * ctxt , xmlStructuredErrorFunc handler , void * data )` |
| [`document\xml\xmlCtxtSetMaxAmplification`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1981) | `XMLPUBFUN void xmlCtxtSetMaxAmplification ( xmlParserCtxt * ctxt , unsigned maxAmpl )` |
| [`document\xml\xmlCtxtSetOptions`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1901) | `XMLPUBFUN int xmlCtxtSetOptions ( xmlParserCtxt * ctxt , int options )` |
| [`document\xml\xmlCtxtSetPrivate`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1909) | `XMLPUBFUN void xmlCtxtSetPrivate ( xmlParserCtxt * ctxt , void * priv )` |
| [`document\xml\xmlCtxtSetResourceLoader`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1973) | `XMLPUBFUN void xmlCtxtSetResourceLoader ( xmlParserCtxt * ctxt , xmlResourceLoader loader , void * vctxt )` |
| [`document\xml\xmlCtxtSetSaxHandler`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1924) | `XMLPUBFUN int xmlCtxtSetSaxHandler ( xmlParserCtxt * ctxt , const xmlSAXHandler * sax )` |
| [`document\xml\xmlCtxtUseOptions`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1904) | `XMLPUBFUN int xmlCtxtUseOptions ( xmlParserCtxt * ctxt , int options )` |
| [`document\xml\xmlCtxtValidateDocument`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1530) | `XMLPUBFUN int xmlCtxtValidateDocument ( xmlParserCtxt * ctxt , xmlDoc * doc )` |
| [`document\xml\xmlCtxtValidateDtd`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1533) | `XMLPUBFUN int xmlCtxtValidateDtd ( xmlParserCtxt * ctxt , xmlDoc * doc , xmlDtd * dtd )` |
| [`document\xml\xmlFreeParserCtxt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1603) | `XMLPUBFUN void xmlFreeParserCtxt ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlGetExternalEntityLoader`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1677) | `XMLPUBFUN xmlExternalEntityLoader xmlGetExternalEntityLoader ( void )` |
| [`document\xml\xmlHasFeature`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L2156) | `XMLPUBFUN int xmlHasFeature ( xmlFeature feature )` |
| [`document\xml\xmlIOParseDTD`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1545) | `XMLPUBFUN xmlDtd * xmlIOParseDTD ( xmlSAXHandler * sax , xmlParserInputBuffer * input , xmlCharEncoding enc )` |
| [`document\xml\xmlInitGlobals`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1385) | `XML_DEPRECATED XMLPUBFUN void xmlInitGlobals ( void )` |
| [`document\xml\xmlInitNodeInfoSeq`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1657) | `XML_DEPRECATED XMLPUBFUN void xmlInitNodeInfoSeq ( xmlParserNodeInfoSeq * seq )` |
| [`document\xml\xmlInitParser`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1380) | `XMLPUBFUN void xmlInitParser ( void )` |
| [`document\xml\xmlInitParserCtxt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1598) | `XMLPUBFUN int xmlInitParserCtxt ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlInputSetEncodingHandler`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L2071) | `XMLPUBFUN xmlParserErrors xmlInputSetEncodingHandler ( xmlParserInput * input , xmlCharEncodingHandler * handler )` |
| [`document\xml\xmlKeepBlanksDefault`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1417) | `XMLPUBFUN int xmlKeepBlanksDefault ( int val )` |
| [`document\xml\xmlLineNumbersDefault`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1425) | `XML_DEPRECATED XMLPUBFUN int xmlLineNumbersDefault ( int val )` |
| [`document\xml\xmlLoadExternalEntity`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1679) | `XMLPUBFUN xmlParserInput * xmlLoadExternalEntity ( const char * URL , const char * ID , xmlParserCtxt * ctxt )` |
| [`document\xml\xmlNewIOInputStream`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1644) | `XMLPUBFUN xmlParserInput * xmlNewIOInputStream ( xmlParserCtxt * ctxt , xmlParserInputBuffer * input , xmlCharEncoding enc )` |
| [`document\xml\xmlNewInputFromFd`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L2065) | `XMLPUBFUN xmlParserInput * xmlNewInputFromFd ( const char * url , int fd , xmlParserInputFlags flags )` |
| [`document\xml\xmlNewInputFromIO`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L2067) | `XMLPUBFUN xmlParserInput * xmlNewInputFromIO ( const char * url , xmlInputReadCallback ioRead , xmlInputCloseCallback ioClose , void * ioCtxt , xmlParserInputFlags flags )` |
| [`document\xml\xmlNewInputFromMemory`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L2059) | `XMLPUBFUN xmlParserInput * xmlNewInputFromMemory ( const char * url , const void * mem , size_t size , xmlParserInputFlags flags )` |
| [`document\xml\xmlNewInputFromString`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L2062) | `XMLPUBFUN xmlParserInput * xmlNewInputFromString ( const char * url , const char * str , xmlParserInputFlags flags )` |
| [`document\xml\xmlNewInputFromUrl`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L2056) | `XMLPUBFUN xmlParserErrors xmlNewInputFromUrl ( const char * url , xmlParserInputFlags flags , xmlParserInput * * out )` |
| [`document\xml\xmlNewParserCtxt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1593) | `XMLPUBFUN xmlParserCtxt * xmlNewParserCtxt ( void )` |
| [`document\xml\xmlNewSAXParserCtxt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1595) | `XMLPUBFUN xmlParserCtxt * xmlNewSAXParserCtxt ( const xmlSAXHandler * sax , void * userData )` |
| [`document\xml\xmlParseBalancedChunkMemory`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1551) | `XMLPUBFUN int xmlParseBalancedChunkMemory ( xmlDoc * doc , xmlSAXHandler * sax , void * user_data , int depth , const xmlChar * string , xmlNode * * lst )` |
| [`document\xml\xmlParseBalancedChunkMemoryRecover`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1566) | `XMLPUBFUN int xmlParseBalancedChunkMemoryRecover ( xmlDoc * doc , xmlSAXHandler * sax , void * user_data , int depth , const xmlChar * string , xmlNode * * lst , int recover )` |
| [`document\xml\xmlParseChunk`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1625) | `XMLPUBFUN int xmlParseChunk ( xmlParserCtxt * ctxt , const char * chunk , int size , int terminate )` |
| [`document\xml\xmlParseCtxtExternalEntity`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1584) | `XMLPUBFUN int xmlParseCtxtExternalEntity ( xmlParserCtxt * ctx , const xmlChar * URL , const xmlChar * ID , xmlNode * * lst )` |
| [`document\xml\xmlParseDTD`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1542) | `XMLPUBFUN xmlDtd * xmlParseDTD ( const xmlChar * publicId , const xmlChar * systemId )` |
| [`document\xml\xmlParseDoc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1406) | `XMLPUBFUN xmlDoc * xmlParseDoc ( const xmlChar * cur )` |
| [`document\xml\xmlParseDocument`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1469) | `XMLPUBFUN int xmlParseDocument ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlParseEntity`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1520) | `XML_DEPRECATED XMLPUBFUN xmlDoc * xmlParseEntity ( const char * filename )` |
| [`document\xml\xmlParseExtParsedEnt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1472) | `XML_DEPRECATED XMLPUBFUN int xmlParseExtParsedEnt ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlParseExternalEntity`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1575) | `XML_DEPRECATED XMLPUBFUN int xmlParseExternalEntity ( xmlDoc * doc , xmlSAXHandler * sax , void * user_data , int depth , const xmlChar * URL , const xmlChar * ID , xmlNode * * lst )` |
| [`document\xml\xmlParseFile`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1408) | `XMLPUBFUN xmlDoc * xmlParseFile ( const char * filename )` |
| [`document\xml\xmlParseInNodeContext`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1559) | `XMLPUBFUN xmlParserErrors xmlParseInNodeContext ( xmlNode * node , const char * data , int datalen , int options , xmlNode * * lst )` |
| [`document\xml\xmlParseMemory`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1410) | `XMLPUBFUN xmlDoc * xmlParseMemory ( const char * buffer , int size )` |
| [`document\xml\xmlParserAddNodeInfo`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1667) | `XML_DEPRECATED XMLPUBFUN void xmlParserAddNodeInfo ( xmlParserCtxt * ctxt , xmlParserNodeInfo * info )` |
| [`document\xml\xmlParserFindNodeInfo`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1653) | `XML_DEPRECATED XMLPUBFUN const xmlParserNodeInfo * xmlParserFindNodeInfo ( xmlParserCtxt * ctxt , xmlNode * node )` |
| [`document\xml\xmlParserFindNodeInfoIndex`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1663) | `XML_DEPRECATED XMLPUBFUN unsigned long xmlParserFindNodeInfoIndex ( xmlParserNodeInfoSeq * seq , xmlNode * node )` |
| [`document\xml\xmlParserInputGrow`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1398) | `XMLPUBFUN int xmlParserInputGrow ( xmlParserInput * in , int len )` |
| [`document\xml\xmlParserInputRead`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1395) | `XML_DEPRECATED XMLPUBFUN int xmlParserInputRead ( xmlParserInput * in , int len )` |
| [`document\xml\xmlPedanticParserDefault`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1422) | `XML_DEPRECATED XMLPUBFUN int xmlPedanticParserDefault ( int val )` |
| [`document\xml\xmlReadDoc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1984) | `XMLPUBFUN xmlDoc * xmlReadDoc ( const xmlChar * cur , const char * URL , const char * encoding , int options )` |
| [`document\xml\xmlReadFd`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1999) | `XMLPUBFUN xmlDoc * xmlReadFd ( int fd , const char * URL , const char * encoding , int options )` |
| [`document\xml\xmlReadFile`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1989) | `XMLPUBFUN xmlDoc * xmlReadFile ( const char * URL , const char * encoding , int options )` |
| [`document\xml\xmlReadIO`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L2004) | `XMLPUBFUN xmlDoc * xmlReadIO ( xmlInputReadCallback ioread , xmlInputCloseCallback ioclose , void * ioctx , const char * URL , const char * encoding , int options )` |
| [`document\xml\xmlReadMemory`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1993) | `XMLPUBFUN xmlDoc * xmlReadMemory ( const char * buffer , int size , const char * URL , const char * encoding , int options )` |
| [`document\xml\xmlRecoverDoc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1455) | `XML_DEPRECATED XMLPUBFUN xmlDoc * xmlRecoverDoc ( const xmlChar * cur )` |
| [`document\xml\xmlRecoverFile`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1462) | `XML_DEPRECATED XMLPUBFUN xmlDoc * xmlRecoverFile ( const char * filename )` |
| [`document\xml\xmlRecoverMemory`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1458) | `XML_DEPRECATED XMLPUBFUN xmlDoc * xmlRecoverMemory ( const char * buffer , int size )` |
| [`document\xml\xmlSAXParseDTD`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1538) | `XML_DEPRECATED XMLPUBFUN xmlDtd * xmlSAXParseDTD ( xmlSAXHandler * sax , const xmlChar * publicId , const xmlChar * systemId )` |
| [`document\xml\xmlSAXParseDoc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1487) | `XML_DEPRECATED XMLPUBFUN xmlDoc * xmlSAXParseDoc ( xmlSAXHandler * sax , const xmlChar * cur , int recovery )` |
| [`document\xml\xmlSAXParseEntity`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1516) | `XML_DEPRECATED XMLPUBFUN xmlDoc * xmlSAXParseEntity ( xmlSAXHandler * sax , const char * filename )` |
| [`document\xml\xmlSAXParseFile`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1505) | `XML_DEPRECATED XMLPUBFUN xmlDoc * xmlSAXParseFile ( xmlSAXHandler * sax , const char * filename , int recovery )` |
| [`document\xml\xmlSAXParseFileWithData`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1510) | `XML_DEPRECATED XMLPUBFUN xmlDoc * xmlSAXParseFileWithData ( xmlSAXHandler * sax , const char * filename , int recovery , void * data )` |
| [`document\xml\xmlSAXParseMemory`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1492) | `XML_DEPRECATED XMLPUBFUN xmlDoc * xmlSAXParseMemory ( xmlSAXHandler * sax , const char * buffer , int size , int recovery )` |
| [`document\xml\xmlSAXParseMemoryWithData`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1498) | `XML_DEPRECATED XMLPUBFUN xmlDoc * xmlSAXParseMemoryWithData ( xmlSAXHandler * sax , const char * buffer , int size , int recovery , void * data )` |
| [`document\xml\xmlSAXUserParseFile`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1476) | `XML_DEPRECATED XMLPUBFUN int xmlSAXUserParseFile ( xmlSAXHandler * sax , void * user_data , const char * filename )` |
| [`document\xml\xmlSAXUserParseMemory`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1481) | `XML_DEPRECATED XMLPUBFUN int xmlSAXUserParseMemory ( xmlSAXHandler * sax , void * user_data , const char * buffer , int size )` |
| [`document\xml\xmlSetExternalEntityLoader`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1675) | `XMLPUBFUN void xmlSetExternalEntityLoader ( xmlExternalEntityLoader f )` |
| [`document\xml\xmlSetupParserForBuffer`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1607) | `XML_DEPRECATED XMLPUBFUN void xmlSetupParserForBuffer ( xmlParserCtxt * ctxt , const xmlChar * buffer , const char * filename )` |
| [`document\xml\xmlStopParser`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1419) | `XMLPUBFUN void xmlStopParser ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlSubstituteEntitiesDefault`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1415) | `XML_DEPRECATED XMLPUBFUN int xmlSubstituteEntitiesDefault ( int val )` |
| [`document\xml\xmlThrDefDoValidityCheckingDefaultValue`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1441) | `XML_DEPRECATED XMLPUBFUN int xmlThrDefDoValidityCheckingDefaultValue ( int v )` |
| [`document\xml\xmlThrDefGetWarningsDefaultValue`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1444) | `XML_DEPRECATED XMLPUBFUN int xmlThrDefGetWarningsDefaultValue ( int v )` |
| [`document\xml\xmlThrDefKeepBlanksDefaultValue`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1432) | `XML_DEPRECATED XMLPUBFUN int xmlThrDefKeepBlanksDefaultValue ( int v )` |
| [`document\xml\xmlThrDefLineNumbersDefaultValue`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1438) | `XML_DEPRECATED XMLPUBFUN int xmlThrDefLineNumbersDefaultValue ( int v )` |
| [`document\xml\xmlThrDefLoadExtDtdDefaultValue`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1447) | `XML_DEPRECATED XMLPUBFUN int xmlThrDefLoadExtDtdDefaultValue ( int v )` |
| [`document\xml\xmlThrDefPedanticParserDefaultValue`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1435) | `XML_DEPRECATED XMLPUBFUN int xmlThrDefPedanticParserDefaultValue ( int v )` |
| [`document\xml\xmlThrDefSubstituteEntitiesDefaultValue`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parser.h#L1429) | `XML_DEPRECATED XMLPUBFUN int xmlThrDefSubstituteEntitiesDefaultValue ( int v )` |

#### `libxml/parserInternals.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\xml\xmlCheckLanguageID`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L521) | `XML_DEPRECATED XMLPUBFUN int xmlCheckLanguageID ( const xmlChar * lang )` |
| [`document\xml\xmlCopyChar`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L533) | `XML_DEPRECATED XMLPUBFUN int xmlCopyChar ( int len , xmlChar * out , int val )` |
| [`document\xml\xmlCopyCharMultiByte`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L530) | `XML_DEPRECATED XMLPUBFUN int xmlCopyCharMultiByte ( xmlChar * out , int val )` |
| [`document\xml\xmlCreateEntityParserCtxt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L274) | `XML_DEPRECATED XMLPUBFUN xmlParserCtxt * xmlCreateEntityParserCtxt ( const xmlChar * URL , const xmlChar * ID , const xmlChar * base )` |
| [`document\xml\xmlCreateFileParserCtxt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L265) | `XMLPUBFUN xmlParserCtxt * xmlCreateFileParserCtxt ( const char * filename )` |
| [`document\xml\xmlCreateMemoryParserCtxt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L270) | `XMLPUBFUN xmlParserCtxt * xmlCreateMemoryParserCtxt ( const char * buffer , int size )` |
| [`document\xml\xmlCreateURLParserCtxt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L267) | `XMLPUBFUN xmlParserCtxt * xmlCreateURLParserCtxt ( const char * filename , int options )` |
| [`document\xml\xmlCtxtErrMemory`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L278) | `XMLPUBFUN void xmlCtxtErrMemory ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlCtxtPopInput`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L308) | `XMLPUBFUN xmlParserInput * xmlCtxtPopInput ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlCtxtPushInput`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L305) | `XMLPUBFUN int xmlCtxtPushInput ( xmlParserCtxt * ctxt , xmlParserInput * input )` |
| [`document\xml\xmlCurrentChar`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L527) | `XML_DEPRECATED XMLPUBFUN int xmlCurrentChar ( xmlParserCtxt * ctxt , int * len )` |
| [`document\xml\xmlFreeInputStream`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L317) | `XMLPUBFUN void xmlFreeInputStream ( xmlParserInput * input )` |
| [`document\xml\xmlIsLetter`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L259) | `XML_DEPRECATED XMLPUBFUN int xmlIsLetter ( int c )` |
| [`document\xml\xmlNewEntityInputStream`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L302) | `XML_DEPRECATED XMLPUBFUN xmlParserInput * xmlNewEntityInputStream ( xmlParserCtxt * ctxt , xmlEntity * entity )` |
| [`document\xml\xmlNewInputFromFile`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L319) | `XMLPUBFUN xmlParserInput * xmlNewInputFromFile ( xmlParserCtxt * ctxt , const char * filename )` |
| [`document\xml\xmlNewInputStream`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L322) | `XMLPUBFUN xmlParserInput * xmlNewInputStream ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlNewStringInputStream`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L298) | `XMLPUBFUN xmlParserInput * xmlNewStringInputStream ( xmlParserCtxt * ctxt , const xmlChar * buffer )` |
| [`document\xml\xmlNextChar`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L537) | `XML_DEPRECATED XMLPUBFUN void xmlNextChar ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlParseAttValue`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L347) | `XML_DEPRECATED XMLPUBFUN xmlChar * xmlParseAttValue ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlParseAttribute`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L438) | `XML_DEPRECATED XMLPUBFUN const xmlChar * xmlParseAttribute ( xmlParserCtxt * ctxt , xmlChar * * value )` |
| [`document\xml\xmlParseAttributeListDecl`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L398) | `XML_DEPRECATED XMLPUBFUN void xmlParseAttributeListDecl ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlParseAttributeType`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L394) | `XML_DEPRECATED XMLPUBFUN int xmlParseAttributeType ( xmlParserCtxt * ctxt , xmlEnumeration * * tree )` |
| [`document\xml\xmlParseCDSect`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L449) | `XML_DEPRECATED XMLPUBFUN void xmlParseCDSect ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlParseCharData`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L356) | `XML_DEPRECATED XMLPUBFUN void xmlParseCharData ( xmlParserCtxt * ctxt , int cdata )` |
| [`document\xml\xmlParseCharRef`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L422) | `XML_DEPRECATED XMLPUBFUN int xmlParseCharRef ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlParseComment`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L365) | `XML_DEPRECATED XMLPUBFUN void xmlParseComment ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlParseContent`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L451) | `XMLPUBFUN void xmlParseContent ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlParseDefaultDecl`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L380) | `XML_DEPRECATED XMLPUBFUN int xmlParseDefaultDecl ( xmlParserCtxt * ctxt , xmlChar * * value )` |
| [`document\xml\xmlParseDocTypeDecl`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L434) | `XML_DEPRECATED XMLPUBFUN void xmlParseDocTypeDecl ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlParseElement`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L454) | `XML_DEPRECATED XMLPUBFUN void xmlParseElement ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlParseElementChildrenContentDecl`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L406) | `XML_DEPRECATED XMLPUBFUN xmlElementContent * xmlParseElementChildrenContentDecl ( xmlParserCtxt * ctxt , int inputchk )` |
| [`document\xml\xmlParseElementContentDecl`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L411) | `XML_DEPRECATED XMLPUBFUN int xmlParseElementContentDecl ( xmlParserCtxt * ctxt , const xmlChar * name , xmlElementContent * * result )` |
| [`document\xml\xmlParseElementDecl`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L416) | `XML_DEPRECATED XMLPUBFUN int xmlParseElementDecl ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlParseElementMixedContentDecl`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L401) | `XML_DEPRECATED XMLPUBFUN xmlElementContent * xmlParseElementMixedContentDecl ( xmlParserCtxt * ctxt , int inputchk )` |
| [`document\xml\xmlParseEncName`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L463) | `XML_DEPRECATED XMLPUBFUN xmlChar * xmlParseEncName ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlParseEncodingDecl`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L466) | `XML_DEPRECATED XMLPUBFUN const xmlChar * xmlParseEncodingDecl ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlParseEndTag`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L445) | `XML_DEPRECATED XMLPUBFUN void xmlParseEndTag ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlParseEntityDecl`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L377) | `XML_DEPRECATED XMLPUBFUN void xmlParseEntityDecl ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlParseEntityRef`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L425) | `XML_DEPRECATED XMLPUBFUN xmlEntity * xmlParseEntityRef ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlParseEntityValue`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L343) | `XML_DEPRECATED XMLPUBFUN xmlChar * xmlParseEntityValue ( xmlParserCtxt * ctxt , xmlChar * * orig )` |
| [`document\xml\xmlParseEnumeratedType`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L390) | `XML_DEPRECATED XMLPUBFUN int xmlParseEnumeratedType ( xmlParserCtxt * ctxt , xmlEnumeration * * tree )` |
| [`document\xml\xmlParseEnumerationType`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L387) | `XML_DEPRECATED XMLPUBFUN xmlEnumeration * xmlParseEnumerationType ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlParseExternalID`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L360) | `XML_DEPRECATED XMLPUBFUN xmlChar * xmlParseExternalID ( xmlParserCtxt * ctxt , xmlChar * * publicId , int strict )` |
| [`document\xml\xmlParseExternalSubset`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L481) | `XML_DEPRECATED XMLPUBFUN void xmlParseExternalSubset ( xmlParserCtxt * ctxt , const xmlChar * publicId , const xmlChar * systemId )` |
| [`document\xml\xmlParseMarkupDecl`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L419) | `XML_DEPRECATED XMLPUBFUN void xmlParseMarkupDecl ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlParseMisc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L478) | `XML_DEPRECATED XMLPUBFUN void xmlParseMisc ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlParseName`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L337) | `XML_DEPRECATED XMLPUBFUN const xmlChar * xmlParseName ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlParseNmtoken`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L340) | `XML_DEPRECATED XMLPUBFUN xmlChar * xmlParseNmtoken ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlParseNotationDecl`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L374) | `XML_DEPRECATED XMLPUBFUN void xmlParseNotationDecl ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlParseNotationType`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L384) | `XML_DEPRECATED XMLPUBFUN xmlEnumeration * xmlParseNotationType ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlParsePEReference`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L431) | `XML_DEPRECATED XMLPUBFUN void xmlParsePEReference ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlParsePI`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L371) | `XML_DEPRECATED XMLPUBFUN void xmlParsePI ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlParsePITarget`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L368) | `XML_DEPRECATED XMLPUBFUN const xmlChar * xmlParsePITarget ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlParsePubidLiteral`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L353) | `XML_DEPRECATED XMLPUBFUN xmlChar * xmlParsePubidLiteral ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlParseReference`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L428) | `XML_DEPRECATED XMLPUBFUN void xmlParseReference ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlParseSDDecl`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L469) | `XML_DEPRECATED XMLPUBFUN int xmlParseSDDecl ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlParseStartTag`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L442) | `XML_DEPRECATED XMLPUBFUN const xmlChar * xmlParseStartTag ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlParseSystemLiteral`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L350) | `XML_DEPRECATED XMLPUBFUN xmlChar * xmlParseSystemLiteral ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlParseTextDecl`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L475) | `XML_DEPRECATED XMLPUBFUN void xmlParseTextDecl ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlParseVersionInfo`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L460) | `XML_DEPRECATED XMLPUBFUN xmlChar * xmlParseVersionInfo ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlParseVersionNum`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L457) | `XML_DEPRECATED XMLPUBFUN xmlChar * xmlParseVersionNum ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlParseXMLDecl`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L472) | `XML_DEPRECATED XMLPUBFUN void xmlParseXMLDecl ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlParserHandlePEReference`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L519) | `XML_DEPRECATED XMLPUBFUN void xmlParserHandlePEReference ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlParserInputShrink`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L539) | `XML_DEPRECATED XMLPUBFUN void xmlParserInputShrink ( xmlParserInput * in )` |
| [`document\xml\xmlPopInput`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L315) | `XML_DEPRECATED XMLPUBFUN xmlChar xmlPopInput ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlPushInput`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L311) | `XML_DEPRECATED XMLPUBFUN int xmlPushInput ( xmlParserCtxt * ctxt , xmlParserInput * input )` |
| [`document\xml\xmlSkipBlankChars`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L513) | `XML_DEPRECATED XMLPUBFUN int xmlSkipBlankChars ( xmlParserCtxt * ctxt )` |
| [`document\xml\xmlSplitQName`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L328) | `XMLPUBFUN xmlChar * xmlSplitQName ( xmlParserCtxt * ctxt , const xmlChar * name , xmlChar * * prefix )` |
| [`document\xml\xmlStringCurrentChar`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L515) | `XML_DEPRECATED XMLPUBFUN int xmlStringCurrentChar ( xmlParserCtxt * ctxt , const xmlChar * cur , int * len )` |
| [`document\xml\xmlStringDecodeEntities`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L493) | `XML_DEPRECATED XMLPUBFUN xmlChar * xmlStringDecodeEntities ( xmlParserCtxt * ctxt , const xmlChar * str , int what , xmlChar end , xmlChar end2 , xmlChar end3 )` |
| [`document\xml\xmlStringLenDecodeEntities`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L501) | `XML_DEPRECATED XMLPUBFUN xmlChar * xmlStringLenDecodeEntities ( xmlParserCtxt * ctxt , const xmlChar * str , int len , int what , xmlChar end , xmlChar end2 , xmlChar end3 )` |
| [`document\xml\xmlSwitchEncoding`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L280) | `XMLPUBFUN int xmlSwitchEncoding ( xmlParserCtxt * ctxt , xmlCharEncoding enc )` |
| [`document\xml\xmlSwitchEncodingName`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L283) | `XMLPUBFUN int xmlSwitchEncodingName ( xmlParserCtxt * ctxt , const char * encoding )` |
| [`document\xml\xmlSwitchInputEncoding`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L290) | `XML_DEPRECATED XMLPUBFUN int xmlSwitchInputEncoding ( xmlParserCtxt * ctxt , xmlParserInput * input , xmlCharEncodingHandler * handler )` |
| [`document\xml\xmlSwitchToEncoding`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/parserInternals.h#L286) | `XMLPUBFUN int xmlSwitchToEncoding ( xmlParserCtxt * ctxt , xmlCharEncodingHandler * handler )` |

#### `libxml/pattern.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\xml\xmlFreePattern`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/pattern.h#L45) | `XMLPUBFUN void xmlFreePattern ( xmlPattern * comp )` |
| [`document\xml\xmlFreePatternList`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/pattern.h#L48) | `XMLPUBFUN void xmlFreePatternList ( xmlPattern * comp )` |
| [`document\xml\xmlFreeStreamCtxt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/pattern.h#L80) | `XMLPUBFUN void xmlFreeStreamCtxt ( xmlStreamCtxt * stream )` |
| [`document\xml\xmlPatternCompileSafe`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/pattern.h#L56) | `XMLPUBFUN int xmlPatternCompileSafe ( const xmlChar * pattern , xmlDict * dict , int flags , const xmlChar * * namespaces , xmlPattern * * patternOut )` |
| [`document\xml\xmlPatternFromRoot`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/pattern.h#L76) | `XMLPUBFUN int xmlPatternFromRoot ( xmlPattern * comp )` |
| [`document\xml\xmlPatternGetStreamCtxt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/pattern.h#L78) | `XMLPUBFUN xmlStreamCtxt * xmlPatternGetStreamCtxt ( xmlPattern * comp )` |
| [`document\xml\xmlPatternMatch`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/pattern.h#L62) | `XMLPUBFUN int xmlPatternMatch ( xmlPattern * comp , xmlNode * node )` |
| [`document\xml\xmlPatternMaxDepth`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/pattern.h#L72) | `XMLPUBFUN int xmlPatternMaxDepth ( xmlPattern * comp )` |
| [`document\xml\xmlPatternMinDepth`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/pattern.h#L74) | `XMLPUBFUN int xmlPatternMinDepth ( xmlPattern * comp )` |
| [`document\xml\xmlPatternStreamable`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/pattern.h#L70) | `XMLPUBFUN int xmlPatternStreamable ( xmlPattern * comp )` |
| [`document\xml\xmlPatterncompile`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/pattern.h#L51) | `XMLPUBFUN xmlPattern * xmlPatterncompile ( const xmlChar * pattern , xmlDict * dict , int flags , const xmlChar * * namespaces )` |
| [`document\xml\xmlStreamPop`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/pattern.h#L95) | `XMLPUBFUN int xmlStreamPop ( xmlStreamCtxt * stream )` |
| [`document\xml\xmlStreamPush`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/pattern.h#L87) | `XMLPUBFUN int xmlStreamPush ( xmlStreamCtxt * stream , const xmlChar * name , const xmlChar * ns )` |
| [`document\xml\xmlStreamPushAttr`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/pattern.h#L91) | `XMLPUBFUN int xmlStreamPushAttr ( xmlStreamCtxt * stream , const xmlChar * name , const xmlChar * ns )` |
| [`document\xml\xmlStreamPushNode`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/pattern.h#L82) | `XMLPUBFUN int xmlStreamPushNode ( xmlStreamCtxt * stream , const xmlChar * name , const xmlChar * ns , int nodeType )` |
| [`document\xml\xmlStreamWantsAnyNode`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/pattern.h#L97) | `XMLPUBFUN int xmlStreamWantsAnyNode ( xmlStreamCtxt * stream )` |

#### `libxml/relaxng.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\xml\xmlRelaxParserSetFlag`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L136) | `XMLPUBFUN int xmlRelaxParserSetFlag ( xmlRelaxNGParserCtxt * ctxt , int flag )` |
| [`document\xml\xmlRelaxParserSetIncLImit`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L140) | `XMLPUBFUN int xmlRelaxParserSetIncLImit ( xmlRelaxNGParserCtxt * ctxt , int limit )` |

#### `libxml/threads.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\xml\xmlCheckThreadLocalStorage`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/threads.h#L32) | `XMLPUBFUN int xmlCheckThreadLocalStorage ( void )` |
| [`document\xml\xmlCleanupThreads`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/threads.h#L64) | `XML_DEPRECATED XMLPUBFUN void xmlCleanupThreads ( void )` |
| [`document\xml\xmlDllMain`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/threads.h#L70) | `int xmlDllMain ( void * hinstDLL , unsigned long fdwReason , void * lpvReserved )` |
| [`document\xml\xmlFreeMutex`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/threads.h#L41) | `XMLPUBFUN void xmlFreeMutex ( xmlMutex * tok )` |
| [`document\xml\xmlFreeRMutex`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/threads.h#L50) | `XMLPUBFUN void xmlFreeRMutex ( xmlRMutex * tok )` |
| [`document\xml\xmlInitThreads`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/threads.h#L57) | `XML_DEPRECATED XMLPUBFUN void xmlInitThreads ( void )` |
| [`document\xml\xmlLockLibrary`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/threads.h#L59) | `XMLPUBFUN void xmlLockLibrary ( void )` |
| [`document\xml\xmlMutexLock`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/threads.h#L37) | `XMLPUBFUN void xmlMutexLock ( xmlMutex * tok )` |
| [`document\xml\xmlMutexUnlock`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/threads.h#L39) | `XMLPUBFUN void xmlMutexUnlock ( xmlMutex * tok )` |
| [`document\xml\xmlNewMutex`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/threads.h#L35) | `XMLPUBFUN xmlMutex * xmlNewMutex ( void )` |
| [`document\xml\xmlNewRMutex`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/threads.h#L44) | `XMLPUBFUN xmlRMutex * xmlNewRMutex ( void )` |
| [`document\xml\xmlRMutexLock`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/threads.h#L46) | `XMLPUBFUN void xmlRMutexLock ( xmlRMutex * tok )` |
| [`document\xml\xmlRMutexUnlock`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/threads.h#L48) | `XMLPUBFUN void xmlRMutexUnlock ( xmlRMutex * tok )` |
| [`document\xml\xmlUnlockLibrary`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/threads.h#L61) | `XMLPUBFUN void xmlUnlockLibrary ( void )` |

[Все группы операторов](../operators.ru.md) · [XML](document-xml.ru.md)
