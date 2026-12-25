# DOM document trees

DOM document trees — the LibDOM library.

[All operator groups](../operators.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document.dom`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LibDOM | [Help](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lm2) · [Example](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L26491) | Build and inspect DOM objects with reference-counted strings and nodes. |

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

- [`document.dom\dom_hubbub_fragment_parser_create`](../../docs/core_catalog/bindings/document.lm2#L33569)

  Create a Hubbub parser instance for a document fragment

  **Result:** Error code

  **Call shape [`dom_hubbub_fragment_parser_create`](../../docs/core_catalog/bindings/document.lm2#L33569):**

  ```lm2
  document.dom\libdom\dom_hubbub_fragment_parser_create(input_params input_document input_parser input_fragment)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create a Hubbub parser instance

  </details>

  **C implementation:** [parser.c:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.c&lang=en#line-877)

  Source: [parser.c:868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.c&lang=en#line-868) · [parser.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.h&lang=en#line-73) · [LMX adapter: document.lm2:33556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33556)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3c8fe2ca89d9eb33).

  <a id="reading-method-capi_3c8fe2ca89d9eb33"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_hubbub_parser_completed`](../../docs/core_catalog/bindings/document.lm2#L35845)

  Notify parser that datastream is empty

  **Result:** DOM_HUBBUB_OK                          on success,
  DOM_HUBBUB_HUBBUB_ERR | <hubbub_error> on underlaying parser failure
  DOMHUBBUB_UNKNOWN | <lwc_error>        on libwapcaplet failure

  **Call shape [`dom_hubbub_parser_completed`](../../docs/core_catalog/bindings/document.lm2#L35845):**

  ```lm2
  document.dom\libdom\dom_hubbub_parser_completed(input_parser)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Notify the parser to complete parsing

  </details>

  **C implementation:** [parser.c:1039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.c&lang=en#line-1039)

  Source: [parser.c:1031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.c&lang=en#line-1031) · [parser.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.h&lang=en#line-90) · [LMX adapter: document.lm2:35837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35837)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ab9d6a0f807683ea).

  <a id="reading-method-capi_ab9d6a0f807683ea"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_hubbub_parser_create`](../../docs/core_catalog/bindings/document.lm2#L33585)

  Create a Hubbub parser instance

  **Result:** Error code

  **Call shape [`dom_hubbub_parser_create`](../../docs/core_catalog/bindings/document.lm2#L33585):**

  ```lm2
  document.dom\libdom\dom_hubbub_parser_create(input_params input_parser input_document)
  ```

  **C implementation:** [parser.c:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.c&lang=en#line-750)

  Source: [parser.c:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.c&lang=en#line-741) · [parser.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.h&lang=en#line-68) · [LMX adapter: document.lm2:33574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33574)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_22dd82d4acca2ccb).

  <a id="reading-method-capi_22dd82d4acca2ccb"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_hubbub_parser_destroy`](../../docs/core_catalog/bindings/document.lm2#L35854)

  Destroy a Hubbub parser instance

  **Call shape [`dom_hubbub_parser_destroy`](../../docs/core_catalog/bindings/document.lm2#L35854):**

  ```lm2
  document.dom\libdom\dom_hubbub_parser_destroy(input_parser)
  ```

  **C implementation:** [parser.c:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.c&lang=en#line-997)

  Source: [parser.c:992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.c&lang=en#line-992) · [parser.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.h&lang=en#line-79) · [LMX adapter: document.lm2:35849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35849)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0df3eae5fc69d9d3).

  <a id="reading-method-capi_0df3eae5fc69d9d3"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_hubbub_parser_get_encoding`](../../docs/core_catalog/bindings/document.lm2#L33599)

  Retrieve the document's encoding

  **Result:** the encoding name

  **Call shape [`dom_hubbub_parser_get_encoding`](../../docs/core_catalog/bindings/document.lm2#L33599):**

  ```lm2
  document.dom\libdom\dom_hubbub_parser_get_encoding(input_parser input_source)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Retrieve the encoding

  </details>

  **C implementation:** [parser.c:1062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.c&lang=en#line-1062)

  Source: [parser.c:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.c&lang=en#line-1055) · [parser.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.h&lang=en#line-93) · [LMX adapter: document.lm2:33590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33590)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_bf9fbe7b242b8392).

  <a id="reading-method-capi_bf9fbe7b242b8392"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_hubbub_parser_insert_chunk`](../../docs/core_catalog/bindings/document.lm2#L33537)

  insert data into the parse stream but do not parse it

  **Call shape [`dom_hubbub_parser_insert_chunk`](../../docs/core_catalog/bindings/document.lm2#L33537):**

  ```lm2
  document.dom\libdom\dom_hubbub_parser_insert_chunk(input_parser input_data input_length)
  ```

  **C implementation:** [parser.c:982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.c&lang=en#line-982)

  Source: [parser.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.h&lang=en#line-86) · [LMX adapter: document.lm2:33527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33527) · [parser.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.h&lang=en#line-87) · [LMX adapter: document.lm2:33527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33527)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c371a6fadd00e001).

  <a id="reading-method-capi_c371a6fadd00e001"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_hubbub_parser_parse_chunk`](../../docs/core_catalog/bindings/document.lm2#L33523)

  Parse a chunk of data

  **Result:** DOM_HUBBUB_OK on success,
  DOM_HUBBUB_HUBBUB_ERR | <hubbub_error> on failure

  **Call shape [`dom_hubbub_parser_parse_chunk`](../../docs/core_catalog/bindings/document.lm2#L33523):**

  ```lm2
  document.dom\libdom\dom_hubbub_parser_parse_chunk(input_parser input_data input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parse data with Hubbub parser

  </details>

  **C implementation:** [parser.c:1019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.c&lang=en#line-1019)

  Source: [parser.c:1010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.c&lang=en#line-1010) · [parser.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.h&lang=en#line-82) · [LMX adapter: document.lm2:33512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33512)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b50c667beada9fea).

  <a id="reading-method-capi_b50c667beada9fea"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_hubbub_parser_pause`](../../docs/core_catalog/bindings/document.lm2#L33551)

  Set the Parse pause state.

  **Result:** DOM_HUBBUB_OK on success,
  DOM_HUBBUB_HUBBUB_ERR | <hubbub_error> on failure

  **Call shape [`dom_hubbub_parser_pause`](../../docs/core_catalog/bindings/document.lm2#L33551):**

  ```lm2
  document.dom\libdom\dom_hubbub_parser_pause(input_parser input_pause)
  ```

  **C implementation:** [parser.c:1079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.c&lang=en#line-1079)

  Source: [parser.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.h&lang=en#line-97) · [LMX adapter: document.lm2:33542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33542) · [parser.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fhubbub%2Fparser.h&lang=en#line-105) · [LMX adapter: document.lm2:33542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33542)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_20f78fe091e31cbc).

  <a id="reading-method-capi_20f78fe091e31cbc"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_xml_parser_completed`](../../docs/core_catalog/bindings/document.lm2#L35942)

  Notify parser that datastream is empty

  **Result:** DOM_XML_OK on success, DOM_XML_EXTERNAL_ERR | expat error on failure

  This will force any remaining data through the parser

  **Call shape [`dom_xml_parser_completed`](../../docs/core_catalog/bindings/document.lm2#L35942):**

  ```lm2
  document.dom\libdom\dom_xml_parser_completed(input_parser)
  ```

  <a id="worked-capi_76fc9df448c63c6b"></a>
  **LMX example · `dom_xml_parser_completed`**

  Collect the inputs of `dom_xml_parser_completed` in one method description.

  ```lm2
  ReadDomXmlParserCompleted:
      parser :@document.dom\libdom\dom_xml_parser
      return: document.dom\libdom\dom_xml_error
      run:
          return: document.dom\libdom\dom_xml_parser_completed(parser)
  ```

  Calling `run` yields a `dom_xml_error` value that another method of the same input type can receive.

  **C implementation:** [expat_xmlparser.c:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fxml%2Fexpat_xmlparser.c&lang=en#line-607)

  Source: [expat_xmlparser.c:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fxml%2Fexpat_xmlparser.c&lang=en#line-598) · [xmlparser.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fxml%2Fxmlparser.h&lang=en#line-31) · [LMX adapter: document.lm2:35934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35934)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_76fc9df448c63c6b).

  <a id="reading-method-capi_76fc9df448c63c6b"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_xml_parser_create`](../../docs/core_catalog/bindings/document.lm2#L26528)

  Create an XML parser instance

  **Result:** Pointer to instance, or NULL on memory exhaustion

  int_enc is ignored due to it being made of bees.

  **Call shape [`dom_xml_parser_create`](../../docs/core_catalog/bindings/document.lm2#L26528):**

  ```lm2
  document.dom\libdom\dom_xml_parser_create(input_enc input_int_enc input_msg input_mctx input_document)
  ```

  **C implementation:** [expat_xmlparser.c:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fxml%2Fexpat_xmlparser.c&lang=en#line-479)

  Source: [expat_xmlparser.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fxml%2Fexpat_xmlparser.c&lang=en#line-466) · [xmlparser.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fxml%2Fxmlparser.h&lang=en#line-20) · [LMX adapter: document.lm2:26514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26514)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0540ac296697a9b0).

  <a id="reading-method-capi_0540ac296697a9b0"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_xml_parser_destroy`](../../docs/core_catalog/bindings/document.lm2#L35951)

  Destroy an XML parser instance

  **Call shape [`dom_xml_parser_destroy`](../../docs/core_catalog/bindings/document.lm2#L35951):**

  ```lm2
  document.dom\libdom\dom_xml_parser_destroy(input_parser)
  ```

  **C implementation:** [expat_xmlparser.c:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fxml%2Fexpat_xmlparser.c&lang=en#line-566)

  Source: [expat_xmlparser.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fxml%2Fexpat_xmlparser.c&lang=en#line-560) · [xmlparser.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fxml%2Fxmlparser.h&lang=en#line-24) · [LMX adapter: document.lm2:35946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35946)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0b769c88be061e49).

  <a id="reading-method-capi_0b769c88be061e49"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_xml_parser_parse_chunk`](../../docs/core_catalog/bindings/document.lm2#L33771)

  Parse a chunk of data

  **Result:** DOM_XML_OK on success, DOM_XML_EXTERNAL_ERR | expat error on failure

  **Call shape [`dom_xml_parser_parse_chunk`](../../docs/core_catalog/bindings/document.lm2#L33771):**

  ```lm2
  document.dom\libdom\dom_xml_parser_parse_chunk(input_parser input_data input_len)
  ```

  **C implementation:** [expat_xmlparser.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fxml%2Fexpat_xmlparser.c&lang=en#line-584)

  Source: [expat_xmlparser.c:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fxml%2Fexpat_xmlparser.c&lang=en#line-575) · [xmlparser.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fbindings%2Fxml%2Fxmlparser.h&lang=en#line-27) · [LMX adapter: document.lm2:33760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33760)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_44c49a2d77b62056).

  <a id="reading-method-capi_44c49a2d77b62056"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

<a id="purpose-attributes"></a>
## Attributes and namespaces

An attribute has a name, value and owning element. Namespace and type queries describe the attribute; token lists represent values such as a set of classes.

| Arguments | Meaning and use |
| --- | --- |
| `a`, `attr` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `value`, `result` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |

- [`document.dom\dom_attr_get_bool`](../../docs/core_catalog/bindings/document.lm2#L26702)

  Get the bool value of this attribute

  **Result:** DOM_NO_ERR on success,
  DOM_ATTR_WRONG_TYPE_ERR if the attribute node is not a bool
  attribute

  **Call shape [`dom_attr_get_bool`](../../docs/core_catalog/bindings/document.lm2#L26702):**

  ```lm2
  document.dom\libdom\dom_attr_get_bool(input_a input_value)
  ```

  **C implementation:** [attr.c:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fattr.c&lang=en#line-341)

  Source: [attr.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fattr.c&lang=en#line-332) · [attr.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=en#line-142) · [LMX adapter: document.lm2:26693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26693)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_26eda91c0dfe246a).

  <a id="reading-method-capi_26eda91c0dfe246a"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_attr_get_integer`](../../docs/core_catalog/bindings/document.lm2#L26716)

  Get the integer value of this attribute

  **Result:** DOM_NO_ERR on success,
  DOM_ATTR_WRONG_TYPE_ERR if the attribute node is not a integer
  attribute

  **Call shape [`dom_attr_get_integer`](../../docs/core_catalog/bindings/document.lm2#L26716):**

  ```lm2
  document.dom\libdom\dom_attr_get_integer(input_a input_value)
  ```

  **C implementation:** [attr.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fattr.c&lang=en#line-207)

  Source: [attr.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fattr.c&lang=en#line-198) · [attr.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=en#line-138) · [LMX adapter: document.lm2:26707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26707)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3d8a68f74dfa1983).

  <a id="reading-method-capi_3d8a68f74dfa1983"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_attr_get_name`](../../docs/core_catalog/bindings/document.lm2#L33817)

  **Call shape [`dom_attr_get_name`](../../docs/core_catalog/bindings/document.lm2#L33817):**

  ```lm2
  document.dom\libdom\dom_attr_get_name(input_attr input_result)
  ```

  **Implementation in header:** [attr.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=en#line-53) · [LMX adapter: document.lm2:33809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33809)

  Source: [attr.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=en#line-53) · [LMX adapter: document.lm2:33809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33809)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e566f430eee3ffd6).

  <a id="reading-method-capi_e566f430eee3ffd6"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_attr_get_schema_type_info`](../../docs/core_catalog/bindings/document.lm2#L33851)

  **Call shape [`dom_attr_get_schema_type_info`](../../docs/core_catalog/bindings/document.lm2#L33851):**

  ```lm2
  document.dom\libdom\dom_attr_get_schema_type_info(input_attr input_result)
  ```

  **Implementation in header:** [attr.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=en#line-95) · [LMX adapter: document.lm2:33843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33843)

  Source: [attr.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=en#line-95) · [LMX adapter: document.lm2:33843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33843)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_95c13a912ab02a0f).

  <a id="reading-method-capi_95c13a912ab02a0f"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_attr_get_short`](../../docs/core_catalog/bindings/document.lm2#L26730)

  Get the short value of this attribute

  **Result:** DOM_NO_ERR on success,
  DOM_ATTR_WRONG_TYPE_ERR if the attribute node is not a short
  attribute

  **Call shape [`dom_attr_get_short`](../../docs/core_catalog/bindings/document.lm2#L26730):**

  ```lm2
  document.dom\libdom\dom_attr_get_short(input_a input_value)
  ```

  **C implementation:** [attr.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fattr.c&lang=en#line-274)

  Source: [attr.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fattr.c&lang=en#line-265) · [attr.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=en#line-140) · [LMX adapter: document.lm2:26721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26721)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3c5182171d499ee1).

  <a id="reading-method-capi_3c5182171d499ee1"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_attr_get_specified`](../../docs/core_catalog/bindings/document.lm2#L33797)

  **Call shape [`dom_attr_get_specified`](../../docs/core_catalog/bindings/document.lm2#L33797):**

  ```lm2
  document.dom\libdom\dom_attr_get_specified(input_attr input_result)
  ```

  **Implementation in header:** [attr.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=en#line-61) · [LMX adapter: document.lm2:33789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33789)

  Source: [attr.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=en#line-61) · [LMX adapter: document.lm2:33789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33789)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6862d2f09e1f662a).

  <a id="reading-method-capi_6862d2f09e1f662a"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_attr_get_type`](../../docs/core_catalog/bindings/document.lm2#L35637)

  Following are our implementation specific APIs.

  **Result:** the type

  **Call shape [`dom_attr_get_type`](../../docs/core_catalog/bindings/document.lm2#L35637):**

  ```lm2
  document.dom\libdom\dom_attr_get_type(input_a)
  ```

  <a id="worked-capi_122ba09db486eb7e"></a>
  **LMX example · `dom_attr_get_type`**

  Collect the inputs of `dom_attr_get_type` in one method description.

  ```lm2
  ReadDomAttrGetType:
      a :@document.dom\libdom\dom_attr
      return: document.dom\libdom\dom_attr_type
      run:
          return: document.dom\libdom\dom_attr_get_type(a)
  ```

  Calling `run` yields a `dom_attr_type` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  These APIs are defined for the purpose that there are some attributes in
  HTML and other DOM module whose type is not DOMString, but uint32_t or
  boolean, for those types of attributes, clients should call one of the
  following APIs to set it.

  When an Attr node is created, its type is unset and it can be turned into
  any of the four types. Once the type is fixed by calling any of the four
  APIs:
  dom_attr_set_value
  dom_attr_set_integer
  dom_attr_set_short
  dom_attr_set_bool
  it can't be modified in future.

  For integer/short/bool type of attributes, we provide no string
  repensentation of them, so when you call dom_attr_get_value on these
  three type of attribute nodes, you will always get a empty dom_string.
  If you want to do something with Attr node, you must know its type
  firstly by calling dom_attr_get_type before you decide to call other
  dom_attr_get_* functions.

  Get the Attr Node type

  </details>

  **C implementation:** [attr.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fattr.c&lang=en#line-193)

  Source: [attr.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fattr.c&lang=en#line-187) · [attr.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=en#line-113) · [LMX adapter: document.lm2:35630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35630)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_122ba09db486eb7e).

  <a id="reading-method-capi_122ba09db486eb7e"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_attr_get_value`](../../docs/core_catalog/bindings/document.lm2#L33824)

  **Call shape [`dom_attr_get_value`](../../docs/core_catalog/bindings/document.lm2#L33824):**

  ```lm2
  document.dom\libdom\dom_attr_get_value(input_attr input_result)
  ```

  **Implementation in header:** [attr.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=en#line-70) · [LMX adapter: document.lm2:33809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33809)

  Source: [attr.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=en#line-70) · [LMX adapter: document.lm2:33809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33809)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_db536aeacf2af203).

  <a id="reading-method-capi_db536aeacf2af203"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_attr_is_id`](../../docs/core_catalog/bindings/document.lm2#L33804)

  **Call shape [`dom_attr_is_id`](../../docs/core_catalog/bindings/document.lm2#L33804):**

  ```lm2
  document.dom\libdom\dom_attr_is_id(input_attr input_result)
  ```

  **Implementation in header:** [attr.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=en#line-104) · [LMX adapter: document.lm2:33789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33789)

  Source: [attr.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=en#line-104) · [LMX adapter: document.lm2:33789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33789)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_091c9d78e3d5f3a2).

  <a id="reading-method-capi_091c9d78e3d5f3a2"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_attr_mark_readonly`](../../docs/core_catalog/bindings/document.lm2#L35646)

  Make a attribute node readonly

  **Call shape [`dom_attr_mark_readonly`](../../docs/core_catalog/bindings/document.lm2#L35646):**

  ```lm2
  document.dom\libdom\dom_attr_mark_readonly(input_a)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set the node as a readonly attribute

  </details>

  **C implementation:** [attr.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fattr.c&lang=en#line-404)

  Source: [attr.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fattr.c&lang=en#line-399) · [attr.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=en#line-144) · [LMX adapter: document.lm2:35641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35641)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1845c03f8e4e9029).

  <a id="reading-method-capi_1845c03f8e4e9029"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_attr_set_bool`](../../docs/core_catalog/bindings/document.lm2#L26688)

  Set the bool value of this attribute

  **Result:** DOM_NO_ERR on success,
  DOM_ATTR_WRONG_TYPE_ERR if the attribute node is not a bool
  attribute,
  DOM_NO_MODIFICATION_ALLOWED_ERR if ::a is readonly

  **Call shape [`dom_attr_set_bool`](../../docs/core_catalog/bindings/document.lm2#L26688):**

  ```lm2
  document.dom\libdom\dom_attr_set_bool(input_a input_value)
  ```

  **C implementation:** [attr.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fattr.c&lang=en#line-361)

  Source: [attr.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fattr.c&lang=en#line-351) · [attr.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=en#line-143) · [LMX adapter: document.lm2:26678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26678)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9769bedb3c881030).

  <a id="reading-method-capi_9769bedb3c881030"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_attr_set_integer`](../../docs/core_catalog/bindings/document.lm2#L26745)

  Set the integer value of this attribute

  **Result:** DOM_NO_ERR on success,
  DOM_ATTR_WRONG_TYPE_ERR if the attribute node is not a integer
  attribute,
  DOM_NO_MODIFICATION_ALLOWED_ERR if ::a is readonly

  **Call shape [`dom_attr_set_integer`](../../docs/core_catalog/bindings/document.lm2#L26745):**

  ```lm2
  document.dom\libdom\dom_attr_set_integer(input_a input_value)
  ```

  **C implementation:** [attr.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fattr.c&lang=en#line-227)

  Source: [attr.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fattr.c&lang=en#line-217) · [attr.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=en#line-139) · [LMX adapter: document.lm2:26735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26735)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_492120e30e7467f5).

  <a id="reading-method-capi_492120e30e7467f5"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_attr_set_short`](../../docs/core_catalog/bindings/document.lm2#L26760)

  Set the short value of this attribute

  **Result:** DOM_NO_ERR on success,
  DOM_ATTR_WRONG_TYPE_ERR if the attribute node is not a short
  attribute,
  DOM_NO_MODIFICATION_ALLOWED_ERR if ::a is readonly

  **Call shape [`dom_attr_set_short`](../../docs/core_catalog/bindings/document.lm2#L26760):**

  ```lm2
  document.dom\libdom\dom_attr_set_short(input_a input_value)
  ```

  **C implementation:** [attr.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fattr.c&lang=en#line-294)

  Source: [attr.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fattr.c&lang=en#line-284) · [attr.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=en#line-141) · [LMX adapter: document.lm2:26750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26750)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_06a654ef9aee50c1).

  <a id="reading-method-capi_06a654ef9aee50c1"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_attr_set_value`](../../docs/core_catalog/bindings/document.lm2#L33784)

  **Call shape [`dom_attr_set_value`](../../docs/core_catalog/bindings/document.lm2#L33784):**

  ```lm2
  document.dom\libdom\dom_attr_set_value(input_attr input_value)
  ```

  **Implementation in header:** [attr.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=en#line-78) · [LMX adapter: document.lm2:33776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33776)

  Source: [attr.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=en#line-78) · [LMX adapter: document.lm2:33776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33776)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c632eba367b2900d).

  <a id="reading-method-capi_c632eba367b2900d"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_namespace_finalise`](../../docs/core_catalog/bindings/document.lm2#L35583)

  Optional client-callable namespace cleanup function

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_namespace_finalise`](../../docs/core_catalog/bindings/document.lm2#L35583):**

  ```lm2
  document.dom\libdom\dom_namespace_finalise()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Finalise the namespace component

  </details>

  **C implementation:** [namespace.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Futils%2Fnamespace.c&lang=en#line-85)

  Source: [namespace.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Futils%2Fnamespace.c&lang=en#line-80) · [dom.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fdom.h&lang=en#line-121) · [LMX adapter: document.lm2:35576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35576)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e1105d10562346f1).

  <a id="reading-method-capi_e1105d10562346f1"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

<a id="purpose-strings"></a>
## Strings and collections

A DOM string stores bytes and uses reference counting. A collection exposes elements by index or name; string length and collection length measure different things.

| Arguments | Meaning and use |
| --- | --- |
| `node`, `ele`, `attr` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `value`, `result`, `name` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `str`, `s1`, `s2`, `source`, `len`, `ptr`, `chr`, `i1` | DOM strings and comparison/copy ranges. UTF-8 and substring operations use the units specified by each string method; ascii_only restricts case conversion to ASCII. |
| `list`, `col`, `index`, `name`, `length` | A collection, item index/name and length-result storage. Classes with n_classes is an array of the element’s class names. |

- [`document.dom\dom_html_collection_get_length`](../../docs/core_catalog/bindings/document.lm2#L28107)

  Get the length of this dom_html_collection

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_collection_get_length`](../../docs/core_catalog/bindings/document.lm2#L28107):**

  ```lm2
  document.dom\libdom\dom_html_collection_get_length(input_col input_len)
  ```

  **C implementation:** [html_collection.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_collection.c&lang=en#line-116)

  Source: [html_collection.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_collection.c&lang=en#line-109) · [html_collection.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_collection.h&lang=en#line-18) · [LMX adapter: document.lm2:28098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28098)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e5ac8d8709e7ed8b).

  <a id="reading-method-capi_e5ac8d8709e7ed8b"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_collection_item`](../../docs/core_catalog/bindings/document.lm2#L28123)

  Get the node with certain index

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_collection_item`](../../docs/core_catalog/bindings/document.lm2#L28123):**

  ```lm2
  document.dom\libdom\dom_html_collection_item(input_col input_index input_node)
  ```

  **C implementation:** [html_collection.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_collection.c&lang=en#line-160)

  Source: [html_collection.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_collection.c&lang=en#line-152) · [html_collection.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_collection.h&lang=en#line-20) · [LMX adapter: document.lm2:28112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28112)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8b80a3f693bf0f14).

  <a id="reading-method-capi_8b80a3f693bf0f14"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_collection_named_item`](../../docs/core_catalog/bindings/document.lm2#L28093)

  Get the node in the collection according name

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_html_collection_named_item`](../../docs/core_catalog/bindings/document.lm2#L28093):**

  ```lm2
  document.dom\libdom\dom_html_collection_named_item(input_col input_name input_node)
  ```

  **C implementation:** [html_collection.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_collection.c&lang=en#line-212)

  Source: [html_collection.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_collection.c&lang=en#line-204) · [html_collection.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_collection.h&lang=en#line-22) · [LMX adapter: document.lm2:28082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28082)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5771697c4bcef093).

  <a id="reading-method-capi_5771697c4bcef093"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_collection_ref`](../../docs/core_catalog/bindings/document.lm2#L35691)

  Claim a reference on this collection

  **Call shape [`dom_html_collection_ref`](../../docs/core_catalog/bindings/document.lm2#L35691):**

  ```lm2
  document.dom\libdom\dom_html_collection_ref(input_col)
  ```

  **C implementation:** [html_collection.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_collection.c&lang=en#line-292)

  Source: [html_collection.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_collection.c&lang=en#line-287) · [html_collection.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_collection.h&lang=en#line-25) · [LMX adapter: document.lm2:35686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35686)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a7deca7081003c9e).

  <a id="reading-method-capi_a7deca7081003c9e"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_collection_unref`](../../docs/core_catalog/bindings/document.lm2#L35697)

  Relese a reference on this collection

  **Call shape [`dom_html_collection_unref`](../../docs/core_catalog/bindings/document.lm2#L35697):**

  ```lm2
  document.dom\libdom\dom_html_collection_unref(input_col)
  ```

  **C implementation:** [html_collection.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_collection.c&lang=en#line-305)

  Source: [html_collection.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_collection.c&lang=en#line-300) · [html_collection.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_collection.h&lang=en#line-26) · [LMX adapter: document.lm2:35686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35686)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_be6f5ab1bcc698e1).

  <a id="reading-method-capi_be6f5ab1bcc698e1"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_string_at`](../../docs/core_catalog/bindings/document.lm2#L33737)

  Get the UCS-4 character at position index, the index should be in [0, length), and length can be get by calling dom_string_length

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_string_at`](../../docs/core_catalog/bindings/document.lm2#L33737):**

  ```lm2
  document.dom\libdom\dom_string_at(input_str input_index input_ch)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Get the UCS4 character at position index

  </details>

  **C implementation:** [string.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-493)

  Source: [string.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-486) · [string.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=en#line-81) · [LMX adapter: document.lm2:33725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33725)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d1441c5225c1e03f).

  <a id="reading-method-capi_d1441c5225c1e03f"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_string_byte_length`](../../docs/core_catalog/bindings/document.lm2#L35625)

  Get the byte length of this dom_string

  **Call shape [`dom_string_byte_length`](../../docs/core_catalog/bindings/document.lm2#L35625):**

  ```lm2
  document.dom\libdom\dom_string_byte_length(input_str)
  ```

  **C implementation:** [string.c:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-910)

  Source: [string.c:906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-906) · [string.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=en#line-78) · [LMX adapter: document.lm2:35619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35619)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_faf6f2a2f9a6c60e).

  <a id="reading-method-capi_faf6f2a2f9a6c60e"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_string_caseless_isequal`](../../docs/core_catalog/bindings/document.lm2#L35596)

  Case insensitively compare two DOM strings

  **Result:** true if strings match, false otherwise

  **Call shape [`dom_string_caseless_isequal`](../../docs/core_catalog/bindings/document.lm2#L35596):**

  ```lm2
  document.dom\libdom\dom_string_caseless_isequal(input_s1 input_s2)
  ```

  **C implementation:** [string.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-254)

  Source: [string.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-247) · [string.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=en#line-55) · [LMX adapter: document.lm2:35588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35588)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f84968ec22e590a1).

  <a id="reading-method-capi_f84968ec22e590a1"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_string_caseless_lwc_isequal`](../../docs/core_catalog/bindings/document.lm2#L26636)

  Case insensitively compare DOM string and lwc_string

  **Result:** true if strings match, false otherwise

  Returns false if either are NULL.

  **Call shape [`dom_string_caseless_lwc_isequal`](../../docs/core_catalog/bindings/document.lm2#L26636):**

  ```lm2
  document.dom\libdom\dom_string_caseless_lwc_isequal(input_s1 input_s2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Case insensitively compare DOM string with lwc_string

  </details>

  **C implementation:** [string.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-344)

  Source: [string.c:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-335) · [string.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=en#line-60) · [LMX adapter: document.lm2:26627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26627)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d6c081f872517652).

  <a id="reading-method-capi_d6c081f872517652"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_string_concat`](../../docs/core_catalog/bindings/document.lm2#L33646)

  Concatenate two dom strings

  **Result:** DOM_NO_ERR on success, DOM_NO_MEM_ERR on memory exhaustion

  The returned string will be referenced. The client
  should dereference it once it has finished with it.

  **Call shape [`dom_string_concat`](../../docs/core_catalog/bindings/document.lm2#L33646):**

  ```lm2
  document.dom\libdom\dom_string_concat(input_s1 input_s2 input_result)
  ```

  **C implementation:** [string.c:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-544)

  Source: [string.c:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-533) · [string.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=en#line-87) · [LMX adapter: document.lm2:33635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33635)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_af30744b5e0f119f).

  <a id="reading-method-capi_af30744b5e0f119f"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

  <a id="scenario-more_data_dom_unicode_string"></a>
  **Join DOM strings containing Unicode**

  Create α and beta and concatenate them as DOM strings. Each string owns a data copy and counts Unicode characters separately from UTF-8 bytes.

  ```lm3
  include: "../bindings/document.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/netsurf_extra_libdom.lm2"

  DomUnicodeString:
      return: int
      run:
          @document.dom\libdom\dom_string: first second joined
          standard.assert(document.dom\dom_string_create((cast: (const: @uint8_t) "α"), 2, @first) = netsurf_extra_libdom.DOM_NO_ERR())
          standard.assert(document.dom\dom_string_create((cast: (const: @uint8_t) "beta"), 4, @second) = netsurf_extra_libdom.DOM_NO_ERR())
          standard.assert(document.dom\dom_string_concat(first, second, @joined) = netsurf_extra_libdom.DOM_NO_ERR())
          standard.assert(document.dom\dom_string_length(joined) = 5 && document.dom\dom_string_byte_length(joined) = 6)
          standard.assert(standard.memcmp(document.dom\dom_string_data(joined), "αbeta", 6) = 0)
          document.dom\dom_string_unref(joined)
          document.dom\dom_string_unref(second)
          document.dom\dom_string_unref(first)
          standard.puts("DOM string: 5 characters, 6 UTF-8 bytes")
          return: 0
  ```

  The result αbeta contains five characters and six bytes. Compare its bounded content without assuming a terminating zero, then release all three references.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_dom_unicode_string.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_dom_unicode_string.lm3&lang=en&ref=main#line-1)

- [`document.dom\dom_string_create`](../../docs/core_catalog/bindings/document.lm2#L26577)

  Create a DOM string from a string of characters

  **Result:** DOM_NO_ERR on success, DOM_NO_MEM_ERR on memory exhaustion

  The returned string will already be referenced, so there is no need
  to explicitly reference it.

  The string of characters passed in will be copied for use by the
  returned DOM string.

  **Call shape [`dom_string_create`](../../docs/core_catalog/bindings/document.lm2#L26577):**

  ```lm2
  document.dom\libdom\dom_string_create(input_ptr input_len input_str)
  ```

  **C implementation:** [string.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-89)

  Source: [string.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-75) · [string.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=en#line-43) · [LMX adapter: document.lm2:26564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26564)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cc2e0c17fd035f7c).

  <a id="reading-method-capi_cc2e0c17fd035f7c"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_string_create_interned`](../../docs/core_catalog/bindings/document.lm2#L26588)

  Create an interned DOM string from a string of characters

  **Result:** DOM_NO_ERR on success, DOM_NO_MEM_ERR on memory exhaustion

  The returned string will already be referenced, so there is no need
  to explicitly reference it.

  The string of characters passed in will be copied for use by the
  returned DOM string.

  **Call shape [`dom_string_create_interned`](../../docs/core_catalog/bindings/document.lm2#L26588):**

  ```lm2
  document.dom\libdom\dom_string_create_interned(input_ptr input_len input_str)
  ```

  **C implementation:** [string.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-137)

  Source: [string.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-123) · [string.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=en#line-46) · [LMX adapter: document.lm2:26564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26564)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cdab38d0e4071443).

  <a id="reading-method-capi_cdab38d0e4071443"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_string_data`](../../docs/core_catalog/bindings/document.lm2#L35615)

  Get the raw character data of the dom_string.

  **Result:** The C string pointer

  **Call shape [`dom_string_data`](../../docs/core_catalog/bindings/document.lm2#L35615):**

  ```lm2
  document.dom\libdom\dom_string_data(input_str)
  ```

  **C implementation:** [string.c:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-896)

  Source: [string.c:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-887) · [string.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=en#line-71) · [LMX adapter: document.lm2:35608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35608)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e3d8eec69efbb889).

  <a id="reading-method-capi_e3d8eec69efbb889"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_string_destroy`](../../docs/core_catalog/bindings/document.lm2#L35923)

  Destroy a DOM string

  **Call shape [`dom_string_destroy`](../../docs/core_catalog/bindings/document.lm2#L35923):**

  ```lm2
  document.dom\libdom\dom_string_destroy(input_str)
  ```

  **C implementation:** [string.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-57)

  Source: [string.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=en#line-32) · [LMX adapter: document.lm2:35918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35918) · [string.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=en#line-33) · [LMX adapter: document.lm2:35918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35918)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_bc4cc39fb54a9833).

  <a id="reading-method-capi_bc4cc39fb54a9833"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_string_hash`](../../docs/core_catalog/bindings/document.lm2#L35907)

  Calculate a hash value from a dom string

  **Result:** The hash value associated with the string

  **Call shape [`dom_string_hash`](../../docs/core_catalog/bindings/document.lm2#L35907):**

  ```lm2
  document.dom\libdom\dom_string_hash(input_str)
  ```

  **C implementation:** [string.c:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-850)

  Source: [string.c:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-844) · [string.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=en#line-113) · [LMX adapter: document.lm2:35900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35900)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d7c906152f506317).

  <a id="reading-method-capi_d7c906152f506317"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_string_index`](../../docs/core_catalog/bindings/document.lm2#L33712)

  Get the index of the first occurrence of a character in a dom string

  **Result:** Character index of found character, or -1 if none found

  **Call shape [`dom_string_index`](../../docs/core_catalog/bindings/document.lm2#L33712):**

  ```lm2
  document.dom\libdom\dom_string_index(input_str input_chr)
  ```

  **C implementation:** [string.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-391)

  Source: [string.c:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-384) · [string.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=en#line-63) · [LMX adapter: document.lm2:33703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33703)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_07ca2307c14f2321).

  <a id="reading-method-capi_07ca2307c14f2321"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_string_insert`](../../docs/core_catalog/bindings/document.lm2#L33665)

  Insert data into a dom string at the given location

  **Result:** DOM_NO_ERR          on success,
  DOM_NO_MEM_ERR      on memory exhaustion,
  DOM_INDEX_SIZE_ERR  if ::offset > len(::target).

  The returned string will have its reference count increased. The client
  should dereference it once it has finished with it.

  **Call shape [`dom_string_insert`](../../docs/core_catalog/bindings/document.lm2#L33665):**

  ```lm2
  document.dom\libdom\dom_string_insert(input_target input_source input_offset input_result)
  ```

  **C implementation:** [string.c:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-661)

  Source: [string.c:647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-647) · [string.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=en#line-95) · [LMX adapter: document.lm2:33651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33651)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_113604229fad01e0).

  <a id="reading-method-capi_113604229fad01e0"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_string_intern`](../../docs/core_catalog/bindings/document.lm2#L33698)

  Obtain an interned representation of a dom string

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_string_intern`](../../docs/core_catalog/bindings/document.lm2#L33698):**

  ```lm2
  document.dom\libdom\dom_string_intern(input_str input_lwcstr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Make the dom_string be interned

  </details>

  **C implementation:** [string.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-173)

  Source: [string.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-166) · [string.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=en#line-49) · [LMX adapter: document.lm2:33689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33689)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_95246c1e7b569256).

  <a id="reading-method-capi_95246c1e7b569256"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_string_isequal`](../../docs/core_catalog/bindings/document.lm2#L35604)

  Case sensitively compare two DOM strings

  **Result:** true if strings match, false otherwise

  **Call shape [`dom_string_isequal`](../../docs/core_catalog/bindings/document.lm2#L35604):**

  ```lm2
  document.dom\libdom\dom_string_isequal(input_s1 input_s2)
  ```

  **C implementation:** [string.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-207)

  Source: [string.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-200) · [string.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=en#line-53) · [LMX adapter: document.lm2:35588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35588)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_456e4765f59dd6fd).

  <a id="reading-method-capi_456e4765f59dd6fd"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_string_length`](../../docs/core_catalog/bindings/document.lm2#L35914)

  Get the length, in characters, of a dom string

  **Result:** The length of the string, in characters

  **Call shape [`dom_string_length`](../../docs/core_catalog/bindings/document.lm2#L35914):**

  ```lm2
  document.dom\libdom\dom_string_length(input_str)
  ```

  <a id="worked-capi_5d0f532024de640c"></a>
  **LMX example · `dom_string_length`**

  Compare the result of `dom_string_length` with a threshold of 16, including the boundary.

  ```lm2
  measured :uint32_t document.dom\libdom\dom_string_length(str)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [string.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-469)

  Source: [string.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-463) · [string.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=en#line-68) · [LMX adapter: document.lm2:35900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35900)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5d0f532024de640c).

  <a id="reading-method-capi_5d0f532024de640c"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_string_lwc_isequal`](../../docs/core_catalog/bindings/document.lm2#L26644)

  Case sensitively compare DOM string and lwc_string

  **Result:** true if strings match, false otherwise

  Returns false if either are NULL.

  **Call shape [`dom_string_lwc_isequal`](../../docs/core_catalog/bindings/document.lm2#L26644):**

  ```lm2
  document.dom\libdom\dom_string_lwc_isequal(input_s1 input_s2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Case sensitively compare DOM string with lwc_string

  </details>

  **C implementation:** [string.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-309)

  Source: [string.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-300) · [string.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=en#line-58) · [LMX adapter: document.lm2:26627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26627)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f696c731d25c8f1e).

  <a id="reading-method-capi_f696c731d25c8f1e"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_string_ref`](../../docs/core_catalog/bindings/document.lm2#L35896)

  Claim a reference on a DOM string

  **Call shape [`dom_string_ref`](../../docs/core_catalog/bindings/document.lm2#L35896):**

  ```lm2
  document.dom\libdom\dom_string_ref(input_str)
  ```

  **Implementation in header:** [string.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=en#line-25) · [LMX adapter: document.lm2:35890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35890)

  Source: [string.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=en#line-24) · [LMX adapter: document.lm2:35890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35890) · [string.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=en#line-25) · [LMX adapter: document.lm2:35890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35890)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_00e39f5757f8ffa0).

  <a id="reading-method-capi_00e39f5757f8ffa0"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_string_replace`](../../docs/core_catalog/bindings/document.lm2#L33684)

  Replace a section of a dom string

  **Result:** DOM_NO_ERR on success, DOM_NO_MEM_ERR on memory exhaustion.

  The returned string will have its reference count increased. The client
  should dereference it once it has finished with it.

  **Call shape [`dom_string_replace`](../../docs/core_catalog/bindings/document.lm2#L33684):**

  ```lm2
  document.dom\libdom\dom_string_replace(input_target input_source input_i1 input_i2 input_result)
  ```

  **C implementation:** [string.c:754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-754)

  Source: [string.c:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-741) · [string.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=en#line-100) · [LMX adapter: document.lm2:33670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33670)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e879e4f0e423a822).

  <a id="reading-method-capi_e879e4f0e423a822"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_string_rindex`](../../docs/core_catalog/bindings/document.lm2#L33720)

  Get the index of the last occurrence of a character in a dom string

  **Result:** Character index of found character, or -1 if none found

  **Call shape [`dom_string_rindex`](../../docs/core_catalog/bindings/document.lm2#L33720):**

  ```lm2
  document.dom\libdom\dom_string_rindex(input_str input_chr)
  ```

  **C implementation:** [string.c:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-428)

  Source: [string.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-421) · [string.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=en#line-65) · [LMX adapter: document.lm2:33703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33703)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2777e29a91c328b2).

  <a id="reading-method-capi_2777e29a91c328b2"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_string_substr`](../../docs/core_catalog/bindings/document.lm2#L33755)

  Extract a substring from a dom string

  **Result:** DOM_NO_ERR on success, DOM_NO_MEM_ERR on memory exhaustion

  The returned string will have its reference count increased. The client
  should dereference it once it has finished with it.

  **Call shape [`dom_string_substr`](../../docs/core_catalog/bindings/document.lm2#L33755):**

  ```lm2
  document.dom\libdom\dom_string_substr(input_str input_i1 input_i2 input_result)
  ```

  **C implementation:** [string.c:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-600)

  Source: [string.c:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-588) · [string.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=en#line-91) · [LMX adapter: document.lm2:33742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33742)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_02a86612b8add1fc).

  <a id="reading-method-capi_02a86612b8add1fc"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_string_tolower`](../../docs/core_catalog/bindings/document.lm2#L33615)

  Generate an lowercase version of the given string

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_string_tolower`](../../docs/core_catalog/bindings/document.lm2#L33615):**

  ```lm2
  document.dom\libdom\dom_string_tolower(input_source input_ascii_only input_lower)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Convert the given string to lowercase

  note: Right now, will return DOM_NOT_SUPPORTED_ERR if ascii_only is false.

  </details>

  **C implementation:** [string.c:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-977)

  Source: [string.c:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-966) · [string.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=en#line-109) · [LMX adapter: document.lm2:33604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33604)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0f06760317d0337b).

  <a id="reading-method-capi_0f06760317d0337b"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_string_toupper`](../../docs/core_catalog/bindings/document.lm2#L33630)

  Generate an uppercase version of the given string

  **Result:** DOM_NO_ERR on success.

  **Call shape [`dom_string_toupper`](../../docs/core_catalog/bindings/document.lm2#L33630):**

  ```lm2
  document.dom\libdom\dom_string_toupper(input_source input_ascii_only input_upper)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Convert the given string to uppercase

  note: Right now, will return DOM_NOT_SUPPORTED_ERR if ascii_only is false.

  </details>

  **C implementation:** [string.c:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-931)

  Source: [string.c:920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-920) · [string.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=en#line-105) · [LMX adapter: document.lm2:33619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33619)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_48bd23621b97dfda).

  <a id="reading-method-capi_48bd23621b97dfda"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_string_unref`](../../docs/core_catalog/bindings/document.lm2#L35929)

  Release a reference on a DOM string

  **Call shape [`dom_string_unref`](../../docs/core_catalog/bindings/document.lm2#L35929):**

  ```lm2
  document.dom\libdom\dom_string_unref(input_str)
  ```

  **Implementation in header:** [string.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=en#line-36) · [LMX adapter: document.lm2:35918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35918)

  Source: [string.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=en#line-35) · [LMX adapter: document.lm2:35918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35918) · [string.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fstring.h&lang=en#line-36) · [LMX adapter: document.lm2:35918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35918)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_fa4f38dd0dab1857).

  <a id="reading-method-capi_fa4f38dd0dab1857"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_tokenlist_add`](../../docs/core_catalog/bindings/document.lm2#L35501)

  **Call shape [`dom_tokenlist_add`](../../docs/core_catalog/bindings/document.lm2#L35501):**

  ```lm2
  document.dom\libdom\dom_tokenlist_add(input_list input_value)
  ```

  **C implementation:** [tokenlist.c:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Ftokenlist.c&lang=en#line-490)

  Source: [tokenlist.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftokenlist.h&lang=en#line-39) · [LMX adapter: document.lm2:35493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35493) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f3345fb6d84dfe3b).

  <a id="reading-method-capi_f3345fb6d84dfe3b"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_tokenlist_contains`](../../docs/core_catalog/bindings/document.lm2#L35529)

  **Call shape [`dom_tokenlist_contains`](../../docs/core_catalog/bindings/document.lm2#L35529):**

  ```lm2
  document.dom\libdom\dom_tokenlist_contains(input_list input_value input_contains)
  ```

  **C implementation:** [tokenlist.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Ftokenlist.c&lang=en#line-460)

  Source: [tokenlist.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftokenlist.h&lang=en#line-37) · [LMX adapter: document.lm2:35519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35519) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3e428d7161f9f2d4).

  <a id="reading-method-capi_3e428d7161f9f2d4"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_tokenlist_create`](../../docs/core_catalog/bindings/document.lm2#L34787)

  **Call shape [`dom_tokenlist_create`](../../docs/core_catalog/bindings/document.lm2#L34787):**

  ```lm2
  document.dom\libdom\dom_tokenlist_create(input_ele input_attr input_list)
  ```

  **C implementation:** [tokenlist.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Ftokenlist.c&lang=en#line-284)

  Source: [tokenlist.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftokenlist.h&lang=en#line-21) · [LMX adapter: document.lm2:34776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34776) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9686a29f5088d874).

  <a id="reading-method-capi_9686a29f5088d874"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_tokenlist_get_length`](../../docs/core_catalog/bindings/document.lm2#L35541)

  **Call shape [`dom_tokenlist_get_length`](../../docs/core_catalog/bindings/document.lm2#L35541):**

  ```lm2
  document.dom\libdom\dom_tokenlist_get_length(input_list input_length)
  ```

  **C implementation:** [tokenlist.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Ftokenlist.c&lang=en#line-381)

  Source: [tokenlist.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftokenlist.h&lang=en#line-23) · [LMX adapter: document.lm2:35534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35534)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_83bfb8584b05765b).

  <a id="reading-method-capi_83bfb8584b05765b"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_tokenlist_get_value`](../../docs/core_catalog/bindings/document.lm2#L35488)

  **Call shape [`dom_tokenlist_get_value`](../../docs/core_catalog/bindings/document.lm2#L35488):**

  ```lm2
  document.dom\libdom\dom_tokenlist_get_value(input_list input_value)
  ```

  **C implementation:** [tokenlist.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Ftokenlist.c&lang=en#line-429)

  Source: [tokenlist.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftokenlist.h&lang=en#line-31) · [LMX adapter: document.lm2:35481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35481)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b730f70316d7ff2d).

  <a id="reading-method-capi_b730f70316d7ff2d"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_tokenlist_ref`](../../docs/core_catalog/bindings/document.lm2#L36029)

  **Call shape [`dom_tokenlist_ref`](../../docs/core_catalog/bindings/document.lm2#L36029):**

  ```lm2
  document.dom\libdom\dom_tokenlist_ref(input_list)
  ```

  **C implementation:** [tokenlist.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Ftokenlist.c&lang=en#line-331)

  Source: [tokenlist.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftokenlist.h&lang=en#line-18) · [LMX adapter: document.lm2:36025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36025)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_530eef5206da1e52).

  <a id="reading-method-capi_530eef5206da1e52"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_tokenlist_remove`](../../docs/core_catalog/bindings/document.lm2#L35508)

  **Call shape [`dom_tokenlist_remove`](../../docs/core_catalog/bindings/document.lm2#L35508):**

  ```lm2
  document.dom\libdom\dom_tokenlist_remove(input_list input_value)
  ```

  **C implementation:** [tokenlist.c:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Ftokenlist.c&lang=en#line-522)

  Source: [tokenlist.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftokenlist.h&lang=en#line-41) · [LMX adapter: document.lm2:35493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35493) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ac9ab0a116bb9364).

  <a id="reading-method-capi_ac9ab0a116bb9364"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_tokenlist_set_value`](../../docs/core_catalog/bindings/document.lm2#L35514)

  **Call shape [`dom_tokenlist_set_value`](../../docs/core_catalog/bindings/document.lm2#L35514):**

  ```lm2
  document.dom\libdom\dom_tokenlist_set_value(input_list input_value)
  ```

  **C implementation:** [tokenlist.c:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Ftokenlist.c&lang=en#line-444)

  Source: [tokenlist.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftokenlist.h&lang=en#line-34) · [LMX adapter: document.lm2:35493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35493)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d5388a42dd20bc23).

  <a id="reading-method-capi_d5388a42dd20bc23"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_tokenlist_unref`](../../docs/core_catalog/bindings/document.lm2#L36034)

  **Call shape [`dom_tokenlist_unref`](../../docs/core_catalog/bindings/document.lm2#L36034):**

  ```lm2
  document.dom\libdom\dom_tokenlist_unref(input_list)
  ```

  **C implementation:** [tokenlist.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Ftokenlist.c&lang=en#line-344)

  Source: [tokenlist.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftokenlist.h&lang=en#line-19) · [LMX adapter: document.lm2:36025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36025)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_14d39661644dd59e).

  <a id="reading-method-capi_14d39661644dd59e"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

<a id="example-capi_faf6f2a2f9a6c60e"></a>
### LMX example · `dom_string_byte_length`

Create the DOM string `LMX` and measure its byte length before copying.

```lm2
DomTextBytes:
    const: text :@document.dom\libdom\dom_string
    return: size_t
    run:
        return: document.dom\libdom\dom_string_byte_length(text)
```

The result is 3 bytes. Other alphabets can need more bytes than letters. Release the reference with `dom_string_unref`.

[`dom_string_byte_length`](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_faf6f2a2f9a6c60e) · [Reference inputs](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lm2#L47) · [Call check](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lm2#L60)

**Practical examples**

- [Join DOM strings containing Unicode](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#scenario-more_data_dom_unicode_string)

<a id="purpose-events"></a>
## Events

A listener holds an event handler. Register it on a target for an event type and remove it when needed; dispatch invokes processing according to DOM event rules.

| Arguments | Meaning and use |
| --- | --- |
| `element`, `ele` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `namespace` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `listener`, `et`, `type`, `capture`, `event`, `namespace`, `evt`, `handler` | An event target, listener and event type. Capture selects the phase; handler receives the event and pw, while success receives dispatch’s result. |

- [`document.dom\dom_event_listener_create`](../../docs/core_catalog/bindings/document.lm2#L26622)

  Create an EventListener

  **Result:** DOM_NO_ERR on success, DOM_NO_MEM_ERR on memory exhaustion.

  **Call shape [`dom_event_listener_create`](../../docs/core_catalog/bindings/document.lm2#L26622):**

  ```lm2
  document.dom\libdom\dom_event_listener_create(input_handler input_pw input_listener)
  ```

  **C implementation:** [event_listener.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fevents%2Fevent_listener.c&lang=en#line-22)

  Source: [event_listener.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fevents%2Fevent_listener.c&lang=en#line-13) · [event_listener.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fevents%2Fevent_listener.h&lang=en#line-20) · [LMX adapter: document.lm2:26611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26611)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_536dc7fd13111ce2).

  <a id="reading-method-capi_536dc7fd13111ce2"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_event_listener_ref`](../../docs/core_catalog/bindings/document.lm2#L35656)

  Claim a new reference on the listener object

  **Call shape [`dom_event_listener_ref`](../../docs/core_catalog/bindings/document.lm2#L35656):**

  ```lm2
  document.dom\libdom\dom_event_listener_ref(input_listener)
  ```

  <a id="worked-capi_c9fc7253b6267b89"></a>
  **LMX example · `dom_event_listener_ref`**

  Count calls to `dom_event_listener_ref` while processing the next item.

  ```lm2
  if: hasItem
      document.dom\libdom\dom_event_listener_ref(listener)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **C implementation:** [event_listener.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fevents%2Fevent_listener.c&lang=en#line-43)

  Source: [event_listener.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fevents%2Fevent_listener.c&lang=en#line-38) · [event_listener.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fevents%2Fevent_listener.h&lang=en#line-23) · [LMX adapter: document.lm2:35651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35651)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c9fc7253b6267b89).

  <a id="reading-method-capi_c9fc7253b6267b89"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_event_listener_unref`](../../docs/core_catalog/bindings/document.lm2#L35662)

  Release a reference on the listener object

  **Call shape [`dom_event_listener_unref`](../../docs/core_catalog/bindings/document.lm2#L35662):**

  ```lm2
  document.dom\libdom\dom_event_listener_unref(input_listener)
  ```

  **C implementation:** [event_listener.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fevents%2Fevent_listener.c&lang=en#line-53)

  Source: [event_listener.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fevents%2Fevent_listener.c&lang=en#line-48) · [event_listener.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fevents%2Fevent_listener.h&lang=en#line-24) · [LMX adapter: document.lm2:35651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35651)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_37f3be83ffb6c985).

  <a id="reading-method-capi_37f3be83ffb6c985"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_event_target_add_event_listener`](../../docs/core_catalog/bindings/document.lm2#L26880)

  **Call shape [`dom_event_target_add_event_listener`](../../docs/core_catalog/bindings/document.lm2#L26880):**

  ```lm2
  document.dom\libdom\dom_event_target_add_event_listener(input_et input_type input_listener input_capture)
  ```

  **Implementation in header:** [event_target.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fevents%2Fevent_target.h&lang=en#line-48) · [LMX adapter: document.lm2:26868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26868)

  Source: [event_target.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fevents%2Fevent_target.h&lang=en#line-48) · [LMX adapter: document.lm2:26868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26868) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cd975816a48092a8).

  <a id="reading-method-capi_cd975816a48092a8"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_event_target_add_event_listener_ns`](../../docs/core_catalog/bindings/document.lm2#L26852)

  **Call shape [`dom_event_target_add_event_listener_ns`](../../docs/core_catalog/bindings/document.lm2#L26852):**

  ```lm2
  document.dom\libdom\dom_event_target_add_event_listener_ns(input_et input_namespace input_type input_listener input_capture)
  ```

  **Implementation in header:** [event_target.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fevents%2Fevent_target.h&lang=en#line-82) · [LMX adapter: document.lm2:26838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26838)

  Source: [event_target.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fevents%2Fevent_target.h&lang=en#line-82) · [LMX adapter: document.lm2:26838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26838) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e055b1cdb3d84e96).

  <a id="reading-method-capi_e055b1cdb3d84e96"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_event_target_dispatch_event`](../../docs/core_catalog/bindings/document.lm2#L26903)

  **Call shape [`dom_event_target_dispatch_event`](../../docs/core_catalog/bindings/document.lm2#L26903):**

  ```lm2
  document.dom\libdom\dom_event_target_dispatch_event(input_et input_evt input_success)
  ```

  **Implementation in header:** [event_target.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fevents%2Fevent_target.h&lang=en#line-72) · [LMX adapter: document.lm2:26894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26894)

  Source: [event_target.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fevents%2Fevent_target.h&lang=en#line-72) · [LMX adapter: document.lm2:26894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26894)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_96ff3a9d04ae7e04).

  <a id="reading-method-capi_96ff3a9d04ae7e04"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_event_target_remove_event_listener`](../../docs/core_catalog/bindings/document.lm2#L26889)

  **Call shape [`dom_event_target_remove_event_listener`](../../docs/core_catalog/bindings/document.lm2#L26889):**

  ```lm2
  document.dom\libdom\dom_event_target_remove_event_listener(input_et input_type input_listener input_capture)
  ```

  **Implementation in header:** [event_target.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fevents%2Fevent_target.h&lang=en#line-60) · [LMX adapter: document.lm2:26868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26868)

  Source: [event_target.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fevents%2Fevent_target.h&lang=en#line-60) · [LMX adapter: document.lm2:26868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26868) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_292c257040ea58cb).

  <a id="reading-method-capi_292c257040ea58cb"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_event_target_remove_event_listener_ns`](../../docs/core_catalog/bindings/document.lm2#L26863)

  **Call shape [`dom_event_target_remove_event_listener_ns`](../../docs/core_catalog/bindings/document.lm2#L26863):**

  ```lm2
  document.dom\libdom\dom_event_target_remove_event_listener_ns(input_et input_namespace input_type input_listener input_capture)
  ```

  **Implementation in header:** [event_target.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fevents%2Fevent_target.h&lang=en#line-96) · [LMX adapter: document.lm2:26838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26838)

  Source: [event_target.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fevents%2Fevent_target.h&lang=en#line-96) · [LMX adapter: document.lm2:26838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26838) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_34c6d13115e62a69).

  <a id="reading-method-capi_34c6d13115e62a69"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_script_element_get_event`](../../docs/core_catalog/bindings/document.lm2#L31618)

  **Call shape [`dom_html_script_element_get_event`](../../docs/core_catalog/bindings/document.lm2#L31618):**

  ```lm2
  document.dom\libdom\dom_html_script_element_get_event(input_element input_event)
  ```

  **Macro-generated implementation:** [html_script_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-190) · [macro body: html_script_element.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-152)

  Source: [html_script_element.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=en#line-57) · [LMX adapter: document.lm2:31611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31611)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_50e8ebaebb4186e0).

  <a id="reading-method-capi_50e8ebaebb4186e0"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_script_element_set_event`](../../docs/core_catalog/bindings/document.lm2#L31500)

  **Call shape [`dom_html_script_element_set_event`](../../docs/core_catalog/bindings/document.lm2#L31500):**

  ```lm2
  document.dom\libdom\dom_html_script_element_set_event(input_ele input_event)
  ```

  **Macro-generated implementation:** [html_script_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-190) · [macro body: html_script_element.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-169)

  Source: [html_script_element.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=en#line-60) · [LMX adapter: document.lm2:31493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31493)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_09a5bb87eae0c804).

  <a id="reading-method-capi_09a5bb87eae0c804"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

[All operator groups](../operators.en.md)
