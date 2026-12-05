# Configuration formats

Configuration formats — the gb, inih, LibYAML and tomlc99 libraries.

[All operator groups](../operators.en.md)

Group: `document\config`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) | [Catalog](../../docs/core_catalog/catalog/bundles_extra_gb.lmx) |
| LibYAML | [Help](../../docs/core_catalog/bindings/documents_libyaml.help.lmx) | [Adapters](../../docs/core_catalog/bindings/documents_libyaml.lm3) | [Catalog](../../docs/core_catalog/catalog/documents_libyaml.lmx) |
| tomlc99 | [Help](../../docs/core_catalog/bindings/documents_tomlc99.help.lmx) | [Adapters](../../docs/core_catalog/bindings/documents_tomlc99.lm3) | [Catalog](../../docs/core_catalog/catalog/documents_tomlc99.lmx) |
| inih | [Help](../../docs/core_catalog/bindings/text_hash_extra_inih.help.lmx) | [Adapters](../../docs/core_catalog/bindings/text_hash_extra_inih.lm3) | [Catalog](../../docs/core_catalog/catalog/text_hash_extra_inih.lmx) |

## Contents

- [Configuration parsing and reading](#purpose-parsing)
- [Value lookup and conversion](#purpose-lookup)
- [Updating and writing](#purpose-update)
- [Objects, arrays and resources](#purpose-structure)

<a id="purpose-parsing"></a>
## Configuration parsing and reading

- [`document\config\gb_ini_error_string`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L508)
- [`document\config\gb_ini_parse`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L509)
- [`document\config\gb_ini_parse_file`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L510)
- [`document\config\ini_parse`](../../docs/core_catalog/catalog/text_hash_extra_inih.lmx#L43)
- [`document\config\ini_parse_file`](../../docs/core_catalog/catalog/text_hash_extra_inih.lmx#L44)
- [`document\config\ini_parse_stream`](../../docs/core_catalog/catalog/text_hash_extra_inih.lmx#L45)
- [`document\config\ini_parse_string`](../../docs/core_catalog/catalog/text_hash_extra_inih.lmx#L46)
- [`document\config\ini_parse_string_length`](../../docs/core_catalog/catalog/text_hash_extra_inih.lmx#L47)
- [`document\config\toml_parse`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L57)
- [`document\config\toml_parse_file`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L58)
- [`document\config\yaml_parser_delete`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L79)
- [`document\config\yaml_parser_initialize`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L80)
- [`document\config\yaml_parser_load`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L81) — Parse the input stream and produce the next YAML document.
- [`document\config\yaml_parser_parse`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L82) — Parse the input stream and produce the next parsing event.
- [`document\config\yaml_parser_scan`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L83) — Scan the input stream and produce the next token.
- [`document\config\yaml_parser_set_encoding`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L84) — Set the source encoding.
- [`document\config\yaml_parser_set_input`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L85) — Set a generic input handler.
- [`document\config\yaml_parser_set_input_file`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L86) — Set a file input.
- [`document\config\yaml_parser_set_input_string`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L87) — Set a string input.

<a id="example-capi_1117ef09b39579e4"></a>
### Example: `document\config\ini_parse_string`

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
| `arg_string` | A NUL-terminated input containing the exact bytes [app], newline, [broken, newline. |
| `arg_handler` | An admitted synchronous ini_handler compatible with the selected INI_HANDLER_LINENO profile; it returns success immediately for any valid callback. |
| `arg_user` | A valid fixture-owned callback context, or an admitted null pointer if the handler ignores user. |

Conditions of this example:

- The malformed second line lacks ']'; this oracle does not depend on whether bare key names are permitted.
- The callback is a C-callable synchronous computation and does not wait for an asynchronous Message result.
- The input and callback context are borrowed for the parse. Copy any strings the handler needs to retain beyond its invocation.

The example check expects: `2`.

[Example and result check](../../docs/core_catalog/bindings/text_hash_extra_inih.help.lmx)

<a id="purpose-lookup"></a>
## Value lookup and conversion

- [`document\config\toml_array_at`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L42)
- [`document\config\toml_array_type`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L47)
- [`document\config\toml_bool_at`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L48)
- [`document\config\toml_double_at`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L50)
- [`document\config\toml_int_at`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L53)
- [`document\config\toml_key_exists`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L55)
- [`document\config\toml_raw_at`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L59)
- [`document\config\toml_string_at`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L68)
- [`document\config\toml_table_at`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L70)
- [`document\config\toml_timestamp_at`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L76)
- [`document\config\yaml_alias_event_initialize`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L45) — Create an ALIAS event.
- [`document\config\yaml_document_get_node`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L53) — Get a node of a YAML document.
- [`document\config\yaml_document_get_root_node`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L54) — Get the root of a YAML document node.
- [`document\config\yaml_get_max_nest_level`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L74) — Get the maximum depth of nesting.
- [`document\config\yaml_get_version`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L75) — Get the library version numbers.
- [`document\config\yaml_get_version_string`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L76) — Get the library version as a string.

<a id="example-capi_1a91736824a0826b"></a>
### Example: `document\config\yaml_get_max_nest_level`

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

- Run in a fresh library context before any yaml_set_max_nest_level call.
- Admit YAML_DECLARE(int) as the exact signed-int return ABI before extracting the primitive result.

The example check expects: `1000`.

[Example and result check](../../docs/core_catalog/bindings/documents_libyaml.help.lmx)

<a id="purpose-update"></a>
## Updating and writing

- [`document\config\toml_set_memutil`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L67)
- [`document\config\yaml_document_add_mapping`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L46) — Create a MAPPING node and attach it to the document.
- [`document\config\yaml_document_add_scalar`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L47) — Create a SCALAR node and attach it to the document.
- [`document\config\yaml_document_add_sequence`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L48) — Create a SEQUENCE node and attach it to the document.
- [`document\config\yaml_document_delete`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L51) — Delete a YAML document and all its nodes.
- [`document\config\yaml_emitter_delete`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L58)
- [`document\config\yaml_emitter_dump`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L59) — Emit a YAML document.
- [`document\config\yaml_emitter_set_break`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L64) — Set the preferred line break.
- [`document\config\yaml_emitter_set_canonical`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L65) — Set if the output should be in the "canonical" format as in the YAML specification.
- [`document\config\yaml_emitter_set_encoding`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L66) — Set the output encoding.
- [`document\config\yaml_emitter_set_indent`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L67) — Set the indentation increment.
- [`document\config\yaml_emitter_set_output`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L68) — Set a generic output handler.
- [`document\config\yaml_emitter_set_output_file`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L69) — Set a file output.
- [`document\config\yaml_emitter_set_output_string`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L70) — Set a string output.
- [`document\config\yaml_emitter_set_unicode`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L71) — Set if unescaped non-ASCII characters are allowed.
- [`document\config\yaml_emitter_set_width`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L72) — Set the preferred line width. -1 means unlimited.
- [`document\config\yaml_event_delete`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L73) — Free any memory allocated for an event object.
- [`document\config\yaml_set_max_nest_level`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L92) — Set the maximum depth of nesting.
- [`document\config\yaml_token_delete`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L95) — Free any memory allocated for a token object.

<a id="purpose-structure"></a>
## Objects, arrays and resources

- [`document\config\toml_array_in`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L43)
- [`document\config\toml_array_key`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L44)
- [`document\config\toml_array_kind`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L45)
- [`document\config\toml_array_nelem`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L46)
- [`document\config\toml_bool_in`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L49)
- [`document\config\toml_double_in`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L51)
- [`document\config\toml_free`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L52)
- [`document\config\toml_int_in`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L54)
- [`document\config\toml_key_in`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L56)
- [`document\config\toml_raw_in`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L60)
- [`document\config\toml_rtob`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L61)
- [`document\config\toml_rtod`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L62)
- [`document\config\toml_rtod_ex`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L63)
- [`document\config\toml_rtoi`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L64)
- [`document\config\toml_rtos`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L65)
- [`document\config\toml_rtots`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L66)
- [`document\config\toml_string_in`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L69)
- [`document\config\toml_table_in`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L71)
- [`document\config\toml_table_key`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L72)
- [`document\config\toml_table_narr`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L73)
- [`document\config\toml_table_nkval`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L74)
- [`document\config\toml_table_ntab`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L75)
- [`document\config\toml_timestamp_in`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L77)
- [`document\config\toml_ucs_to_utf8`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L78)
- [`document\config\toml_utf8_to_ucs`](../../docs/core_catalog/catalog/documents_tomlc99.lmx#L79)
- [`document\config\yaml_document_append_mapping_pair`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L49) — Add a pair of a key and a value to a MAPPING node.
- [`document\config\yaml_document_append_sequence_item`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L50) — Add an item to a SEQUENCE node.
- [`document\config\yaml_document_end_event_initialize`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L52) — Create the DOCUMENT-END event.
- [`document\config\yaml_document_initialize`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L55) — Create a YAML document.
- [`document\config\yaml_document_start_event_initialize`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L56) — Create the DOCUMENT-START event.
- [`document\config\yaml_emitter_close`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L57) — Finish a YAML stream.
- [`document\config\yaml_emitter_emit`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L60)
- [`document\config\yaml_emitter_flush`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L61) — Flush the accumulated characters to the output.
- [`document\config\yaml_emitter_initialize`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L62)
- [`document\config\yaml_emitter_open`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L63) — Start a YAML stream.
- [`document\config\yaml_mapping_end_event_initialize`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L77) — Create a MAPPING-END event.
- [`document\config\yaml_mapping_start_event_initialize`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L78) — Create a MAPPING-START event.
- [`document\config\yaml_scalar_event_initialize`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L89) — Create a SCALAR event.
- [`document\config\yaml_sequence_end_event_initialize`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L90) — Create a SEQUENCE-END event.
- [`document\config\yaml_sequence_start_event_initialize`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L91) — Create a SEQUENCE-START event.
- [`document\config\yaml_stream_end_event_initialize`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L93) — Create the STREAM-END event.
- [`document\config\yaml_stream_start_event_initialize`](../../docs/core_catalog/catalog/documents_libyaml.lmx#L94) — Create the STREAM-START event.

<a id="example-capi_f17a05b71ce615c8"></a>
### Example: `document\config\toml_array_nelem`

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
| `arr` | Non-null toml_array_t returned by toml_array_in(root, "values") after successfully parsing values = [1, 2, 3]. |

Conditions of this example:

- Keep the parsed root alive through the call; release it with toml_free after all borrowed arrays are finished.

The example check expects: `3`.

[Example and result check](../../docs/core_catalog/bindings/documents_tomlc99.help.lmx)

[All operator groups](../operators.en.md)
