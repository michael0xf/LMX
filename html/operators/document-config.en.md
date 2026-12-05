# Configuration formats

Configuration formats — the gb, inih, LibYAML and tomlc99 libraries.

[All operator groups](../operators.en.md)

Group: `document\config`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) | Memory, strings, containers, files and system services. |
| LibYAML | [Help](../../docs/core_catalog/bindings/documents_libyaml.help.lmx) | [Adapters](../../docs/core_catalog/bindings/documents_libyaml.lm3) | YAML scanning, parsing and emitting with explicit parser/emitter and event lifetimes. |
| tomlc99 | [Help](../../docs/core_catalog/bindings/documents_tomlc99.help.lmx) | [Adapters](../../docs/core_catalog/bindings/documents_tomlc99.lm3) | Parse TOML configuration tables and inspect their typed values; parsed arrays borrow their owning TOML table. |
| inih | [Help](../../docs/core_catalog/bindings/text_hash_extra_inih.help.lmx) | [Adapters](../../docs/core_catalog/bindings/text_hash_extra_inih.lm3) | INI parsing calls a synchronous handler for parsed entries and reports the first malformed line. |

## Contents

- [Configuration parsing and reading](#purpose-parsing)
- [Value lookup and conversion](#purpose-lookup)
- [Updating and writing](#purpose-update)
- [Objects, arrays and resources](#purpose-structure)

<a id="purpose-parsing"></a>
## Configuration parsing and reading

INI delivers key–value pairs to a handler. TOML returns a table tree, while YAML can expose tokens, events or a whole document; choose the parsing model before consuming input.

- `document\config\gb_ini_error_string`
- `document\config\gb_ini_parse`
- `document\config\gb_ini_parse_file`
- `document\config\ini_parse`
- `document\config\ini_parse_file`
- `document\config\ini_parse_stream`
- `document\config\ini_parse_string`
- `document\config\ini_parse_string_length`
- `document\config\toml_parse`
- `document\config\toml_parse_file`
- `document\config\yaml_parser_delete`
- `document\config\yaml_parser_initialize`
- `document\config\yaml_parser_load` — Parse the input stream and produce the next YAML document.
- `document\config\yaml_parser_parse` — Parse the input stream and produce the next parsing event.
- `document\config\yaml_parser_scan` — Scan the input stream and produce the next token.
- `document\config\yaml_parser_set_encoding` — Set the source encoding.
- `document\config\yaml_parser_set_input` — Set a generic input handler.
- `document\config\yaml_parser_set_input_file` — Set a file input.
- `document\config\yaml_parser_set_input_string` — Set a string input.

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

[LMX example](../../docs/core_catalog/bindings/text_hash_extra_inih.help.lmx#L52) · [LMX test](../../docs/core_catalog/bindings/text_hash_extra_inih.help.lmx#L69)

<a id="purpose-lookup"></a>
## Value lookup and conversion

TOML distinguishes table-key lookup from array-index access. Typed queries check the value representation; key presence and successful conversion are separate checks.

- `document\config\toml_array_at`
- `document\config\toml_array_type`
- `document\config\toml_bool_at`
- `document\config\toml_double_at`
- `document\config\toml_int_at`
- `document\config\toml_key_exists`
- `document\config\toml_raw_at`
- `document\config\toml_string_at`
- `document\config\toml_table_at`
- `document\config\toml_timestamp_at`
- `document\config\yaml_alias_event_initialize` — Create an ALIAS event.
- `document\config\yaml_document_get_node` — Get a node of a YAML document.
- `document\config\yaml_document_get_root_node` — Get the root of a YAML document node.
- `document\config\yaml_get_max_nest_level` — Get the maximum depth of nesting.
- `document\config\yaml_get_version` — Get the library version numbers.
- `document\config\yaml_get_version_string` — Get the library version as a string.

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

[LMX example](../../docs/core_catalog/bindings/documents_libyaml.help.lmx#L48) · [LMX test](../../docs/core_catalog/bindings/documents_libyaml.help.lmx#L70)

<a id="purpose-update"></a>
## Updating and writing

Build a YAML document from scalars, sequences and mappings, then pass it to the emitter. Emitter options control width, indentation and representation; cleanup releases the associated objects.

- `document\config\toml_set_memutil`
- `document\config\yaml_document_add_mapping` — Create a MAPPING node and attach it to the document.
- `document\config\yaml_document_add_scalar` — Create a SCALAR node and attach it to the document.
- `document\config\yaml_document_add_sequence` — Create a SEQUENCE node and attach it to the document.
- `document\config\yaml_document_delete` — Delete a YAML document and all its nodes.
- `document\config\yaml_emitter_delete`
- `document\config\yaml_emitter_dump` — Emit a YAML document.
- `document\config\yaml_emitter_set_break` — Set the preferred line break.
- `document\config\yaml_emitter_set_canonical` — Set if the output should be in the "canonical" format as in the YAML specification.
- `document\config\yaml_emitter_set_encoding` — Set the output encoding.
- `document\config\yaml_emitter_set_indent` — Set the indentation increment.
- `document\config\yaml_emitter_set_output` — Set a generic output handler.
- `document\config\yaml_emitter_set_output_file` — Set a file output.
- `document\config\yaml_emitter_set_output_string` — Set a string output.
- `document\config\yaml_emitter_set_unicode` — Set if unescaped non-ASCII characters are allowed.
- `document\config\yaml_emitter_set_width` — Set the preferred line width. -1 means unlimited.
- `document\config\yaml_event_delete` — Free any memory allocated for an event object.
- `document\config\yaml_set_max_nest_level` — Set the maximum depth of nesting.
- `document\config\yaml_token_delete` — Free any memory allocated for a token object.

<a id="purpose-structure"></a>
## Objects, arrays and resources

Traverse TOML tables and arrays within their parsed document. YAML sequence items and mapping pairs connect nodes; deleting the document releases those nodes.

- `document\config\toml_array_in`
- `document\config\toml_array_key`
- `document\config\toml_array_kind`
- `document\config\toml_array_nelem`
- `document\config\toml_bool_in`
- `document\config\toml_double_in`
- `document\config\toml_free`
- `document\config\toml_int_in`
- `document\config\toml_key_in`
- `document\config\toml_raw_in`
- `document\config\toml_rtob`
- `document\config\toml_rtod`
- `document\config\toml_rtod_ex`
- `document\config\toml_rtoi`
- `document\config\toml_rtos`
- `document\config\toml_rtots`
- `document\config\toml_string_in`
- `document\config\toml_table_in`
- `document\config\toml_table_key`
- `document\config\toml_table_narr`
- `document\config\toml_table_nkval`
- `document\config\toml_table_ntab`
- `document\config\toml_timestamp_in`
- `document\config\toml_ucs_to_utf8`
- `document\config\toml_utf8_to_ucs`
- `document\config\yaml_document_append_mapping_pair` — Add a pair of a key and a value to a MAPPING node.
- `document\config\yaml_document_append_sequence_item` — Add an item to a SEQUENCE node.
- `document\config\yaml_document_end_event_initialize` — Create the DOCUMENT-END event.
- `document\config\yaml_document_initialize` — Create a YAML document.
- `document\config\yaml_document_start_event_initialize` — Create the DOCUMENT-START event.
- `document\config\yaml_emitter_close` — Finish a YAML stream.
- `document\config\yaml_emitter_emit`
- `document\config\yaml_emitter_flush` — Flush the accumulated characters to the output.
- `document\config\yaml_emitter_initialize`
- `document\config\yaml_emitter_open` — Start a YAML stream.
- `document\config\yaml_mapping_end_event_initialize` — Create a MAPPING-END event.
- `document\config\yaml_mapping_start_event_initialize` — Create a MAPPING-START event.
- `document\config\yaml_scalar_event_initialize` — Create a SCALAR event.
- `document\config\yaml_sequence_end_event_initialize` — Create a SEQUENCE-END event.
- `document\config\yaml_sequence_start_event_initialize` — Create a SEQUENCE-START event.
- `document\config\yaml_stream_end_event_initialize` — Create the STREAM-END event.
- `document\config\yaml_stream_start_event_initialize` — Create the STREAM-START event.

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

[LMX example](../../docs/core_catalog/bindings/documents_tomlc99.help.lmx#L44) · [LMX test](../../docs/core_catalog/bindings/documents_tomlc99.help.lmx#L61)

[All operator groups](../operators.en.md)
