# Configuration formats

Configuration formats — the gb, inih, LibYAML and tomlc99 libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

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

| Arguments | Meaning and use |
| --- | --- |
| `parser`, `document`, `event`, `token` | A parser, emitter, document or configuration node. TOML arr/tab belongs to its parsed document; YAML events/tokens have their own cleanup operations. |
| `handler`, `user`, `data`, `file`, `string`, `filename`, `handler_func`, `input` | Input text with its length, a file or a read callback. An INI handler receives section/key/value and the supplied user state. |
| `errbuf`, `errbufsz`, `err`, `encoding` | Error-text storage and capacity or an error object; encoding selects the YAML input encoding. |

- [`document\config\gb_ini_error_string`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4242)
- [`document\config\gb_ini_parse`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4254)
- [`document\config\gb_ini_parse_file`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4268)
- [`document\config\ini_parse`](../../docs/core_catalog/bindings/text_hash_extra_inih.lm3#L54)
- [`document\config\ini_parse_file`](../../docs/core_catalog/bindings/text_hash_extra_inih.lm3#L68)
- [`document\config\ini_parse_stream`](../../docs/core_catalog/bindings/text_hash_extra_inih.lm3#L82)
- [`document\config\ini_parse_string`](../../docs/core_catalog/bindings/text_hash_extra_inih.lm3#L97)
- [`document\config\ini_parse_string_length`](../../docs/core_catalog/bindings/text_hash_extra_inih.lm3#L111)
- [`document\config\toml_parse`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L541)
- [`document\config\toml_parse_file`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L555)
- [`document\config\yaml_parser_delete`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L910)
- [`document\config\yaml_parser_initialize`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L922)
- [`document\config\yaml_parser_load`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L934) — Parse the input stream and produce the next YAML document.
- [`document\config\yaml_parser_parse`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L947) — Parse the input stream and produce the next parsing event.
- [`document\config\yaml_parser_scan`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L960) — Scan the input stream and produce the next token.
- [`document\config\yaml_parser_set_encoding`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L973) — Set the source encoding.
- [`document\config\yaml_parser_set_input`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L986) — Set a generic input handler.
- [`document\config\yaml_parser_set_input_file`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L1000) — Set a file input.
- [`document\config\yaml_parser_set_input_string`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L1013) — Set a string input.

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

| Arguments | Meaning and use |
| --- | --- |
| `arr`, `document`, `event`, `tab` | A parser, emitter, document or configuration node. TOML arr/tab belongs to its parsed document; YAML events/tokens have their own cleanup operations. |
| `idx`, `key`, `index`, `anchor` | A key name, array index or YAML node ID. Mapping joins key/value nodes, sequence receives an item, and anchor/tag supplies YAML metadata. |

- [`document\config\toml_array_at`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L351)
- [`document\config\toml_array_type`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L413)
- [`document\config\toml_bool_at`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L425)
- [`document\config\toml_double_at`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L451)
- [`document\config\toml_int_at`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L489)
- [`document\config\toml_key_exists`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L515)
- [`document\config\toml_raw_at`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L569)
- [`document\config\toml_string_at`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L688)
- [`document\config\toml_table_at`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L714)
- [`document\config\toml_timestamp_at`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L788)
- [`document\config\yaml_alias_event_initialize`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L459) — Create an ALIAS event.
- [`document\config\yaml_document_get_node`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L570) — Get a node of a YAML document.
- [`document\config\yaml_document_get_root_node`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L583) — Get the root of a YAML document node.
- [`document\config\yaml_get_max_nest_level`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L846) — Get the maximum depth of nesting.
- [`document\config\yaml_get_version`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L857) — Get the library version numbers.
- [`document\config\yaml_get_version_string`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L871) — Get the library version as a string.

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

| Arguments | Meaning and use |
| --- | --- |
| `emitter`, `document`, `event`, `token` | A parser, emitter, document or configuration node. TOML arr/tab belongs to its parsed document; YAML events/tokens have their own cleanup operations. |
| `value`, `length`, `output`, `size`, `size_written`, `file`, `handler`, `data` | A scalar value with its length and an output destination. For in-memory output, output/size supplies storage and size_written receives the byte count. |
| `style`, `canonical`, `encoding`, `indent`, `width`, `line_break`, `unicode` | YAML style, indentation, width, line breaks and implicit-tag/boundary flags. These control serialization while preserving the specified node values. |

- [`document\config\toml_set_memutil`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L675)
- [`document\config\yaml_document_add_mapping`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L472) — Create a MAPPING node and attach it to the document.
- [`document\config\yaml_document_add_scalar`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L486) — Create a SCALAR node and attach it to the document.
- [`document\config\yaml_document_add_sequence`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L502) — Create a SEQUENCE node and attach it to the document.
- [`document\config\yaml_document_delete`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L545) — Delete a YAML document and all its nodes.
- [`document\config\yaml_emitter_delete`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L640)
- [`document\config\yaml_emitter_dump`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L652) — Emit a YAML document.
- [`document\config\yaml_emitter_set_break`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L714) — Set the preferred line break.
- [`document\config\yaml_emitter_set_canonical`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L727) — Set if the output should be in the "canonical" format as in the YAML specification.
- [`document\config\yaml_emitter_set_encoding`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L740) — Set the output encoding.
- [`document\config\yaml_emitter_set_indent`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L753) — Set the indentation increment.
- [`document\config\yaml_emitter_set_output`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L766) — Set a generic output handler.
- [`document\config\yaml_emitter_set_output_file`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L780) — Set a file output.
- [`document\config\yaml_emitter_set_output_string`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L793) — Set a string output.
- [`document\config\yaml_emitter_set_unicode`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L808) — Set if unescaped non-ASCII characters are allowed.
- [`document\config\yaml_emitter_set_width`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L821) — Set the preferred line width. -1 means unlimited.
- [`document\config\yaml_event_delete`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L834) — Free any memory allocated for an event object.
- [`document\config\yaml_set_max_nest_level`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L1074) — Set the maximum depth of nesting.
- [`document\config\yaml_token_delete`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L1111) — Free any memory allocated for a token object.

<a id="purpose-structure"></a>
## Objects, arrays and resources

Traverse TOML tables and arrays within their parsed document. YAML sequence items and mapping pairs connect nodes; deleting the document releases those nodes.

| Arguments | Meaning and use |
| --- | --- |
| `event`, `tab`, `arr`, `emitter`, `document` | A parser, emitter, document or configuration node. TOML arr/tab belongs to its parsed document; YAML events/tokens have their own cleanup operations. |
| `key`, `anchor`, `tag`, `keyidx`, `mapping`, `sequence`, `item` | A key name, array index or YAML node ID. Mapping joins key/value nodes, sequence receives an item, and anchor/tag supplies YAML metadata. |
| `value`, `length` | A scalar value with its length and an output destination. For in-memory output, output/size supplies storage and size_written receives the byte count. |
| `implicit`, `style`, `encoding`, `plain_implicit`, `quoted_implicit`, `start_implicit`, `end_implicit` | YAML style, indentation, width, line breaks and implicit-tag/boundary flags. These control serialization while preserving the specified node values. |

- [`document\config\toml_array_in`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L364)
- [`document\config\toml_array_key`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L377)
- [`document\config\toml_array_kind`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L389)
- [`document\config\toml_array_nelem`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L401)
- [`document\config\toml_bool_in`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L438)
- [`document\config\toml_double_in`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L464)
- [`document\config\toml_free`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L477)
- [`document\config\toml_int_in`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L502)
- [`document\config\toml_key_in`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L528)
- [`document\config\toml_raw_in`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L582)
- [`document\config\toml_rtob`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L595)
- [`document\config\toml_rtod`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L608)
- [`document\config\toml_rtod_ex`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L621)
- [`document\config\toml_rtoi`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L636)
- [`document\config\toml_rtos`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L649)
- [`document\config\toml_rtots`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L662)
- [`document\config\toml_string_in`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L701)
- [`document\config\toml_table_in`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L727)
- [`document\config\toml_table_key`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L740)
- [`document\config\toml_table_narr`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L752)
- [`document\config\toml_table_nkval`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L764)
- [`document\config\toml_table_ntab`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L776)
- [`document\config\toml_timestamp_in`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L801)
- [`document\config\toml_ucs_to_utf8`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L814)
- [`document\config\toml_utf8_to_ucs`](../../docs/core_catalog/bindings/documents_tomlc99.lm3#L827)
- [`document\config\yaml_document_append_mapping_pair`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L516) — Add a pair of a key and a value to a MAPPING node.
- [`document\config\yaml_document_append_sequence_item`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L531) — Add an item to a SEQUENCE node.
- [`document\config\yaml_document_end_event_initialize`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L557) — Create the DOCUMENT-END event.
- [`document\config\yaml_document_initialize`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L595) — Create a YAML document.
- [`document\config\yaml_document_start_event_initialize`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L612) — Create the DOCUMENT-START event.
- [`document\config\yaml_emitter_close`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L628) — Finish a YAML stream.
- [`document\config\yaml_emitter_emit`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L665)
- [`document\config\yaml_emitter_flush`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L678) — Flush the accumulated characters to the output.
- [`document\config\yaml_emitter_initialize`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L690)
- [`document\config\yaml_emitter_open`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L702) — Start a YAML stream.
- [`document\config\yaml_mapping_end_event_initialize`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L882) — Create a MAPPING-END event.
- [`document\config\yaml_mapping_start_event_initialize`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L894) — Create a MAPPING-START event.
- [`document\config\yaml_scalar_event_initialize`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L1027) — Create a SCALAR event.
- [`document\config\yaml_sequence_end_event_initialize`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L1046) — Create a SEQUENCE-END event.
- [`document\config\yaml_sequence_start_event_initialize`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L1058) — Create a SEQUENCE-START event.
- [`document\config\yaml_stream_end_event_initialize`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L1086) — Create the STREAM-END event.
- [`document\config\yaml_stream_start_event_initialize`](../../docs/core_catalog/bindings/documents_libyaml.lm3#L1098) — Create the STREAM-START event.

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
