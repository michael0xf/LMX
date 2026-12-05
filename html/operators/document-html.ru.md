# HTML

[Все группы операторов](../operators.ru.md)

Группа: `document\html`.

## Библиотеки

- [libhubbub](#library-netsurf-extra-libhubbub)
- [libxml2](#library-scientific-formats-libxml2)

<a id="library-netsurf-extra-libhubbub"></a>
## libhubbub

Пошаговая токенизация и построение HTML-дерева с настройками parser и синхронными callbacks.

[Справка библиотеки](../../docs/core_catalog/bindings/netsurf_extra_libhubbub.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/netsurf_extra_libhubbub.lm3) · [Каталог операций](../../docs/core_catalog/catalog/netsurf_extra_libhubbub.lmx)

### Пример

Завершение разбора <p>LMX</p> с получением ровно одного токена EOF.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_netsurf_extra_libhubbub\capi_4cd886a8d69706ad(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `parser` | Live UTF-8 hubbub parser with an admitted token handler installed through HUBBUB\_PARSER\_TOKEN\_HANDLER, after successfully feeding exactly the bytes <p>LMX</p>; completion has not been called before. |

Условия примера:

- The synchronous token handler records token data immediately and returns HUBBUB\_OK; it does not keep borrowed pointers beyond their valid callback lifetime.
- Admit a hubbub\_error ordinal observer, keep parser and handler state live, and destroy the parser after checks.

В проверке примера ожидается: `0`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/netsurf_extra_libhubbub.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `hubbub/errors.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\html\hubbub_error_to_string`](../../third_party/lmx_c99_compact/vendor/libhubbub/include/hubbub/errors.h#L35) | `const char * hubbub_error_to_string ( hubbub_error error )` |

#### `hubbub/parser.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\html\hubbub_parser_completed`](../../third_party/lmx_c99_compact/vendor/libhubbub/include/hubbub/parser.h#L99) | `hubbub_error hubbub_parser_completed ( hubbub_parser * parser )` |
| [`document\html\hubbub_parser_create`](../../third_party/lmx_c99_compact/vendor/libhubbub/include/hubbub/parser.h#L67) | `hubbub_error hubbub_parser_create ( const char * enc , bool fix_enc , hubbub_parser * * parser )` |
| [`document\html\hubbub_parser_destroy`](../../third_party/lmx_c99_compact/vendor/libhubbub/include/hubbub/parser.h#L70) | `hubbub_error hubbub_parser_destroy ( hubbub_parser * parser )` |
| [`document\html\hubbub_parser_insert_chunk`](../../third_party/lmx_c99_compact/vendor/libhubbub/include/hubbub/parser.h#L96) | Insert a chunk of data into a hubbub parser input stream `hubbub_error hubbub_parser_insert_chunk ( hubbub_parser * parser , const uint8_t * data , size_t len )` |
| [`document\html\hubbub_parser_parse_chunk`](../../third_party/lmx_c99_compact/vendor/libhubbub/include/hubbub/parser.h#L79) | `hubbub_error hubbub_parser_parse_chunk ( hubbub_parser * parser , const uint8_t * data , size_t len )` |
| [`document\html\hubbub_parser_read_charset`](../../third_party/lmx_c99_compact/vendor/libhubbub/include/hubbub/parser.h#L102) | `const char * hubbub_parser_read_charset ( hubbub_parser * parser , hubbub_charset_source * source )` |
| [`document\html\hubbub_parser_setopt`](../../third_party/lmx_c99_compact/vendor/libhubbub/include/hubbub/parser.h#L73) | `hubbub_error hubbub_parser_setopt ( hubbub_parser * parser , hubbub_parser_opttype type , hubbub_parser_optparams * params )` |

<a id="library-scientific-formats-libxml2"></a>
## libxml2

Разбор XML и изменение деревьев используют строки xmlChar, обычно с байтами UTF-8.

[Справка библиотеки](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/scientific_formats_libxml2.lm3) · [Каталог операций](../../docs/core_catalog/catalog/scientific_formats_libxml2.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `libxml/HTMLparser.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\html\htmlAttrAllowed`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L384) | `XML_DEPRECATED XMLPUBFUN htmlStatus htmlAttrAllowed ( const htmlElemDesc * , const xmlChar * , int )` |
| [`document\html\htmlAutoCloseTag`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L126) | `XML_DEPRECATED XMLPUBFUN int htmlAutoCloseTag ( xmlDoc * doc , const xmlChar * name , xmlNode * elem )` |
| [`document\html\htmlCreateFileParserCtxt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L162) | `XMLPUBFUN htmlParserCtxt * htmlCreateFileParserCtxt ( const char * filename , const char * encoding )` |
| [`document\html\htmlCreateMemoryParserCtxt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L147) | `XMLPUBFUN htmlParserCtxt * htmlCreateMemoryParserCtxt ( const char * buffer , int size )` |
| [`document\html\htmlCreatePushParserCtxt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L197) | `XMLPUBFUN htmlParserCtxt * htmlCreatePushParserCtxt ( htmlSAXHandler * sax , void * user_data , const char * chunk , int size , const char * filename , xmlCharEncoding enc )` |
| [`document\html\htmlCtxtParseDocument`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L334) | `XMLPUBFUN xmlDoc * htmlCtxtParseDocument ( htmlParserCtxt * ctxt , xmlParserInput * input )` |
| [`document\html\htmlCtxtReadDoc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L337) | `XMLPUBFUN xmlDoc * htmlCtxtReadDoc ( xmlParserCtxt * ctxt , const xmlChar * cur , const char * URL , const char * encoding , int options )` |
| [`document\html\htmlCtxtReadFd`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L355) | `XMLPUBFUN xmlDoc * htmlCtxtReadFd ( xmlParserCtxt * ctxt , int fd , const char * URL , const char * encoding , int options )` |
| [`document\html\htmlCtxtReadFile`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L343) | `XMLPUBFUN xmlDoc * htmlCtxtReadFile ( xmlParserCtxt * ctxt , const char * filename , const char * encoding , int options )` |
| [`document\html\htmlCtxtReadIO`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L361) | `XMLPUBFUN xmlDoc * htmlCtxtReadIO ( xmlParserCtxt * ctxt , xmlInputReadCallback ioread , xmlInputCloseCallback ioclose , void * ioctx , const char * URL , const char * encoding , int options )` |
| [`document\html\htmlCtxtReadMemory`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L348) | `XMLPUBFUN xmlDoc * htmlCtxtReadMemory ( xmlParserCtxt * ctxt , const char * buffer , int size , const char * URL , const char * encoding , int options )` |
| [`document\html\htmlCtxtReset`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L299) | `XMLPUBFUN void htmlCtxtReset ( htmlParserCtxt * ctxt )` |
| [`document\html\htmlCtxtSetOptions`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L301) | `XMLPUBFUN int htmlCtxtSetOptions ( htmlParserCtxt * ctxt , int options )` |
| [`document\html\htmlCtxtUseOptions`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L304) | `XMLPUBFUN int htmlCtxtUseOptions ( htmlParserCtxt * ctxt , int options )` |
| [`document\html\htmlElementAllowedHere`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L386) | `XML_DEPRECATED XMLPUBFUN int htmlElementAllowedHere ( const htmlElemDesc * , const xmlChar * )` |
| [`document\html\htmlElementStatusHere`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L388) | `XML_DEPRECATED XMLPUBFUN htmlStatus htmlElementStatusHere ( const htmlElemDesc * , const htmlElemDesc * )` |
| [`document\html\htmlEncodeEntities`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L181) | `XML_DEPRECATED XMLPUBFUN int htmlEncodeEntities ( unsigned char * out , int * outlen , const unsigned char * in , int * inlen , int quoteChar )` |
| [`document\html\htmlEntityLookup`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L115) | `XML_DEPRECATED XMLPUBFUN const htmlEntityDesc * htmlEntityLookup ( const xmlChar * name )` |
| [`document\html\htmlEntityValueLookup`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L118) | `XML_DEPRECATED XMLPUBFUN const htmlEntityDesc * htmlEntityValueLookup ( unsigned int value )` |
| [`document\html\htmlFreeParserCtxt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L211) | `XMLPUBFUN void htmlFreeParserCtxt ( htmlParserCtxt * ctxt )` |
| [`document\html\htmlHandleOmittedElem`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L190) | `XML_DEPRECATED XMLPUBFUN int htmlHandleOmittedElem ( int val )` |
| [`document\html\htmlInitAutoClose`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L109) | `XML_DEPRECATED XMLPUBFUN void htmlInitAutoClose ( void )` |
| [`document\html\htmlIsAutoClosed`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L122) | `XML_DEPRECATED XMLPUBFUN int htmlIsAutoClosed ( xmlDoc * doc , xmlNode * elem )` |
| [`document\html\htmlIsScriptAttribute`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L187) | `XML_DEPRECATED XMLPUBFUN int htmlIsScriptAttribute ( const xmlChar * name )` |
| [`document\html\htmlNewParserCtxt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L141) | `XMLPUBFUN htmlParserCtxt * htmlNewParserCtxt ( void )` |
| [`document\html\htmlNewSAXParserCtxt`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L143) | `XMLPUBFUN htmlParserCtxt * htmlNewSAXParserCtxt ( const htmlSAXHandler * sax , void * userData )` |
| [`document\html\htmlNodeStatus`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L390) | `XML_DEPRECATED XMLPUBFUN htmlStatus htmlNodeStatus ( xmlNode * , int )` |
| [`document\html\htmlParseCharRef`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L135) | `XML_DEPRECATED XMLPUBFUN int htmlParseCharRef ( htmlParserCtxt * ctxt )` |
| [`document\html\htmlParseChunk`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L204) | `XMLPUBFUN int htmlParseChunk ( htmlParserCtxt * ctxt , const char * chunk , int size , int terminate )` |
| [`document\html\htmlParseDoc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L159) | `XMLPUBFUN xmlDoc * htmlParseDoc ( const xmlChar * cur , const char * encoding )` |
| [`document\html\htmlParseDocument`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L151) | `XMLPUBFUN int htmlParseDocument ( htmlParserCtxt * ctxt )` |
| [`document\html\htmlParseElement`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L138) | `XML_DEPRECATED XMLPUBFUN void htmlParseElement ( htmlParserCtxt * ctxt )` |
| [`document\html\htmlParseEntityRef`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L131) | `XML_DEPRECATED XMLPUBFUN const htmlEntityDesc * htmlParseEntityRef ( htmlParserCtxt * ctxt , const xmlChar * * str )` |
| [`document\html\htmlParseFile`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L171) | `XMLPUBFUN xmlDoc * htmlParseFile ( const char * filename , const char * encoding )` |
| [`document\html\htmlReadDoc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L307) | `XMLPUBFUN xmlDoc * htmlReadDoc ( const xmlChar * cur , const char * URL , const char * encoding , int options )` |
| [`document\html\htmlReadFd`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L322) | `XMLPUBFUN xmlDoc * htmlReadFd ( int fd , const char * URL , const char * encoding , int options )` |
| [`document\html\htmlReadFile`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L312) | `XMLPUBFUN xmlDoc * htmlReadFile ( const char * URL , const char * encoding , int options )` |
| [`document\html\htmlReadIO`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L327) | `XMLPUBFUN xmlDoc * htmlReadIO ( xmlInputReadCallback ioread , xmlInputCloseCallback ioclose , void * ioctx , const char * URL , const char * encoding , int options )` |
| [`document\html\htmlReadMemory`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L316) | `XMLPUBFUN xmlDoc * htmlReadMemory ( const char * buffer , int size , const char * URL , const char * encoding , int options )` |
| [`document\html\htmlSAXParseDoc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L154) | `XML_DEPRECATED XMLPUBFUN xmlDoc * htmlSAXParseDoc ( const xmlChar * cur , const char * encoding , htmlSAXHandler * sax , void * userData )` |
| [`document\html\htmlSAXParseFile`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L166) | `XML_DEPRECATED XMLPUBFUN xmlDoc * htmlSAXParseFile ( const char * filename , const char * encoding , htmlSAXHandler * sax , void * userData )` |
| [`document\html\htmlTagLookup`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L112) | `XML_DEPRECATED XMLPUBFUN const htmlElemDesc * htmlTagLookup ( const xmlChar * tag )` |
| [`document\html\htmlUTF8ToHtml`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLparser.h#L175) | `XML_DEPRECATED XMLPUBFUN int htmlUTF8ToHtml ( unsigned char * out , int * outlen , const unsigned char * in , int * inlen )` |

#### `libxml/HTMLtree.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\html\htmlDocContentDumpFormatOutput`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L104) | `XMLPUBFUN void htmlDocContentDumpFormatOutput ( xmlOutputBuffer * buf , xmlDoc * cur , const char * encoding , int format )` |
| [`document\html\htmlDocContentDumpOutput`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L100) | `XMLPUBFUN void htmlDocContentDumpOutput ( xmlOutputBuffer * buf , xmlDoc * cur , const char * encoding )` |
| [`document\html\htmlDocDump`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L75) | `XMLPUBFUN int htmlDocDump ( FILE * f , xmlDoc * cur )` |
| [`document\html\htmlDocDumpMemory`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L50) | `XMLPUBFUN void htmlDocDumpMemory ( xmlDoc * cur , xmlChar * * mem , int * size )` |
| [`document\html\htmlDocDumpMemoryFormat`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L54) | `XMLPUBFUN void htmlDocDumpMemoryFormat ( xmlDoc * cur , xmlChar * * mem , int * size , int format )` |
| [`document\html\htmlGetMetaEncoding`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L44) | `XMLPUBFUN const xmlChar * htmlGetMetaEncoding ( xmlDoc * doc )` |
| [`document\html\htmlIsBooleanAttr`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L113) | `XML_DEPRECATED XMLPUBFUN int htmlIsBooleanAttr ( const xmlChar * name )` |
| [`document\html\htmlNewDoc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L38) | `XMLPUBFUN xmlDoc * htmlNewDoc ( const xmlChar * URI , const xmlChar * ExternalID )` |
| [`document\html\htmlNewDocNoDtD`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L41) | `XMLPUBFUN xmlDoc * htmlNewDocNoDtD ( const xmlChar * URI , const xmlChar * ExternalID )` |
| [`document\html\htmlNodeDump`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L71) | `XMLPUBFUN int htmlNodeDump ( xmlBuffer * buf , xmlDoc * doc , xmlNode * cur )` |
| [`document\html\htmlNodeDumpFile`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L78) | `XMLPUBFUN void htmlNodeDumpFile ( FILE * out , xmlDoc * doc , xmlNode * cur )` |
| [`document\html\htmlNodeDumpFileFormat`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L82) | `XMLPUBFUN int htmlNodeDumpFileFormat ( FILE * out , xmlDoc * doc , xmlNode * cur , const char * encoding , int format )` |
| [`document\html\htmlNodeDumpFormatOutput`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L94) | `XMLPUBFUN void htmlNodeDumpFormatOutput ( xmlOutputBuffer * buf , xmlDoc * doc , xmlNode * cur , const char * encoding , int format )` |
| [`document\html\htmlNodeDumpOutput`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L89) | `XMLPUBFUN void htmlNodeDumpOutput ( xmlOutputBuffer * buf , xmlDoc * doc , xmlNode * cur , const char * encoding )` |
| [`document\html\htmlSaveFile`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L59) | `XMLPUBFUN int htmlSaveFile ( const char * filename , xmlDoc * cur )` |
| [`document\html\htmlSaveFileEnc`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L62) | `XMLPUBFUN int htmlSaveFileEnc ( const char * filename , xmlDoc * cur , const char * encoding )` |
| [`document\html\htmlSaveFileFormat`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L66) | `XMLPUBFUN int htmlSaveFileFormat ( const char * filename , xmlDoc * cur , const char * encoding , int format )` |
| [`document\html\htmlSetMetaEncoding`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/HTMLtree.h#L46) | `XMLPUBFUN int htmlSetMetaEncoding ( xmlDoc * doc , const xmlChar * encoding )` |

#### `libxml/SAX2.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\html\htmlDefaultSAXHandlerInit`](../../third_party/lmx_c99_compact/vendor/libxml2/include/libxml/SAX2.h#L165) | `XML_DEPRECATED XMLPUBFUN void htmlDefaultSAXHandlerInit ( void )` |

[Все группы операторов](../operators.ru.md)
