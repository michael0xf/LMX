# APR-util

[All operator groups](../operators.en.md) · [XML](document-xml.en.md)

Group: `document\xml`.

<a id="library-platform-extra-apr-util"></a>
## APR-util

Companion utilities for APR include Base64 encoding with explicit destination sizing.

[Library help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) · [Operation catalog](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`document\xml\apr_text_append`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L77) | Append a piece of text to the end of a list `APU_DECLARE ( void ) apr_text_append ( apr_pool_t * p , apr_text_header * hdr , const char * text )` |
| [`document\xml\apr_xml_empty_elem`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L304) | `APU_DECLARE ( const char * ) apr_xml_empty_elem ( apr_pool_t * p , const apr_xml_elem * elem )` |
| [`document\xml\apr_xml_insert_uri`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L335) | `APU_DECLARE ( int ) apr_xml_insert_uri ( apr_array_header_t * uri_array , const char * uri )` |
| [`document\xml\apr_xml_parse_file`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L227) | Parse a File, producing a xml\_doc `APU_DECLARE ( apr_status_t ) apr_xml_parse_file ( apr_pool_t * p , apr_xml_parser * * parser , apr_xml_doc * * ppdoc , apr_file_t * xmlfd , apr_size_t buffer_length )` |
| [`document\xml\apr_xml_parser_convert_doc`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L349) | Convert parsed tree in EBCDIC `APU_DECLARE ( apr_status_t ) apr_xml_parser_convert_doc ( apr_pool_t * p , apr_xml_doc * pdoc , apr_xlate_t * convset )` |
| [`document\xml\apr_xml_parser_create`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L215) | Create an XML parser `APU_DECLARE ( apr_xml_parser * ) apr_xml_parser_create ( apr_pool_t * pool )` |
| [`document\xml\apr_xml_parser_done`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L254) | Terminate the parsing and return the result `APU_DECLARE ( apr_status_t ) apr_xml_parser_done ( apr_xml_parser * parser , apr_xml_doc * * pdoc )` |
| [`document\xml\apr_xml_parser_feed`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L242) | Feed input into the parser `APU_DECLARE ( apr_status_t ) apr_xml_parser_feed ( apr_xml_parser * parser , const char * data , apr_size_t len )` |
| [`document\xml\apr_xml_parser_geterror`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L264) | Fetch additional error information from the parser. `APU_DECLARE ( char * ) apr_xml_parser_geterror ( apr_xml_parser * parser , char * errbuf , apr_size_t errbufsize )` |
| [`document\xml\apr_xml_quote_elem`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L325) | Quote an XML element `APU_DECLARE ( void ) apr_xml_quote_elem ( apr_pool_t * p , apr_xml_elem * elem )` |
| [`document\xml\apr_xml_quote_string`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L317) | quote an XML string Replace '\\<', '\\>', and '\\&' with '\\&lt;', '\\&gt;', and '\\&amp;'. `APU_DECLARE ( const char * ) apr_xml_quote_string ( apr_pool_t * p , const char * s , int quotes )` |
| [`document\xml\apr_xml_to_text`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L286) | Converts an XML element tree to flat text `APU_DECLARE ( void ) apr_xml_to_text ( apr_pool_t * p , const apr_xml_elem * elem , int style , apr_array_header_t * namespaces , int * ns_map , const char * * pbuf , apr_size_t * psize )` |

[All operator groups](../operators.en.md) · [XML](document-xml.en.md)
