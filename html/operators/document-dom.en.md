# DOM document trees

DOM document trees — the LibDOM library.

[All operator groups](../operators.en.md)

Group: `document\dom`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LibDOM | [Help](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lmx) | [Adapters](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3) | Build and inspect DOM objects with reference-counted strings and nodes. |

## Operations by purpose

| Section | Operations |
| --- | ---: |
| [Documents and page structure](document-dom--document.en.md) | 122 |
| [Nodes and elements](document-dom--nodes.en.md) | 153 |
| [Forms and input controls](document-dom--forms.en.md) | 141 |
| [Tables](document-dom--tables.en.md) | 103 |
| [Links, images and embedded objects](document-dom--links-media.en.md) | 197 |

## Contents

- [Tree construction from text](#purpose-parsing)
- [Attributes and namespaces](#purpose-attributes)
- [Strings and collections](#purpose-strings)
- [Events](#purpose-events)

<a id="purpose-parsing"></a>
## Tree construction from text

A streaming parser consumes HTML or XML chunks and builds a DOM document. Signal completion after the last chunk; the document and parser context have separate lifetimes.

- `document\dom\dom_hubbub_fragment_parser_create`
- `document\dom\dom_hubbub_parser_completed`
- `document\dom\dom_hubbub_parser_create`
- `document\dom\dom_hubbub_parser_destroy`
- `document\dom\dom_hubbub_parser_get_encoding`
- `document\dom\dom_hubbub_parser_insert_chunk`
- `document\dom\dom_hubbub_parser_parse_chunk`
- `document\dom\dom_hubbub_parser_pause` — Set the Parse pause state.
- `document\dom\dom_xml_parser_completed`
- `document\dom\dom_xml_parser_create`
- `document\dom\dom_xml_parser_destroy`
- `document\dom\dom_xml_parser_parse_chunk`

<a id="purpose-attributes"></a>
## Attributes and namespaces

An attribute has a name, value and owning element. Namespace and type queries describe the attribute; token lists represent values such as a set of classes.

- `document\dom\dom_attr_get_bool`
- `document\dom\dom_attr_get_integer`
- `document\dom\dom_attr_get_name`
- `document\dom\dom_attr_get_schema_type_info`
- `document\dom\dom_attr_get_short`
- `document\dom\dom_attr_get_specified`
- `document\dom\dom_attr_get_type`
- `document\dom\dom_attr_get_value`
- `document\dom\dom_attr_is_id`
- `document\dom\dom_attr_mark_readonly`
- `document\dom\dom_attr_set_bool`
- `document\dom\dom_attr_set_integer`
- `document\dom\dom_attr_set_short`
- `document\dom\dom_attr_set_value`
- `document\dom\dom_namespace_finalise`

<a id="purpose-strings"></a>
## Strings and collections

A DOM string stores bytes and uses reference counting. A collection exposes elements by index or name; string length and collection length measure different things.

- `document\dom\dom_html_collection_get_length`
- `document\dom\dom_html_collection_item`
- `document\dom\dom_html_collection_named_item`
- `document\dom\dom_html_collection_ref`
- `document\dom\dom_html_collection_unref`
- `document\dom\dom_string_at`
- `document\dom\dom_string_byte_length`
- `document\dom\dom_string_caseless_isequal`
- `document\dom\dom_string_caseless_lwc_isequal`
- `document\dom\dom_string_concat`
- `document\dom\dom_string_create`
- `document\dom\dom_string_create_interned`
- `document\dom\dom_string_data` — Get the raw character data of the dom_string.
- `document\dom\dom_string_destroy`
- `document\dom\dom_string_hash`
- `document\dom\dom_string_index`
- `document\dom\dom_string_insert`
- `document\dom\dom_string_intern`
- `document\dom\dom_string_isequal`
- `document\dom\dom_string_length`
- `document\dom\dom_string_lwc_isequal`
- `document\dom\dom_string_ref`
- `document\dom\dom_string_replace`
- `document\dom\dom_string_rindex`
- `document\dom\dom_string_substr`
- `document\dom\dom_string_tolower`
- `document\dom\dom_string_toupper`
- `document\dom\dom_string_unref`
- `document\dom\dom_tokenlist_add`
- `document\dom\dom_tokenlist_contains`
- `document\dom\dom_tokenlist_create`
- `document\dom\dom_tokenlist_get_length`
- `document\dom\dom_tokenlist_get_value`
- `document\dom\dom_tokenlist_ref`
- `document\dom\dom_tokenlist_remove`
- `document\dom\dom_tokenlist_set_value`
- `document\dom\dom_tokenlist_unref`

<a id="example-capi_faf6f2a2f9a6c60e"></a>
### Example: `document\dom\dom_string_byte_length`

The DOM string containing ASCII LMX has byte length 3.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_netsurf_extra_libdom\capi_faf6f2a2f9a6c60e(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `str` | Live dom_string created successfully from the three bytes L,M,X with an explicit length of 3. |

Conditions of this example:

- Keep the string reference live and release it with dom_string_unref after the call; byte count is distinct from character count.

The example check expects: `3`.

[LMX example](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lmx#L44) · [LMX test](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lmx#L61)

<a id="purpose-events"></a>
## Events

A listener holds an event handler. Register it on a target for an event type and remove it when needed; dispatch invokes processing according to DOM event rules.

- `document\dom\dom_event_listener_create`
- `document\dom\dom_event_listener_ref`
- `document\dom\dom_event_listener_unref`
- `document\dom\dom_event_target_add_event_listener`
- `document\dom\dom_event_target_add_event_listener_ns`
- `document\dom\dom_event_target_dispatch_event`
- `document\dom\dom_event_target_remove_event_listener`
- `document\dom\dom_event_target_remove_event_listener_ns`
- `document\dom\dom_html_script_element_get_event`
- `document\dom\dom_html_script_element_set_event`

[All operator groups](../operators.en.md)
