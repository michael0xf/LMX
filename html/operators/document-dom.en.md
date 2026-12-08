# DOM document trees

DOM document trees — the LibDOM library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\dom`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LibDOM | [Help](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L26473) | Build and inspect DOM objects with reference-counted strings and nodes. |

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

- [`document\dom\dom_hubbub_fragment_parser_create`](../../docs/core_catalog/bindings/document.lm2#L34430)

  Create a Hubbub parser instance for a document fragment

  **Result:** Error code

  **Call shape [`dom_hubbub_fragment_parser_create`](../../docs/core_catalog/bindings/document.lm2#L34430):**

  ```lm2
  document\dom\libdom\dom_hubbub_fragment_parser_create(input_params input_document input_parser input_fragment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parser.c:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.c&lang=en#line-877)

  Source: [parser.c:868](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.c#L868) · [parser.h:73](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3c8fe2ca89d9eb33).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_hubbub_parser_completed`](../../docs/core_catalog/bindings/document.lm2#L36654)

  Notify parser that datastream is empty

  **Result:** DOM_HUBBUB_OK                          on success,
  DOM_HUBBUB_HUBBUB_ERR | <hubbub_error> on underlaying parser failure
  DOMHUBBUB_UNKNOWN | <lwc_error>        on libwapcaplet failure

  **Call shape [`dom_hubbub_parser_completed`](../../docs/core_catalog/bindings/document.lm2#L36654):**

  ```lm2
  document\dom\libdom\dom_hubbub_parser_completed(input_parser)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parser.c:1039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.c&lang=en#line-1039)

  Source: [parser.c:1031](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.c#L1031) · [parser.h:90](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ab9d6a0f807683ea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_hubbub_parser_create`](../../docs/core_catalog/bindings/document.lm2#L34446)

  Create a Hubbub parser instance

  **Result:** Error code

  **Call shape [`dom_hubbub_parser_create`](../../docs/core_catalog/bindings/document.lm2#L34446):**

  ```lm2
  document\dom\libdom\dom_hubbub_parser_create(input_params input_parser input_document)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parser.c:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.c&lang=en#line-750)

  Source: [parser.c:741](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.c#L741) · [parser.h:68](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L68)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_22dd82d4acca2ccb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_hubbub_parser_destroy`](../../docs/core_catalog/bindings/document.lm2#L36663)

  Destroy a Hubbub parser instance

  **Call shape [`dom_hubbub_parser_destroy`](../../docs/core_catalog/bindings/document.lm2#L36663):**

  ```lm2
  document\dom\libdom\dom_hubbub_parser_destroy(input_parser)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parser.c:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.c&lang=en#line-997)

  Source: [parser.c:992](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.c#L992) · [parser.h:79](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L79)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0df3eae5fc69d9d3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_hubbub_parser_get_encoding`](../../docs/core_catalog/bindings/document.lm2#L34460)

  Retrieve the document's encoding

  **Result:** the encoding name

  **Call shape [`dom_hubbub_parser_get_encoding`](../../docs/core_catalog/bindings/document.lm2#L34460):**

  ```lm2
  document\dom\libdom\dom_hubbub_parser_get_encoding(input_parser input_source)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parser.c:1062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.c&lang=en#line-1062)

  Source: [parser.c:1055](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.c#L1055) · [parser.h:93](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L93)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_bf9fbe7b242b8392).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_hubbub_parser_insert_chunk`](../../docs/core_catalog/bindings/document.lm2#L34398)

  insert data into the parse stream but do not parse it

  **Call shape [`dom_hubbub_parser_insert_chunk`](../../docs/core_catalog/bindings/document.lm2#L34398):**

  ```lm2
  document\dom\libdom\dom_hubbub_parser_insert_chunk(input_parser input_data input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parser.c:982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.c&lang=en#line-982)

  Source: [parser.h:86](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L86) · [parser.h:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c371a6fadd00e001).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_hubbub_parser_parse_chunk`](../../docs/core_catalog/bindings/document.lm2#L34384)

  Parse a chunk of data

  **Result:** DOM_HUBBUB_OK on success,
  DOM_HUBBUB_HUBBUB_ERR | <hubbub_error> on failure

  **Call shape [`dom_hubbub_parser_parse_chunk`](../../docs/core_catalog/bindings/document.lm2#L34384):**

  ```lm2
  document\dom\libdom\dom_hubbub_parser_parse_chunk(input_parser input_data input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parser.c:1019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.c&lang=en#line-1019)

  Source: [parser.c:1010](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.c#L1010) · [parser.h:82](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b50c667beada9fea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_hubbub_parser_pause`](../../docs/core_catalog/bindings/document.lm2#L34412)

  Set the Parse pause state.

  **Result:** DOM_HUBBUB_OK on success,
  DOM_HUBBUB_HUBBUB_ERR | <hubbub_error> on failure

  **Call shape [`dom_hubbub_parser_pause`](../../docs/core_catalog/bindings/document.lm2#L34412):**

  ```lm2
  document\dom\libdom\dom_hubbub_parser_pause(input_parser input_pause)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parser.c:1079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.c&lang=en#line-1079)

  Source: [parser.h:97](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L97) · [parser.h:105](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/hubbub/parser.h#L105)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_20f78fe091e31cbc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_xml_parser_completed`](../../docs/core_catalog/bindings/document.lm2#L36751)

  Notify parser that datastream is empty

  **Result:** DOM_XML_OK on success, DOM_XML_EXTERNAL_ERR | expat error on failure

  This will force any remaining data through the parser

  **Call shape [`dom_xml_parser_completed`](../../docs/core_catalog/bindings/document.lm2#L36751):**

  ```lm2
  document\dom\libdom\dom_xml_parser_completed(input_parser)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [expat_xmlparser.c:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fxml%2Fexpat_xmlparser.c&lang=en#line-607)

  Source: [expat_xmlparser.c:598](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/expat_xmlparser.c#L598) · [xmlparser.h:31](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/xmlparser.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_76fc9df448c63c6b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_xml_parser_create`](../../docs/core_catalog/bindings/document.lm2#L27402)

  Create an XML parser instance

  **Result:** Pointer to instance, or NULL on memory exhaustion

  int_enc is ignored due to it being made of bees.

  **Call shape [`dom_xml_parser_create`](../../docs/core_catalog/bindings/document.lm2#L27402):**

  ```lm2
  document\dom\libdom\dom_xml_parser_create(input_enc input_int_enc input_msg input_mctx input_document)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [expat_xmlparser.c:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fxml%2Fexpat_xmlparser.c&lang=en#line-479)

  Source: [expat_xmlparser.c:466](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/expat_xmlparser.c#L466) · [xmlparser.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/xmlparser.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0540ac296697a9b0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_xml_parser_destroy`](../../docs/core_catalog/bindings/document.lm2#L36760)

  Destroy an XML parser instance

  **Call shape [`dom_xml_parser_destroy`](../../docs/core_catalog/bindings/document.lm2#L36760):**

  ```lm2
  document\dom\libdom\dom_xml_parser_destroy(input_parser)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [expat_xmlparser.c:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fxml%2Fexpat_xmlparser.c&lang=en#line-566)

  Source: [expat_xmlparser.c:560](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/expat_xmlparser.c#L560) · [xmlparser.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/xmlparser.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0b769c88be061e49).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_xml_parser_parse_chunk`](../../docs/core_catalog/bindings/document.lm2#L34637)

  Parse a chunk of data

  **Result:** DOM_XML_OK on success, DOM_XML_EXTERNAL_ERR | expat error on failure

  **Call shape [`dom_xml_parser_parse_chunk`](../../docs/core_catalog/bindings/document.lm2#L34637):**

  ```lm2
  document\dom\libdom\dom_xml_parser_parse_chunk(input_parser input_data input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [expat_xmlparser.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fxml%2Fexpat_xmlparser.c&lang=en#line-584)

  Source: [expat_xmlparser.c:575](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/expat_xmlparser.c#L575) · [xmlparser.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/bindings/xml/xmlparser.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_44c49a2d77b62056).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

<a id="purpose-attributes"></a>
## Attributes and namespaces

An attribute has a name, value and owning element. Namespace and type queries describe the attribute; token lists represent values such as a set of classes.

| Arguments | Meaning and use |
| --- | --- |
| `a`, `attr` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `value`, `result` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |

- [`document\dom\dom_attr_get_bool`](../../docs/core_catalog/bindings/document.lm2#L27576)

  Get the bool value of this attribute

  **Result:** DOM_NO_ERR on success,
  DOM_ATTR_WRONG_TYPE_ERR if the attribute node is not a bool
  attribute

  **Call shape [`dom_attr_get_bool`](../../docs/core_catalog/bindings/document.lm2#L27576):**

  ```lm2
  document\dom\libdom\dom_attr_get_bool(input_a input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [attr.c:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fattr.c&lang=en#line-341)

  Source: [attr.c:332](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/attr.c#L332) · [attr.h:142](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L142)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_26eda91c0dfe246a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_attr_get_integer`](../../docs/core_catalog/bindings/document.lm2#L27590)

  Get the integer value of this attribute

  **Result:** DOM_NO_ERR on success,
  DOM_ATTR_WRONG_TYPE_ERR if the attribute node is not a integer
  attribute

  **Call shape [`dom_attr_get_integer`](../../docs/core_catalog/bindings/document.lm2#L27590):**

  ```lm2
  document\dom\libdom\dom_attr_get_integer(input_a input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [attr.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fattr.c&lang=en#line-207)

  Source: [attr.c:198](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/attr.c#L198) · [attr.h:138](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3d8a68f74dfa1983).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_attr_get_name`](../../docs/core_catalog/bindings/document.lm2#L34679)

  **Call shape [`dom_attr_get_name`](../../docs/core_catalog/bindings/document.lm2#L34679):**

  ```lm2
  document\dom\libdom\dom_attr_get_name(input_attr input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [attr.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=en#line-53)

  Source: [attr.h:53](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e566f430eee3ffd6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_attr_get_schema_type_info`](../../docs/core_catalog/bindings/document.lm2#L34710)

  **Call shape [`dom_attr_get_schema_type_info`](../../docs/core_catalog/bindings/document.lm2#L34710):**

  ```lm2
  document\dom\libdom\dom_attr_get_schema_type_info(input_attr input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [attr.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=en#line-95)

  Source: [attr.h:95](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_95c13a912ab02a0f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_attr_get_short`](../../docs/core_catalog/bindings/document.lm2#L27604)

  Get the short value of this attribute

  **Result:** DOM_NO_ERR on success,
  DOM_ATTR_WRONG_TYPE_ERR if the attribute node is not a short
  attribute

  **Call shape [`dom_attr_get_short`](../../docs/core_catalog/bindings/document.lm2#L27604):**

  ```lm2
  document\dom\libdom\dom_attr_get_short(input_a input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [attr.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fattr.c&lang=en#line-274)

  Source: [attr.c:265](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/attr.c#L265) · [attr.h:140](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3c5182171d499ee1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_attr_get_specified`](../../docs/core_catalog/bindings/document.lm2#L34661)

  **Call shape [`dom_attr_get_specified`](../../docs/core_catalog/bindings/document.lm2#L34661):**

  ```lm2
  document\dom\libdom\dom_attr_get_specified(input_attr input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [attr.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=en#line-61)

  Source: [attr.h:61](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6862d2f09e1f662a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_attr_get_type`](../../docs/core_catalog/bindings/document.lm2#L36446)

  Following are our implementation specific APIs.

  **Result:** the type

  **Call shape [`dom_attr_get_type`](../../docs/core_catalog/bindings/document.lm2#L36446):**

  ```lm2
  document\dom\libdom\dom_attr_get_type(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [attr.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fattr.c&lang=en#line-193)

  Source: [attr.c:187](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/attr.c#L187) · [attr.h:113](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L113)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_122ba09db486eb7e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_attr_get_value`](../../docs/core_catalog/bindings/document.lm2#L34685)

  **Call shape [`dom_attr_get_value`](../../docs/core_catalog/bindings/document.lm2#L34685):**

  ```lm2
  document\dom\libdom\dom_attr_get_value(input_attr input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [attr.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=en#line-70)

  Source: [attr.h:70](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_db536aeacf2af203).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_attr_is_id`](../../docs/core_catalog/bindings/document.lm2#L34667)

  **Call shape [`dom_attr_is_id`](../../docs/core_catalog/bindings/document.lm2#L34667):**

  ```lm2
  document\dom\libdom\dom_attr_is_id(input_attr input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [attr.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=en#line-104)

  Source: [attr.h:104](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L104)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_091c9d78e3d5f3a2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_attr_mark_readonly`](../../docs/core_catalog/bindings/document.lm2#L36455)

  Make a attribute node readonly

  **Call shape [`dom_attr_mark_readonly`](../../docs/core_catalog/bindings/document.lm2#L36455):**

  ```lm2
  document\dom\libdom\dom_attr_mark_readonly(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [attr.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fattr.c&lang=en#line-404)

  Source: [attr.c:399](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/attr.c#L399) · [attr.h:144](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L144)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1845c03f8e4e9029).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_attr_set_bool`](../../docs/core_catalog/bindings/document.lm2#L27562)

  Set the bool value of this attribute

  **Result:** DOM_NO_ERR on success,
  DOM_ATTR_WRONG_TYPE_ERR if the attribute node is not a bool
  attribute,
  DOM_NO_MODIFICATION_ALLOWED_ERR if ::a is readonly

  **Call shape [`dom_attr_set_bool`](../../docs/core_catalog/bindings/document.lm2#L27562):**

  ```lm2
  document\dom\libdom\dom_attr_set_bool(input_a input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [attr.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fattr.c&lang=en#line-361)

  Source: [attr.c:351](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/attr.c#L351) · [attr.h:143](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L143)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9769bedb3c881030).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_attr_set_integer`](../../docs/core_catalog/bindings/document.lm2#L27619)

  Set the integer value of this attribute

  **Result:** DOM_NO_ERR on success,
  DOM_ATTR_WRONG_TYPE_ERR if the attribute node is not a integer
  attribute,
  DOM_NO_MODIFICATION_ALLOWED_ERR if ::a is readonly

  **Call shape [`dom_attr_set_integer`](../../docs/core_catalog/bindings/document.lm2#L27619):**

  ```lm2
  document\dom\libdom\dom_attr_set_integer(input_a input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [attr.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fattr.c&lang=en#line-227)

  Source: [attr.c:217](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/attr.c#L217) · [attr.h:139](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L139)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_492120e30e7467f5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_attr_set_short`](../../docs/core_catalog/bindings/document.lm2#L27634)

  Set the short value of this attribute

  **Result:** DOM_NO_ERR on success,
  DOM_ATTR_WRONG_TYPE_ERR if the attribute node is not a short
  attribute,
  DOM_NO_MODIFICATION_ALLOWED_ERR if ::a is readonly

  **Call shape [`dom_attr_set_short`](../../docs/core_catalog/bindings/document.lm2#L27634):**

  ```lm2
  document\dom\libdom\dom_attr_set_short(input_a input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [attr.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fattr.c&lang=en#line-294)

  Source: [attr.c:284](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/attr.c#L284) · [attr.h:141](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L141)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_06a654ef9aee50c1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_attr_set_value`](../../docs/core_catalog/bindings/document.lm2#L34649)

  **Call shape [`dom_attr_set_value`](../../docs/core_catalog/bindings/document.lm2#L34649):**

  ```lm2
  document\dom\libdom\dom_attr_set_value(input_attr input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [attr.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=en#line-78)

  Source: [attr.h:78](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/attr.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c632eba367b2900d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_namespace_finalise`](../../docs/core_catalog/bindings/document.lm2#L36391)

  Optional client-callable namespace cleanup function

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_namespace_finalise`](../../docs/core_catalog/bindings/document.lm2#L36391):**

  ```lm2
  document\dom\libdom\dom_namespace_finalise()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [namespace.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Futils%2Fnamespace.c&lang=en#line-85)

  Source: [namespace.c:80](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/utils/namespace.c#L80) · [dom.h:121](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/dom.h#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e1105d10562346f1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

<a id="purpose-strings"></a>
## Strings and collections

A DOM string stores bytes and uses reference counting. A collection exposes elements by index or name; string length and collection length measure different things.

| Arguments | Meaning and use |
| --- | --- |
| `node`, `ele`, `attr` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `value`, `result`, `name` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `str`, `s1`, `s2`, `source`, `len`, `ptr`, `chr`, `i1` | DOM strings and comparison/copy ranges. UTF-8 and substring operations use the units specified by each string method; ascii_only restricts case conversion to ASCII. |
| `list`, `col`, `index`, `name`, `length` | A collection, item index/name and length-result storage. Classes with n_classes is an array of the element’s class names. |

- [`document\dom\dom_html_collection_get_length`](../../docs/core_catalog/bindings/document.lm2#L28972)

  Get the length of this dom_html_collection

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_collection_get_length`](../../docs/core_catalog/bindings/document.lm2#L28972):**

  ```lm2
  document\dom\libdom\dom_html_collection_get_length(input_col input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_collection.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_collection.c&lang=en#line-116)

  Source: [html_collection.c:109](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_collection.c#L109) · [html_collection.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_collection.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e5ac8d8709e7ed8b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_collection_item`](../../docs/core_catalog/bindings/document.lm2#L28988)

  Get the node with certain index

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_collection_item`](../../docs/core_catalog/bindings/document.lm2#L28988):**

  ```lm2
  document\dom\libdom\dom_html_collection_item(input_col input_index input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_collection.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_collection.c&lang=en#line-160)

  Source: [html_collection.c:152](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_collection.c#L152) · [html_collection.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_collection.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8b80a3f693bf0f14).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_collection_named_item`](../../docs/core_catalog/bindings/document.lm2#L28958)

  Get the node in the collection according name

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_collection_named_item`](../../docs/core_catalog/bindings/document.lm2#L28958):**

  ```lm2
  document\dom\libdom\dom_html_collection_named_item(input_col input_name input_node)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_collection.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_collection.c&lang=en#line-212)

  Source: [html_collection.c:204](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_collection.c#L204) · [html_collection.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_collection.h#L22)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5771697c4bcef093).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_collection_ref`](../../docs/core_catalog/bindings/document.lm2#L36500)

  Claim a reference on this collection

  **Call shape [`dom_html_collection_ref`](../../docs/core_catalog/bindings/document.lm2#L36500):**

  ```lm2
  document\dom\libdom\dom_html_collection_ref(input_col)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_collection.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_collection.c&lang=en#line-292)

  Source: [html_collection.c:287](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_collection.c#L287) · [html_collection.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_collection.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a7deca7081003c9e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_collection_unref`](../../docs/core_catalog/bindings/document.lm2#L36506)

  Relese a reference on this collection

  **Call shape [`dom_html_collection_unref`](../../docs/core_catalog/bindings/document.lm2#L36506):**

  ```lm2
  document\dom\libdom\dom_html_collection_unref(input_col)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_collection.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_collection.c&lang=en#line-305)

  Source: [html_collection.c:300](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_collection.c#L300) · [html_collection.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_collection.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_be6f5ab1bcc698e1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_at`](../../docs/core_catalog/bindings/document.lm2#L34602)

  Get the UCS-4 character at position index, the index should be in [0, length), and length can be get by calling dom_string_length

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_string_at`](../../docs/core_catalog/bindings/document.lm2#L34602):**

  ```lm2
  document\dom\libdom\dom_string_at(input_str input_index input_ch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [string.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-493)

  Source: [string.c:486](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L486) · [string.h:81](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d1441c5225c1e03f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_byte_length`](../../docs/core_catalog/bindings/document.lm2#L36434)

  Get the byte length of this dom_string

  **Call shape [`dom_string_byte_length`](../../docs/core_catalog/bindings/document.lm2#L36434):**

  ```lm2
  document\dom\libdom\dom_string_byte_length(input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [string.c:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-910)

  Source: [string.c:906](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L906) · [string.h:78](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_faf6f2a2f9a6c60e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_caseless_isequal`](../../docs/core_catalog/bindings/document.lm2#L36405)

  Case insensitively compare two DOM strings

  **Result:** true if strings match, false otherwise

  **Call shape [`dom_string_caseless_isequal`](../../docs/core_catalog/bindings/document.lm2#L36405):**

  ```lm2
  document\dom\libdom\dom_string_caseless_isequal(input_s1 input_s2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [string.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-254)

  Source: [string.c:247](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L247) · [string.h:55](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f84968ec22e590a1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_caseless_lwc_isequal`](../../docs/core_catalog/bindings/document.lm2#L27512)

  Case insensitively compare DOM string and lwc_string

  **Result:** true if strings match, false otherwise

  Returns false if either are NULL.

  **Call shape [`dom_string_caseless_lwc_isequal`](../../docs/core_catalog/bindings/document.lm2#L27512):**

  ```lm2
  document\dom\libdom\dom_string_caseless_lwc_isequal(input_s1 input_s2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [string.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-344)

  Source: [string.c:335](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L335) · [string.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d6c081f872517652).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_concat`](../../docs/core_catalog/bindings/document.lm2#L34508)

  Concatenate two dom strings

  **Result:** DOM_NO_ERR on success, DOM_NO_MEM_ERR on memory exhaustion

  The returned string will be referenced. The client
  should dereference it once it has finished with it.

  **Call shape [`dom_string_concat`](../../docs/core_catalog/bindings/document.lm2#L34508):**

  ```lm2
  document\dom\libdom\dom_string_concat(input_s1 input_s2 input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [string.c:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-544)

  Source: [string.c:533](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L533) · [string.h:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_af30744b5e0f119f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_create`](../../docs/core_catalog/bindings/document.lm2#L27453)

  Create a DOM string from a string of characters

  **Result:** DOM_NO_ERR on success, DOM_NO_MEM_ERR on memory exhaustion

  The returned string will already be referenced, so there is no need
  to explicitly reference it.

  The string of characters passed in will be copied for use by the
  returned DOM string.

  **Call shape [`dom_string_create`](../../docs/core_catalog/bindings/document.lm2#L27453):**

  ```lm2
  document\dom\libdom\dom_string_create(input_ptr input_len input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [string.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-89)

  Source: [string.c:75](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L75) · [string.h:43](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cc2e0c17fd035f7c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_create_interned`](../../docs/core_catalog/bindings/document.lm2#L27464)

  Create an interned DOM string from a string of characters

  **Result:** DOM_NO_ERR on success, DOM_NO_MEM_ERR on memory exhaustion

  The returned string will already be referenced, so there is no need
  to explicitly reference it.

  The string of characters passed in will be copied for use by the
  returned DOM string.

  **Call shape [`dom_string_create_interned`](../../docs/core_catalog/bindings/document.lm2#L27464):**

  ```lm2
  document\dom\libdom\dom_string_create_interned(input_ptr input_len input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [string.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-137)

  Source: [string.c:123](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L123) · [string.h:46](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L46)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cdab38d0e4071443).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_data`](../../docs/core_catalog/bindings/document.lm2#L36424)

  Get the raw character data of the dom_string.

  **Result:** The C string pointer

  **Call shape [`dom_string_data`](../../docs/core_catalog/bindings/document.lm2#L36424):**

  ```lm2
  document\dom\libdom\dom_string_data(input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [string.c:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-896)

  Source: [string.c:887](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L887) · [string.h:71](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e3d8eec69efbb889).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_destroy`](../../docs/core_catalog/bindings/document.lm2#L36732)

  Destroy a DOM string

  **Call shape [`dom_string_destroy`](../../docs/core_catalog/bindings/document.lm2#L36732):**

  ```lm2
  document\dom\libdom\dom_string_destroy(input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [string.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-57)

  Source: [string.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L32) · [string.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_bc4cc39fb54a9833).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_hash`](../../docs/core_catalog/bindings/document.lm2#L36716)

  Calculate a hash value from a dom string

  **Result:** The hash value associated with the string

  **Call shape [`dom_string_hash`](../../docs/core_catalog/bindings/document.lm2#L36716):**

  ```lm2
  document\dom\libdom\dom_string_hash(input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [string.c:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-850)

  Source: [string.c:844](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L844) · [string.h:113](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L113)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d7c906152f506317).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_index`](../../docs/core_catalog/bindings/document.lm2#L34577)

  Get the index of the first occurrence of a character in a dom string

  **Result:** Character index of found character, or -1 if none found

  **Call shape [`dom_string_index`](../../docs/core_catalog/bindings/document.lm2#L34577):**

  ```lm2
  document\dom\libdom\dom_string_index(input_str input_chr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [string.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-391)

  Source: [string.c:384](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L384) · [string.h:63](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_07ca2307c14f2321).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_insert`](../../docs/core_catalog/bindings/document.lm2#L34528)

  Insert data into a dom string at the given location

  **Result:** DOM_NO_ERR          on success,
  DOM_NO_MEM_ERR      on memory exhaustion,
  DOM_INDEX_SIZE_ERR  if ::offset > len(::target).

  The returned string will have its reference count increased. The client
  should dereference it once it has finished with it.

  **Call shape [`dom_string_insert`](../../docs/core_catalog/bindings/document.lm2#L34528):**

  ```lm2
  document\dom\libdom\dom_string_insert(input_target input_source input_offset input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [string.c:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-661)

  Source: [string.c:647](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L647) · [string.h:95](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_113604229fad01e0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_intern`](../../docs/core_catalog/bindings/document.lm2#L34563)

  Obtain an interned representation of a dom string

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_string_intern`](../../docs/core_catalog/bindings/document.lm2#L34563):**

  ```lm2
  document\dom\libdom\dom_string_intern(input_str input_lwcstr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [string.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-173)

  Source: [string.c:166](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L166) · [string.h:49](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_95246c1e7b569256).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_isequal`](../../docs/core_catalog/bindings/document.lm2#L36413)

  Case sensitively compare two DOM strings

  **Result:** true if strings match, false otherwise

  **Call shape [`dom_string_isequal`](../../docs/core_catalog/bindings/document.lm2#L36413):**

  ```lm2
  document\dom\libdom\dom_string_isequal(input_s1 input_s2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [string.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-207)

  Source: [string.c:200](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L200) · [string.h:53](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_456e4765f59dd6fd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_length`](../../docs/core_catalog/bindings/document.lm2#L36723)

  Get the length, in characters, of a dom string

  **Result:** The length of the string, in characters

  **Call shape [`dom_string_length`](../../docs/core_catalog/bindings/document.lm2#L36723):**

  ```lm2
  document\dom\libdom\dom_string_length(input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [string.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-469)

  Source: [string.c:463](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L463) · [string.h:68](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L68)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5d0f532024de640c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_lwc_isequal`](../../docs/core_catalog/bindings/document.lm2#L27520)

  Case sensitively compare DOM string and lwc_string

  **Result:** true if strings match, false otherwise

  Returns false if either are NULL.

  **Call shape [`dom_string_lwc_isequal`](../../docs/core_catalog/bindings/document.lm2#L27520):**

  ```lm2
  document\dom\libdom\dom_string_lwc_isequal(input_s1 input_s2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [string.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-309)

  Source: [string.c:300](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L300) · [string.h:58](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f696c731d25c8f1e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_ref`](../../docs/core_catalog/bindings/document.lm2#L36705)

  Claim a reference on a DOM string

  **Call shape [`dom_string_ref`](../../docs/core_catalog/bindings/document.lm2#L36705):**

  ```lm2
  document\dom\libdom\dom_string_ref(input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [string.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=en#line-25)

  Source: [string.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L24) · [string.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_00e39f5757f8ffa0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_replace`](../../docs/core_catalog/bindings/document.lm2#L34549)

  Replace a section of a dom string

  **Result:** DOM_NO_ERR on success, DOM_NO_MEM_ERR on memory exhaustion.

  The returned string will have its reference count increased. The client
  should dereference it once it has finished with it.

  **Call shape [`dom_string_replace`](../../docs/core_catalog/bindings/document.lm2#L34549):**

  ```lm2
  document\dom\libdom\dom_string_replace(input_target input_source input_i1 input_i2 input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [string.c:754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-754)

  Source: [string.c:741](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L741) · [string.h:100](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L100)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e879e4f0e423a822).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_rindex`](../../docs/core_catalog/bindings/document.lm2#L34585)

  Get the index of the last occurrence of a character in a dom string

  **Result:** Character index of found character, or -1 if none found

  **Call shape [`dom_string_rindex`](../../docs/core_catalog/bindings/document.lm2#L34585):**

  ```lm2
  document\dom\libdom\dom_string_rindex(input_str input_chr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [string.c:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-428)

  Source: [string.c:421](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L421) · [string.h:65](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2777e29a91c328b2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_substr`](../../docs/core_catalog/bindings/document.lm2#L34621)

  Extract a substring from a dom string

  **Result:** DOM_NO_ERR on success, DOM_NO_MEM_ERR on memory exhaustion

  The returned string will have its reference count increased. The client
  should dereference it once it has finished with it.

  **Call shape [`dom_string_substr`](../../docs/core_catalog/bindings/document.lm2#L34621):**

  ```lm2
  document\dom\libdom\dom_string_substr(input_str input_i1 input_i2 input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [string.c:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-600)

  Source: [string.c:588](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L588) · [string.h:91](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_02a86612b8add1fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_tolower`](../../docs/core_catalog/bindings/document.lm2#L34476)

  Generate an lowercase version of the given string

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_string_tolower`](../../docs/core_catalog/bindings/document.lm2#L34476):**

  ```lm2
  document\dom\libdom\dom_string_tolower(input_source input_ascii_only input_lower)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [string.c:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-977)

  Source: [string.c:966](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L966) · [string.h:109](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L109)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0f06760317d0337b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_toupper`](../../docs/core_catalog/bindings/document.lm2#L34491)

  Generate an uppercase version of the given string

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_string_toupper`](../../docs/core_catalog/bindings/document.lm2#L34491):**

  ```lm2
  document\dom\libdom\dom_string_toupper(input_source input_ascii_only input_upper)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [string.c:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-931)

  Source: [string.c:920](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/core/string.c#L920) · [string.h:105](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L105)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_48bd23621b97dfda).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_string_unref`](../../docs/core_catalog/bindings/document.lm2#L36738)

  Release a reference on a DOM string

  **Call shape [`dom_string_unref`](../../docs/core_catalog/bindings/document.lm2#L36738):**

  ```lm2
  document\dom\libdom\dom_string_unref(input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [string.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=en#line-36)

  Source: [string.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L35) · [string.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/string.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_fa4f38dd0dab1857).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_tokenlist_add`](../../docs/core_catalog/bindings/document.lm2#L36311)

  **Call shape [`dom_tokenlist_add`](../../docs/core_catalog/bindings/document.lm2#L36311):**

  ```lm2
  document\dom\libdom\dom_tokenlist_add(input_list input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tokenlist.c:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Ftokenlist.c&lang=en#line-490)

  Source: [tokenlist.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/tokenlist.h#L39) · [string.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/string.c#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f3345fb6d84dfe3b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_tokenlist_contains`](../../docs/core_catalog/bindings/document.lm2#L36337)

  **Call shape [`dom_tokenlist_contains`](../../docs/core_catalog/bindings/document.lm2#L36337):**

  ```lm2
  document\dom\libdom\dom_tokenlist_contains(input_list input_value input_contains)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tokenlist.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Ftokenlist.c&lang=en#line-460)

  Source: [tokenlist.h:37](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/tokenlist.h#L37) · [string.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/string.c#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3e428d7161f9f2d4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_tokenlist_create`](../../docs/core_catalog/bindings/document.lm2#L35613)

  **Call shape [`dom_tokenlist_create`](../../docs/core_catalog/bindings/document.lm2#L35613):**

  ```lm2
  document\dom\libdom\dom_tokenlist_create(input_ele input_attr input_list)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tokenlist.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Ftokenlist.c&lang=en#line-284)

  Source: [tokenlist.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/tokenlist.h#L21) · [string.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/string.c#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9686a29f5088d874).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_tokenlist_get_length`](../../docs/core_catalog/bindings/document.lm2#L36349)

  **Call shape [`dom_tokenlist_get_length`](../../docs/core_catalog/bindings/document.lm2#L36349):**

  ```lm2
  document\dom\libdom\dom_tokenlist_get_length(input_list input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tokenlist.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Ftokenlist.c&lang=en#line-381)

  Source: [tokenlist.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/tokenlist.h#L23)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_83bfb8584b05765b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_tokenlist_get_value`](../../docs/core_catalog/bindings/document.lm2#L36299)

  **Call shape [`dom_tokenlist_get_value`](../../docs/core_catalog/bindings/document.lm2#L36299):**

  ```lm2
  document\dom\libdom\dom_tokenlist_get_value(input_list input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tokenlist.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Ftokenlist.c&lang=en#line-429)

  Source: [tokenlist.h:31](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/tokenlist.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b730f70316d7ff2d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_tokenlist_ref`](../../docs/core_catalog/bindings/document.lm2#L36838)

  **Call shape [`dom_tokenlist_ref`](../../docs/core_catalog/bindings/document.lm2#L36838):**

  ```lm2
  document\dom\libdom\dom_tokenlist_ref(input_list)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tokenlist.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Ftokenlist.c&lang=en#line-331)

  Source: [tokenlist.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/tokenlist.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_530eef5206da1e52).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_tokenlist_remove`](../../docs/core_catalog/bindings/document.lm2#L36317)

  **Call shape [`dom_tokenlist_remove`](../../docs/core_catalog/bindings/document.lm2#L36317):**

  ```lm2
  document\dom\libdom\dom_tokenlist_remove(input_list input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tokenlist.c:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Ftokenlist.c&lang=en#line-522)

  Source: [tokenlist.h:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/tokenlist.h#L41) · [string.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/string.c#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ac9ab0a116bb9364).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_tokenlist_set_value`](../../docs/core_catalog/bindings/document.lm2#L36323)

  **Call shape [`dom_tokenlist_set_value`](../../docs/core_catalog/bindings/document.lm2#L36323):**

  ```lm2
  document\dom\libdom\dom_tokenlist_set_value(input_list input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tokenlist.c:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Ftokenlist.c&lang=en#line-444)

  Source: [tokenlist.h:34](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/tokenlist.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d5388a42dd20bc23).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_tokenlist_unref`](../../docs/core_catalog/bindings/document.lm2#L36843)

  **Call shape [`dom_tokenlist_unref`](../../docs/core_catalog/bindings/document.lm2#L36843):**

  ```lm2
  document\dom\libdom\dom_tokenlist_unref(input_list)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tokenlist.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Ftokenlist.c&lang=en#line-344)

  Source: [tokenlist.h:19](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/core/tokenlist.h#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_14d39661644dd59e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

<a id="example-capi_faf6f2a2f9a6c60e"></a>
### Call template: `document\dom\dom_string_byte_length`

The DOM string containing ASCII LMX has byte length 3.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @document\dom\libdom\const_dom_string: str
        return: size_t
        run:
            return: document\dom\dom_string_byte_length(str)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `str` | Live dom_string created successfully from the three bytes L,M,X with an explicit length of 3. |

Conditions of this example:

- Keep the string reference live and release it with dom_string_unref after the call; byte count is distinct from character count.

The check expects the native result: `3`.

[LMX example](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lm2#L47) · [LMX test](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lm2#L60)

Test execution status: `NOT_RUN`.

<a id="purpose-events"></a>
## Events

A listener holds an event handler. Register it on a target for an event type and remove it when needed; dispatch invokes processing according to DOM event rules.

| Arguments | Meaning and use |
| --- | --- |
| `element`, `ele` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `namespace` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `listener`, `et`, `type`, `capture`, `event`, `namespace`, `evt`, `handler` | An event target, listener and event type. Capture selects the phase; handler receives the event and pw, while success receives dispatch’s result. |

- [`document\dom\dom_event_listener_create`](../../docs/core_catalog/bindings/document.lm2#L27498)

  Create an EventListener

  **Result:** DOM_NO_ERR on success, DOM_NO_MEM_ERR on memory exhaustion.

  **Call shape [`dom_event_listener_create`](../../docs/core_catalog/bindings/document.lm2#L27498):**

  ```lm2
  document\dom\libdom\dom_event_listener_create(input_handler input_pw input_listener)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [event_listener.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fevents%2Fevent_listener.c&lang=en#line-22)

  Source: [event_listener.c:13](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/events/event_listener.c#L13) · [event_listener.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/events/event_listener.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_536dc7fd13111ce2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: DOM event](https://en.wikipedia.org/wiki/DOM_event) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_event_listener_ref`](../../docs/core_catalog/bindings/document.lm2#L36465)

  Claim a new reference on the listener object

  **Call shape [`dom_event_listener_ref`](../../docs/core_catalog/bindings/document.lm2#L36465):**

  ```lm2
  document\dom\libdom\dom_event_listener_ref(input_listener)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [event_listener.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fevents%2Fevent_listener.c&lang=en#line-43)

  Source: [event_listener.c:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/events/event_listener.c#L38) · [event_listener.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/events/event_listener.h#L23)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c9fc7253b6267b89).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: DOM event](https://en.wikipedia.org/wiki/DOM_event) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_event_listener_unref`](../../docs/core_catalog/bindings/document.lm2#L36471)

  Release a reference on the listener object

  **Call shape [`dom_event_listener_unref`](../../docs/core_catalog/bindings/document.lm2#L36471):**

  ```lm2
  document\dom\libdom\dom_event_listener_unref(input_listener)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [event_listener.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fevents%2Fevent_listener.c&lang=en#line-53)

  Source: [event_listener.c:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/events/event_listener.c#L48) · [event_listener.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/events/event_listener.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_37f3be83ffb6c985).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: DOM event](https://en.wikipedia.org/wiki/DOM_event) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_event_target_add_event_listener`](../../docs/core_catalog/bindings/document.lm2#L27750)

  **Call shape [`dom_event_target_add_event_listener`](../../docs/core_catalog/bindings/document.lm2#L27750):**

  ```lm2
  document\dom\libdom\dom_event_target_add_event_listener(input_et input_type input_listener input_capture)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [event_target.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fevents%2Fevent_target.h&lang=en#line-48)

  Source: [event_target.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/events/event_target.h#L48) · [string.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/string.c#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cd975816a48092a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: DOM event](https://en.wikipedia.org/wiki/DOM_event) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_event_target_add_event_listener_ns`](../../docs/core_catalog/bindings/document.lm2#L27725)

  **Call shape [`dom_event_target_add_event_listener_ns`](../../docs/core_catalog/bindings/document.lm2#L27725):**

  ```lm2
  document\dom\libdom\dom_event_target_add_event_listener_ns(input_et input_namespace input_type input_listener input_capture)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [event_target.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fevents%2Fevent_target.h&lang=en#line-82)

  Source: [event_target.h:82](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/events/event_target.h#L82) · [string.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/string.c#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e055b1cdb3d84e96).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: DOM event](https://en.wikipedia.org/wiki/DOM_event) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_event_target_dispatch_event`](../../docs/core_catalog/bindings/document.lm2#L27772)

  **Call shape [`dom_event_target_dispatch_event`](../../docs/core_catalog/bindings/document.lm2#L27772):**

  ```lm2
  document\dom\libdom\dom_event_target_dispatch_event(input_et input_evt input_success)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [event_target.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fevents%2Fevent_target.h&lang=en#line-72)

  Source: [event_target.h:72](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/events/event_target.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_96ff3a9d04ae7e04).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: DOM event](https://en.wikipedia.org/wiki/DOM_event) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_event_target_remove_event_listener`](../../docs/core_catalog/bindings/document.lm2#L27758)

  **Call shape [`dom_event_target_remove_event_listener`](../../docs/core_catalog/bindings/document.lm2#L27758):**

  ```lm2
  document\dom\libdom\dom_event_target_remove_event_listener(input_et input_type input_listener input_capture)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [event_target.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fevents%2Fevent_target.h&lang=en#line-60)

  Source: [event_target.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/events/event_target.h#L60) · [string.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/string.c#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_292c257040ea58cb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: DOM event](https://en.wikipedia.org/wiki/DOM_event) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_event_target_remove_event_listener_ns`](../../docs/core_catalog/bindings/document.lm2#L27734)

  **Call shape [`dom_event_target_remove_event_listener_ns`](../../docs/core_catalog/bindings/document.lm2#L27734):**

  ```lm2
  document\dom\libdom\dom_event_target_remove_event_listener_ns(input_et input_namespace input_type input_listener input_capture)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [event_target.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fevents%2Fevent_target.h&lang=en#line-96)

  Source: [event_target.h:96](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/events/event_target.h#L96) · [string.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libdom/src/core/string.c#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_34c6d13115e62a69).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: DOM event](https://en.wikipedia.org/wiki/DOM_event) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_script_element_get_event`](../../docs/core_catalog/bindings/document.lm2#L32479)

  **Call shape [`dom_html_script_element_get_event`](../../docs/core_catalog/bindings/document.lm2#L32479):**

  ```lm2
  document\dom\libdom\dom_html_script_element_get_event(input_element input_event)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_script_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-190) · [macro body: html_script_element.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-152)

  Source: [html_script_element.h:57](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_50e8ebaebb4186e0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: DOM event](https://en.wikipedia.org/wiki/DOM_event) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_script_element_set_event`](../../docs/core_catalog/bindings/document.lm2#L32361)

  **Call shape [`dom_html_script_element_set_event`](../../docs/core_catalog/bindings/document.lm2#L32361):**

  ```lm2
  document\dom\libdom\dom_html_script_element_set_event(input_ele input_event)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_script_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-190) · [macro body: html_script_element.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-169)

  Source: [html_script_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_script_element.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_09a5bb87eae0c804).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: DOM event](https://en.wikipedia.org/wiki/DOM_event) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

[All operator groups](../operators.en.md)
