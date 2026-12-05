# DOM document trees

DOM document trees — the LibDOM library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\dom`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LibDOM | [Help](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L31754) | Build and inspect DOM objects with reference-counted strings and nodes. |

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

| Arguments | Meaning and use |
| --- | --- |
| `document` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `data` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `parser`, `data`, `params`, `len`, `source`, `length`, `fragment`, `pause` | The parser and an input-text chunk with its byte length; params/enc sets options and encoding, and fragment selects document-fragment construction. |

- [`document\dom\dom_hubbub_fragment_parser_create`](../../docs/core_catalog/bindings/document.lm2#L37365)
- [`document\dom\dom_hubbub_parser_completed`](../../docs/core_catalog/bindings/document.lm2#L37387)
- [`document\dom\dom_hubbub_parser_create`](../../docs/core_catalog/bindings/document.lm2#L37377)
- [`document\dom\dom_hubbub_parser_destroy`](../../docs/core_catalog/bindings/document.lm2#L37392)
- [`document\dom\dom_hubbub_parser_get_encoding`](../../docs/core_catalog/bindings/document.lm2#L37413)
- [`document\dom\dom_hubbub_parser_insert_chunk`](../../docs/core_catalog/bindings/document.lm2#L32434)
- [`document\dom\dom_hubbub_parser_parse_chunk`](../../docs/core_catalog/bindings/document.lm2#L32417)
- [`document\dom\dom_hubbub_parser_pause`](../../docs/core_catalog/bindings/document.lm2#L32071) — Set the Parse pause state.
- [`document\dom\dom_xml_parser_completed`](../../docs/core_catalog/bindings/document.lm2#L37397)
- [`document\dom\dom_xml_parser_create`](../../docs/core_catalog/bindings/document.lm2#L32369)
- [`document\dom\dom_xml_parser_destroy`](../../docs/core_catalog/bindings/document.lm2#L37402)
- [`document\dom\dom_xml_parser_parse_chunk`](../../docs/core_catalog/bindings/document.lm2#L32422)

<a id="purpose-attributes"></a>
## Attributes and namespaces

An attribute has a name, value and owning element. Namespace and type queries describe the attribute; token lists represent values such as a set of classes.

| Arguments | Meaning and use |
| --- | --- |
| `a`, `attr` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `value`, `result` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |

- [`document\dom\dom_attr_get_bool`](../../docs/core_catalog/bindings/document.lm2#L32960)
- [`document\dom\dom_attr_get_integer`](../../docs/core_catalog/bindings/document.lm2#L32965)
- [`document\dom\dom_attr_get_name`](../../docs/core_catalog/bindings/document.lm2#L33441)
- [`document\dom\dom_attr_get_schema_type_info`](../../docs/core_catalog/bindings/document.lm2#L33451)
- [`document\dom\dom_attr_get_short`](../../docs/core_catalog/bindings/document.lm2#L32970)
- [`document\dom\dom_attr_get_specified`](../../docs/core_catalog/bindings/document.lm2#L33456)
- [`document\dom\dom_attr_get_type`](../../docs/core_catalog/bindings/document.lm2#L32944)
- [`document\dom\dom_attr_get_value`](../../docs/core_catalog/bindings/document.lm2#L33461)
- [`document\dom\dom_attr_is_id`](../../docs/core_catalog/bindings/document.lm2#L33466)
- [`document\dom\dom_attr_mark_readonly`](../../docs/core_catalog/bindings/document.lm2#L32949)
- [`document\dom\dom_attr_set_bool`](../../docs/core_catalog/bindings/document.lm2#L31788)
- [`document\dom\dom_attr_set_integer`](../../docs/core_catalog/bindings/document.lm2#L32493)
- [`document\dom\dom_attr_set_short`](../../docs/core_catalog/bindings/document.lm2#L32906)
- [`document\dom\dom_attr_set_value`](../../docs/core_catalog/bindings/document.lm2#L33477)
- [`document\dom\dom_namespace_finalise`](../../docs/core_catalog/bindings/document.lm2#L32933)

<a id="purpose-strings"></a>
## Strings and collections

A DOM string stores bytes and uses reference counting. A collection exposes elements by index or name; string length and collection length measure different things.

| Arguments | Meaning and use |
| --- | --- |
| `node`, `ele`, `attr` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `value`, `result`, `name` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `str`, `s1`, `s2`, `source`, `len`, `ptr`, `chr`, `i1` | DOM strings and comparison/copy ranges. UTF-8 and substring operations use the units specified by each string method; ascii_only restricts case conversion to ASCII. |
| `list`, `col`, `index`, `name`, `length` | A collection, item index/name and length-result storage. Classes with n_classes is an array of the element’s class names. |

- [`document\dom\dom_html_collection_get_length`](../../docs/core_catalog/bindings/document.lm2#L33637)
- [`document\dom\dom_html_collection_item`](../../docs/core_catalog/bindings/document.lm2#L32820)
- [`document\dom\dom_html_collection_named_item`](../../docs/core_catalog/bindings/document.lm2#L33654)
- [`document\dom\dom_html_collection_ref`](../../docs/core_catalog/bindings/document.lm2#L33611)
- [`document\dom\dom_html_collection_unref`](../../docs/core_catalog/bindings/document.lm2#L33616)
- [`document\dom\dom_string_at`](../../docs/core_catalog/bindings/document.lm2#L32837)
- [`document\dom\dom_string_byte_length`](../../docs/core_catalog/bindings/document.lm2#L37486)
- [`document\dom\dom_string_caseless_isequal`](../../docs/core_catalog/bindings/document.lm2#L37437)
- [`document\dom\dom_string_caseless_lwc_isequal`](../../docs/core_catalog/bindings/document.lm2#L37442)
- [`document\dom\dom_string_concat`](../../docs/core_catalog/bindings/document.lm2#L37464)
- [`document\dom\dom_string_create`](../../docs/core_catalog/bindings/document.lm2#L32476)
- [`document\dom\dom_string_create_interned`](../../docs/core_catalog/bindings/document.lm2#L32481)
- [`document\dom\dom_string_data`](../../docs/core_catalog/bindings/document.lm2#L37491) — Get the raw character data of the dom_string.
- [`document\dom\dom_string_destroy`](../../docs/core_catalog/bindings/document.lm2#L37496)
- [`document\dom\dom_string_hash`](../../docs/core_catalog/bindings/document.lm2#L37501)
- [`document\dom\dom_string_index`](../../docs/core_catalog/bindings/document.lm2#L32724)
- [`document\dom\dom_string_insert`](../../docs/core_catalog/bindings/document.lm2#L32448)
- [`document\dom\dom_string_intern`](../../docs/core_catalog/bindings/document.lm2#L37527)
- [`document\dom\dom_string_isequal`](../../docs/core_catalog/bindings/document.lm2#L37447)
- [`document\dom\dom_string_length`](../../docs/core_catalog/bindings/document.lm2#L37506)
- [`document\dom\dom_string_lwc_isequal`](../../docs/core_catalog/bindings/document.lm2#L37452)
- [`document\dom\dom_string_ref`](../../docs/core_catalog/bindings/document.lm2#L37511)
- [`document\dom\dom_string_replace`](../../docs/core_catalog/bindings/document.lm2#L32463)
- [`document\dom\dom_string_rindex`](../../docs/core_catalog/bindings/document.lm2#L32729)
- [`document\dom\dom_string_substr`](../../docs/core_catalog/bindings/document.lm2#L32894)
- [`document\dom\dom_string_tolower`](../../docs/core_catalog/bindings/document.lm2#L32118)
- [`document\dom\dom_string_toupper`](../../docs/core_catalog/bindings/document.lm2#L32130)
- [`document\dom\dom_string_unref`](../../docs/core_catalog/bindings/document.lm2#L37516)
- [`document\dom\dom_tokenlist_add`](../../docs/core_catalog/bindings/document.lm2#L36601)
- [`document\dom\dom_tokenlist_contains`](../../docs/core_catalog/bindings/document.lm2#L36628)
- [`document\dom\dom_tokenlist_create`](../../docs/core_catalog/bindings/document.lm2#L34267)
- [`document\dom\dom_tokenlist_get_length`](../../docs/core_catalog/bindings/document.lm2#L36590)
- [`document\dom\dom_tokenlist_get_value`](../../docs/core_catalog/bindings/document.lm2#L36606)
- [`document\dom\dom_tokenlist_ref`](../../docs/core_catalog/bindings/document.lm2#L36569)
- [`document\dom\dom_tokenlist_remove`](../../docs/core_catalog/bindings/document.lm2#L36611)
- [`document\dom\dom_tokenlist_set_value`](../../docs/core_catalog/bindings/document.lm2#L36616)
- [`document\dom\dom_tokenlist_unref`](../../docs/core_catalog/bindings/document.lm2#L36574)

<a id="example-capi_faf6f2a2f9a6c60e"></a>
### Example: `document\dom\dom_string_byte_length`

The DOM string containing ASCII LMX has byte length 3.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: document\dom\libdom\prepared\dom_string_byte_length(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `str` | Live dom_string created successfully from the three bytes L,M,X with an explicit length of 3. |

Conditions of this example:

- Keep the string reference live and release it with dom_string_unref after the call; byte count is distinct from character count.

The example check expects: `3`.

[LMX example](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lmx#L46) · [LMX test](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lmx#L62)

<a id="purpose-events"></a>
## Events

A listener holds an event handler. Register it on a target for an event type and remove it when needed; dispatch invokes processing according to DOM event rules.

| Arguments | Meaning and use |
| --- | --- |
| `element`, `ele` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `namespace` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `listener`, `et`, `type`, `capture`, `event`, `namespace`, `evt`, `handler` | An event target, listener and event type. Capture selects the phase; handler receives the event and pw, while success receives dispatch’s result. |

- [`document\dom\dom_event_listener_create`](../../docs/core_catalog/bindings/document.lm2#L31762)
- [`document\dom\dom_event_listener_ref`](../../docs/core_catalog/bindings/document.lm2#L36638)
- [`document\dom\dom_event_listener_unref`](../../docs/core_catalog/bindings/document.lm2#L36643)
- [`document\dom\dom_event_target_add_event_listener`](../../docs/core_catalog/bindings/document.lm2#L32349)
- [`document\dom\dom_event_target_add_event_listener_ns`](../../docs/core_catalog/bindings/document.lm2#L32399)
- [`document\dom\dom_event_target_dispatch_event`](../../docs/core_catalog/bindings/document.lm2#L36126)
- [`document\dom\dom_event_target_remove_event_listener`](../../docs/core_catalog/bindings/document.lm2#L32354)
- [`document\dom\dom_event_target_remove_event_listener_ns`](../../docs/core_catalog/bindings/document.lm2#L32404)
- [`document\dom\dom_html_script_element_get_event`](../../docs/core_catalog/bindings/document.lm2#L35477)
- [`document\dom\dom_html_script_element_set_event`](../../docs/core_catalog/bindings/document.lm2#L34554)

[All operator groups](../operators.en.md)
