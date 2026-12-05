# Разметка документов

[Все группы операторов](../operators.ru.md)

Группа: `document\markup`.

## Библиотеки

- [ezxml](#library-documents-ezxml)
- [gumbo](#library-documents-gumbo)
- [md4c](#library-documents-md4c)
- [yxml](#library-documents-yxml)
- [expat](#library-xlsxio-expat)

<a id="library-documents-ezxml"></a>
## ezxml

Разбор XML в деревья с заимствованными строками атрибутов и текста. Буфер разбора и документ сохраняются до завершения использования зависимых указателей.

[Справка библиотеки](../../docs/core_catalog/bindings/documents_ezxml.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/documents_ezxml.lm3) · [Каталог операций](../../docs/core_catalog/catalog/documents_ezxml.lmx)

### Пример

Поиск отсутствующего атрибута id у корня без атрибутов и значений по умолчанию из DTD.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_documents_ezxml\capi_d40db43917262b03(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `xml` | A live ezxml root parsed from the exact writable XML buffer <root/>; keep the backing buffer and root alive. |
| `attr` | `"id"` — The absent attribute name. |

Ожидаемое значение в проверке примера: `1`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/documents_ezxml.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\markup\ezxml_add_child`](../../third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L126) | `ezxml_t ezxml_add_child ( ezxml_t xml , const char * name , size_t off )` |
| [`document\markup\ezxml_attr`](../../third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L94) | `const char * ezxml_attr ( ezxml_t xml , const char * attr )` |
| [`document\markup\ezxml_child`](../../third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L77) | `ezxml_t ezxml_child ( ezxml_t xml , const char * name )` |
| [`document\markup\ezxml_cut`](../../third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L151) | `ezxml_t ezxml_cut ( ezxml_t xml )` |
| [`document\markup\ezxml_error`](../../third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L116) | `const char * ezxml_error ( ezxml_t xml )` |
| [`document\markup\ezxml_free`](../../third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L113) | `void ezxml_free ( ezxml_t xml )` |
| [`document\markup\ezxml_get`](../../third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L102) | `ezxml_t ezxml_get ( ezxml_t xml , ... )` |
| [`document\markup\ezxml_idx`](../../third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L85) | `ezxml_t ezxml_idx ( ezxml_t xml , int idx )` |
| [`document\markup\ezxml_insert`](../../third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L154) | `ezxml_t ezxml_insert ( ezxml_t xml , ezxml_t dest , size_t off )` |
| [`document\markup\ezxml_new`](../../third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L119) | `ezxml_t ezxml_new ( const char * name )` |
| [`document\markup\ezxml_parse_fd`](../../third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L65) | `ezxml_t ezxml_parse_fd ( int fd )` |
| [`document\markup\ezxml_parse_file`](../../third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L68) | `ezxml_t ezxml_parse_file ( const char * file )` |
| [`document\markup\ezxml_parse_fp`](../../third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L73) | `ezxml_t ezxml_parse_fp ( FILE * fp )` |
| [`document\markup\ezxml_parse_str`](../../third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L60) | `ezxml_t ezxml_parse_str ( char * s , size_t len )` |
| [`document\markup\ezxml_pi`](../../third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L110) | `const char * * ezxml_pi ( ezxml_t xml , const char * target )` |
| [`document\markup\ezxml_set_attr`](../../third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L141) | `ezxml_t ezxml_set_attr ( ezxml_t xml , const char * name , const char * value )` |
| [`document\markup\ezxml_set_flag`](../../third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L148) | `ezxml_t ezxml_set_flag ( ezxml_t xml , short flag )` |
| [`document\markup\ezxml_set_txt`](../../third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L133) | `ezxml_t ezxml_set_txt ( ezxml_t xml , const char * txt )` |
| [`document\markup\ezxml_toxml`](../../third_party/lmx_c99_compact/vendor/ezxml/ezxml.h#L106) | `char * ezxml_toxml ( ezxml_t xml )` |

<a id="library-documents-gumbo"></a>
## gumbo

Разбор HTML5 и операции над ограниченными строками и векторами. GumboStringPiece заимствует диапазон байтов; дерево освобождается аллокатором из соответствующих настроек.

[Справка библиотеки](../../docs/core_catalog/bindings/documents_gumbo.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/documents_gumbo.lm3) · [Каталог операций](../../docs/core_catalog/catalog/documents_gumbo.lmx)

### Пример

Сравнение двух независимых трёхбайтовых срезов с содержимым abc.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_documents_gumbo\capi_cafcbfab56552dae(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `str1` | A GumboStringPiece with length 3 and readable bytes abc. |
| `str2` | A second GumboStringPiece with length 3 and readable bytes abc at a different allocation. |

В проверке примера ожидается: `1`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/documents_gumbo.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\markup\gumbo_destroy_output`](../../third_party/lmx_c99_compact/vendor/gumbo/src/gumbo.h#L665) | Release the memory used for the parse tree & parse errors. `void gumbo_destroy_output ( const GumboOptions * options , GumboOutput * output )` |
| [`document\markup\gumbo_get_attribute`](../../third_party/lmx_c99_compact/vendor/gumbo/src/gumbo.h#L285) | Given a vector of GumboAttributes, look up the one with the specified name and return it, or NULL if no such attribute exists. `GumboAttribute * gumbo_get_attribute ( const GumboVector * attrs , const char * name )` |
| [`document\markup\gumbo_normalize_svg_tagname`](../../third_party/lmx_c99_compact/vendor/gumbo/src/gumbo.h#L198) | Fixes the case of SVG elements that are not all lowercase. http://www.whatwg.org/specs/web-apps/current-work/multipage/tree-construction.html#parsing-main-inforeign This is not done at parse time because there's no place to store a mutated tag name. tag\_name is an enum (which will be TAG\_UNKNOWN for most SVG tags without special handling), while original\_tag\_name is a pointer into the original buffer. `const char * gumbo_normalize_svg_tagname ( const GumboStringPiece * tagname )` |
| [`document\markup\gumbo_normalized_tagname`](../../third_party/lmx_c99_compact/vendor/gumbo/src/gumbo.h#L172) | `const char * gumbo_normalized_tagname ( GumboTag tag )` |
| [`document\markup\gumbo_parse`](../../third_party/lmx_c99_compact/vendor/gumbo/src/gumbo.h#L655) | Parses a buffer of UTF8 text into an GumboNode parse tree. `GumboOutput * gumbo_parse ( const char * buffer )` |
| [`document\markup\gumbo_parse_with_options`](../../third_party/lmx_c99_compact/vendor/gumbo/src/gumbo.h#L661) | Extended version of gumbo\_parse that takes an explicit options structure, buffer, and length. `GumboOutput * gumbo_parse_with_options ( const GumboOptions * options , const char * buffer , size_t buffer_length )` |
| [`document\markup\gumbo_string_equals`](../../third_party/lmx_c99_compact/vendor/gumbo/src/gumbo.h#L103) | Compares two GumboStringPieces, and returns true if they're equal or false otherwise. `bool gumbo_string_equals ( const GumboStringPiece * str1 , const GumboStringPiece * str2 )` |
| [`document\markup\gumbo_string_equals_ignore_case`](../../third_party/lmx_c99_compact/vendor/gumbo/src/gumbo.h#L110) | Compares two GumboStringPieces ignoring case, and returns true if they're equal or false otherwise. `bool gumbo_string_equals_ignore_case ( const GumboStringPiece * str1 , const GumboStringPiece * str2 )` |
| [`document\markup\gumbo_tag_enum`](../../third_party/lmx_c99_compact/vendor/gumbo/src/gumbo.h#L204) | Converts a tag name string (which may be in upper or mixed case) to a tag enum. `GumboTag gumbo_tag_enum ( const char * tagname )` |
| [`document\markup\gumbo_tag_from_original_text`](../../third_party/lmx_c99_compact/vendor/gumbo/src/gumbo.h#L184) | Extracts the tag name from the original\_text field of an element or token by stripping off </> characters and attributes and adjusting the passed-in GumboStringPiece appropriately. `void gumbo_tag_from_original_text ( GumboStringPiece * text )` |
| [`document\markup\gumbo_tagn_enum`](../../third_party/lmx_c99_compact/vendor/gumbo/src/gumbo.h#L205) | `GumboTag gumbo_tagn_enum ( const char * tagname , unsigned int length )` |
| [`document\markup\gumbo_vector_index_of`](../../third_party/lmx_c99_compact/vendor/gumbo/src/gumbo.h#L142) | `int gumbo_vector_index_of ( GumboVector * vector , const void * element )` |

<a id="library-documents-md4c"></a>
## md4c

Разбор Markdown через синхронные callbacks блоков, фрагментов и текста. Callbacks сразу возвращают статус; время жизни заимствованных срезов исходника задаёт контракт parser.

[Справка библиотеки](../../docs/core_catalog/bindings/documents_md4c.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/documents_md4c.lm3) · [Каталог операций](../../docs/core_catalog/catalog/documents_md4c.lmx)

### Пример

Разбор трёхбайтового заголовка Markdown # H с callbacks, принимающими каждое событие.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_documents_md4c\capi_30bf1b1fd3228f1f(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `text` | `"# H"` — A readable three-byte Markdown source. |
| `size` | `3` — Source byte length. |
| `parser` | An MD\_PARSER with abi\_version = 0, flags = 0 and valid synchronous callbacks that return 0 for every event. |
| `userdata` | A live callback collector recording block/span/text events. |

Условия примера:

- Register all required callbacks for the entire parse; they may collect events but cannot substitute asynchronous Message for a required immediate C status return.

В проверке примера ожидается: `0`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/documents_md4c.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `md4c/src/md4c-html.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\markup\md_html`](../../third_party/lmx_c99_compact/vendor/md4c/src/md4c-html.h#L59) | `int md_html ( const MD_CHAR * input , MD_SIZE input_size , void ( * process_output ) ( const MD_CHAR * , MD_SIZE , void * ) , void * userdata , unsigned parser_flags , unsigned renderer_flags )` |

#### `md4c/src/md4c.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\markup\md_parse`](../../third_party/lmx_c99_compact/vendor/md4c/src/md4c.h#L488) | `int md_parse ( const MD_CHAR * text , MD_SIZE size , const MD_PARSER * parser , void * userdata )` |

<a id="library-documents-yxml"></a>
## yxml

Побайтовый разбор XML с parser и стеком в памяти вызывающего. Имена ссылаются на данные этого стека.

[Справка библиотеки](../../docs/core_catalog/bindings/documents_yxml.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/documents_yxml.lm3) · [Каталог операций](../../docs/core_catalog/catalog/documents_yxml.lmx)

### Пример

Измерение длины имени корневого элемента сразу после разбора <root>.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_documents_yxml\capi_0a12629201f8dfec(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `x` | Live yxml\_t initialized with a stack large enough for the document and stopped immediately after YXML\_ELEMSTART for <root>. |
| `s` | Exactly x->elem from that parser event, not a separately allocated copy of the name. |

Условия примера:

- Do not advance or destroy the parser before measuring this borrowed symbol.

В проверке примера ожидается: `4`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/documents_yxml.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\markup\yxml_eof`](../../third_party/lmx_c99_compact/vendor/yxml/yxml.h#L143) | `yxml_ret_t yxml_eof ( yxml_t * )` |
| [`document\markup\yxml_init`](../../third_party/lmx_c99_compact/vendor/yxml/yxml.h#L131) | `void yxml_init ( yxml_t * , void * , size_t )` |
| [`document\markup\yxml_parse`](../../third_party/lmx_c99_compact/vendor/yxml/yxml.h#L134) | `yxml_ret_t yxml_parse ( yxml_t * , int )` |
| [`document\markup\yxml_symlen`](../../third_party/lmx_c99_compact/vendor/yxml/yxml.h#L156) | `static inline size_t yxml_symlen ( yxml_t * x , const char * s )` |

<a id="library-xlsxio-expat"></a>
## expat

Потоковый разбор XML с 64-битными методами чтения координат, сохраняющими полный диапазон позиций.

[Справка библиотеки](../../docs/core_catalog/bindings/xlsxio_expat.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/xlsxio_expat.lm3) · [Каталог операций](../../docs/core_catalog/catalog/xlsxio_expat.lmx)

### Пример

Разбор трёхстрочного XML-документа и чтение конечного номера строки с нумерацией от 1.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_xlsxio_expat\capi_34b7ef32abb4b031(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_parser` | A live XML\_Parser after a successful complete XML\_Parse of <root>, newline, <item/>, newline, </root>, with no trailing newline. |

Условия примера:

- Check parsing succeeded and keep the parser live. Use the retained XML\_GetCurrentLineNumber64 API; the older accessor can truncate on some platforms.
- The fixture owns the parser and frees it with XML\_ParserFree after the query. Any callbacks complete during the parse.

В проверке примера ожидается: `3`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/xlsxio_expat.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\markup\XML_DefaultCurrent`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L685) | `XMLPARSEAPI ( void ) XML_DefaultCurrent ( XML_Parser parser )` |
| [`document\markup\XML_ErrorString`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1035) | `XMLPARSEAPI ( const XML_LChar * ) XML_ErrorString ( enum XML_Error code )` |
| [`document\markup\XML_ExpatVersion`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1039) | `XMLPARSEAPI ( const XML_LChar * ) XML_ExpatVersion ( void )` |
| [`document\markup\XML_ExpatVersionInfo`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1051) | `XMLPARSEAPI ( XML_Expat_Version ) XML_ExpatVersionInfo ( void )` |
| [`document\markup\XML_ExternalEntityParserCreate`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L887) | `XMLPARSEAPI ( XML_Parser ) XML_ExternalEntityParserCreate ( XML_Parser parser , const XML_Char * context , const XML_Char * encoding )` |
| [`document\markup\XML_FreeContentModel`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1014) | `XMLPARSEAPI ( void ) XML_FreeContentModel ( XML_Parser parser , XML_Content * model )` |
| [`document\markup\XML_GetBase`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L761) | `XMLPARSEAPI ( const XML_Char * ) XML_GetBase ( XML_Parser parser )` |
| [`document\markup\XML_GetBuffer`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L793) | `XMLPARSEAPI ( void * ) XML_GetBuffer ( XML_Parser parser , int len )` |
| [`document\markup\XML_GetBuffer64`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L797) | `XMLPARSEAPI ( void * ) XML_GetBuffer64 ( XML_Parser parser , size_t len )` |
| [`document\markup\XML_GetCurrentByteCount`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L987) | `XML_ATTR_DEPRECATED ( "please use XML_GetCurrentByteCount64 instead" ) XMLPARSEAPI ( int ) XML_GetCurrentByteCount ( XML_Parser parser )` |
| [`document\markup\XML_GetCurrentByteCount64`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L989) | `XMLPARSEAPI ( uint64_t ) XML_GetCurrentByteCount64 ( XML_Parser parser )` |
| [`document\markup\XML_GetCurrentByteIndex`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L979) | `XML_ATTR_DEPRECATED ( "please use XML_GetCurrentByteIndex64 instead" ) XMLPARSEAPI ( XML_Index ) XML_GetCurrentByteIndex ( XML_Parser parser )` |
| [`document\markup\XML_GetCurrentByteIndex64`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L980) | `XMLPARSEAPI ( int64_t ) XML_GetCurrentByteIndex64 ( XML_Parser parser )` |
| [`document\markup\XML_GetCurrentColumnNumber`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L976) | `XML_ATTR_DEPRECATED ( "please use XML_GetCurrentColumnNumber64 instead" ) XMLPARSEAPI ( XML_Size ) XML_GetCurrentColumnNumber ( XML_Parser parser )` |
| [`document\markup\XML_GetCurrentColumnNumber64`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L977) | `XMLPARSEAPI ( uint64_t ) XML_GetCurrentColumnNumber64 ( XML_Parser parser )` |
| [`document\markup\XML_GetCurrentLineNumber`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L973) | `XML_ATTR_DEPRECATED ( "please use XML_GetCurrentLineNumber64 instead" ) XMLPARSEAPI ( XML_Size ) XML_GetCurrentLineNumber ( XML_Parser parser )` |
| [`document\markup\XML_GetCurrentLineNumber64`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L974) | `XMLPARSEAPI ( uint64_t ) XML_GetCurrentLineNumber64 ( XML_Parser parser )` |
| [`document\markup\XML_GetErrorCode`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L950) | `XMLPARSEAPI ( enum XML_Error ) XML_GetErrorCode ( XML_Parser parser )` |
| [`document\markup\XML_GetFeatureList`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1088) | `XMLPARSEAPI ( const XML_Feature * ) XML_GetFeatureList ( void )` |
| [`document\markup\XML_GetIdAttributeIndex`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L779) | `XMLPARSEAPI ( int ) XML_GetIdAttributeIndex ( XML_Parser parser )` |
| [`document\markup\XML_GetInputContext`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1003) | `XML_ATTR_DEPRECATED ( "please use XML_GetInputContext64 instead" ) XMLPARSEAPI ( const char * ) XML_GetInputContext ( XML_Parser parser , int * offset , int * size )` |
| [`document\markup\XML_GetInputContext64`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1005) | `XMLPARSEAPI ( const char * ) XML_GetInputContext64 ( XML_Parser parser , int64_t * offset , uint64_t * size )` |
| [`document\markup\XML_GetParsingStatus`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L868) | `XMLPARSEAPI ( void ) XML_GetParsingStatus ( XML_Parser parser , XML_ParsingStatus * status )` |
| [`document\markup\XML_GetPropertyBool`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1107) | `XMLPARSEAPI ( enum XML_Prop_Error ) XML_GetPropertyBool ( XML_Parser parser , enum XML_Parser_Property property , XML_Bool * value )` |
| [`document\markup\XML_GetPropertyDouble`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1110) | `XMLPARSEAPI ( enum XML_Prop_Error ) XML_GetPropertyDouble ( XML_Parser parser , enum XML_Parser_Property property , double * value )` |
| [`document\markup\XML_GetPropertyUInt64`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1113) | `XMLPARSEAPI ( enum XML_Prop_Error ) XML_GetPropertyUInt64 ( XML_Parser parser , enum XML_Parser_Property property , uint64_t * value )` |
| [`document\markup\XML_GetSpecifiedAttributeCount`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L770) | `XMLPARSEAPI ( int ) XML_GetSpecifiedAttributeCount ( XML_Parser parser )` |
| [`document\markup\XML_MemFree`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1027) | `XMLPARSEAPI ( void ) XML_MemFree ( XML_Parser parser , void * ptr )` |
| [`document\markup\XML_MemMalloc`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1020) | `XMLPARSEAPI ( void * ) XML_ATTR_MALLOC XML_ATTR_ALLOC_SIZE ( 2 ) XML_MemMalloc ( XML_Parser parser , size_t size )` |
| [`document\markup\XML_MemRealloc`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1024) | `XMLPARSEAPI ( void * ) XML_ATTR_ALLOC_SIZE ( 3 ) XML_MemRealloc ( XML_Parser parser , void * ptr , size_t size )` |
| [`document\markup\XML_Parse`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L786) | `XMLPARSEAPI ( enum XML_Status ) XML_Parse ( XML_Parser parser , const char * s , int len , int isFinal )` |
| [`document\markup\XML_Parse64`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L790) | `XMLPARSEAPI ( enum XML_Status ) XML_Parse64 ( XML_Parser parser , const char * s , size_t len , XML_Bool isFinal )` |
| [`document\markup\XML_ParseBuffer`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L800) | `XMLPARSEAPI ( enum XML_Status ) XML_ParseBuffer ( XML_Parser parser , int len , int isFinal )` |
| [`document\markup\XML_ParseBuffer64`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L804) | `XMLPARSEAPI ( enum XML_Status ) XML_ParseBuffer64 ( XML_Parser parser , size_t len , XML_Bool isFinal )` |
| [`document\markup\XML_ParserCreate`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L262) | `XMLPARSEAPI ( XML_Parser ) XML_ParserCreate ( const XML_Char * encoding )` |
| [`document\markup\XML_ParserCreateNS`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L287) | `XMLPARSEAPI ( XML_Parser ) XML_ParserCreateNS ( const XML_Char * encoding , XML_Char namespaceSeparator )` |
| [`document\markup\XML_ParserCreate_MM`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L299) | `XMLPARSEAPI ( XML_Parser ) XML_ParserCreate_MM ( const XML_Char * encoding , const XML_Memory_Handling_Suite * memsuite , const XML_Char * namespaceSeparator )` |
| [`document\markup\XML_ParserFree`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1031) | `XMLPARSEAPI ( void ) XML_ParserFree ( XML_Parser parser )` |
| [`document\markup\XML_ParserReset`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L313) | `XMLPARSEAPI ( XML_Bool ) XML_ParserReset ( XML_Parser parser , const XML_Char * encoding )` |
| [`document\markup\XML_ResumeParser`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L853) | `XMLPARSEAPI ( enum XML_Status ) XML_ResumeParser ( XML_Parser parser )` |
| [`document\markup\XML_SetAllocTrackerActivationThreshold`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1145) | `XMLPARSEAPI ( XML_Bool ) XML_SetAllocTrackerActivationThreshold ( XML_Parser parser , unsigned long long activationThresholdBytes )` |
| [`document\markup\XML_SetAllocTrackerMaximumAmplification`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1140) | `XMLPARSEAPI ( XML_Bool ) XML_SetAllocTrackerMaximumAmplification ( XML_Parser parser , float maximumAmplificationFactor )` |
| [`document\markup\XML_SetAttlistDeclHandler`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L234) | `XMLPARSEAPI ( void ) XML_SetAttlistDeclHandler ( XML_Parser parser , XML_AttlistDeclHandler attdecl )` |
| [`document\markup\XML_SetBase`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L758) | `XMLPARSEAPI ( enum XML_Status ) XML_SetBase ( XML_Parser parser , const XML_Char * base )` |
| [`document\markup\XML_SetBillionLaughsAttackProtectionActivationThreshold`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1135) | `XMLPARSEAPI ( XML_Bool ) XML_SetBillionLaughsAttackProtectionActivationThreshold ( XML_Parser parser , unsigned long long activationThresholdBytes )` |
| [`document\markup\XML_SetBillionLaughsAttackProtectionMaximumAmplification`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1129) | `XMLPARSEAPI ( XML_Bool ) XML_SetBillionLaughsAttackProtectionMaximumAmplification ( XML_Parser parser , float maximumAmplificationFactor )` |
| [`document\markup\XML_SetCdataSectionHandler`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L599) | `XMLPARSEAPI ( void ) XML_SetCdataSectionHandler ( XML_Parser parser , XML_StartCdataSectionHandler start , XML_EndCdataSectionHandler end )` |
| [`document\markup\XML_SetCharacterDataHandler`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L589) | `XMLPARSEAPI ( void ) XML_SetCharacterDataHandler ( XML_Parser parser , XML_CharacterDataHandler handler )` |
| [`document\markup\XML_SetCommentHandler`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L596) | `XMLPARSEAPI ( void ) XML_SetCommentHandler ( XML_Parser parser , XML_CommentHandler handler )` |
| [`document\markup\XML_SetDefaultHandler`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L616) | `XMLPARSEAPI ( void ) XML_SetDefaultHandler ( XML_Parser parser , XML_DefaultHandler handler )` |
| [`document\markup\XML_SetDefaultHandlerExpand`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L623) | `XMLPARSEAPI ( void ) XML_SetDefaultHandlerExpand ( XML_Parser parser , XML_DefaultHandler handler )` |
| [`document\markup\XML_SetDoctypeDeclHandler`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L626) | `XMLPARSEAPI ( void ) XML_SetDoctypeDeclHandler ( XML_Parser parser , XML_StartDoctypeDeclHandler start , XML_EndDoctypeDeclHandler end )` |
| [`document\markup\XML_SetElementDeclHandler`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L219) | `XMLPARSEAPI ( void ) XML_SetElementDeclHandler ( XML_Parser parser , XML_ElementDeclHandler eldecl )` |
| [`document\markup\XML_SetElementHandler`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L579) | `XMLPARSEAPI ( void ) XML_SetElementHandler ( XML_Parser parser , XML_StartElementHandler start , XML_EndElementHandler end )` |
| [`document\markup\XML_SetEncoding`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L718) | `XMLPARSEAPI ( enum XML_Status ) XML_SetEncoding ( XML_Parser parser , const XML_Char * encoding )` |
| [`document\markup\XML_SetEndCdataSectionHandler`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L608) | `XMLPARSEAPI ( void ) XML_SetEndCdataSectionHandler ( XML_Parser parser , XML_EndCdataSectionHandler end )` |
| [`document\markup\XML_SetEndDoctypeDeclHandler`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L634) | `XMLPARSEAPI ( void ) XML_SetEndDoctypeDeclHandler ( XML_Parser parser , XML_EndDoctypeDeclHandler end )` |
| [`document\markup\XML_SetEndElementHandler`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L586) | `XMLPARSEAPI ( void ) XML_SetEndElementHandler ( XML_Parser parser , XML_EndElementHandler handler )` |
| [`document\markup\XML_SetEndNamespaceDeclHandler`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L653) | `XMLPARSEAPI ( void ) XML_SetEndNamespaceDeclHandler ( XML_Parser parser , XML_EndNamespaceDeclHandler end )` |
| [`document\markup\XML_SetEntityDeclHandler`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L396) | `XMLPARSEAPI ( void ) XML_SetEntityDeclHandler ( XML_Parser parser , XML_EntityDeclHandler handler )` |
| [`document\markup\XML_SetExternalEntityRefHandler`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L661) | `XMLPARSEAPI ( void ) XML_SetExternalEntityRefHandler ( XML_Parser parser , XML_ExternalEntityRefHandler handler )` |
| [`document\markup\XML_SetExternalEntityRefHandlerArg`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L669) | `XMLPARSEAPI ( void ) XML_SetExternalEntityRefHandlerArg ( XML_Parser parser , void * arg )` |
| [`document\markup\XML_SetHashSalt`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L934) | `XML_ATTR_DEPRECATED ( "please use XML_SetHashSalt16Bytes instead" ) XMLPARSEAPI ( int ) XML_SetHashSalt ( XML_Parser parser , unsigned long hash_salt )` |
| [`document\markup\XML_SetHashSalt16Bytes`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L944) | `XMLPARSEAPI ( XML_Bool ) XML_SetHashSalt16Bytes ( XML_Parser parser , const uint8_t entropy [ 16 ] )` |
| [`document\markup\XML_SetNamespaceDeclHandler`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L644) | `XMLPARSEAPI ( void ) XML_SetNamespaceDeclHandler ( XML_Parser parser , XML_StartNamespaceDeclHandler start , XML_EndNamespaceDeclHandler end )` |
| [`document\markup\XML_SetNotStandaloneHandler`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L657) | `XMLPARSEAPI ( void ) XML_SetNotStandaloneHandler ( XML_Parser parser , XML_NotStandaloneHandler handler )` |
| [`document\markup\XML_SetNotationDeclHandler`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L641) | `XMLPARSEAPI ( void ) XML_SetNotationDeclHandler ( XML_Parser parser , XML_NotationDeclHandler handler )` |
| [`document\markup\XML_SetParamEntityParsing`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L921) | `XMLPARSEAPI ( int ) XML_SetParamEntityParsing ( XML_Parser parser , enum XML_ParamEntityParsing parsing )` |
| [`document\markup\XML_SetProcessingInstructionHandler`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L593) | `XMLPARSEAPI ( void ) XML_SetProcessingInstructionHandler ( XML_Parser parser , XML_ProcessingInstructionHandler handler )` |
| [`document\markup\XML_SetPropertyBool`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1116) | `XMLPARSEAPI ( enum XML_Prop_Error ) XML_SetPropertyBool ( XML_Parser parser , enum XML_Parser_Property property , XML_Bool value )` |
| [`document\markup\XML_SetPropertyDouble`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1119) | `XMLPARSEAPI ( enum XML_Prop_Error ) XML_SetPropertyDouble ( XML_Parser parser , enum XML_Parser_Property property , double value )` |
| [`document\markup\XML_SetPropertyUInt64`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1122) | `XMLPARSEAPI ( enum XML_Prop_Error ) XML_SetPropertyUInt64 ( XML_Parser parser , enum XML_Parser_Property property , uint64_t value )` |
| [`document\markup\XML_SetReparseDeferralEnabled`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L1151) | `XMLPARSEAPI ( XML_Bool ) XML_SetReparseDeferralEnabled ( XML_Parser parser , XML_Bool enabled )` |
| [`document\markup\XML_SetReturnNSTriplet`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L702) | `XMLPARSEAPI ( void ) XML_SetReturnNSTriplet ( XML_Parser parser , int do_nst )` |
| [`document\markup\XML_SetSkippedEntityHandler`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L672) | `XMLPARSEAPI ( void ) XML_SetSkippedEntityHandler ( XML_Parser parser , XML_SkippedEntityHandler handler )` |
| [`document\markup\XML_SetStartCdataSectionHandler`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L604) | `XMLPARSEAPI ( void ) XML_SetStartCdataSectionHandler ( XML_Parser parser , XML_StartCdataSectionHandler start )` |
| [`document\markup\XML_SetStartDoctypeDeclHandler`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L630) | `XMLPARSEAPI ( void ) XML_SetStartDoctypeDeclHandler ( XML_Parser parser , XML_StartDoctypeDeclHandler start )` |
| [`document\markup\XML_SetStartElementHandler`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L583) | `XMLPARSEAPI ( void ) XML_SetStartElementHandler ( XML_Parser parser , XML_StartElementHandler handler )` |
| [`document\markup\XML_SetStartNamespaceDeclHandler`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L649) | `XMLPARSEAPI ( void ) XML_SetStartNamespaceDeclHandler ( XML_Parser parser , XML_StartNamespaceDeclHandler start )` |
| [`document\markup\XML_SetUnknownEncodingHandler`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L676) | `XMLPARSEAPI ( void ) XML_SetUnknownEncodingHandler ( XML_Parser parser , XML_UnknownEncodingHandler handler , void * encodingHandlerData )` |
| [`document\markup\XML_SetUnparsedEntityDeclHandler`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L637) | `XMLPARSEAPI ( void ) XML_SetUnparsedEntityDeclHandler ( XML_Parser parser , XML_UnparsedEntityDeclHandler handler )` |
| [`document\markup\XML_SetUserData`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L706) | `XMLPARSEAPI ( void ) XML_SetUserData ( XML_Parser parser , void * userData )` |
| [`document\markup\XML_SetXmlDeclHandler`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L250) | `XMLPARSEAPI ( void ) XML_SetXmlDeclHandler ( XML_Parser parser , XML_XmlDeclHandler xmldecl )` |
| [`document\markup\XML_StopParser`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L838) | `XMLPARSEAPI ( enum XML_Status ) XML_StopParser ( XML_Parser parser , XML_Bool resumable )` |
| [`document\markup\XML_UseForeignDTD`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L747) | `XMLPARSEAPI ( enum XML_Error ) XML_UseForeignDTD ( XML_Parser parser , XML_Bool useDTD )` |
| [`document\markup\XML_UseParserAsHandlerArg`](../../third_party/lmx_c99_compact/vendor/expat/lib/expat.h#L725) | `XMLPARSEAPI ( void ) XML_UseParserAsHandlerArg ( XML_Parser parser )` |

[Все группы операторов](../operators.ru.md)
