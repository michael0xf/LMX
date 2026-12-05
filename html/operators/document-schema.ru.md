# Схемы данных

[Все группы операторов](../operators.ru.md)

Группа: `document\schema`.

<a id="library-scientific-formats-libxml2"></a>
## libxml2

Разбор XML и изменение деревьев используют строки xmlChar, обычно с байтами UTF-8.

[Справка библиотеки](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3) · [Каталог операций](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `libxml/relaxng.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\schema\xmlRelaxNGCleanupTypes`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L122) | `XML_DEPRECATED XMLPUBFUN void xmlRelaxNGCleanupTypes ( void )` |
| [`document\schema\xmlRelaxNGDump`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L170) | `XMLPUBFUN void xmlRelaxNGDump ( FILE * output , xmlRelaxNG * schema )` |
| [`document\schema\xmlRelaxNGDumpTree`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L175) | `XMLPUBFUN void xmlRelaxNGDumpTree ( FILE * output , xmlRelaxNG * schema )` |
| [`document\schema\xmlRelaxNGFree`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L167) | `XMLPUBFUN void xmlRelaxNGFree ( xmlRelaxNG * schema )` |
| [`document\schema\xmlRelaxNGFreeParserCtxt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L144) | `XMLPUBFUN void xmlRelaxNGFreeParserCtxt ( xmlRelaxNGParserCtxt * ctxt )` |
| [`document\schema\xmlRelaxNGFreeValidCtxt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L197) | `XMLPUBFUN void xmlRelaxNGFreeValidCtxt ( xmlRelaxNGValidCtxt * ctxt )` |
| [`document\schema\xmlRelaxNGGetParserErrors`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L151) | `XMLPUBFUN int xmlRelaxNGGetParserErrors ( xmlRelaxNGParserCtxt * ctxt , xmlRelaxNGValidityErrorFunc * err , xmlRelaxNGValidityWarningFunc * warn , void * * ctx )` |
| [`document\schema\xmlRelaxNGGetValidErrors`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L187) | `XMLPUBFUN int xmlRelaxNGGetValidErrors ( xmlRelaxNGValidCtxt * ctxt , xmlRelaxNGValidityErrorFunc * err , xmlRelaxNGValidityWarningFunc * warn , void * * ctx )` |
| [`document\schema\xmlRelaxNGInitTypes`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L119) | `XMLPUBFUN int xmlRelaxNGInitTypes ( void )` |
| [`document\schema\xmlRelaxNGNewDocParserCtxt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L133) | `XMLPUBFUN xmlRelaxNGParserCtxt * xmlRelaxNGNewDocParserCtxt ( xmlDoc * doc )` |
| [`document\schema\xmlRelaxNGNewMemParserCtxt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L130) | `XMLPUBFUN xmlRelaxNGParserCtxt * xmlRelaxNGNewMemParserCtxt ( const char * buffer , int size )` |
| [`document\schema\xmlRelaxNGNewParserCtxt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L128) | `XMLPUBFUN xmlRelaxNGParserCtxt * xmlRelaxNGNewParserCtxt ( const char * URL )` |
| [`document\schema\xmlRelaxNGNewValidCtxt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L195) | `XMLPUBFUN xmlRelaxNGValidCtxt * xmlRelaxNGNewValidCtxt ( xmlRelaxNG * schema )` |
| [`document\schema\xmlRelaxNGParse`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L165) | `XMLPUBFUN xmlRelaxNG * xmlRelaxNGParse ( xmlRelaxNGParserCtxt * ctxt )` |
| [`document\schema\xmlRelaxNGSetParserErrors`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L146) | `XMLPUBFUN void xmlRelaxNGSetParserErrors ( xmlRelaxNGParserCtxt * ctxt , xmlRelaxNGValidityErrorFunc err , xmlRelaxNGValidityWarningFunc warn , void * ctx )` |
| [`document\schema\xmlRelaxNGSetParserStructuredErrors`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L156) | `XMLPUBFUN void xmlRelaxNGSetParserStructuredErrors ( xmlRelaxNGParserCtxt * ctxt , xmlStructuredErrorFunc serror , void * ctx )` |
| [`document\schema\xmlRelaxNGSetResourceLoader`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L161) | `XMLPUBFUN void xmlRelaxNGSetResourceLoader ( xmlRelaxNGParserCtxt * ctxt , xmlResourceLoader loader , void * vctxt )` |
| [`document\schema\xmlRelaxNGSetValidErrors`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L182) | `XMLPUBFUN void xmlRelaxNGSetValidErrors ( xmlRelaxNGValidCtxt * ctxt , xmlRelaxNGValidityErrorFunc err , xmlRelaxNGValidityWarningFunc warn , void * ctx )` |
| [`document\schema\xmlRelaxNGSetValidStructuredErrors`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L192) | `XMLPUBFUN void xmlRelaxNGSetValidStructuredErrors ( xmlRelaxNGValidCtxt * ctxt , xmlStructuredErrorFunc serror , void * ctx )` |
| [`document\schema\xmlRelaxNGValidCtxtClearErrors`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L221) | `XMLPUBFUN void xmlRelaxNGValidCtxtClearErrors ( xmlRelaxNGValidCtxt * ctxt )` |
| [`document\schema\xmlRelaxNGValidateDoc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L199) | `XMLPUBFUN int xmlRelaxNGValidateDoc ( xmlRelaxNGValidCtxt * ctxt , xmlDoc * doc )` |
| [`document\schema\xmlRelaxNGValidateFullElement`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L217) | `XMLPUBFUN int xmlRelaxNGValidateFullElement ( xmlRelaxNGValidCtxt * ctxt , xmlDoc * doc , xmlNode * elem )` |
| [`document\schema\xmlRelaxNGValidatePopElement`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L213) | `XMLPUBFUN int xmlRelaxNGValidatePopElement ( xmlRelaxNGValidCtxt * ctxt , xmlDoc * doc , xmlNode * elem )` |
| [`document\schema\xmlRelaxNGValidatePushCData`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L209) | `XMLPUBFUN int xmlRelaxNGValidatePushCData ( xmlRelaxNGValidCtxt * ctxt , const xmlChar * data , int len )` |
| [`document\schema\xmlRelaxNGValidatePushElement`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/relaxng.h#L205) | `XMLPUBFUN int xmlRelaxNGValidatePushElement ( xmlRelaxNGValidCtxt * ctxt , xmlDoc * doc , xmlNode * elem )` |

#### `libxml/schemasInternals.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\schema\xmlSchemaFreeType`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/schemasInternals.h#L797) | `XMLPUBFUN void xmlSchemaFreeType ( xmlSchemaType * type )` |
| [`document\schema\xmlSchemaFreeWildcard`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/schemasInternals.h#L798) | `XMLPUBFUN void xmlSchemaFreeWildcard ( xmlSchemaWildcard * wildcard )` |

#### `libxml/schematron.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\schema\xmlSchematronFree`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/schematron.h#L107) | `XMLPUBFUN void xmlSchematronFree ( xmlSchematron * schema )` |
| [`document\schema\xmlSchematronFreeParserCtxt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/schematron.h#L89) | `XMLPUBFUN void xmlSchematronFreeParserCtxt ( xmlSchematronParserCtxt * ctxt )` |
| [`document\schema\xmlSchematronFreeValidCtxt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/schematron.h#L141) | `XMLPUBFUN void xmlSchematronFreeValidCtxt ( xmlSchematronValidCtxt * ctxt )` |
| [`document\schema\xmlSchematronNewDocParserCtxt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/schematron.h#L87) | `XMLPUBFUN xmlSchematronParserCtxt * xmlSchematronNewDocParserCtxt ( xmlDoc * doc )` |
| [`document\schema\xmlSchematronNewMemParserCtxt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/schematron.h#L84) | `XMLPUBFUN xmlSchematronParserCtxt * xmlSchematronNewMemParserCtxt ( const char * buffer , int size )` |
| [`document\schema\xmlSchematronNewParserCtxt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/schematron.h#L82) | `XMLPUBFUN xmlSchematronParserCtxt * xmlSchematronNewParserCtxt ( const char * URL )` |
| [`document\schema\xmlSchematronNewValidCtxt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/schematron.h#L138) | `XMLPUBFUN xmlSchematronValidCtxt * xmlSchematronNewValidCtxt ( xmlSchematron * schema , int options )` |
| [`document\schema\xmlSchematronParse`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/schematron.h#L105) | XMLPUBFUN void xmlSchematronSetParserErrors(xmlSchematronParserCtxt \*ctxt, xmlSchematronValidityErrorFunc err, xmlSchematronValidityWarningFunc warn, void \*ctx); XMLPUBFUN int xmlSchematronGetParserErrors(xmlSchematronParserCtxt \*ctxt, xmlSchematronValidityErrorFunc \* err, xmlSchematronValidityWarningFunc \* warn, void \*\*ctx); XMLPUBFUN int xmlSchematronIsValid (xmlSchematronValidCtxt \*ctxt); `XMLPUBFUN xmlSchematron * xmlSchematronParse ( xmlSchematronParserCtxt * ctxt )` |
| [`document\schema\xmlSchematronSetValidStructuredErrors`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/schematron.h#L112) | `XMLPUBFUN void xmlSchematronSetValidStructuredErrors ( xmlSchematronValidCtxt * ctxt , xmlStructuredErrorFunc serror , void * ctx )` |
| [`document\schema\xmlSchematronValidateDoc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/schematron.h#L143) | `XMLPUBFUN int xmlSchematronValidateDoc ( xmlSchematronValidCtxt * ctxt , xmlDoc * instance )` |

#### `libxml/xmlschemas.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\schema\xmlSchemaDump`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L171) | `XMLPUBFUN void xmlSchemaDump ( FILE * output , xmlSchema * schema )` |
| [`document\schema\xmlSchemaFree`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L168) | `XMLPUBFUN void xmlSchemaFree ( xmlSchema * schema )` |
| [`document\schema\xmlSchemaFreeParserCtxt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L143) | `XMLPUBFUN void xmlSchemaFreeParserCtxt ( xmlSchemaParserCtxt * ctxt )` |
| [`document\schema\xmlSchemaFreeValidCtxt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L203) | `XMLPUBFUN void xmlSchemaFreeValidCtxt ( xmlSchemaValidCtxt * ctxt )` |
| [`document\schema\xmlSchemaGetParserErrors`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L154) | `XMLPUBFUN int xmlSchemaGetParserErrors ( xmlSchemaParserCtxt * ctxt , xmlSchemaValidityErrorFunc * err , xmlSchemaValidityWarningFunc * warn , void * * ctx )` |
| [`document\schema\xmlSchemaGetValidErrors`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L187) | `XMLPUBFUN int xmlSchemaGetValidErrors ( xmlSchemaValidCtxt * ctxt , xmlSchemaValidityErrorFunc * err , xmlSchemaValidityWarningFunc * warn , void * * ctx )` |
| [`document\schema\xmlSchemaIsValid`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L163) | `XMLPUBFUN int xmlSchemaIsValid ( xmlSchemaValidCtxt * ctxt )` |
| [`document\schema\xmlSchemaNewDocParserCtxt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L141) | `XMLPUBFUN xmlSchemaParserCtxt * xmlSchemaNewDocParserCtxt ( xmlDoc * doc )` |
| [`document\schema\xmlSchemaNewMemParserCtxt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L138) | `XMLPUBFUN xmlSchemaParserCtxt * xmlSchemaNewMemParserCtxt ( const char * buffer , int size )` |
| [`document\schema\xmlSchemaNewParserCtxt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L136) | `XMLPUBFUN xmlSchemaParserCtxt * xmlSchemaNewParserCtxt ( const char * URL )` |
| [`document\schema\xmlSchemaNewValidCtxt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L201) | `XMLPUBFUN xmlSchemaValidCtxt * xmlSchemaNewValidCtxt ( xmlSchema * schema )` |
| [`document\schema\xmlSchemaParse`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L166) | `XMLPUBFUN xmlSchema * xmlSchemaParse ( xmlSchemaParserCtxt * ctxt )` |
| [`document\schema\xmlSchemaSAXPlug`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L231) | `XMLPUBFUN xmlSchemaSAXPlugStruct * xmlSchemaSAXPlug ( xmlSchemaValidCtxt * ctxt , xmlSAXHandler * * sax , void * * user_data )` |
| [`document\schema\xmlSchemaSAXUnplug`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L235) | `XMLPUBFUN int xmlSchemaSAXUnplug ( xmlSchemaSAXPlugStruct * plug )` |
| [`document\schema\xmlSchemaSetParserErrors`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L145) | `XMLPUBFUN void xmlSchemaSetParserErrors ( xmlSchemaParserCtxt * ctxt , xmlSchemaValidityErrorFunc err , xmlSchemaValidityWarningFunc warn , void * ctx )` |
| [`document\schema\xmlSchemaSetParserStructuredErrors`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L150) | `XMLPUBFUN void xmlSchemaSetParserStructuredErrors ( xmlSchemaParserCtxt * ctxt , xmlStructuredErrorFunc serror , void * ctx )` |
| [`document\schema\xmlSchemaSetResourceLoader`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L159) | `XMLPUBFUN void xmlSchemaSetResourceLoader ( xmlSchemaParserCtxt * ctxt , xmlResourceLoader loader , void * data )` |
| [`document\schema\xmlSchemaSetValidErrors`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L178) | `XMLPUBFUN void xmlSchemaSetValidErrors ( xmlSchemaValidCtxt * ctxt , xmlSchemaValidityErrorFunc err , xmlSchemaValidityWarningFunc warn , void * ctx )` |
| [`document\schema\xmlSchemaSetValidOptions`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L192) | `XMLPUBFUN int xmlSchemaSetValidOptions ( xmlSchemaValidCtxt * ctxt , int options )` |
| [`document\schema\xmlSchemaSetValidStructuredErrors`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L183) | `XMLPUBFUN void xmlSchemaSetValidStructuredErrors ( xmlSchemaValidCtxt * ctxt , xmlStructuredErrorFunc serror , void * ctx )` |
| [`document\schema\xmlSchemaValidCtxtGetOptions`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L198) | `XMLPUBFUN int xmlSchemaValidCtxtGetOptions ( xmlSchemaValidCtxt * ctxt )` |
| [`document\schema\xmlSchemaValidCtxtGetParserCtxt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L222) | `XMLPUBFUN xmlParserCtxt * xmlSchemaValidCtxtGetParserCtxt ( xmlSchemaValidCtxt * ctxt )` |
| [`document\schema\xmlSchemaValidateDoc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L205) | `XMLPUBFUN int xmlSchemaValidateDoc ( xmlSchemaValidCtxt * ctxt , xmlDoc * instance )` |
| [`document\schema\xmlSchemaValidateFile`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L217) | `XMLPUBFUN int xmlSchemaValidateFile ( xmlSchemaValidCtxt * ctxt , const char * filename , int options )` |
| [`document\schema\xmlSchemaValidateOneElement`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L208) | `XMLPUBFUN int xmlSchemaValidateOneElement ( xmlSchemaValidCtxt * ctxt , xmlNode * elem )` |
| [`document\schema\xmlSchemaValidateSetFilename`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L195) | `XMLPUBFUN void xmlSchemaValidateSetFilename ( xmlSchemaValidCtxt * vctxt , const char * filename )` |
| [`document\schema\xmlSchemaValidateSetLocator`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L239) | `XMLPUBFUN void xmlSchemaValidateSetLocator ( xmlSchemaValidCtxt * vctxt , xmlSchemaValidityLocatorFunc f , void * ctxt )` |
| [`document\schema\xmlSchemaValidateStream`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemas.h#L211) | `XMLPUBFUN int xmlSchemaValidateStream ( xmlSchemaValidCtxt * ctxt , xmlParserInputBuffer * input , xmlCharEncoding enc , const xmlSAXHandler * sax , void * user_data )` |

#### `libxml/xmlschemastypes.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\schema\xmlSchemaCheckFacet`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L73) | `XMLPUBFUN int xmlSchemaCheckFacet ( xmlSchemaFacet * facet , xmlSchemaType * typeDecl , xmlSchemaParserCtxt * ctxt , const xmlChar * name )` |
| [`document\schema\xmlSchemaCleanupTypes`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L43) | `XML_DEPRECATED XMLPUBFUN void xmlSchemaCleanupTypes ( void )` |
| [`document\schema\xmlSchemaCollapseString`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L95) | `XMLPUBFUN xmlChar * xmlSchemaCollapseString ( const xmlChar * value )` |
| [`document\schema\xmlSchemaCompareValues`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L80) | `XMLPUBFUN int xmlSchemaCompareValues ( xmlSchemaVal * x , xmlSchemaVal * y )` |
| [`document\schema\xmlSchemaCompareValuesWhtsp`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L144) | `XMLPUBFUN int xmlSchemaCompareValuesWhtsp ( xmlSchemaVal * x , xmlSchemaWhitespaceValueType xws , xmlSchemaVal * y , xmlSchemaWhitespaceValueType yws )` |
| [`document\schema\xmlSchemaCopyValue`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L149) | `XMLPUBFUN xmlSchemaVal * xmlSchemaCopyValue ( xmlSchemaVal * val )` |
| [`document\schema\xmlSchemaFreeFacet`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L78) | `XMLPUBFUN void xmlSchemaFreeFacet ( xmlSchemaFacet * facet )` |
| [`document\schema\xmlSchemaFreeValue`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L69) | `XMLPUBFUN void xmlSchemaFreeValue ( xmlSchemaVal * val )` |
| [`document\schema\xmlSchemaGetBuiltInListSimpleTypeItemType`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L83) | `XMLPUBFUN xmlSchemaType * xmlSchemaGetBuiltInListSimpleTypeItemType ( xmlSchemaType * type )` |
| [`document\schema\xmlSchemaGetBuiltInType`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L90) | `XMLPUBFUN xmlSchemaType * xmlSchemaGetBuiltInType ( xmlSchemaValType type )` |
| [`document\schema\xmlSchemaGetCanonValue`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L119) | `XMLPUBFUN int xmlSchemaGetCanonValue ( xmlSchemaVal * val , const xmlChar * * retValue )` |
| [`document\schema\xmlSchemaGetCanonValueWhtsp`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L122) | `XMLPUBFUN int xmlSchemaGetCanonValueWhtsp ( xmlSchemaVal * val , const xmlChar * * retValue , xmlSchemaWhitespaceValueType ws )` |
| [`document\schema\xmlSchemaGetFacetValueAsULong`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L99) | `XMLPUBFUN unsigned long xmlSchemaGetFacetValueAsULong ( xmlSchemaFacet * facet )` |
| [`document\schema\xmlSchemaGetPredefinedType`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L45) | `XMLPUBFUN xmlSchemaType * xmlSchemaGetPredefinedType ( const xmlChar * name , const xmlChar * ns )` |
| [`document\schema\xmlSchemaGetValType`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L151) | `XMLPUBFUN xmlSchemaValType xmlSchemaGetValType ( xmlSchemaVal * val )` |
| [`document\schema\xmlSchemaInitTypes`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L40) | `XMLPUBFUN int xmlSchemaInitTypes ( void )` |
| [`document\schema\xmlSchemaIsBuiltInTypeFacet`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L92) | `XMLPUBFUN int xmlSchemaIsBuiltInTypeFacet ( xmlSchemaType * type , int facetType )` |
| [`document\schema\xmlSchemaNewFacet`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L71) | `XMLPUBFUN xmlSchemaFacet * xmlSchemaNewFacet ( void )` |
| [`document\schema\xmlSchemaNewNOTATIONValue`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L138) | `XMLPUBFUN xmlSchemaVal * xmlSchemaNewNOTATIONValue ( const xmlChar * name , const xmlChar * ns )` |
| [`document\schema\xmlSchemaNewQNameValue`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L141) | `XMLPUBFUN xmlSchemaVal * xmlSchemaNewQNameValue ( const xmlChar * namespaceName , const xmlChar * localName )` |
| [`document\schema\xmlSchemaNewStringValue`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L135) | `XMLPUBFUN xmlSchemaVal * xmlSchemaNewStringValue ( xmlSchemaValType type , const xmlChar * value )` |
| [`document\schema\xmlSchemaValPredefTypeNode`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L52) | `XMLPUBFUN int xmlSchemaValPredefTypeNode ( xmlSchemaType * type , const xmlChar * value , xmlSchemaVal * * val , xmlNode * node )` |
| [`document\schema\xmlSchemaValPredefTypeNodeNoNorm`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L114) | `XMLPUBFUN int xmlSchemaValPredefTypeNodeNoNorm ( xmlSchemaType * type , const xmlChar * value , xmlSchemaVal * * val , xmlNode * node )` |
| [`document\schema\xmlSchemaValidateFacet`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L57) | `XMLPUBFUN int xmlSchemaValidateFacet ( xmlSchemaType * base , xmlSchemaFacet * facet , const xmlChar * value , xmlSchemaVal * val )` |
| [`document\schema\xmlSchemaValidateFacetWhtsp`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L62) | `XMLPUBFUN int xmlSchemaValidateFacetWhtsp ( xmlSchemaFacet * facet , xmlSchemaWhitespaceValueType fws , xmlSchemaValType valType , const xmlChar * value , xmlSchemaVal * val , xmlSchemaWhitespaceValueType ws )` |
| [`document\schema\xmlSchemaValidateLengthFacet`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L101) | `XMLPUBFUN int xmlSchemaValidateLengthFacet ( xmlSchemaType * type , xmlSchemaFacet * facet , const xmlChar * value , xmlSchemaVal * val , unsigned long * length )` |
| [`document\schema\xmlSchemaValidateLengthFacetWhtsp`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L107) | `XMLPUBFUN int xmlSchemaValidateLengthFacetWhtsp ( xmlSchemaFacet * facet , xmlSchemaValType valType , const xmlChar * value , xmlSchemaVal * val , unsigned long * length , xmlSchemaWhitespaceValueType ws )` |
| [`document\schema\xmlSchemaValidateListSimpleTypeFacet`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L85) | `XMLPUBFUN int xmlSchemaValidateListSimpleTypeFacet ( xmlSchemaFacet * facet , const xmlChar * value , unsigned long actualLen , unsigned long * expectedLen )` |
| [`document\schema\xmlSchemaValidatePredefinedType`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L48) | `XMLPUBFUN int xmlSchemaValidatePredefinedType ( xmlSchemaType * type , const xmlChar * value , xmlSchemaVal * * val )` |
| [`document\schema\xmlSchemaValueAppend`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L126) | `XMLPUBFUN int xmlSchemaValueAppend ( xmlSchemaVal * prev , xmlSchemaVal * cur )` |
| [`document\schema\xmlSchemaValueGetAsBoolean`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L133) | `XMLPUBFUN int xmlSchemaValueGetAsBoolean ( xmlSchemaVal * val )` |
| [`document\schema\xmlSchemaValueGetAsString`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L131) | `XMLPUBFUN const xmlChar * xmlSchemaValueGetAsString ( xmlSchemaVal * val )` |
| [`document\schema\xmlSchemaValueGetNext`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L129) | `XMLPUBFUN xmlSchemaVal * xmlSchemaValueGetNext ( xmlSchemaVal * cur )` |
| [`document\schema\xmlSchemaWhiteSpaceReplace`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/xmlschemastypes.h#L97) | `XMLPUBFUN xmlChar * xmlSchemaWhiteSpaceReplace ( const xmlChar * value )` |

[Все группы операторов](../operators.ru.md)
