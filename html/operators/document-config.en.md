# Configuration formats

[All operator groups](../operators.en.md)

Group: `document\config`.

## Libraries

- [gb](#library-bundles-extra-gb)
- [libyaml](#library-documents-libyaml)
- [tomlc99](#library-documents-tomlc99)
- [inih](#library-text-hash-extra-inih)

<a id="library-bundles-extra-gb"></a>
## gb

C utilities covering memory, strings, containers and platform services. Use the exact platform profile and each returned allocation owner.

[Library help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) · [Operation catalog](../../docs/core_catalog/catalog/bundles_extra_gb.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`document\config\gb_ini_error_string`](../../third_party/lmx_c99_compact/vendor/gb/gb_ini.h#L245) | `char const * gb_ini_error_string ( gbIniError const err )` |
| [`document\config\gb_ini_parse`](../../third_party/lmx_c99_compact/vendor/gb/gb_ini.h#L242) | `gbIniError gb_ini_parse ( char const * filename , gbIniHandler * handler_func , void * data )` |
| [`document\config\gb_ini_parse_file`](../../third_party/lmx_c99_compact/vendor/gb/gb_ini.h#L243) | `gbIniError gb_ini_parse_file ( FILE * file , gbIniHandler * handler_func , void * data )` |

<a id="library-documents-libyaml"></a>
## libyaml

YAML scanning, parsing and emitting with explicit parser/emitter and event lifetimes. Input/output callbacks and documents must remain valid for their operations.

[Library help](../../docs/core_catalog/bindings/documents_libyaml.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/documents_libyaml.lm3) · [Operation catalog](../../docs/core_catalog/catalog/documents_libyaml.lmx)

### Example

Read the default nesting limit of the pinned parser.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_documents_libyaml\capi_1a91736824a0826b(request := activeRequest)
```

Conditions of this example:

- Run in a fresh library context before any yaml\_set\_max\_nest\_level call.
- Admit YAML\_DECLARE(int) as the exact signed-int return ABI before extracting the primitive result.

The example check expects: `1000`.

[Example, result check and source references](../../docs/core_catalog/bindings/documents_libyaml.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`document\config\yaml_alias_event_initialize`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L555) | Create an ALIAS event. `YAML_DECLARE ( int ) yaml_alias_event_initialize ( yaml_event_t * event , const yaml_char_t * anchor )` |
| [`document\config\yaml_document_add_mapping`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L931) | Create a MAPPING node and attach it to the document. `YAML_DECLARE ( int ) yaml_document_add_mapping ( yaml_document_t * document , const yaml_char_t * tag , yaml_mapping_style_t style )` |
| [`document\config\yaml_document_add_scalar`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L898) | Create a SCALAR node and attach it to the document. `YAML_DECLARE ( int ) yaml_document_add_scalar ( yaml_document_t * document , const yaml_char_t * tag , const yaml_char_t * value , int length , yaml_scalar_style_t style )` |
| [`document\config\yaml_document_add_sequence`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L915) | Create a SEQUENCE node and attach it to the document. `YAML_DECLARE ( int ) yaml_document_add_sequence ( yaml_document_t * document , const yaml_char_t * tag , yaml_sequence_style_t style )` |
| [`document\config\yaml_document_append_mapping_pair`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L960) | Add a pair of a key and a value to a MAPPING node. `YAML_DECLARE ( int ) yaml_document_append_mapping_pair ( yaml_document_t * document , int mapping , int key , int value )` |
| [`document\config\yaml_document_append_sequence_item`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L945) | Add an item to a SEQUENCE node. `YAML_DECLARE ( int ) yaml_document_append_sequence_item ( yaml_document_t * document , int sequence , int item )` |
| [`document\config\yaml_document_delete`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L847) | Delete a YAML document and all its nodes. `YAML_DECLARE ( void ) yaml_document_delete ( yaml_document_t * document )` |
| [`document\config\yaml_document_end_event_initialize`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L543) | Create the DOCUMENT-END event. `YAML_DECLARE ( int ) yaml_document_end_event_initialize ( yaml_event_t * event , int implicit )` |
| [`document\config\yaml_document_get_node`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L862) | Get a node of a YAML document. `YAML_DECLARE ( yaml_node_t * ) yaml_document_get_node ( yaml_document_t * document , int index )` |
| [`document\config\yaml_document_get_root_node`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L881) | Get the root of a YAML document node. `YAML_DECLARE ( yaml_node_t * ) yaml_document_get_root_node ( yaml_document_t * document )` |
| [`document\config\yaml_document_initialize`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L834) | Create a YAML document. `YAML_DECLARE ( int ) yaml_document_initialize ( yaml_document_t * document , yaml_version_directive_t * version_directive , yaml_tag_directive_t * tag_directives_start , yaml_tag_directive_t * tag_directives_end , int start_implicit , int end_implicit )` |
| [`document\config\yaml_document_start_event_initialize`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L524) | Create the DOCUMENT-START event. `YAML_DECLARE ( int ) yaml_document_start_event_initialize ( yaml_event_t * event , yaml_version_directive_t * version_directive , yaml_tag_directive_t * tag_directives_start , yaml_tag_directive_t * tag_directives_end , int implicit )` |
| [`document\config\yaml_emitter_close`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1982) | Finish a YAML stream. `YAML_DECLARE ( int ) yaml_emitter_close ( yaml_emitter_t * emitter )` |
| [`document\config\yaml_emitter_delete`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1833) | `YAML_DECLARE ( void ) yaml_emitter_delete ( yaml_emitter_t * emitter )` |
| [`document\config\yaml_emitter_dump`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1999) | Emit a YAML document. `YAML_DECLARE ( int ) yaml_emitter_dump ( yaml_emitter_t * emitter , yaml_document_t * document )` |
| [`document\config\yaml_emitter_emit`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1956) | `YAML_DECLARE ( int ) yaml_emitter_emit ( yaml_emitter_t * emitter , yaml_event_t * event )` |
| [`document\config\yaml_emitter_flush`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L2010) | Flush the accumulated characters to the output. `YAML_DECLARE ( int ) yaml_emitter_flush ( yaml_emitter_t * emitter )` |
| [`document\config\yaml_emitter_initialize`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1824) | `YAML_DECLARE ( int ) yaml_emitter_initialize ( yaml_emitter_t * emitter )` |
| [`document\config\yaml_emitter_open`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1969) | Start a YAML stream. `YAML_DECLARE ( int ) yaml_emitter_open ( yaml_emitter_t * emitter )` |
| [`document\config\yaml_emitter_set_break`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1939) | Set the preferred line break. `YAML_DECLARE ( void ) yaml_emitter_set_break ( yaml_emitter_t * emitter , yaml_break_t line_break )` |
| [`document\config\yaml_emitter_set_canonical`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1899) | Set if the output should be in the "canonical" format as in the YAML specification. `YAML_DECLARE ( void ) yaml_emitter_set_canonical ( yaml_emitter_t * emitter , int canonical )` |
| [`document\config\yaml_emitter_set_encoding`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1888) | Set the output encoding. `YAML_DECLARE ( void ) yaml_emitter_set_encoding ( yaml_emitter_t * emitter , yaml_encoding_t encoding )` |
| [`document\config\yaml_emitter_set_indent`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1909) | Set the indentation increment. `YAML_DECLARE ( void ) yaml_emitter_set_indent ( yaml_emitter_t * emitter , int indent )` |
| [`document\config\yaml_emitter_set_output`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1877) | Set a generic output handler. `YAML_DECLARE ( void ) yaml_emitter_set_output ( yaml_emitter_t * emitter , yaml_write_handler_t * handler , void * data )` |
| [`document\config\yaml_emitter_set_output_file`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1865) | Set a file output. `YAML_DECLARE ( void ) yaml_emitter_set_output_file ( yaml_emitter_t * emitter , FILE * file )` |
| [`document\config\yaml_emitter_set_output_string`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1851) | Set a string output. `YAML_DECLARE ( void ) yaml_emitter_set_output_string ( yaml_emitter_t * emitter , unsigned char * output , size_t size , size_t * size_written )` |
| [`document\config\yaml_emitter_set_unicode`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1929) | Set if unescaped non-ASCII characters are allowed. `YAML_DECLARE ( void ) yaml_emitter_set_unicode ( yaml_emitter_t * emitter , int unicode )` |
| [`document\config\yaml_emitter_set_width`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1919) | Set the preferred line width. -1 means unlimited. `YAML_DECLARE ( void ) yaml_emitter_set_width ( yaml_emitter_t * emitter , int width )` |
| [`document\config\yaml_event_delete`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L657) | Free any memory allocated for an event object. `YAML_DECLARE ( void ) yaml_event_delete ( yaml_event_t * event )` |
| [`document\config\yaml_get_max_nest_level`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1477) | Get the maximum depth of nesting. `YAML_DECLARE ( int ) yaml_get_max_nest_level ( void )` |
| [`document\config\yaml_get_version`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L70) | Get the library version numbers. `YAML_DECLARE ( void ) yaml_get_version ( int * major , int * minor , int * patch )` |
| [`document\config\yaml_get_version_string`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L59) | Get the library version as a string. `YAML_DECLARE ( const char * ) yaml_get_version_string ( void )` |
| [`document\config\yaml_mapping_end_event_initialize`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L648) | Create a MAPPING-END event. `YAML_DECLARE ( int ) yaml_mapping_end_event_initialize ( yaml_event_t * event )` |
| [`document\config\yaml_mapping_start_event_initialize`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L635) | Create a MAPPING-START event. `YAML_DECLARE ( int ) yaml_mapping_start_event_initialize ( yaml_event_t * event , const yaml_char_t * anchor , const yaml_char_t * tag , int implicit , yaml_mapping_style_t style )` |
| [`document\config\yaml_parser_delete`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1332) | `YAML_DECLARE ( void ) yaml_parser_delete ( yaml_parser_t * parser )` |
| [`document\config\yaml_parser_initialize`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1323) | `YAML_DECLARE ( int ) yaml_parser_initialize ( yaml_parser_t * parser )` |
| [`document\config\yaml_parser_load`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1457) | Parse the input stream and produce the next YAML document. `YAML_DECLARE ( int ) yaml_parser_load ( yaml_parser_t * parser , yaml_document_t * document )` |
| [`document\config\yaml_parser_parse`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1432) | Parse the input stream and produce the next parsing event. `YAML_DECLARE ( int ) yaml_parser_parse ( yaml_parser_t * parser , yaml_event_t * event )` |
| [`document\config\yaml_parser_scan`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1408) | Scan the input stream and produce the next token. `YAML_DECLARE ( int ) yaml_parser_scan ( yaml_parser_t * parser , yaml_token_t * token )` |
| [`document\config\yaml_parser_set_encoding`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1384) | Set the source encoding. `YAML_DECLARE ( void ) yaml_parser_set_encoding ( yaml_parser_t * parser , yaml_encoding_t encoding )` |
| [`document\config\yaml_parser_set_input`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1373) | Set a generic input handler. `YAML_DECLARE ( void ) yaml_parser_set_input ( yaml_parser_t * parser , yaml_read_handler_t * handler , void * data )` |
| [`document\config\yaml_parser_set_input_file`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1361) | Set a file input. `YAML_DECLARE ( void ) yaml_parser_set_input_file ( yaml_parser_t * parser , FILE * file )` |
| [`document\config\yaml_parser_set_input_string`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1347) | Set a string input. `YAML_DECLARE ( void ) yaml_parser_set_input_string ( yaml_parser_t * parser , const unsigned char * input , size_t size )` |
| [`document\config\yaml_scalar_event_initialize`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L580) | Create a SCALAR event. `YAML_DECLARE ( int ) yaml_scalar_event_initialize ( yaml_event_t * event , const yaml_char_t * anchor , const yaml_char_t * tag , const yaml_char_t * value , int length , int plain_implicit , int quoted_implicit , yaml_scalar_style_t style )` |
| [`document\config\yaml_sequence_end_event_initialize`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L616) | Create a SEQUENCE-END event. `YAML_DECLARE ( int ) yaml_sequence_end_event_initialize ( yaml_event_t * event )` |
| [`document\config\yaml_sequence_start_event_initialize`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L603) | Create a SEQUENCE-START event. `YAML_DECLARE ( int ) yaml_sequence_start_event_initialize ( yaml_event_t * event , const yaml_char_t * anchor , const yaml_char_t * tag , int implicit , yaml_sequence_style_t style )` |
| [`document\config\yaml_set_max_nest_level`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L1491) | Set the maximum depth of nesting. `YAML_DECLARE ( void ) yaml_set_max_nest_level ( int max )` |
| [`document\config\yaml_stream_end_event_initialize`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L502) | Create the STREAM-END event. `YAML_DECLARE ( int ) yaml_stream_end_event_initialize ( yaml_event_t * event )` |
| [`document\config\yaml_stream_start_event_initialize`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L490) | Create the STREAM-START event. `YAML_DECLARE ( int ) yaml_stream_start_event_initialize ( yaml_event_t * event , yaml_encoding_t encoding )` |
| [`document\config\yaml_token_delete`](../../third_party/lmx_c99_compact/vendor/libyaml/include/yaml.h#L345) | Free any memory allocated for a token object. `YAML_DECLARE ( void ) yaml_token_delete ( yaml_token_t * token )` |

<a id="library-documents-tomlc99"></a>
## tomlc99

Parse TOML configuration tables and inspect their typed values; parsed arrays borrow their owning TOML table.

[Library help](../../docs/core_catalog/bindings/documents_tomlc99.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/documents_tomlc99.lm3) · [Operation catalog](../../docs/core_catalog/catalog/documents_tomlc99.lmx)

### Example

Count the three elements in values = [1, 2, 3].

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_documents_tomlc99\capi_f17a05b71ce615c8(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arr` | Non-null toml\_array\_t returned by toml\_array\_in(root, "values") after successfully parsing values = \[1, 2, 3\]. |

Conditions of this example:

- Keep the parsed root alive through the call; release it with toml\_free after all borrowed arrays are finished.

The example check expects: `3`.

[Example, result check and source references](../../docs/core_catalog/bindings/documents_tomlc99.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`document\config\toml_array_at`](../../third_party/lmx_c99_compact/vendor/tomlc99/toml.h#L103) | `TOML_EXTERN toml_array_t * toml_array_at ( const toml_array_t * arr , int idx )` |
| [`document\config\toml_array_in`](../../third_party/lmx_c99_compact/vendor/tomlc99/toml.h#L121) | `TOML_EXTERN toml_array_t * toml_array_in ( const toml_table_t * tab , const char * key )` |
| [`document\config\toml_array_key`](../../third_party/lmx_c99_compact/vendor/tomlc99/toml.h#L139) | `TOML_EXTERN const char * toml_array_key ( const toml_array_t * arr )` |
| [`document\config\toml_array_kind`](../../third_party/lmx_c99_compact/vendor/tomlc99/toml.h#L130) | `TOML_EXTERN char toml_array_kind ( const toml_array_t * arr )` |
| [`document\config\toml_array_nelem`](../../third_party/lmx_c99_compact/vendor/tomlc99/toml.h#L95) | `TOML_EXTERN int toml_array_nelem ( const toml_array_t * arr )` |
| [`document\config\toml_array_type`](../../third_party/lmx_c99_compact/vendor/tomlc99/toml.h#L136) | `TOML_EXTERN char toml_array_type ( const toml_array_t * arr )` |
| [`document\config\toml_bool_at`](../../third_party/lmx_c99_compact/vendor/tomlc99/toml.h#L98) | `TOML_EXTERN toml_datum_t toml_bool_at ( const toml_array_t * arr , int idx )` |
| [`document\config\toml_bool_in`](../../third_party/lmx_c99_compact/vendor/tomlc99/toml.h#L114) | `TOML_EXTERN toml_datum_t toml_bool_in ( const toml_table_t * arr , const char * key )` |
| [`document\config\toml_double_at`](../../third_party/lmx_c99_compact/vendor/tomlc99/toml.h#L100) | `TOML_EXTERN toml_datum_t toml_double_at ( const toml_array_t * arr , int idx )` |
| [`document\config\toml_double_in`](../../third_party/lmx_c99_compact/vendor/tomlc99/toml.h#L116) | `TOML_EXTERN toml_datum_t toml_double_in ( const toml_table_t * arr , const char * key )` |
| [`document\config\toml_free`](../../third_party/lmx_c99_compact/vendor/tomlc99/toml.h#L62) | `TOML_EXTERN void toml_free ( toml_table_t * tab )` |
| [`document\config\toml_int_at`](../../third_party/lmx_c99_compact/vendor/tomlc99/toml.h#L99) | `TOML_EXTERN toml_datum_t toml_int_at ( const toml_array_t * arr , int idx )` |
| [`document\config\toml_int_in`](../../third_party/lmx_c99_compact/vendor/tomlc99/toml.h#L115) | `TOML_EXTERN toml_datum_t toml_int_in ( const toml_table_t * arr , const char * key )` |
| [`document\config\toml_key_exists`](../../third_party/lmx_c99_compact/vendor/tomlc99/toml.h#L110) | `TOML_EXTERN int toml_key_exists ( const toml_table_t * tab , const char * key )` |
| [`document\config\toml_key_in`](../../third_party/lmx_c99_compact/vendor/tomlc99/toml.h#L108) | `TOML_EXTERN const char * toml_key_in ( const toml_table_t * tab , int keyidx )` |
| [`document\config\toml_parse`](../../third_party/lmx_c99_compact/vendor/tomlc99/toml.h#L55) | `TOML_EXTERN toml_table_t * toml_parse ( char * conf , char * errbuf , int errbufsz )` |
| [`document\config\toml_parse_file`](../../third_party/lmx_c99_compact/vendor/tomlc99/toml.h#L49) | `TOML_EXTERN toml_table_t * toml_parse_file ( FILE * fp , char * errbuf , int errbufsz )` |
| [`document\config\toml_raw_at`](../../third_party/lmx_c99_compact/vendor/tomlc99/toml.h#L167) | `TOML_EXTERN toml_raw_t toml_raw_at ( const toml_array_t * arr , int idx )` |
| [`document\config\toml_raw_in`](../../third_party/lmx_c99_compact/vendor/tomlc99/toml.h#L166) | `TOML_EXTERN toml_raw_t toml_raw_in ( const toml_table_t * tab , const char * key )` |
| [`document\config\toml_rtob`](../../third_party/lmx_c99_compact/vendor/tomlc99/toml.h#L169) | `TOML_EXTERN int toml_rtob ( toml_raw_t s , int * ret )` |
| [`document\config\toml_rtod`](../../third_party/lmx_c99_compact/vendor/tomlc99/toml.h#L171) | `TOML_EXTERN int toml_rtod ( toml_raw_t s , double * ret )` |
| [`document\config\toml_rtod_ex`](../../third_party/lmx_c99_compact/vendor/tomlc99/toml.h#L172) | `TOML_EXTERN int toml_rtod_ex ( toml_raw_t s , double * ret , char * buf , int buflen )` |
| [`document\config\toml_rtoi`](../../third_party/lmx_c99_compact/vendor/tomlc99/toml.h#L170) | `TOML_EXTERN int toml_rtoi ( toml_raw_t s , int64_t * ret )` |
| [`document\config\toml_rtos`](../../third_party/lmx_c99_compact/vendor/tomlc99/toml.h#L168) | `TOML_EXTERN int toml_rtos ( toml_raw_t s , char * * ret )` |
| [`document\config\toml_rtots`](../../third_party/lmx_c99_compact/vendor/tomlc99/toml.h#L173) | `TOML_EXTERN int toml_rtots ( toml_raw_t s , toml_timestamp_t * ret )` |
| [`document\config\toml_set_memutil`](../../third_party/lmx_c99_compact/vendor/tomlc99/toml.h#L158) | `TOML_EXTERN void toml_set_memutil ( void * ( * xxmalloc ) ( size_t ) , void ( * xxfree ) ( void * ) )` |
| [`document\config\toml_string_at`](../../third_party/lmx_c99_compact/vendor/tomlc99/toml.h#L97) | `TOML_EXTERN toml_datum_t toml_string_at ( const toml_array_t * arr , int idx )` |
| [`document\config\toml_string_in`](../../third_party/lmx_c99_compact/vendor/tomlc99/toml.h#L112) | `TOML_EXTERN toml_datum_t toml_string_in ( const toml_table_t * arr , const char * key )` |
| [`document\config\toml_table_at`](../../third_party/lmx_c99_compact/vendor/tomlc99/toml.h#L104) | `TOML_EXTERN toml_table_t * toml_table_at ( const toml_array_t * arr , int idx )` |
| [`document\config\toml_table_in`](../../third_party/lmx_c99_compact/vendor/tomlc99/toml.h#L123) | `TOML_EXTERN toml_table_t * toml_table_in ( const toml_table_t * tab , const char * key )` |
| [`document\config\toml_table_key`](../../third_party/lmx_c99_compact/vendor/tomlc99/toml.h#L151) | `TOML_EXTERN const char * toml_table_key ( const toml_table_t * tab )` |
| [`document\config\toml_table_narr`](../../third_party/lmx_c99_compact/vendor/tomlc99/toml.h#L145) | `TOML_EXTERN int toml_table_narr ( const toml_table_t * tab )` |
| [`document\config\toml_table_nkval`](../../third_party/lmx_c99_compact/vendor/tomlc99/toml.h#L142) | `TOML_EXTERN int toml_table_nkval ( const toml_table_t * tab )` |
| [`document\config\toml_table_ntab`](../../third_party/lmx_c99_compact/vendor/tomlc99/toml.h#L148) | `TOML_EXTERN int toml_table_ntab ( const toml_table_t * tab )` |
| [`document\config\toml_timestamp_at`](../../third_party/lmx_c99_compact/vendor/tomlc99/toml.h#L101) | `TOML_EXTERN toml_datum_t toml_timestamp_at ( const toml_array_t * arr , int idx )` |
| [`document\config\toml_timestamp_in`](../../third_party/lmx_c99_compact/vendor/tomlc99/toml.h#L118) | `TOML_EXTERN toml_datum_t toml_timestamp_in ( const toml_table_t * arr , const char * key )` |
| [`document\config\toml_ucs_to_utf8`](../../third_party/lmx_c99_compact/vendor/tomlc99/toml.h#L157) | `TOML_EXTERN int toml_ucs_to_utf8 ( int64_t code , char buf [ 6 ] )` |
| [`document\config\toml_utf8_to_ucs`](../../third_party/lmx_c99_compact/vendor/tomlc99/toml.h#L156) | `TOML_EXTERN int toml_utf8_to_ucs ( const char * orig , int len , int64_t * ret )` |

<a id="library-text-hash-extra-inih"></a>
## inih

INI parsing calls a synchronous handler for parsed entries and reports the first malformed line.

[Library help](../../docs/core_catalog/bindings/text_hash_extra_inih.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/text_hash_extra_inih.lm3) · [Operation catalog](../../docs/core_catalog/catalog/text_hash_extra_inih.lmx)

### Example

Parse [app] followed by an unterminated [broken section header and check that the error line is 2.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_text_hash_extra_inih\capi_1117ef09b39579e4(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_string` | A NUL-terminated input containing the exact bytes \[app\], newline, \[broken, newline. |
| `arg_handler` | An admitted synchronous ini\_handler compatible with the selected INI\_HANDLER\_LINENO profile; it returns success immediately for any valid callback. |
| `arg_user` | A valid fixture-owned callback context, or an admitted null pointer if the handler ignores user. |

Conditions of this example:

- The malformed second line lacks '\]'; this oracle does not depend on whether bare key names are permitted.
- The callback is a C-callable synchronous computation and does not wait for an asynchronous Message result.
- The input and callback context are borrowed for the parse. Copy any strings the handler needs to retain beyond its invocation.

The example check expects: `2`.

[Example, result check and source references](../../docs/core_catalog/bindings/text_hash_extra_inih.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`document\config\ini_parse`](../../third_party/lmx_c99_compact/vendor/inih/ini.h#L82) | `INI_API int ini_parse ( const char * filename , ini_handler handler , void * user )` |
| [`document\config\ini_parse_file`](../../third_party/lmx_c99_compact/vendor/inih/ini.h#L86) | `INI_API int ini_parse_file ( FILE * file , ini_handler handler , void * user )` |
| [`document\config\ini_parse_stream`](../../third_party/lmx_c99_compact/vendor/inih/ini.h#L91) | `INI_API int ini_parse_stream ( ini_reader reader , void * stream , ini_handler handler , void * user )` |
| [`document\config\ini_parse_string`](../../third_party/lmx_c99_compact/vendor/inih/ini.h#L97) | `INI_API int ini_parse_string ( const char * string , ini_handler handler , void * user )` |
| [`document\config\ini_parse_string_length`](../../third_party/lmx_c99_compact/vendor/inih/ini.h#L102) | `INI_API int ini_parse_string_length ( const char * string , size_t length , ini_handler handler , void * user )` |

[All operator groups](../operators.en.md)
