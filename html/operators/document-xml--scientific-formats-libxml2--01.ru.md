# libxml2 — libxml/SAX2.h … libxml/nanohttp.h

[Все группы операторов](../operators.ru.md) · [XML](document-xml.ru.md)

Группа: `document\xml`.

<a id="library-scientific-formats-libxml2"></a>
## libxml2

Разбор XML и изменение деревьев используют строки xmlChar, обычно с байтами UTF-8.

[Справка библиотеки](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3) · [Каталог операций](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `libxml/SAX2.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\xml\xmlDefaultSAXHandlerInit`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L169) | `XML_DEPRECATED XMLPUBFUN void xmlDefaultSAXHandlerInit ( void )` |
| [`document\xml\xmlSAX2AttributeDecl`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L73) | `XMLPUBFUN void xmlSAX2AttributeDecl ( void * ctx , const xmlChar * elem , const xmlChar * fullname , int type , int def , const xmlChar * defaultValue , xmlEnumeration * tree )` |
| [`document\xml\xmlSAX2CDataBlock`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L144) | `XMLPUBFUN void xmlSAX2CDataBlock ( void * ctx , const xmlChar * value , int len )` |
| [`document\xml\xmlSAX2Characters`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L129) | `XMLPUBFUN void xmlSAX2Characters ( void * ctx , const xmlChar * ch , int len )` |
| [`document\xml\xmlSAX2Comment`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L141) | `XMLPUBFUN void xmlSAX2Comment ( void * ctx , const xmlChar * value )` |
| [`document\xml\xmlSAX2ElementDecl`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L81) | `XMLPUBFUN void xmlSAX2ElementDecl ( void * ctx , const xmlChar * name , int type , xmlElementContent * content )` |
| [`document\xml\xmlSAX2EndDocument`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L100) | `XMLPUBFUN void xmlSAX2EndDocument ( void * ctx )` |
| [`document\xml\xmlSAX2EndElement`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L108) | `XML_DEPRECATED XMLPUBFUN void xmlSAX2EndElement ( void * ctx , const xmlChar * name )` |
| [`document\xml\xmlSAX2EndElementNs`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L121) | `XMLPUBFUN void xmlSAX2EndElementNs ( void * ctx , const xmlChar * localname , const xmlChar * prefix , const xmlChar * URI )` |
| [`document\xml\xmlSAX2EntityDecl`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L66) | `XMLPUBFUN void xmlSAX2EntityDecl ( void * ctx , const xmlChar * name , int type , const xmlChar * publicId , const xmlChar * systemId , xmlChar * content )` |
| [`document\xml\xmlSAX2ExternalSubset`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L50) | `XMLPUBFUN void xmlSAX2ExternalSubset ( void * ctx , const xmlChar * name , const xmlChar * publicId , const xmlChar * systemId )` |
| [`document\xml\xmlSAX2GetColumnNumber`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L35) | `XMLPUBFUN int xmlSAX2GetColumnNumber ( void * ctx )` |
| [`document\xml\xmlSAX2GetEntity`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L55) | `XMLPUBFUN xmlEntity * xmlSAX2GetEntity ( void * ctx , const xmlChar * name )` |
| [`document\xml\xmlSAX2GetLineNumber`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L33) | `XMLPUBFUN int xmlSAX2GetLineNumber ( void * ctx )` |
| [`document\xml\xmlSAX2GetParameterEntity`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L58) | `XMLPUBFUN xmlEntity * xmlSAX2GetParameterEntity ( void * ctx , const xmlChar * name )` |
| [`document\xml\xmlSAX2GetPublicId`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L25) | `XMLPUBFUN const xmlChar * xmlSAX2GetPublicId ( void * ctx )` |
| [`document\xml\xmlSAX2GetSystemId`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L27) | `XMLPUBFUN const xmlChar * xmlSAX2GetSystemId ( void * ctx )` |
| [`document\xml\xmlSAX2HasExternalSubset`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L42) | `XMLPUBFUN int xmlSAX2HasExternalSubset ( void * ctx )` |
| [`document\xml\xmlSAX2HasInternalSubset`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L40) | `XMLPUBFUN int xmlSAX2HasInternalSubset ( void * ctx )` |
| [`document\xml\xmlSAX2IgnorableWhitespace`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L133) | `XMLPUBFUN void xmlSAX2IgnorableWhitespace ( void * ctx , const xmlChar * ch , int len )` |
| [`document\xml\xmlSAX2InitDefaultSAXHandler`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L158) | `XMLPUBFUN void xmlSAX2InitDefaultSAXHandler ( xmlSAXHandler * hdlr , int warning )` |
| [`document\xml\xmlSAX2InitHtmlDefaultSAXHandler`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L162) | `XMLPUBFUN void xmlSAX2InitHtmlDefaultSAXHandler ( xmlSAXHandler * hdlr )` |
| [`document\xml\xmlSAX2InternalSubset`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L45) | `XMLPUBFUN void xmlSAX2InternalSubset ( void * ctx , const xmlChar * name , const xmlChar * publicId , const xmlChar * systemId )` |
| [`document\xml\xmlSAX2IsStandalone`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L38) | `XMLPUBFUN int xmlSAX2IsStandalone ( void * ctx )` |
| [`document\xml\xmlSAX2NotationDecl`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L86) | `XMLPUBFUN void xmlSAX2NotationDecl ( void * ctx , const xmlChar * name , const xmlChar * publicId , const xmlChar * systemId )` |
| [`document\xml\xmlSAX2ProcessingInstruction`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L137) | `XMLPUBFUN void xmlSAX2ProcessingInstruction ( void * ctx , const xmlChar * target , const xmlChar * data )` |
| [`document\xml\xmlSAX2Reference`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L126) | `XMLPUBFUN void xmlSAX2Reference ( void * ctx , const xmlChar * name )` |
| [`document\xml\xmlSAX2ResolveEntity`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L61) | `XMLPUBFUN xmlParserInput * xmlSAX2ResolveEntity ( void * ctx , const xmlChar * publicId , const xmlChar * systemId )` |
| [`document\xml\xmlSAX2SetDocumentLocator`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L29) | `XMLPUBFUN void xmlSAX2SetDocumentLocator ( void * ctx , xmlSAXLocator * loc )` |
| [`document\xml\xmlSAX2StartDocument`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L98) | `XMLPUBFUN void xmlSAX2StartDocument ( void * ctx )` |
| [`document\xml\xmlSAX2StartElement`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L103) | `XML_DEPRECATED XMLPUBFUN void xmlSAX2StartElement ( void * ctx , const xmlChar * fullname , const xmlChar * * atts )` |
| [`document\xml\xmlSAX2StartElementNs`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L111) | `XMLPUBFUN void xmlSAX2StartElementNs ( void * ctx , const xmlChar * localname , const xmlChar * prefix , const xmlChar * URI , int nb_namespaces , const xmlChar * * namespaces , int nb_attributes , int nb_defaulted , const xmlChar * * attributes )` |
| [`document\xml\xmlSAX2UnparsedEntityDecl`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L91) | `XMLPUBFUN void xmlSAX2UnparsedEntityDecl ( void * ctx , const xmlChar * name , const xmlChar * publicId , const xmlChar * systemId , const xmlChar * notationName )` |
| [`document\xml\xmlSAXDefaultVersion`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L151) | `XML_DEPRECATED XMLPUBFUN int xmlSAXDefaultVersion ( int version )` |
| [`document\xml\xmlSAXVersion`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L155) | `XMLPUBFUN int xmlSAXVersion ( xmlSAXHandler * hdlr , int version )` |

#### `libxml/c14n.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\xml\xmlC14NDocDumpMemory`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/c14n.h#L69) | `XMLPUBFUN int xmlC14NDocDumpMemory ( xmlDoc * doc , xmlNodeSet * nodes , int mode , xmlChar * * inclusive_ns_prefixes , int with_comments , xmlChar * * doc_txt_ptr )` |
| [`document\xml\xmlC14NDocSave`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/c14n.h#L77) | `XMLPUBFUN int xmlC14NDocSave ( xmlDoc * doc , xmlNodeSet * nodes , int mode , xmlChar * * inclusive_ns_prefixes , int with_comments , const char * filename , int compression )` |
| [`document\xml\xmlC14NDocSaveTo`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/c14n.h#L61) | `XMLPUBFUN int xmlC14NDocSaveTo ( xmlDoc * doc , xmlNodeSet * nodes , int mode , xmlChar * * inclusive_ns_prefixes , int with_comments , xmlOutputBuffer * buf )` |
| [`document\xml\xmlC14NExecute`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/c14n.h#L102) | `XMLPUBFUN int xmlC14NExecute ( xmlDoc * doc , xmlC14NIsVisibleCallback is_visible_callback , void * user_data , int mode , xmlChar * * inclusive_ns_prefixes , int with_comments , xmlOutputBuffer * buf )` |

#### `libxml/catalog.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\xml\xmlACatalogAdd`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L89) | `XML_DEPRECATED XMLPUBFUN int xmlACatalogAdd ( xmlCatalog * catal , const xmlChar * type , const xmlChar * orig , const xmlChar * replace )` |
| [`document\xml\xmlACatalogDump`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L117) | `XML_DEPRECATED XMLPUBFUN void xmlACatalogDump ( xmlCatalog * catal , FILE * out )` |
| [`document\xml\xmlACatalogRemove`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L95) | `XML_DEPRECATED XMLPUBFUN int xmlACatalogRemove ( xmlCatalog * catal , const xmlChar * value )` |
| [`document\xml\xmlACatalogResolve`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L99) | `XML_DEPRECATED XMLPUBFUN xmlChar * xmlACatalogResolve ( xmlCatalog * catal , const xmlChar * pubID , const xmlChar * sysID )` |
| [`document\xml\xmlACatalogResolvePublic`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L108) | `XML_DEPRECATED XMLPUBFUN xmlChar * xmlACatalogResolvePublic ( xmlCatalog * catal , const xmlChar * pubID )` |
| [`document\xml\xmlACatalogResolveSystem`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L104) | `XML_DEPRECATED XMLPUBFUN xmlChar * xmlACatalogResolveSystem ( xmlCatalog * catal , const xmlChar * sysID )` |
| [`document\xml\xmlACatalogResolveURI`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L112) | `XML_DEPRECATED XMLPUBFUN xmlChar * xmlACatalogResolveURI ( xmlCatalog * catal , const xmlChar * URI )` |
| [`document\xml\xmlCatalogAdd`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L154) | `XMLPUBFUN int xmlCatalogAdd ( const xmlChar * type , const xmlChar * orig , const xmlChar * replace )` |
| [`document\xml\xmlCatalogAddLocal`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L175) | `XMLPUBFUN void * xmlCatalogAddLocal ( void * catalogs , const xmlChar * URL )` |
| [`document\xml\xmlCatalogCleanup`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L137) | `XMLPUBFUN void xmlCatalogCleanup ( void )` |
| [`document\xml\xmlCatalogConvert`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L165) | `XML_DEPRECATED XMLPUBFUN int xmlCatalogConvert ( void )` |
| [`document\xml\xmlCatalogDump`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L140) | `XMLPUBFUN void xmlCatalogDump ( FILE * out )` |
| [`document\xml\xmlCatalogDumpDoc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L142) | `XMLPUBFUN xmlDocPtr xmlCatalogDumpDoc ( void )` |
| [`document\xml\xmlCatalogFreeLocal`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L173) | `XMLPUBFUN void xmlCatalogFreeLocal ( void * catalogs )` |
| [`document\xml\xmlCatalogGetDefaults`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L195) | `XMLPUBFUN xmlCatalogAllow xmlCatalogGetDefaults ( void )` |
| [`document\xml\xmlCatalogGetPublic`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L204) | `XML_DEPRECATED XMLPUBFUN const xmlChar * xmlCatalogGetPublic ( const xmlChar * pubID )` |
| [`document\xml\xmlCatalogGetSystem`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L201) | `XML_DEPRECATED XMLPUBFUN const xmlChar * xmlCatalogGetSystem ( const xmlChar * sysID )` |
| [`document\xml\xmlCatalogIsEmpty`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L125) | `XML_DEPRECATED XMLPUBFUN int xmlCatalogIsEmpty ( xmlCatalog * catal )` |
| [`document\xml\xmlCatalogLocalResolve`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L178) | `XMLPUBFUN xmlChar * xmlCatalogLocalResolve ( void * catalogs , const xmlChar * pubID , const xmlChar * sysID )` |
| [`document\xml\xmlCatalogLocalResolveURI`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L182) | `XMLPUBFUN xmlChar * xmlCatalogLocalResolveURI ( void * catalogs , const xmlChar * URI )` |
| [`document\xml\xmlCatalogRemove`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L158) | `XMLPUBFUN int xmlCatalogRemove ( const xmlChar * value )` |
| [`document\xml\xmlCatalogResolve`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L145) | `XMLPUBFUN xmlChar * xmlCatalogResolve ( const xmlChar * pubID , const xmlChar * sysID )` |
| [`document\xml\xmlCatalogResolvePublic`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L150) | `XMLPUBFUN xmlChar * xmlCatalogResolvePublic ( const xmlChar * pubID )` |
| [`document\xml\xmlCatalogResolveSystem`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L148) | `XMLPUBFUN xmlChar * xmlCatalogResolveSystem ( const xmlChar * sysID )` |
| [`document\xml\xmlCatalogResolveURI`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L152) | `XMLPUBFUN xmlChar * xmlCatalogResolveURI ( const xmlChar * URI )` |
| [`document\xml\xmlCatalogSetDebug`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L188) | `XMLPUBFUN int xmlCatalogSetDebug ( int level )` |
| [`document\xml\xmlCatalogSetDefaultPrefer`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L191) | `XML_DEPRECATED XMLPUBFUN xmlCatalogPrefer xmlCatalogSetDefaultPrefer ( xmlCatalogPrefer prefer )` |
| [`document\xml\xmlCatalogSetDefaults`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L193) | `XMLPUBFUN void xmlCatalogSetDefaults ( xmlCatalogAllow allow )` |
| [`document\xml\xmlConvertSGMLCatalog`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L85) | `XML_DEPRECATED XMLPUBFUN int xmlConvertSGMLCatalog ( xmlCatalog * catal )` |
| [`document\xml\xmlFreeCatalog`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L122) | `XML_DEPRECATED XMLPUBFUN void xmlFreeCatalog ( xmlCatalog * catal )` |
| [`document\xml\xmlInitializeCatalog`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L131) | `XMLPUBFUN void xmlInitializeCatalog ( void )` |
| [`document\xml\xmlLoadACatalog`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L78) | `XML_DEPRECATED XMLPUBFUN xmlCatalog * xmlLoadACatalog ( const char * filename )` |
| [`document\xml\xmlLoadCatalog`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L133) | `XMLPUBFUN int xmlLoadCatalog ( const char * filename )` |
| [`document\xml\xmlLoadCatalogs`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L135) | `XMLPUBFUN void xmlLoadCatalogs ( const char * paths )` |
| [`document\xml\xmlLoadSGMLSuperCatalog`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L82) | `XML_DEPRECATED XMLPUBFUN xmlCatalog * xmlLoadSGMLSuperCatalog ( const char * filename )` |
| [`document\xml\xmlNewCatalog`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L75) | `XML_DEPRECATED XMLPUBFUN xmlCatalog * xmlNewCatalog ( int sgml )` |
| [`document\xml\xmlParseCatalogFile`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/catalog.h#L161) | `XML_DEPRECATED XMLPUBFUN xmlDoc * xmlParseCatalogFile ( const char * filename )` |

#### `libxml/chvalid.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\xml\xmlCharInRange`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/chvalid.h#L61) | `XMLPUBFUN int xmlCharInRange ( unsigned int val , const xmlChRangeGroup * group )` |
| [`document\xml\xmlIsBaseChar`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/chvalid.h#L192) | `XML_DEPRECATED XMLPUBFUN int xmlIsBaseChar ( unsigned int ch )` |
| [`document\xml\xmlIsBlank`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/chvalid.h#L195) | `XML_DEPRECATED XMLPUBFUN int xmlIsBlank ( unsigned int ch )` |
| [`document\xml\xmlIsChar`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/chvalid.h#L198) | `XML_DEPRECATED XMLPUBFUN int xmlIsChar ( unsigned int ch )` |
| [`document\xml\xmlIsCombining`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/chvalid.h#L201) | `XML_DEPRECATED XMLPUBFUN int xmlIsCombining ( unsigned int ch )` |
| [`document\xml\xmlIsDigit`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/chvalid.h#L204) | `XML_DEPRECATED XMLPUBFUN int xmlIsDigit ( unsigned int ch )` |
| [`document\xml\xmlIsExtender`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/chvalid.h#L207) | `XML_DEPRECATED XMLPUBFUN int xmlIsExtender ( unsigned int ch )` |
| [`document\xml\xmlIsIdeographic`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/chvalid.h#L210) | `XML_DEPRECATED XMLPUBFUN int xmlIsIdeographic ( unsigned int ch )` |
| [`document\xml\xmlIsPubidChar`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/chvalid.h#L213) | `XML_DEPRECATED XMLPUBFUN int xmlIsPubidChar ( unsigned int ch )` |

#### `libxml/debugXML.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\xml\xmlDebugCheckDocument`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/debugXML.h#L74) | `XMLPUBFUN int xmlDebugCheckDocument ( FILE * output , xmlDoc * doc )` |
| [`document\xml\xmlDebugDumpAttr`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/debugXML.h#L35) | `XMLPUBFUN void xmlDebugDumpAttr ( FILE * output , xmlAttr * attr , int depth )` |
| [`document\xml\xmlDebugDumpAttrList`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/debugXML.h#L39) | `XMLPUBFUN void xmlDebugDumpAttrList ( FILE * output , xmlAttr * attr , int depth )` |
| [`document\xml\xmlDebugDumpDTD`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/debugXML.h#L61) | `XMLPUBFUN void xmlDebugDumpDTD ( FILE * output , xmlDtd * dtd )` |
| [`document\xml\xmlDebugDumpDocument`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/debugXML.h#L58) | `XMLPUBFUN void xmlDebugDumpDocument ( FILE * output , xmlDoc * doc )` |
| [`document\xml\xmlDebugDumpDocumentHead`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/debugXML.h#L55) | `XMLPUBFUN void xmlDebugDumpDocumentHead ( FILE * output , xmlDoc * doc )` |
| [`document\xml\xmlDebugDumpEntities`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/debugXML.h#L64) | `XMLPUBFUN void xmlDebugDumpEntities ( FILE * output , xmlDoc * doc )` |
| [`document\xml\xmlDebugDumpNode`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/debugXML.h#L47) | `XMLPUBFUN void xmlDebugDumpNode ( FILE * output , xmlNode * node , int depth )` |
| [`document\xml\xmlDebugDumpNodeList`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/debugXML.h#L51) | `XMLPUBFUN void xmlDebugDumpNodeList ( FILE * output , xmlNode * node , int depth )` |
| [`document\xml\xmlDebugDumpOneNode`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/debugXML.h#L43) | `XMLPUBFUN void xmlDebugDumpOneNode ( FILE * output , xmlNode * node , int depth )` |
| [`document\xml\xmlDebugDumpString`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/debugXML.h#L32) | `XMLPUBFUN void xmlDebugDumpString ( FILE * output , const xmlChar * str )` |

#### `libxml/dict.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\xml\xmlDictCleanup`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/dict.h#L80) | `XML_DEPRECATED XMLPUBFUN void xmlDictCleanup ( void )` |
| [`document\xml\xmlDictCreate`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/dict.h#L41) | `XMLPUBFUN xmlDict * xmlDictCreate ( void )` |
| [`document\xml\xmlDictCreateSub`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/dict.h#L48) | `XMLPUBFUN xmlDict * xmlDictCreateSub ( xmlDict * sub )` |
| [`document\xml\xmlDictExists`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/dict.h#L62) | `XMLPUBFUN const xmlChar * xmlDictExists ( xmlDict * dict , const xmlChar * name , int len )` |
| [`document\xml\xmlDictFree`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/dict.h#L52) | `XMLPUBFUN void xmlDictFree ( xmlDict * dict )` |
| [`document\xml\xmlDictGetUsage`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/dict.h#L46) | `XMLPUBFUN size_t xmlDictGetUsage ( xmlDict * dict )` |
| [`document\xml\xmlDictLookup`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/dict.h#L58) | `XMLPUBFUN const xmlChar * xmlDictLookup ( xmlDict * dict , const xmlChar * name , int len )` |
| [`document\xml\xmlDictOwns`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/dict.h#L70) | `XMLPUBFUN int xmlDictOwns ( xmlDict * dict , const xmlChar * str )` |
| [`document\xml\xmlDictQLookup`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/dict.h#L66) | `XMLPUBFUN const xmlChar * xmlDictQLookup ( xmlDict * dict , const xmlChar * prefix , const xmlChar * name )` |
| [`document\xml\xmlDictReference`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/dict.h#L50) | `XMLPUBFUN int xmlDictReference ( xmlDict * dict )` |
| [`document\xml\xmlDictSetLimit`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/dict.h#L43) | `XMLPUBFUN size_t xmlDictSetLimit ( xmlDict * dict , size_t limit )` |
| [`document\xml\xmlDictSize`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/dict.h#L73) | `XMLPUBFUN int xmlDictSize ( xmlDict * dict )` |
| [`document\xml\xmlInitializeDict`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/dict.h#L35) | `XML_DEPRECATED XMLPUBFUN int xmlInitializeDict ( void )` |

#### `libxml/encoding.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\xml\xmlAddEncodingAlias`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L280) | `XML_DEPRECATED XMLPUBFUN int xmlAddEncodingAlias ( const char * name , const char * alias )` |
| [`document\xml\xmlCharEncCloseFunc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L319) | `XMLPUBFUN int xmlCharEncCloseFunc ( xmlCharEncodingHandler * handler )` |
| [`document\xml\xmlCharEncFirstLine`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L315) | `XML_DEPRECATED XMLPUBFUN int xmlCharEncFirstLine ( xmlCharEncodingHandler * handler , struct _xmlBuffer * out , struct _xmlBuffer * in )` |
| [`document\xml\xmlCharEncInFunc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L310) | `XMLPUBFUN int xmlCharEncInFunc ( xmlCharEncodingHandler * handler , struct _xmlBuffer * out , struct _xmlBuffer * in )` |
| [`document\xml\xmlCharEncNewCustomHandler`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L267) | `XMLPUBFUN xmlParserErrors xmlCharEncNewCustomHandler ( const char * name , xmlCharEncConvFunc input , xmlCharEncConvFunc output , xmlCharEncConvCtxtDtor ctxtDtor , void * inputCtxt , void * outputCtxt , xmlCharEncodingHandler * * out )` |
| [`document\xml\xmlCharEncOutFunc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L305) | `XMLPUBFUN int xmlCharEncOutFunc ( xmlCharEncodingHandler * handler , struct _xmlBuffer * out , struct _xmlBuffer * in )` |
| [`document\xml\xmlCleanupCharEncodingHandlers`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L240) | `XML_DEPRECATED XMLPUBFUN void xmlCleanupCharEncodingHandlers ( void )` |
| [`document\xml\xmlCleanupEncodingAliases`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L290) | `XML_DEPRECATED XMLPUBFUN void xmlCleanupEncodingAliases ( void )` |
| [`document\xml\xmlCreateCharEncodingHandler`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L252) | `XMLPUBFUN xmlParserErrors xmlCreateCharEncodingHandler ( const char * name , xmlCharEncFlags flags , xmlCharEncConvImpl impl , void * implCtxt , xmlCharEncodingHandler * * out )` |
| [`document\xml\xmlDelEncodingAlias`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L284) | `XML_DEPRECATED XMLPUBFUN int xmlDelEncodingAlias ( const char * alias )` |
| [`document\xml\xmlDetectCharEncoding`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L300) | `XMLPUBFUN xmlCharEncoding xmlDetectCharEncoding ( const unsigned char * in , int len )` |
| [`document\xml\xmlFindCharEncodingHandler`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L260) | `XMLPUBFUN xmlCharEncodingHandler * xmlFindCharEncodingHandler ( const char * name )` |
| [`document\xml\xmlGetCharEncodingHandler`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L258) | `XMLPUBFUN xmlCharEncodingHandler * xmlGetCharEncodingHandler ( xmlCharEncoding enc )` |
| [`document\xml\xmlGetCharEncodingName`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L294) | `XMLPUBFUN const char * xmlGetCharEncodingName ( xmlCharEncoding enc )` |
| [`document\xml\xmlGetEncodingAlias`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L287) | `XML_DEPRECATED XMLPUBFUN const char * xmlGetEncodingAlias ( const char * alias )` |
| [`document\xml\xmlInitCharEncodingHandlers`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L237) | `XML_DEPRECATED XMLPUBFUN void xmlInitCharEncodingHandlers ( void )` |
| [`document\xml\xmlIsolat1ToUTF8`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L332) | `XMLPUBFUN int xmlIsolat1ToUTF8 ( unsigned char * out , int * outlen , const unsigned char * in , int * inlen )` |
| [`document\xml\xmlLookupCharEncodingHandler`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L245) | `XMLPUBFUN xmlParserErrors xmlLookupCharEncodingHandler ( xmlCharEncoding enc , xmlCharEncodingHandler * * out )` |
| [`document\xml\xmlNewCharEncodingHandler`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L263) | `XML_DEPRECATED XMLPUBFUN xmlCharEncodingHandler * xmlNewCharEncodingHandler ( const char * name , xmlCharEncodingInputFunc input , xmlCharEncodingOutputFunc output )` |
| [`document\xml\xmlOpenCharEncodingHandler`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L248) | `XMLPUBFUN xmlParserErrors xmlOpenCharEncodingHandler ( const char * name , int output , xmlCharEncodingHandler * * out )` |
| [`document\xml\xmlParseCharEncoding`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L292) | `XMLPUBFUN xmlCharEncoding xmlParseCharEncoding ( const char * name )` |
| [`document\xml\xmlRegisterCharEncodingHandler`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L243) | `XML_DEPRECATED XMLPUBFUN void xmlRegisterCharEncodingHandler ( xmlCharEncodingHandler * handler )` |
| [`document\xml\xmlUTF8ToIsolat1`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/encoding.h#L326) | `XMLPUBFUN int xmlUTF8ToIsolat1 ( unsigned char * out , int * outlen , const unsigned char * in , int * inlen )` |

#### `libxml/entities.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\xml\xmlAddDocEntity`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L113) | `XMLPUBFUN xmlEntity * xmlAddDocEntity ( xmlDoc * doc , const xmlChar * name , int type , const xmlChar * publicId , const xmlChar * systemId , const xmlChar * content )` |
| [`document\xml\xmlAddDtdEntity`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L120) | `XMLPUBFUN xmlEntity * xmlAddDtdEntity ( xmlDoc * doc , const xmlChar * name , int type , const xmlChar * publicId , const xmlChar * systemId , const xmlChar * content )` |
| [`document\xml\xmlAddEntity`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L104) | `XMLPUBFUN int xmlAddEntity ( xmlDoc * doc , int extSubset , const xmlChar * name , int type , const xmlChar * publicId , const xmlChar * systemId , const xmlChar * content , xmlEntity * * out )` |
| [`document\xml\xmlCopyEntitiesTable`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L148) | `XML_DEPRECATED XMLPUBFUN xmlEntitiesTable * xmlCopyEntitiesTable ( xmlEntitiesTable * table )` |
| [`document\xml\xmlCreateEntitiesTable`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L145) | `XML_DEPRECATED XMLPUBFUN xmlEntitiesTable * xmlCreateEntitiesTable ( void )` |
| [`document\xml\xmlDumpEntitiesTable`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L155) | `XML_DEPRECATED XMLPUBFUN void xmlDumpEntitiesTable ( xmlBuffer * buf , xmlEntitiesTable * table )` |
| [`document\xml\xmlDumpEntityDecl`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L159) | `XML_DEPRECATED XMLPUBFUN void xmlDumpEntityDecl ( xmlBuffer * buf , xmlEntity * ent )` |
| [`document\xml\xmlEncodeEntitiesReentrant`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L138) | `XMLPUBFUN xmlChar * xmlEncodeEntitiesReentrant ( xmlDoc * doc , const xmlChar * input )` |
| [`document\xml\xmlEncodeSpecialChars`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L141) | `XMLPUBFUN xmlChar * xmlEncodeSpecialChars ( const xmlDoc * doc , const xmlChar * input )` |
| [`document\xml\xmlFreeEntitiesTable`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L151) | `XML_DEPRECATED XMLPUBFUN void xmlFreeEntitiesTable ( xmlEntitiesTable * table )` |
| [`document\xml\xmlFreeEntity`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L102) | `XMLPUBFUN void xmlFreeEntity ( xmlEntity * entity )` |
| [`document\xml\xmlGetDocEntity`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L129) | `XMLPUBFUN xmlEntity * xmlGetDocEntity ( const xmlDoc * doc , const xmlChar * name )` |
| [`document\xml\xmlGetDtdEntity`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L132) | `XMLPUBFUN xmlEntity * xmlGetDtdEntity ( xmlDoc * doc , const xmlChar * name )` |
| [`document\xml\xmlGetParameterEntity`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L135) | `XMLPUBFUN xmlEntity * xmlGetParameterEntity ( xmlDoc * doc , const xmlChar * name )` |
| [`document\xml\xmlGetPredefinedEntity`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L127) | `XMLPUBFUN xmlEntity * xmlGetPredefinedEntity ( const xmlChar * name )` |
| [`document\xml\xmlNewEntity`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/entities.h#L95) | `XMLPUBFUN xmlEntity * xmlNewEntity ( xmlDoc * doc , const xmlChar * name , int type , const xmlChar * publicId , const xmlChar * systemId , const xmlChar * content )` |

#### `libxml/hash.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\xml\xmlHashAdd`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L110) | `XMLPUBFUN int xmlHashAdd ( xmlHashTable * hash , const xmlChar * name , void * userdata )` |
| [`document\xml\xmlHashAdd2`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L123) | `XMLPUBFUN int xmlHashAdd2 ( xmlHashTable * hash , const xmlChar * name , const xmlChar * name2 , void * userdata )` |
| [`document\xml\xmlHashAdd3`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L139) | `XMLPUBFUN int xmlHashAdd3 ( xmlHashTable * hash , const xmlChar * name , const xmlChar * name2 , const xmlChar * name3 , void * userdata )` |
| [`document\xml\xmlHashAddEntry`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L114) | `XMLPUBFUN int xmlHashAddEntry ( xmlHashTable * hash , const xmlChar * name , void * userdata )` |
| [`document\xml\xmlHashAddEntry2`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L128) | `XMLPUBFUN int xmlHashAddEntry2 ( xmlHashTable * hash , const xmlChar * name , const xmlChar * name2 , void * userdata )` |
| [`document\xml\xmlHashAddEntry3`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L145) | `XMLPUBFUN int xmlHashAddEntry3 ( xmlHashTable * hash , const xmlChar * name , const xmlChar * name2 , const xmlChar * name3 , void * userdata )` |
| [`document\xml\xmlHashCopy`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L219) | `XMLPUBFUN xmlHashTable * xmlHashCopy ( xmlHashTable * hash , xmlHashCopier copy )` |
| [`document\xml\xmlHashCopySafe`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L215) | `XMLPUBFUN xmlHashTable * xmlHashCopySafe ( xmlHashTable * hash , xmlHashCopier copy , xmlHashDeallocator dealloc )` |
| [`document\xml\xmlHashCreate`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L95) | `XMLPUBFUN xmlHashTable * xmlHashCreate ( int size )` |
| [`document\xml\xmlHashCreateDict`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L97) | `XMLPUBFUN xmlHashTable * xmlHashCreateDict ( int size , xmlDict * dict )` |
| [`document\xml\xmlHashDefaultDeallocator`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L103) | `XMLPUBFUN void xmlHashDefaultDeallocator ( void * entry , const xmlChar * name )` |
| [`document\xml\xmlHashFree`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L100) | `XMLPUBFUN void xmlHashFree ( xmlHashTable * hash , xmlHashDeallocator dealloc )` |
| [`document\xml\xmlHashLookup`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L181) | `XMLPUBFUN void * xmlHashLookup ( xmlHashTable * hash , const xmlChar * name )` |
| [`document\xml\xmlHashLookup2`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L184) | `XMLPUBFUN void * xmlHashLookup2 ( xmlHashTable * hash , const xmlChar * name , const xmlChar * name2 )` |
| [`document\xml\xmlHashLookup3`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L188) | `XMLPUBFUN void * xmlHashLookup3 ( xmlHashTable * hash , const xmlChar * name , const xmlChar * name2 , const xmlChar * name3 )` |
| [`document\xml\xmlHashQLookup`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L193) | `XMLPUBFUN void * xmlHashQLookup ( xmlHashTable * hash , const xmlChar * prefix , const xmlChar * name )` |
| [`document\xml\xmlHashQLookup2`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L197) | `XMLPUBFUN void * xmlHashQLookup2 ( xmlHashTable * hash , const xmlChar * prefix , const xmlChar * name , const xmlChar * prefix2 , const xmlChar * name2 )` |
| [`document\xml\xmlHashQLookup3`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L203) | `XMLPUBFUN void * xmlHashQLookup3 ( xmlHashTable * hash , const xmlChar * prefix , const xmlChar * name , const xmlChar * prefix2 , const xmlChar * name2 , const xmlChar * prefix3 , const xmlChar * name3 )` |
| [`document\xml\xmlHashRemoveEntry`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L162) | `XMLPUBFUN int xmlHashRemoveEntry ( xmlHashTable * hash , const xmlChar * name , xmlHashDeallocator dealloc )` |
| [`document\xml\xmlHashRemoveEntry2`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L166) | `XMLPUBFUN int xmlHashRemoveEntry2 ( xmlHashTable * hash , const xmlChar * name , const xmlChar * name2 , xmlHashDeallocator dealloc )` |
| [`document\xml\xmlHashRemoveEntry3`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L171) | `XMLPUBFUN int xmlHashRemoveEntry3 ( xmlHashTable * hash , const xmlChar * name , const xmlChar * name2 , const xmlChar * name3 , xmlHashDeallocator dealloc )` |
| [`document\xml\xmlHashScan`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L224) | `XMLPUBFUN void xmlHashScan ( xmlHashTable * hash , xmlHashScanner scan , void * data )` |
| [`document\xml\xmlHashScan3`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L228) | `XMLPUBFUN void xmlHashScan3 ( xmlHashTable * hash , const xmlChar * name , const xmlChar * name2 , const xmlChar * name3 , xmlHashScanner scan , void * data )` |
| [`document\xml\xmlHashScanFull`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L235) | `XMLPUBFUN void xmlHashScanFull ( xmlHashTable * hash , xmlHashScannerFull scan , void * data )` |
| [`document\xml\xmlHashScanFull3`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L239) | `XMLPUBFUN void xmlHashScanFull3 ( xmlHashTable * hash , const xmlChar * name , const xmlChar * name2 , const xmlChar * name3 , xmlHashScannerFull scan , void * data )` |
| [`document\xml\xmlHashSize`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L222) | `XMLPUBFUN int xmlHashSize ( xmlHashTable * hash )` |
| [`document\xml\xmlHashUpdateEntry`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L118) | `XMLPUBFUN int xmlHashUpdateEntry ( xmlHashTable * hash , const xmlChar * name , void * userdata , xmlHashDeallocator dealloc )` |
| [`document\xml\xmlHashUpdateEntry2`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L133) | `XMLPUBFUN int xmlHashUpdateEntry2 ( xmlHashTable * hash , const xmlChar * name , const xmlChar * name2 , void * userdata , xmlHashDeallocator dealloc )` |
| [`document\xml\xmlHashUpdateEntry3`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/hash.h#L151) | `XMLPUBFUN int xmlHashUpdateEntry3 ( xmlHashTable * hash , const xmlChar * name , const xmlChar * name2 , const xmlChar * name3 , void * userdata , xmlHashDeallocator dealloc )` |

#### `libxml/list.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\xml\xmlLinkGetData`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L136) | `XMLPUBFUN void * xmlLinkGetData ( xmlLink * lk )` |
| [`document\xml\xmlListAppend`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L80) | `XMLPUBFUN int xmlListAppend ( xmlList * l , void * data )` |
| [`document\xml\xmlListClear`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L92) | `XMLPUBFUN void xmlListClear ( xmlList * l )` |
| [`document\xml\xmlListCopy`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L132) | `XMLPUBFUN int xmlListCopy ( xmlList * cur , xmlList * old )` |
| [`document\xml\xmlListCreate`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L64) | `XMLPUBFUN xmlList * xmlListCreate ( xmlListDeallocator deallocator , xmlListDataCompare compare )` |
| [`document\xml\xmlListDelete`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L67) | `XMLPUBFUN void xmlListDelete ( xmlList * l )` |
| [`document\xml\xmlListDup`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L130) | `XMLPUBFUN xmlList * xmlListDup ( xmlList * old )` |
| [`document\xml\xmlListEmpty`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L94) | `XMLPUBFUN int xmlListEmpty ( xmlList * l )` |
| [`document\xml\xmlListEnd`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L98) | `XMLPUBFUN xmlLink * xmlListEnd ( xmlList * l )` |
| [`document\xml\xmlListFront`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L96) | `XMLPUBFUN xmlLink * xmlListFront ( xmlList * l )` |
| [`document\xml\xmlListInsert`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L77) | `XMLPUBFUN int xmlListInsert ( xmlList * l , void * data )` |
| [`document\xml\xmlListMerge`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L127) | `XMLPUBFUN void xmlListMerge ( xmlList * l1 , xmlList * l2 )` |
| [`document\xml\xmlListPopBack`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L105) | `XMLPUBFUN void xmlListPopBack ( xmlList * l )` |
| [`document\xml\xmlListPopFront`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L103) | `XMLPUBFUN void xmlListPopFront ( xmlList * l )` |
| [`document\xml\xmlListPushBack`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L110) | `XMLPUBFUN int xmlListPushBack ( xmlList * l , void * data )` |
| [`document\xml\xmlListPushFront`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L107) | `XMLPUBFUN int xmlListPushFront ( xmlList * l , void * data )` |
| [`document\xml\xmlListRemoveAll`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L89) | `XMLPUBFUN int xmlListRemoveAll ( xmlList * l , void * data )` |
| [`document\xml\xmlListRemoveFirst`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L83) | `XMLPUBFUN int xmlListRemoveFirst ( xmlList * l , void * data )` |
| [`document\xml\xmlListRemoveLast`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L86) | `XMLPUBFUN int xmlListRemoveLast ( xmlList * l , void * data )` |
| [`document\xml\xmlListReverse`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L115) | `XMLPUBFUN void xmlListReverse ( xmlList * l )` |
| [`document\xml\xmlListReverseSearch`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L74) | `XMLPUBFUN void * xmlListReverseSearch ( xmlList * l , void * data )` |
| [`document\xml\xmlListReverseWalk`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L123) | `XMLPUBFUN void xmlListReverseWalk ( xmlList * l , xmlListWalker walker , void * user )` |
| [`document\xml\xmlListSearch`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L71) | `XMLPUBFUN void * xmlListSearch ( xmlList * l , void * data )` |
| [`document\xml\xmlListSize`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L100) | `XMLPUBFUN int xmlListSize ( xmlList * l )` |
| [`document\xml\xmlListSort`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L117) | `XMLPUBFUN void xmlListSort ( xmlList * l )` |
| [`document\xml\xmlListWalk`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/list.h#L119) | `XMLPUBFUN void xmlListWalk ( xmlList * l , xmlListWalker walker , void * user )` |

#### `libxml/nanohttp.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\xml\xmlNanoHTTPAuthHeader`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L69) | `XML_DEPRECATED XMLPUBFUN const char * xmlNanoHTTPAuthHeader ( void * ctx )` |
| [`document\xml\xmlNanoHTTPCleanup`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L29) | `XML_DEPRECATED XMLPUBFUN void xmlNanoHTTPCleanup ( void )` |
| [`document\xml\xmlNanoHTTPClose`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L95) | `XML_DEPRECATED XMLPUBFUN void xmlNanoHTTPClose ( void * ctx )` |
| [`document\xml\xmlNanoHTTPContentLength`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L75) | `XML_DEPRECATED XMLPUBFUN int xmlNanoHTTPContentLength ( void * ctx )` |
| [`document\xml\xmlNanoHTTPEncoding`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L78) | `XML_DEPRECATED XMLPUBFUN const char * xmlNanoHTTPEncoding ( void * ctx )` |
| [`document\xml\xmlNanoHTTPFetch`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L35) | `XML_DEPRECATED XMLPUBFUN int xmlNanoHTTPFetch ( const char * URL , const char * filename , char * * contentType )` |
| [`document\xml\xmlNanoHTTPInit`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L26) | `XML_DEPRECATED XMLPUBFUN void xmlNanoHTTPInit ( void )` |
| [`document\xml\xmlNanoHTTPMethod`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L40) | `XML_DEPRECATED XMLPUBFUN void * xmlNanoHTTPMethod ( const char * URL , const char * method , const char * input , char * * contentType , const char * headers , int ilen )` |
| [`document\xml\xmlNanoHTTPMethodRedir`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L48) | `XML_DEPRECATED XMLPUBFUN void * xmlNanoHTTPMethodRedir ( const char * URL , const char * method , const char * input , char * * contentType , char * * redir , const char * headers , int ilen )` |
| [`document\xml\xmlNanoHTTPMimeType`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L81) | `XML_DEPRECATED XMLPUBFUN const char * xmlNanoHTTPMimeType ( void * ctx )` |
| [`document\xml\xmlNanoHTTPOpen`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L57) | `XML_DEPRECATED XMLPUBFUN void * xmlNanoHTTPOpen ( const char * URL , char * * contentType )` |
| [`document\xml\xmlNanoHTTPOpenRedir`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L61) | `XML_DEPRECATED XMLPUBFUN void * xmlNanoHTTPOpenRedir ( const char * URL , char * * contentType , char * * redir )` |
| [`document\xml\xmlNanoHTTPRead`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L84) | `XML_DEPRECATED XMLPUBFUN int xmlNanoHTTPRead ( void * ctx , void * dest , int len )` |
| [`document\xml\xmlNanoHTTPRedir`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L72) | `XML_DEPRECATED XMLPUBFUN const char * xmlNanoHTTPRedir ( void * ctx )` |
| [`document\xml\xmlNanoHTTPReturnCode`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L66) | `XML_DEPRECATED XMLPUBFUN int xmlNanoHTTPReturnCode ( void * ctx )` |
| [`document\xml\xmlNanoHTTPSave`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L90) | `XML_DEPRECATED XMLPUBFUN int xmlNanoHTTPSave ( void * ctxt , const char * filename )` |
| [`document\xml\xmlNanoHTTPScanProxy`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/nanohttp.h#L32) | `XML_DEPRECATED XMLPUBFUN void xmlNanoHTTPScanProxy ( const char * URL )` |

[Все группы операторов](../operators.ru.md) · [XML](document-xml.ru.md)
