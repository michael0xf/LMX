# Documents and page structure

Documents and page structure — the LibDOM library.

[All operator groups](../operators.en.md) · [DOM document trees](document-dom.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document.dom`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LibDOM | [Help](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lm2) · [Example](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L26491) | Build and inspect DOM objects with reference-counted strings and nodes. |

<a id="purpose-document"></a>
## Documents and page structure

A document creates its elements, text and attributes. Import copies a node from another document; adopt changes its document ownership. HTML-document properties have separate accessors.

### Creating document nodes

| Arguments | Meaning and use |
| --- | --- |
| `doc` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `result`, `data`, `name`, `namespace`, `qname`, `tag_name` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |

- [`document.dom\dom_document_create_attribute`](../../docs/core_catalog/bindings/document.lm2#L34096)

  **Call shape [`dom_document_create_attribute`](../../docs/core_catalog/bindings/document.lm2#L34096):**

  ```lm2
  document.dom\libdom\dom_document_create_attribute(input_doc input_name input_result)
  ```

  **Implementation in header:** [document.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-230) · [LMX adapter: document.lm2:34086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34086)

  Source: [document.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-230) · [LMX adapter: document.lm2:34086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34086) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:34086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34086)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ddc4f6b345b30f69).

  <a id="reading-method-capi_ddc4f6b345b30f69"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_document_create_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L34045)

  **Call shape [`dom_document_create_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L34045):**

  ```lm2
  document.dom\libdom\dom_document_create_attribute_ns(input_doc input_namespace input_qname input_result)
  ```

  **Implementation in header:** [document.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-288) · [LMX adapter: document.lm2:34033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34033)

  Source: [document.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-288) · [LMX adapter: document.lm2:34033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34033) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:34033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34033)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a2028d0e47ba53fb).

  <a id="reading-method-capi_a2028d0e47ba53fb"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_document_create_cdata_section`](../../docs/core_catalog/bindings/document.lm2#L34112)

  **Call shape [`dom_document_create_cdata_section`](../../docs/core_catalog/bindings/document.lm2#L34112):**

  ```lm2
  document.dom\libdom\dom_document_create_cdata_section(input_doc input_data input_result)
  ```

  **Implementation in header:** [document.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-205) · [LMX adapter: document.lm2:34101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34101)

  Source: [document.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-205) · [LMX adapter: document.lm2:34101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34101) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8bd5fdfe3b73597a).

  <a id="reading-method-capi_8bd5fdfe3b73597a"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_document_create_comment`](../../docs/core_catalog/bindings/document.lm2#L34127)

  **Call shape [`dom_document_create_comment`](../../docs/core_catalog/bindings/document.lm2#L34127):**

  ```lm2
  document.dom\libdom\dom_document_create_comment(input_doc input_data input_result)
  ```

  **Implementation in header:** [document.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-194) · [LMX adapter: document.lm2:34117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34117)

  Source: [document.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-194) · [LMX adapter: document.lm2:34117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34117) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_98fc7a2ee51d86b5).

  <a id="reading-method-capi_98fc7a2ee51d86b5"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_document_create_document_fragment`](../../docs/core_catalog/bindings/document.lm2#L34300)

  **Call shape [`dom_document_create_document_fragment`](../../docs/core_catalog/bindings/document.lm2#L34300):**

  ```lm2
  document.dom\libdom\dom_document_create_document_fragment(input_doc input_result)
  ```

  <a id="worked-capi_9b60990a77d2353f"></a>
  **LMX example · `dom_document_create_document_fragment`**

  Call `dom_document_create_document_fragment` once and compare the status with the one expected for this case.

  ```lm2
  observed :document.dom\libdom\dom_exception document.dom\libdom\dom_document_create_document_fragment(doc givenResult)
  matched :int (observed = expectedStatus)
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **Implementation in header:** [document.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-172) · [LMX adapter: document.lm2:34291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34291)

  Source: [document.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-172) · [LMX adapter: document.lm2:34291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34291) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:34291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34291)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9b60990a77d2353f).

  <a id="reading-method-capi_9b60990a77d2353f"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_document_create_element`](../../docs/core_catalog/bindings/document.lm2#L34159)

  **Call shape [`dom_document_create_element`](../../docs/core_catalog/bindings/document.lm2#L34159):**

  ```lm2
  document.dom\libdom\dom_document_create_element(input_doc input_tag_name input_result)
  ```

  **Implementation in header:** [document.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-161) · [LMX adapter: document.lm2:34147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34147)

  Source: [document.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-161) · [LMX adapter: document.lm2:34147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34147) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:34147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34147)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1851bbb85c0840cf).

  <a id="reading-method-capi_1851bbb85c0840cf"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_document_create_element_ns`](../../docs/core_catalog/bindings/document.lm2#L34063)

  **Call shape [`dom_document_create_element_ns`](../../docs/core_catalog/bindings/document.lm2#L34063):**

  ```lm2
  document.dom\libdom\dom_document_create_element_ns(input_doc input_namespace input_qname input_result)
  ```

  **Implementation in header:** [document.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-275) · [LMX adapter: document.lm2:34050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34050)

  Source: [document.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-275) · [LMX adapter: document.lm2:34050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34050) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:34050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34050)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f247e4be0e7e1059).

  <a id="reading-method-capi_f247e4be0e7e1059"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_document_create_entity_reference`](../../docs/core_catalog/bindings/document.lm2#L34175)

  **Call shape [`dom_document_create_entity_reference`](../../docs/core_catalog/bindings/document.lm2#L34175):**

  ```lm2
  document.dom\libdom\dom_document_create_entity_reference(input_doc input_name input_result)
  ```

  **Implementation in header:** [document.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-241) · [LMX adapter: document.lm2:34164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34164)

  Source: [document.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-241) · [LMX adapter: document.lm2:34164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34164) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:34164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34164)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4263f8b82ae56667).

  <a id="reading-method-capi_4263f8b82ae56667"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_document_create_processing_instruction`](../../docs/core_catalog/bindings/document.lm2#L34028)

  **Call shape [`dom_document_create_processing_instruction`](../../docs/core_catalog/bindings/document.lm2#L34028):**

  ```lm2
  document.dom\libdom\dom_document_create_processing_instruction(input_doc input_target input_data input_result)
  ```

  **Implementation in header:** [document.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-216) · [LMX adapter: document.lm2:34016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34016)

  Source: [document.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-216) · [LMX adapter: document.lm2:34016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34016) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2d6e868d2ac76a12).

  <a id="reading-method-capi_2d6e868d2ac76a12"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_document_create_text_node`](../../docs/core_catalog/bindings/document.lm2#L34206)

  **Call shape [`dom_document_create_text_node`](../../docs/core_catalog/bindings/document.lm2#L34206):**

  ```lm2
  document.dom\libdom\dom_document_create_text_node(input_doc input_data input_result)
  ```

  **Implementation in header:** [document.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-183) · [LMX adapter: document.lm2:34196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34196)

  Source: [document.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-183) · [LMX adapter: document.lm2:34196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34196) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_71d1970be4014ea5).

  <a id="reading-method-capi_71d1970be4014ea5"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

### Lookup, import and ownership

| Arguments | Meaning and use |
| --- | --- |
| `doc`, `node` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `result`, `namespace`, `localname`, `qname`, `tagname` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `node`, `deep` | Nodes for insertion, replacement and comparison. Ref_child selects the position before an existing child; deep includes descendants in a copy. |

- [`document.dom\dom_document_adopt_node`](../../docs/core_catalog/bindings/document.lm2#L34384)

  **Call shape [`dom_document_adopt_node`](../../docs/core_catalog/bindings/document.lm2#L34384):**

  ```lm2
  document.dom\libdom\dom_document_adopt_node(input_doc input_node input_result)
  ```

  **Implementation in header:** [document.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-415) · [LMX adapter: document.lm2:34372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34372)

  Source: [document.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-415) · [LMX adapter: document.lm2:34372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34372) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:34372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34372)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f653a5e9efb81b41).

  <a id="reading-method-capi_f653a5e9efb81b41"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_document_get_element_by_id`](../../docs/core_catalog/bindings/document.lm2#L34143)

  **Call shape [`dom_document_get_element_by_id`](../../docs/core_catalog/bindings/document.lm2#L34143):**

  ```lm2
  document.dom\libdom\dom_document_get_element_by_id(input_doc input_id input_result)
  ```

  **Implementation in header:** [document.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-312) · [LMX adapter: document.lm2:34132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34132)

  Source: [document.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-312) · [LMX adapter: document.lm2:34132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34132) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:34132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34132)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c598ba829fec7a78).

  <a id="reading-method-capi_c598ba829fec7a78"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_document_get_elements_by_tag_name`](../../docs/core_catalog/bindings/document.lm2#L34191)

  **Call shape [`dom_document_get_elements_by_tag_name`](../../docs/core_catalog/bindings/document.lm2#L34191):**

  ```lm2
  document.dom\libdom\dom_document_get_elements_by_tag_name(input_doc input_tagname input_result)
  ```

  **Implementation in header:** [document.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-253) · [LMX adapter: document.lm2:34180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34180)

  Source: [document.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-253) · [LMX adapter: document.lm2:34180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34180) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:34180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34180)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3678ac13be0273d7).

  <a id="reading-method-capi_3678ac13be0273d7"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_document_get_elements_by_tag_name_ns`](../../docs/core_catalog/bindings/document.lm2#L34081)

  **Call shape [`dom_document_get_elements_by_tag_name_ns`](../../docs/core_catalog/bindings/document.lm2#L34081):**

  ```lm2
  document.dom\libdom\dom_document_get_elements_by_tag_name_ns(input_doc input_namespace input_localname input_result)
  ```

  **Implementation in header:** [document.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-300) · [LMX adapter: document.lm2:34068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34068)

  Source: [document.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-300) · [LMX adapter: document.lm2:34068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34068) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:34068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34068)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1b33e7599c79e20e).

  <a id="reading-method-capi_1b33e7599c79e20e"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_document_import_node`](../../docs/core_catalog/bindings/document.lm2#L34346)

  **Call shape [`dom_document_import_node`](../../docs/core_catalog/bindings/document.lm2#L34346):**

  ```lm2
  document.dom\libdom\dom_document_import_node(input_doc input_node input_deep input_result)
  ```

  **Implementation in header:** [document.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-265) · [LMX adapter: document.lm2:34332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34332)

  Source: [document.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-265) · [LMX adapter: document.lm2:34332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34332) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:34332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34332)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7204e295937a1fcf).

  <a id="reading-method-capi_7204e295937a1fcf"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_document_normalize`](../../docs/core_catalog/bindings/document.lm2#L35962)

  **Call shape [`dom_document_normalize`](../../docs/core_catalog/bindings/document.lm2#L35962):**

  ```lm2
  document.dom\libdom\dom_document_normalize(input_doc)
  ```

  <a id="worked-capi_ebbf5e7047cfd6d0"></a>
  **LMX example · `dom_document_normalize`**

  Call `dom_document_normalize` once and compare the status with the one expected for this case.

  ```lm2
  observed :document.dom\libdom\dom_exception document.dom\libdom\dom_document_normalize(doc)
  matched :int (observed = expectedStatus)
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **Implementation in header:** [document.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-433) · [LMX adapter: document.lm2:35956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35956)

  Source: [document.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-433) · [LMX adapter: document.lm2:35956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35956) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:35956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35956)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ebbf5e7047cfd6d0).

  <a id="reading-method-capi_ebbf5e7047cfd6d0"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_document_rename_node`](../../docs/core_catalog/bindings/document.lm2#L34367)

  **Call shape [`dom_document_rename_node`](../../docs/core_catalog/bindings/document.lm2#L34367):**

  ```lm2
  document.dom\libdom\dom_document_rename_node(input_doc input_node input_namespace input_qname input_result)
  ```

  **Implementation in header:** [document.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-440) · [LMX adapter: document.lm2:34351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34351)

  Source: [document.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-440) · [LMX adapter: document.lm2:34351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34351) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:34351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34351)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b157ca2889c79eee).

  <a id="reading-method-capi_b157ca2889c79eee"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

### Document metadata and properties

| Arguments | Meaning and use |
| --- | --- |
| `doc` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `result`, `text`, `title`, `name` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `body`, `cookie`, `title`, `uri`, `url`, `version`, `domain`, `strict` | Document/element properties: body, cookie, address, version, language and identifiers. In a get/set pair, the same name denotes the retrieved or assigned property. |

- [`document.dom\dom_document_get_doctype`](../../docs/core_catalog/bindings/document.lm2#L34313)

  **Call shape [`dom_document_get_doctype`](../../docs/core_catalog/bindings/document.lm2#L34313):**

  ```lm2
  document.dom\libdom\dom_document_get_doctype(input_doc input_result)
  ```

  **Implementation in header:** [document.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-133) · [LMX adapter: document.lm2:34305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34305)

  Source: [document.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-133) · [LMX adapter: document.lm2:34305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34305) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:34305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34305)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0fada98327dd9abe).

  <a id="reading-method-capi_0fada98327dd9abe"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_document_get_document_element`](../../docs/core_catalog/bindings/document.lm2#L34327)

  **Call shape [`dom_document_get_document_element`](../../docs/core_catalog/bindings/document.lm2#L34327):**

  ```lm2
  document.dom\libdom\dom_document_get_document_element(input_doc input_result)
  ```

  **Implementation in header:** [document.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-151) · [LMX adapter: document.lm2:34318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34318)

  Source: [document.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-151) · [LMX adapter: document.lm2:34318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34318) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:34318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34318)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1bf897f0e0832027).

  <a id="reading-method-capi_1bf897f0e0832027"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_document_get_dom_config`](../../docs/core_catalog/bindings/document.lm2#L34286)

  **Call shape [`dom_document_get_dom_config`](../../docs/core_catalog/bindings/document.lm2#L34286):**

  ```lm2
  document.dom\libdom\dom_document_get_dom_config(input_doc input_result)
  ```

  **Implementation in header:** [document.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-424) · [LMX adapter: document.lm2:34278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34278)

  Source: [document.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-424) · [LMX adapter: document.lm2:34278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34278) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:34278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34278)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c9ee7995830edae0).

  <a id="reading-method-capi_c9ee7995830edae0"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_document_get_implementation`](../../docs/core_catalog/bindings/document.lm2#L34239)

  **Call shape [`dom_document_get_implementation`](../../docs/core_catalog/bindings/document.lm2#L34239):**

  ```lm2
  document.dom\libdom\dom_document_get_implementation(input_doc input_result)
  ```

  **Implementation in header:** [document.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-142) · [LMX adapter: document.lm2:34231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34231)

  Source: [document.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-142) · [LMX adapter: document.lm2:34231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34231) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:34231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34231)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cae7e7e37a15303e).

  <a id="reading-method-capi_cae7e7e37a15303e"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_document_get_quirks_mode`](../../docs/core_catalog/bindings/document.lm2#L26786)

  **Call shape [`dom_document_get_quirks_mode`](../../docs/core_catalog/bindings/document.lm2#L26786):**

  ```lm2
  document.dom\libdom\dom_document_get_quirks_mode(input_doc input_result)
  ```

  **Implementation in header:** [document.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-453) · [LMX adapter: document.lm2:26778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26778)

  Source: [document.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-453) · [LMX adapter: document.lm2:26778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26778) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:26778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26778)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a1ebfcbe4a5ad8a3).

  <a id="reading-method-capi_a1ebfcbe4a5ad8a3"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_document_get_strict_error_checking`](../../docs/core_catalog/bindings/document.lm2#L34219)

  **Call shape [`dom_document_get_strict_error_checking`](../../docs/core_catalog/bindings/document.lm2#L34219):**

  ```lm2
  document.dom\libdom\dom_document_get_strict_error_checking(input_doc input_result)
  ```

  **Implementation in header:** [document.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-377) · [LMX adapter: document.lm2:34211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34211)

  Source: [document.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-377) · [LMX adapter: document.lm2:34211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34211) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:34211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34211)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6efa0295ddc79b0e).

  <a id="reading-method-capi_6efa0295ddc79b0e"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_document_get_uri`](../../docs/core_catalog/bindings/document.lm2#L34259)

  **Call shape [`dom_document_get_uri`](../../docs/core_catalog/bindings/document.lm2#L34259):**

  ```lm2
  document.dom\libdom\dom_document_get_uri(input_doc input_result)
  ```

  **Implementation in header:** [document.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-397) · [LMX adapter: document.lm2:34244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34244)

  Source: [document.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-397) · [LMX adapter: document.lm2:34244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34244) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:34244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34244)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_255d1a837001c499).

  <a id="reading-method-capi_255d1a837001c499"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_document_get_xml_encoding`](../../docs/core_catalog/bindings/document.lm2#L34266)

  **Call shape [`dom_document_get_xml_encoding`](../../docs/core_catalog/bindings/document.lm2#L34266):**

  ```lm2
  document.dom\libdom\dom_document_get_xml_encoding(input_doc input_result)
  ```

  **Implementation in header:** [document.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-332) · [LMX adapter: document.lm2:34244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34244)

  Source: [document.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-332) · [LMX adapter: document.lm2:34244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34244) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:34244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34244)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b67da83fdb406b51).

  <a id="reading-method-capi_b67da83fdb406b51"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_document_get_xml_standalone`](../../docs/core_catalog/bindings/document.lm2#L34226)

  **Call shape [`dom_document_get_xml_standalone`](../../docs/core_catalog/bindings/document.lm2#L34226):**

  ```lm2
  document.dom\libdom\dom_document_get_xml_standalone(input_doc input_result)
  ```

  **Implementation in header:** [document.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-341) · [LMX adapter: document.lm2:34211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34211)

  Source: [document.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-341) · [LMX adapter: document.lm2:34211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34211) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:34211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34211)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b8400e25db2c1d57).

  <a id="reading-method-capi_b8400e25db2c1d57"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_document_get_xml_version`](../../docs/core_catalog/bindings/document.lm2#L34273)

  **Call shape [`dom_document_get_xml_version`](../../docs/core_catalog/bindings/document.lm2#L34273):**

  ```lm2
  document.dom\libdom\dom_document_get_xml_version(input_doc input_result)
  ```

  <a id="worked-capi_67077679e279ca23"></a>
  **LMX example · `dom_document_get_xml_version`**

  Call `dom_document_get_xml_version` once and compare the status with the one expected for this case.

  ```lm2
  observed :document.dom\libdom\dom_exception document.dom\libdom\dom_document_get_xml_version(doc givenResult)
  matched :int (observed = expectedStatus)
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **Implementation in header:** [document.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-359) · [LMX adapter: document.lm2:34244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34244)

  Source: [document.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-359) · [LMX adapter: document.lm2:34244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34244) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:34244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34244)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_67077679e279ca23).

  <a id="reading-method-capi_67077679e279ca23"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_document_set_quirks_mode`](../../docs/core_catalog/bindings/document.lm2#L26773)

  **Call shape [`dom_document_set_quirks_mode`](../../docs/core_catalog/bindings/document.lm2#L26773):**

  ```lm2
  document.dom\libdom\dom_document_set_quirks_mode(input_doc input_quirks)
  ```

  **Implementation in header:** [document.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-462) · [LMX adapter: document.lm2:26765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26765)

  Source: [document.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-462) · [LMX adapter: document.lm2:26765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26765) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:26765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26765)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d9925e1343040494).

  <a id="reading-method-capi_d9925e1343040494"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_document_set_strict_error_checking`](../../docs/core_catalog/bindings/document.lm2#L33986)

  **Call shape [`dom_document_set_strict_error_checking`](../../docs/core_catalog/bindings/document.lm2#L33986):**

  ```lm2
  document.dom\libdom\dom_document_set_strict_error_checking(input_doc input_strict)
  ```

  **Implementation in header:** [document.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-387) · [LMX adapter: document.lm2:33978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33978)

  Source: [document.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-387) · [LMX adapter: document.lm2:33978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33978) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:33978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33978)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e118e5a4d721a82e).

  <a id="reading-method-capi_e118e5a4d721a82e"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_document_set_uri`](../../docs/core_catalog/bindings/document.lm2#L33999)

  **Call shape [`dom_document_set_uri`](../../docs/core_catalog/bindings/document.lm2#L33999):**

  ```lm2
  document.dom\libdom\dom_document_set_uri(input_doc input_uri)
  ```

  **Implementation in header:** [document.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-406) · [LMX adapter: document.lm2:33991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33991)

  Source: [document.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-406) · [LMX adapter: document.lm2:33991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33991) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:33991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33991)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d4ea939e7bf0e3f1).

  <a id="reading-method-capi_d4ea939e7bf0e3f1"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_document_set_xml_standalone`](../../docs/core_catalog/bindings/document.lm2#L33974)

  **Call shape [`dom_document_set_xml_standalone`](../../docs/core_catalog/bindings/document.lm2#L33974):**

  ```lm2
  document.dom\libdom\dom_document_set_xml_standalone(input_doc input_standalone)
  ```

  **Implementation in header:** [document.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-350) · [LMX adapter: document.lm2:33966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33966)

  Source: [document.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-350) · [LMX adapter: document.lm2:33966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33966) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:33966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33966)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a3d47652c366015f).

  <a id="reading-method-capi_a3d47652c366015f"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_document_set_xml_version`](../../docs/core_catalog/bindings/document.lm2#L34011)

  **Call shape [`dom_document_set_xml_version`](../../docs/core_catalog/bindings/document.lm2#L34011):**

  ```lm2
  document.dom\libdom\dom_document_set_xml_version(input_doc input_version)
  ```

  **Implementation in header:** [document.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-368) · [LMX adapter: document.lm2:34003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34003)

  Source: [document.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-368) · [LMX adapter: document.lm2:34003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34003) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:34003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34003)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2a7ceae207b74be8).

  <a id="reading-method-capi_2a7ceae207b74be8"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_document_type_get_entities`](../../docs/core_catalog/bindings/document.lm2#L34431)

  **Call shape [`dom_document_type_get_entities`](../../docs/core_catalog/bindings/document.lm2#L34431):**

  ```lm2
  document.dom\libdom\dom_document_type_get_entities(input_doc_type input_result)
  ```

  **Implementation in header:** [document_type.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument_type.h&lang=en#line-51) · [LMX adapter: document.lm2:34423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34423)

  Source: [document_type.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument_type.h&lang=en#line-51) · [LMX adapter: document.lm2:34423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34423)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2cc7b6e4246aa76e).

  <a id="reading-method-capi_2cc7b6e4246aa76e"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_document_type_get_internal_subset`](../../docs/core_catalog/bindings/document.lm2#L34397)

  **Call shape [`dom_document_type_get_internal_subset`](../../docs/core_catalog/bindings/document.lm2#L34397):**

  ```lm2
  document.dom\libdom\dom_document_type_get_internal_subset(input_doc_type input_result)
  ```

  **Implementation in header:** [document_type.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument_type.h&lang=en#line-93) · [LMX adapter: document.lm2:34389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34389)

  Source: [document_type.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument_type.h&lang=en#line-93) · [LMX adapter: document.lm2:34389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34389)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ed9678d10db7a547).

  <a id="reading-method-capi_ed9678d10db7a547"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_document_type_get_name`](../../docs/core_catalog/bindings/document.lm2#L34404)

  **Call shape [`dom_document_type_get_name`](../../docs/core_catalog/bindings/document.lm2#L34404):**

  ```lm2
  document.dom\libdom\dom_document_type_get_name(input_doc_type input_result)
  ```

  **Implementation in header:** [document_type.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument_type.h&lang=en#line-42) · [LMX adapter: document.lm2:34389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34389)

  Source: [document_type.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument_type.h&lang=en#line-42) · [LMX adapter: document.lm2:34389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34389)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e3dc42a6f6df72fa).

  <a id="reading-method-capi_e3dc42a6f6df72fa"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_document_type_get_notations`](../../docs/core_catalog/bindings/document.lm2#L34438)

  **Call shape [`dom_document_type_get_notations`](../../docs/core_catalog/bindings/document.lm2#L34438):**

  ```lm2
  document.dom\libdom\dom_document_type_get_notations(input_doc_type input_result)
  ```

  **Implementation in header:** [document_type.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument_type.h&lang=en#line-61) · [LMX adapter: document.lm2:34423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34423)

  Source: [document_type.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument_type.h&lang=en#line-61) · [LMX adapter: document.lm2:34423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34423)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a73cc3ddfe24f92d).

  <a id="reading-method-capi_a73cc3ddfe24f92d"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_document_type_get_public_id`](../../docs/core_catalog/bindings/document.lm2#L34411)

  **Call shape [`dom_document_type_get_public_id`](../../docs/core_catalog/bindings/document.lm2#L34411):**

  ```lm2
  document.dom\libdom\dom_document_type_get_public_id(input_doc_type input_result)
  ```

  **Implementation in header:** [document_type.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument_type.h&lang=en#line-71) · [LMX adapter: document.lm2:34389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34389)

  Source: [document_type.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument_type.h&lang=en#line-71) · [LMX adapter: document.lm2:34389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34389)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5833d6487a7f1125).

  <a id="reading-method-capi_5833d6487a7f1125"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_document_type_get_system_id`](../../docs/core_catalog/bindings/document.lm2#L34418)

  **Call shape [`dom_document_type_get_system_id`](../../docs/core_catalog/bindings/document.lm2#L34418):**

  ```lm2
  document.dom\libdom\dom_document_type_get_system_id(input_doc_type input_result)
  ```

  **Implementation in header:** [document_type.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument_type.h&lang=en#line-82) · [LMX adapter: document.lm2:34389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34389)

  Source: [document_type.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument_type.h&lang=en#line-82) · [LMX adapter: document.lm2:34389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34389)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ee51f25d9647870c).

  <a id="reading-method-capi_ee51f25d9647870c"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_document_close`](../../docs/core_catalog/bindings/document.lm2#L35707)

  **Call shape [`dom_html_document_close`](../../docs/core_catalog/bindings/document.lm2#L35707):**

  ```lm2
  document.dom\libdom\dom_html_document_close(input_doc)
  ```

  **Implementation in header:** [html_document.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-207) · [LMX adapter: document.lm2:35702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35702)

  Source: [html_document.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-207) · [LMX adapter: document.lm2:35702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35702)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2d6042ca4a9a953a).

  <a id="reading-method-capi_2d6042ca4a9a953a"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_document_get_body`](../../docs/core_catalog/bindings/document.lm2#L28361)

  **Call shape [`dom_html_document_get_body`](../../docs/core_catalog/bindings/document.lm2#L28361):**

  ```lm2
  document.dom\libdom\dom_html_document_get_body(input_doc input_body)
  ```

  **Implementation in header:** [html_document.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-110) · [LMX adapter: document.lm2:28354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28354)

  Source: [html_document.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-110) · [LMX adapter: document.lm2:28354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28354)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_56d95ac8aa64b198).

  <a id="reading-method-capi_56d95ac8aa64b198"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_document_get_cookie`](../../docs/core_catalog/bindings/document.lm2#L28269)

  **Call shape [`dom_html_document_get_cookie`](../../docs/core_catalog/bindings/document.lm2#L28269):**

  ```lm2
  document.dom\libdom\dom_html_document_get_cookie(input_doc input_cookie)
  ```

  **Implementation in header:** [html_document.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-180) · [LMX adapter: document.lm2:28262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28262)

  Source: [html_document.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-180) · [LMX adapter: document.lm2:28262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28262)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b34e55e1ee395d36).

  <a id="reading-method-capi_b34e55e1ee395d36"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_document_get_domain`](../../docs/core_catalog/bindings/document.lm2#L28280)

  **Call shape [`dom_html_document_get_domain`](../../docs/core_catalog/bindings/document.lm2#L28280):**

  ```lm2
  document.dom\libdom\dom_html_document_get_domain(input_doc input_domain)
  ```

  **Implementation in header:** [html_document.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-92) · [LMX adapter: document.lm2:28273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28273)

  Source: [html_document.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-92) · [LMX adapter: document.lm2:28273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28273)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a71fc049f61d4f06).

  <a id="reading-method-capi_a71fc049f61d4f06"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_document_get_elements_by_name`](../../docs/core_catalog/bindings/document.lm2#L28257)

  **Call shape [`dom_html_document_get_elements_by_name`](../../docs/core_catalog/bindings/document.lm2#L28257):**

  ```lm2
  document.dom\libdom\dom_html_document_get_elements_by_name(input_doc input_name input_list)
  ```

  **Implementation in header:** [html_document.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-234) · [LMX adapter: document.lm2:28248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28248)

  Source: [html_document.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-234) · [LMX adapter: document.lm2:28248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28248) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1a0b65d6f670348a).

  <a id="reading-method-capi_1a0b65d6f670348a"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_document_get_links`](../../docs/core_catalog/bindings/document.lm2#L28349)

  **Call shape [`dom_html_document_get_links`](../../docs/core_catalog/bindings/document.lm2#L28349):**

  ```lm2
  document.dom\libdom\dom_html_document_get_links(input_doc input_col)
  ```

  **Implementation in header:** [html_document.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-150) · [LMX adapter: document.lm2:28318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28318)

  Source: [html_document.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-150) · [LMX adapter: document.lm2:28318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28318)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c7f1e860cde6bd7b).

  <a id="reading-method-capi_c7f1e860cde6bd7b"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_document_get_referrer`](../../docs/core_catalog/bindings/document.lm2#L28291)

  **Call shape [`dom_html_document_get_referrer`](../../docs/core_catalog/bindings/document.lm2#L28291):**

  ```lm2
  document.dom\libdom\dom_html_document_get_referrer(input_doc input_referrer)
  ```

  **Implementation in header:** [html_document.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-83) · [LMX adapter: document.lm2:28284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28284)

  Source: [html_document.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-83) · [LMX adapter: document.lm2:28284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28284)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c31774732d48d57b).

  <a id="reading-method-capi_c31774732d48d57b"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_document_get_title`](../../docs/core_catalog/bindings/document.lm2#L28302)

  **Call shape [`dom_html_document_get_title`](../../docs/core_catalog/bindings/document.lm2#L28302):**

  ```lm2
  document.dom\libdom\dom_html_document_get_title(input_doc input_title)
  ```

  **Implementation in header:** [html_document.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-65) · [LMX adapter: document.lm2:28295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28295)

  Source: [html_document.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-65) · [LMX adapter: document.lm2:28295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28295)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2266bd3d818feb4f).

  <a id="reading-method-capi_2266bd3d818feb4f"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_document_get_url`](../../docs/core_catalog/bindings/document.lm2#L28313)

  **Call shape [`dom_html_document_get_url`](../../docs/core_catalog/bindings/document.lm2#L28313):**

  ```lm2
  document.dom\libdom\dom_html_document_get_url(input_doc input_url)
  ```

  **Implementation in header:** [html_document.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-101) · [LMX adapter: document.lm2:28306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28306)

  Source: [html_document.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-101) · [LMX adapter: document.lm2:28306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28306)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_40974c8e2e7ba94e).

  <a id="reading-method-capi_40974c8e2e7ba94e"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_document_open`](../../docs/core_catalog/bindings/document.lm2#L35712)

  **Call shape [`dom_html_document_open`](../../docs/core_catalog/bindings/document.lm2#L35712):**

  ```lm2
  document.dom\libdom\dom_html_document_open(input_doc)
  ```

  **Implementation in header:** [html_document.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-199) · [LMX adapter: document.lm2:35702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35702)

  Source: [html_document.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-199) · [LMX adapter: document.lm2:35702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35702)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_79a280436ef449d3).

  <a id="reading-method-capi_79a280436ef449d3"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_document_set_body`](../../docs/core_catalog/bindings/document.lm2#L28373)

  **Call shape [`dom_html_document_set_body`](../../docs/core_catalog/bindings/document.lm2#L28373):**

  ```lm2
  document.dom\libdom\dom_html_document_set_body(input_doc input_body)
  ```

  **Implementation in header:** [html_document.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-120) · [LMX adapter: document.lm2:28366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28366)

  Source: [html_document.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-120) · [LMX adapter: document.lm2:28366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28366)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_745ecf98400d488e).

  <a id="reading-method-capi_745ecf98400d488e"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_document_set_cookie`](../../docs/core_catalog/bindings/document.lm2#L28215)

  **Call shape [`dom_html_document_set_cookie`](../../docs/core_catalog/bindings/document.lm2#L28215):**

  ```lm2
  document.dom\libdom\dom_html_document_set_cookie(input_doc input_cookie)
  ```

  **Implementation in header:** [html_document.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-189) · [LMX adapter: document.lm2:28208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28208)

  Source: [html_document.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-189) · [LMX adapter: document.lm2:28208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28208)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cd5438b90f324930).

  <a id="reading-method-capi_cd5438b90f324930"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_document_set_title`](../../docs/core_catalog/bindings/document.lm2#L28243)

  **Call shape [`dom_html_document_set_title`](../../docs/core_catalog/bindings/document.lm2#L28243):**

  ```lm2
  document.dom\libdom\dom_html_document_set_title(input_doc input_title)
  ```

  **Implementation in header:** [html_document.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-74) · [LMX adapter: document.lm2:28236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28236)

  Source: [html_document.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-74) · [LMX adapter: document.lm2:28236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28236)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d593904c4ce769ef).

  <a id="reading-method-capi_d593904c4ce769ef"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_document_write`](../../docs/core_catalog/bindings/document.lm2#L28226)

  **Call shape [`dom_html_document_write`](../../docs/core_catalog/bindings/document.lm2#L28226):**

  ```lm2
  document.dom\libdom\dom_html_document_write(input_doc input_text)
  ```

  **Implementation in header:** [html_document.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-216) · [LMX adapter: document.lm2:28219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28219)

  Source: [html_document.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-216) · [LMX adapter: document.lm2:28219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28219) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_83eaad055c43b203).

  <a id="reading-method-capi_83eaad055c43b203"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_document_writeln`](../../docs/core_catalog/bindings/document.lm2#L28232)

  **Call shape [`dom_html_document_writeln`](../../docs/core_catalog/bindings/document.lm2#L28232):**

  ```lm2
  document.dom\libdom\dom_html_document_writeln(input_doc input_text)
  ```

  **Implementation in header:** [html_document.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-225) · [LMX adapter: document.lm2:28219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28219)

  Source: [html_document.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-225) · [LMX adapter: document.lm2:28219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28219) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8d22767131226816).

  <a id="reading-method-capi_8d22767131226816"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

### Page structure elements

| Arguments | Meaning and use |
| --- | --- |
| `ele`, `element`, `node`, `doc`, `object` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `text`, `result`, `content`, `title`, `name`, `qname`, `namespace` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `version`, `title`, `dir`, `id`, `lang`, `class_name` | Document/element properties: body, cookie, address, version, language and identifiers. In a get/set pair, the same name denotes the retrieved or assigned property. |

- [`document.dom\dom_html_base_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L27642)

  **Call shape [`dom_html_base_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L27642):**

  ```lm2
  document.dom\libdom\dom_html_base_element_get_href(input_element input_href)
  ```

  **Macro-generated implementation:** [html_base_element.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_base_element.c&lang=en#line-183) · [macro body: html_base_element.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_base_element.c&lang=en#line-146)

  Source: [html_base_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_base_element.h&lang=en#line-17) · [LMX adapter: document.lm2:27635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27635)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_19dd6a0c35ae7ec1).

  <a id="reading-method-capi_19dd6a0c35ae7ec1"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_base_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L27653)

  **Call shape [`dom_html_base_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L27653):**

  ```lm2
  document.dom\libdom\dom_html_base_element_get_target(input_element input_target)
  ```

  **Macro-generated implementation:** [html_base_element.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_base_element.c&lang=en#line-184) · [macro body: html_base_element.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_base_element.c&lang=en#line-146)

  Source: [html_base_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_base_element.h&lang=en#line-23) · [LMX adapter: document.lm2:27646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27646)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1408a9bad95dd18c).

  <a id="reading-method-capi_1408a9bad95dd18c"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_base_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L27619)

  **Call shape [`dom_html_base_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L27619):**

  ```lm2
  document.dom\libdom\dom_html_base_element_set_href(input_element input_href)
  ```

  **Macro-generated implementation:** [html_base_element.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_base_element.c&lang=en#line-183) · [macro body: html_base_element.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_base_element.c&lang=en#line-163)

  Source: [html_base_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_base_element.h&lang=en#line-20) · [LMX adapter: document.lm2:27612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27612)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4a409fd6f1294959).

  <a id="reading-method-capi_4a409fd6f1294959"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_base_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L27630)

  **Call shape [`dom_html_base_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L27630):**

  ```lm2
  document.dom\libdom\dom_html_base_element_set_target(input_element input_target)
  ```

  **Macro-generated implementation:** [html_base_element.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_base_element.c&lang=en#line-184) · [macro body: html_base_element.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_base_element.c&lang=en#line-163)

  Source: [html_base_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_base_element.h&lang=en#line-26) · [LMX adapter: document.lm2:27623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27623)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_53d5854f8f5e6929).

  <a id="reading-method-capi_53d5854f8f5e6929"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_body_element_get_a_link`](../../docs/core_catalog/bindings/document.lm2#L27808)

  **Call shape [`dom_html_body_element_get_a_link`](../../docs/core_catalog/bindings/document.lm2#L27808):**

  ```lm2
  document.dom\libdom\dom_html_body_element_get_a_link(input_ele input_a_link)
  ```

  **Macro-generated implementation:** [html_body_element.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=en#line-185) · [macro body: html_body_element.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=en#line-148)

  Source: [html_body_element.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_body_element.h&lang=en#line-16) · [LMX adapter: document.lm2:27801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27801)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7e1039fad3743f41).

  <a id="reading-method-capi_7e1039fad3743f41"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_body_element_get_background`](../../docs/core_catalog/bindings/document.lm2#L27819)

  **Call shape [`dom_html_body_element_get_background`](../../docs/core_catalog/bindings/document.lm2#L27819):**

  ```lm2
  document.dom\libdom\dom_html_body_element_get_background(input_ele input_background)
  ```

  **Macro-generated implementation:** [html_body_element.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=en#line-186) · [macro body: html_body_element.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=en#line-148)

  Source: [html_body_element.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_body_element.h&lang=en#line-28) · [LMX adapter: document.lm2:27812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27812)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_bba7c04a10b3d898).

  <a id="reading-method-capi_bba7c04a10b3d898"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_body_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L27830)

  **Call shape [`dom_html_body_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L27830):**

  ```lm2
  document.dom\libdom\dom_html_body_element_get_bg_color(input_ele input_bg_color)
  ```

  **Macro-generated implementation:** [html_body_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=en#line-187) · [macro body: html_body_element.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=en#line-148)

  Source: [html_body_element.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_body_element.h&lang=en#line-34) · [LMX adapter: document.lm2:27823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27823)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_94aed3daebf1b13f).

  <a id="reading-method-capi_94aed3daebf1b13f"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_body_element_get_link`](../../docs/core_catalog/bindings/document.lm2#L27841)

  **Call shape [`dom_html_body_element_get_link`](../../docs/core_catalog/bindings/document.lm2#L27841):**

  ```lm2
  document.dom\libdom\dom_html_body_element_get_link(input_ele input_link)
  ```

  **Macro-generated implementation:** [html_body_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=en#line-188) · [macro body: html_body_element.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=en#line-148)

  Source: [html_body_element.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_body_element.h&lang=en#line-40) · [LMX adapter: document.lm2:27834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27834)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_72fd89a7a796a468).

  <a id="reading-method-capi_72fd89a7a796a468"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_body_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L27852)

  **Call shape [`dom_html_body_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L27852):**

  ```lm2
  document.dom\libdom\dom_html_body_element_get_text(input_ele input_text)
  ```

  **Macro-generated implementation:** [html_body_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=en#line-189) · [macro body: html_body_element.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=en#line-148)

  Source: [html_body_element.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_body_element.h&lang=en#line-46) · [LMX adapter: document.lm2:27845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27845)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b78e80036c8c3c9a).

  <a id="reading-method-capi_b78e80036c8c3c9a"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_body_element_get_v_link`](../../docs/core_catalog/bindings/document.lm2#L27863)

  **Call shape [`dom_html_body_element_get_v_link`](../../docs/core_catalog/bindings/document.lm2#L27863):**

  ```lm2
  document.dom\libdom\dom_html_body_element_get_v_link(input_ele input_v_link)
  ```

  **Macro-generated implementation:** [html_body_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=en#line-190) · [macro body: html_body_element.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=en#line-148)

  Source: [html_body_element.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_body_element.h&lang=en#line-22) · [LMX adapter: document.lm2:27856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27856)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_457ba65d8a110718).

  <a id="reading-method-capi_457ba65d8a110718"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_body_element_set_a_link`](../../docs/core_catalog/bindings/document.lm2#L27741)

  **Call shape [`dom_html_body_element_set_a_link`](../../docs/core_catalog/bindings/document.lm2#L27741):**

  ```lm2
  document.dom\libdom\dom_html_body_element_set_a_link(input_ele input_a_link)
  ```

  **Macro-generated implementation:** [html_body_element.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=en#line-185) · [macro body: html_body_element.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=en#line-165)

  Source: [html_body_element.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_body_element.h&lang=en#line-19) · [LMX adapter: document.lm2:27734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27734)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8e32b466b0a75950).

  <a id="reading-method-capi_8e32b466b0a75950"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_body_element_set_background`](../../docs/core_catalog/bindings/document.lm2#L27752)

  **Call shape [`dom_html_body_element_set_background`](../../docs/core_catalog/bindings/document.lm2#L27752):**

  ```lm2
  document.dom\libdom\dom_html_body_element_set_background(input_ele input_background)
  ```

  **Macro-generated implementation:** [html_body_element.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=en#line-186) · [macro body: html_body_element.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=en#line-165)

  Source: [html_body_element.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_body_element.h&lang=en#line-31) · [LMX adapter: document.lm2:27745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27745)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f2f0ae64158fb7d9).

  <a id="reading-method-capi_f2f0ae64158fb7d9"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_body_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L27763)

  **Call shape [`dom_html_body_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L27763):**

  ```lm2
  document.dom\libdom\dom_html_body_element_set_bg_color(input_ele input_bg_color)
  ```

  **Macro-generated implementation:** [html_body_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=en#line-187) · [macro body: html_body_element.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=en#line-165)

  Source: [html_body_element.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_body_element.h&lang=en#line-37) · [LMX adapter: document.lm2:27756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27756)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_46dffe23a80333bc).

  <a id="reading-method-capi_46dffe23a80333bc"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_body_element_set_link`](../../docs/core_catalog/bindings/document.lm2#L27774)

  **Call shape [`dom_html_body_element_set_link`](../../docs/core_catalog/bindings/document.lm2#L27774):**

  ```lm2
  document.dom\libdom\dom_html_body_element_set_link(input_ele input_link)
  ```

  **Macro-generated implementation:** [html_body_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=en#line-188) · [macro body: html_body_element.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=en#line-165)

  Source: [html_body_element.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_body_element.h&lang=en#line-43) · [LMX adapter: document.lm2:27767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27767)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2258a054e7af04dd).

  <a id="reading-method-capi_2258a054e7af04dd"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_body_element_set_text`](../../docs/core_catalog/bindings/document.lm2#L27785)

  **Call shape [`dom_html_body_element_set_text`](../../docs/core_catalog/bindings/document.lm2#L27785):**

  ```lm2
  document.dom\libdom\dom_html_body_element_set_text(input_ele input_text)
  ```

  **Macro-generated implementation:** [html_body_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=en#line-189) · [macro body: html_body_element.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=en#line-165)

  Source: [html_body_element.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_body_element.h&lang=en#line-49) · [LMX adapter: document.lm2:27778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27778)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_edf560074a2de5c1).

  <a id="reading-method-capi_edf560074a2de5c1"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_body_element_set_v_link`](../../docs/core_catalog/bindings/document.lm2#L27796)

  **Call shape [`dom_html_body_element_set_v_link`](../../docs/core_catalog/bindings/document.lm2#L27796):**

  ```lm2
  document.dom\libdom\dom_html_body_element_set_v_link(input_ele input_v_link)
  ```

  **Macro-generated implementation:** [html_body_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=en#line-190) · [macro body: html_body_element.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=en#line-165)

  Source: [html_body_element.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_body_element.h&lang=en#line-25) · [LMX adapter: document.lm2:27789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27789)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7581ab1f1024b9db).

  <a id="reading-method-capi_7581ab1f1024b9db"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_element_get_class_name`](../../docs/core_catalog/bindings/document.lm2#L34861)

  **Call shape [`dom_html_element_get_class_name`](../../docs/core_catalog/bindings/document.lm2#L34861):**

  ```lm2
  document.dom\libdom\dom_html_element_get_class_name(input_element input_class_name)
  ```

  **Implementation in header:** [html_element.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=en#line-129) · [LMX adapter: document.lm2:34853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34853)

  Source: [html_element.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=en#line-129) · [LMX adapter: document.lm2:34853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34853)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5d7b89e1938a1080).

  <a id="reading-method-capi_5d7b89e1938a1080"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_element_get_dir`](../../docs/core_catalog/bindings/document.lm2#L34873)

  **Call shape [`dom_html_element_get_dir`](../../docs/core_catalog/bindings/document.lm2#L34873):**

  ```lm2
  document.dom\libdom\dom_html_element_get_dir(input_element input_dir)
  ```

  **Implementation in header:** [html_element.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=en#line-111) · [LMX adapter: document.lm2:34865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34865)

  Source: [html_element.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=en#line-111) · [LMX adapter: document.lm2:34865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34865)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5f8ab384c83a01a9).

  <a id="reading-method-capi_5f8ab384c83a01a9"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_element_get_id`](../../docs/core_catalog/bindings/document.lm2#L34885)

  **Call shape [`dom_html_element_get_id`](../../docs/core_catalog/bindings/document.lm2#L34885):**

  ```lm2
  document.dom\libdom\dom_html_element_get_id(input_element input_id)
  ```

  **Implementation in header:** [html_element.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=en#line-57) · [LMX adapter: document.lm2:34877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34877)

  Source: [html_element.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=en#line-57) · [LMX adapter: document.lm2:34877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34877)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_efc529c4d165a2d3).

  <a id="reading-method-capi_efc529c4d165a2d3"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_element_get_lang`](../../docs/core_catalog/bindings/document.lm2#L34897)

  **Call shape [`dom_html_element_get_lang`](../../docs/core_catalog/bindings/document.lm2#L34897):**

  ```lm2
  document.dom\libdom\dom_html_element_get_lang(input_element input_lang)
  ```

  **Implementation in header:** [html_element.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=en#line-93) · [LMX adapter: document.lm2:34889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34889)

  Source: [html_element.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=en#line-93) · [LMX adapter: document.lm2:34889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34889)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cea6d9c57a485848).

  <a id="reading-method-capi_cea6d9c57a485848"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_element_get_tag_type`](../../docs/core_catalog/bindings/document.lm2#L26657)

  **Call shape [`dom_html_element_get_tag_type`](../../docs/core_catalog/bindings/document.lm2#L26657):**

  ```lm2
  document.dom\libdom\dom_html_element_get_tag_type(input_element input_type)
  ```

  **Implementation in header:** [html_element.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=en#line-149) · [LMX adapter: document.lm2:26649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26649)

  Source: [html_element.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=en#line-149) · [LMX adapter: document.lm2:26649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26649)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_838ea88fa33e7c3f).

  <a id="reading-method-capi_838ea88fa33e7c3f"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_element_get_title`](../../docs/core_catalog/bindings/document.lm2#L34909)

  **Call shape [`dom_html_element_get_title`](../../docs/core_catalog/bindings/document.lm2#L34909):**

  ```lm2
  document.dom\libdom\dom_html_element_get_title(input_element input_title)
  ```

  **Implementation in header:** [html_element.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=en#line-75) · [LMX adapter: document.lm2:34901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34901)

  Source: [html_element.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=en#line-75) · [LMX adapter: document.lm2:34901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34901)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b0b3157715cea927).

  <a id="reading-method-capi_b0b3157715cea927"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_element_set_class_name`](../../docs/core_catalog/bindings/document.lm2#L34800)

  **Call shape [`dom_html_element_set_class_name`](../../docs/core_catalog/bindings/document.lm2#L34800):**

  ```lm2
  document.dom\libdom\dom_html_element_set_class_name(input_element input_class_name)
  ```

  **Implementation in header:** [html_element.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=en#line-139) · [LMX adapter: document.lm2:34792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34792)

  Source: [html_element.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=en#line-139) · [LMX adapter: document.lm2:34792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34792)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8c84e56bda071e8f).

  <a id="reading-method-capi_8c84e56bda071e8f"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_element_set_dir`](../../docs/core_catalog/bindings/document.lm2#L34812)

  **Call shape [`dom_html_element_set_dir`](../../docs/core_catalog/bindings/document.lm2#L34812):**

  ```lm2
  document.dom\libdom\dom_html_element_set_dir(input_element input_dir)
  ```

  **Implementation in header:** [html_element.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=en#line-120) · [LMX adapter: document.lm2:34804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34804)

  Source: [html_element.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=en#line-120) · [LMX adapter: document.lm2:34804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34804)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_faa5bbbf4169e4b6).

  <a id="reading-method-capi_faa5bbbf4169e4b6"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_element_set_id`](../../docs/core_catalog/bindings/document.lm2#L34824)

  **Call shape [`dom_html_element_set_id`](../../docs/core_catalog/bindings/document.lm2#L34824):**

  ```lm2
  document.dom\libdom\dom_html_element_set_id(input_element input_id)
  ```

  **Implementation in header:** [html_element.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=en#line-66) · [LMX adapter: document.lm2:34816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34816)

  Source: [html_element.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=en#line-66) · [LMX adapter: document.lm2:34816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34816)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c511003290f86e7d).

  <a id="reading-method-capi_c511003290f86e7d"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_element_set_lang`](../../docs/core_catalog/bindings/document.lm2#L34836)

  **Call shape [`dom_html_element_set_lang`](../../docs/core_catalog/bindings/document.lm2#L34836):**

  ```lm2
  document.dom\libdom\dom_html_element_set_lang(input_element input_lang)
  ```

  **Implementation in header:** [html_element.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=en#line-102) · [LMX adapter: document.lm2:34828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34828)

  Source: [html_element.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=en#line-102) · [LMX adapter: document.lm2:34828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34828)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b8988dd36e8f1fde).

  <a id="reading-method-capi_b8988dd36e8f1fde"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_element_set_title`](../../docs/core_catalog/bindings/document.lm2#L34848)

  **Call shape [`dom_html_element_set_title`](../../docs/core_catalog/bindings/document.lm2#L34848):**

  ```lm2
  document.dom\libdom\dom_html_element_set_title(input_element input_title)
  ```

  **Implementation in header:** [html_element.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=en#line-84) · [LMX adapter: document.lm2:34840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34840)

  Source: [html_element.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=en#line-84) · [LMX adapter: document.lm2:34840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34840)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2a359cd288f3e06b).

  <a id="reading-method-capi_2a359cd288f3e06b"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_head_element_get_profile`](../../docs/core_catalog/bindings/document.lm2#L34933)

  **Call shape [`dom_html_head_element_get_profile`](../../docs/core_catalog/bindings/document.lm2#L34933):**

  ```lm2
  document.dom\libdom\dom_html_head_element_get_profile(input_element input_profile)
  ```

  **C implementation:** [html_head_element.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_head_element.c&lang=en#line-146)

  Source: [html_head_element.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_head_element.h&lang=en#line-15) · [LMX adapter: document.lm2:34926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34926)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4c6774ccef3fffde).

  <a id="reading-method-capi_4c6774ccef3fffde"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_head_element_set_profile`](../../docs/core_catalog/bindings/document.lm2#L34921)

  **Call shape [`dom_html_head_element_set_profile`](../../docs/core_catalog/bindings/document.lm2#L34921):**

  ```lm2
  document.dom\libdom\dom_html_head_element_set_profile(input_element input_profile)
  ```

  **C implementation:** [html_head_element.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_head_element.c&lang=en#line-161)

  Source: [html_head_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_head_element.h&lang=en#line-17) · [LMX adapter: document.lm2:34914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34914)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_85027bce02526144).

  <a id="reading-method-capi_85027bce02526144"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_html_element_get_version`](../../docs/core_catalog/bindings/document.lm2#L34957)

  **Call shape [`dom_html_html_element_get_version`](../../docs/core_catalog/bindings/document.lm2#L34957):**

  ```lm2
  document.dom\libdom\dom_html_html_element_get_version(input_element input_version)
  ```

  <a id="worked-capi_7b6dee0ec45cb7dc"></a>
  **LMX example · `dom_html_html_element_get_version`**

  Call `dom_html_html_element_get_version` once and compare the status with the one expected for this case.

  ```lm2
  observed :document.dom\libdom\dom_exception document.dom\libdom\dom_html_html_element_get_version(element version)
  matched :int (observed = expectedStatus)
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [html_html_element.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_html_element.c&lang=en#line-147)

  Source: [html_html_element.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_html_element.h&lang=en#line-15) · [LMX adapter: document.lm2:34950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34950)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7b6dee0ec45cb7dc).

  <a id="reading-method-capi_7b6dee0ec45cb7dc"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_html_element_set_version`](../../docs/core_catalog/bindings/document.lm2#L34945)

  **Call shape [`dom_html_html_element_set_version`](../../docs/core_catalog/bindings/document.lm2#L34945):**

  ```lm2
  document.dom\libdom\dom_html_html_element_set_version(input_element input_version)
  ```

  **C implementation:** [html_html_element.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_html_element.c&lang=en#line-162)

  Source: [html_html_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_html_element.h&lang=en#line-17) · [LMX adapter: document.lm2:34938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34938)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e2c650457db8d7ed).

  <a id="reading-method-capi_e2c650457db8d7ed"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_meta_element_get_content`](../../docs/core_catalog/bindings/document.lm2#L30412)

  **Call shape [`dom_html_meta_element_get_content`](../../docs/core_catalog/bindings/document.lm2#L30412):**

  ```lm2
  document.dom\libdom\dom_html_meta_element_get_content(input_ele input_content)
  ```

  **Macro-generated implementation:** [html_meta_element.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=en#line-181) · [macro body: html_meta_element.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=en#line-146)

  Source: [html_meta_element.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_meta_element.h&lang=en#line-15) · [LMX adapter: document.lm2:30405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30405)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5af734f40497c23d).

  <a id="reading-method-capi_5af734f40497c23d"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_meta_element_get_http_equiv`](../../docs/core_catalog/bindings/document.lm2#L30423)

  **Call shape [`dom_html_meta_element_get_http_equiv`](../../docs/core_catalog/bindings/document.lm2#L30423):**

  ```lm2
  document.dom\libdom\dom_html_meta_element_get_http_equiv(input_ele input_http_equiv)
  ```

  **Macro-generated implementation:** [html_meta_element.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=en#line-182) · [macro body: html_meta_element.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=en#line-146)

  Source: [html_meta_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_meta_element.h&lang=en#line-21) · [LMX adapter: document.lm2:30416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30416)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_004bc4421db0f779).

  <a id="reading-method-capi_004bc4421db0f779"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_meta_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L30434)

  **Call shape [`dom_html_meta_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L30434):**

  ```lm2
  document.dom\libdom\dom_html_meta_element_get_name(input_ele input_name)
  ```

  **Macro-generated implementation:** [html_meta_element.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=en#line-183) · [macro body: html_meta_element.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=en#line-146)

  Source: [html_meta_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_meta_element.h&lang=en#line-27) · [LMX adapter: document.lm2:30427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30427)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7cbdca6dab67646a).

  <a id="reading-method-capi_7cbdca6dab67646a"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_meta_element_get_scheme`](../../docs/core_catalog/bindings/document.lm2#L30445)

  **Call shape [`dom_html_meta_element_get_scheme`](../../docs/core_catalog/bindings/document.lm2#L30445):**

  ```lm2
  document.dom\libdom\dom_html_meta_element_get_scheme(input_ele input_scheme)
  ```

  **Macro-generated implementation:** [html_meta_element.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=en#line-184) · [macro body: html_meta_element.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=en#line-146)

  Source: [html_meta_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_meta_element.h&lang=en#line-33) · [LMX adapter: document.lm2:30438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30438)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_eb3171381a113d44).

  <a id="reading-method-capi_eb3171381a113d44"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_meta_element_set_content`](../../docs/core_catalog/bindings/document.lm2#L30367)

  **Call shape [`dom_html_meta_element_set_content`](../../docs/core_catalog/bindings/document.lm2#L30367):**

  ```lm2
  document.dom\libdom\dom_html_meta_element_set_content(input_ele input_content)
  ```

  **Macro-generated implementation:** [html_meta_element.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=en#line-181) · [macro body: html_meta_element.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=en#line-146)

  Source: [html_meta_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_meta_element.h&lang=en#line-18) · [LMX adapter: document.lm2:30360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30360)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c119d16d02f9cb56).

  <a id="reading-method-capi_c119d16d02f9cb56"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_meta_element_set_http_equiv`](../../docs/core_catalog/bindings/document.lm2#L30378)

  **Call shape [`dom_html_meta_element_set_http_equiv`](../../docs/core_catalog/bindings/document.lm2#L30378):**

  ```lm2
  document.dom\libdom\dom_html_meta_element_set_http_equiv(input_ele input_http_equiv)
  ```

  **Macro-generated implementation:** [html_meta_element.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=en#line-182) · [macro body: html_meta_element.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=en#line-146)

  Source: [html_meta_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_meta_element.h&lang=en#line-24) · [LMX adapter: document.lm2:30371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30371)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_64cab9d07cabad98).

  <a id="reading-method-capi_64cab9d07cabad98"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_meta_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L30389)

  **Call shape [`dom_html_meta_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L30389):**

  ```lm2
  document.dom\libdom\dom_html_meta_element_set_name(input_ele input_name)
  ```

  **Macro-generated implementation:** [html_meta_element.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=en#line-183) · [macro body: html_meta_element.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=en#line-146)

  Source: [html_meta_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_meta_element.h&lang=en#line-30) · [LMX adapter: document.lm2:30382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30382)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_25f46a2611f526b8).

  <a id="reading-method-capi_25f46a2611f526b8"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_meta_element_set_scheme`](../../docs/core_catalog/bindings/document.lm2#L30400)

  **Call shape [`dom_html_meta_element_set_scheme`](../../docs/core_catalog/bindings/document.lm2#L30400):**

  ```lm2
  document.dom\libdom\dom_html_meta_element_set_scheme(input_ele input_scheme)
  ```

  **Macro-generated implementation:** [html_meta_element.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=en#line-184) · [macro body: html_meta_element.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=en#line-146)

  Source: [html_meta_element.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_meta_element.h&lang=en#line-36) · [LMX adapter: document.lm2:30393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30393)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6f8d1c4c5877f752).

  <a id="reading-method-capi_6f8d1c4c5877f752"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_script_element_get_async`](../../docs/core_catalog/bindings/document.lm2#L31560)

  Get the async property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_script_element_get_async`](../../docs/core_catalog/bindings/document.lm2#L31560):**

  ```lm2
  document.dom\libdom\dom_html_script_element_get_async(input_ele input_async)
  ```

  **C implementation:** [html_script_element.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-230)

  Source: [html_script_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-223) · [html_script_element.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=en#line-39) · [LMX adapter: document.lm2:31551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31551)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_14d70a3053cc4998).

  <a id="reading-method-capi_14d70a3053cc4998"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_script_element_get_charset`](../../docs/core_catalog/bindings/document.lm2#L31585)

  **Call shape [`dom_html_script_element_get_charset`](../../docs/core_catalog/bindings/document.lm2#L31585):**

  ```lm2
  document.dom\libdom\dom_html_script_element_get_charset(input_ele input_charset)
  ```

  **Macro-generated implementation:** [html_script_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-191) · [macro body: html_script_element.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-152)

  Source: [html_script_element.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=en#line-63) · [LMX adapter: document.lm2:31578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31578)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_140eb60c24f406d1).

  <a id="reading-method-capi_140eb60c24f406d1"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_script_element_get_defer`](../../docs/core_catalog/bindings/document.lm2#L31573)

  Get the defer property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_script_element_get_defer`](../../docs/core_catalog/bindings/document.lm2#L31573):**

  ```lm2
  document.dom\libdom\dom_html_script_element_get_defer(input_ele input_defer)
  ```

  **C implementation:** [html_script_element.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-202)

  Source: [html_script_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-195) · [html_script_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=en#line-33) · [LMX adapter: document.lm2:31564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31564)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d91acd652e37defc).

  <a id="reading-method-capi_d91acd652e37defc"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_script_element_get_flags`](../../docs/core_catalog/bindings/document.lm2#L31477)

  Read the internal node flags

  **Result:** DOM_NO_ERR on success

  **Call shape [`dom_html_script_element_get_flags`](../../docs/core_catalog/bindings/document.lm2#L31477):**

  ```lm2
  document.dom\libdom\dom_html_script_element_get_flags(input_ele input_flags)
  ```

  **C implementation:** [html_script_element.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-286)

  Source: [html_script_element.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-279) · [html_script_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=en#line-27) · [LMX adapter: document.lm2:31468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31468)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0bebd2df0553fb1a).

  <a id="reading-method-capi_0bebd2df0553fb1a"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_script_element_get_html_for`](../../docs/core_catalog/bindings/document.lm2#L31629)

  **Call shape [`dom_html_script_element_get_html_for`](../../docs/core_catalog/bindings/document.lm2#L31629):**

  ```lm2
  document.dom\libdom\dom_html_script_element_get_html_for(input_element input_html_for)
  ```

  **Macro-generated implementation:** [html_script_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-189) · [macro body: html_script_element.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-152)

  Source: [html_script_element.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=en#line-51) · [LMX adapter: document.lm2:31622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31622)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2efbf7ca99e61e2e).

  <a id="reading-method-capi_2efbf7ca99e61e2e"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_script_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L31596)

  **Call shape [`dom_html_script_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L31596):**

  ```lm2
  document.dom\libdom\dom_html_script_element_get_src(input_ele input_src)
  ```

  **Macro-generated implementation:** [html_script_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-192) · [macro body: html_script_element.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-152)

  Source: [html_script_element.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=en#line-69) · [LMX adapter: document.lm2:31589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31589)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c1a785346584cae6).

  <a id="reading-method-capi_c1a785346584cae6"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_script_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L31642)

  Get the text property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_script_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L31642):**

  ```lm2
  document.dom\libdom\dom_html_script_element_get_text(input_element input_text)
  ```

  **C implementation:** [html_script_element.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-258)

  Source: [html_script_element.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-251) · [html_script_element.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=en#line-45) · [LMX adapter: document.lm2:31633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31633)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a18aef44e8a5188b).

  <a id="reading-method-capi_a18aef44e8a5188b"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_script_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L31607)

  **Call shape [`dom_html_script_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L31607):**

  ```lm2
  document.dom\libdom\dom_html_script_element_get_type(input_ele input_type)
  ```

  **Macro-generated implementation:** [html_script_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-193) · [macro body: html_script_element.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-152)

  Source: [html_script_element.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=en#line-75) · [LMX adapter: document.lm2:31600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31600)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_35b32f9fbc35b974).

  <a id="reading-method-capi_35b32f9fbc35b974"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_script_element_set_async`](../../docs/core_catalog/bindings/document.lm2#L31450)

  Set the async property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_script_element_set_async`](../../docs/core_catalog/bindings/document.lm2#L31450):**

  ```lm2
  document.dom\libdom\dom_html_script_element_set_async(input_ele input_async)
  ```

  **C implementation:** [html_script_element.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-244)

  Source: [html_script_element.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-237) · [html_script_element.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=en#line-42) · [LMX adapter: document.lm2:31441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31441)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9d7db2515ec738fa).

  <a id="reading-method-capi_9d7db2515ec738fa"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_script_element_set_charset`](../../docs/core_catalog/bindings/document.lm2#L31489)

  **Call shape [`dom_html_script_element_set_charset`](../../docs/core_catalog/bindings/document.lm2#L31489):**

  ```lm2
  document.dom\libdom\dom_html_script_element_set_charset(input_ele input_charset)
  ```

  **Macro-generated implementation:** [html_script_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-191) · [macro body: html_script_element.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-169)

  Source: [html_script_element.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=en#line-66) · [LMX adapter: document.lm2:31482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31482)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_31d803238e17a5d8).

  <a id="reading-method-capi_31d803238e17a5d8"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_script_element_set_defer`](../../docs/core_catalog/bindings/document.lm2#L31463)

  Set the defer property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_script_element_set_defer`](../../docs/core_catalog/bindings/document.lm2#L31463):**

  ```lm2
  document.dom\libdom\dom_html_script_element_set_defer(input_ele input_defer)
  ```

  **C implementation:** [html_script_element.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-216)

  Source: [html_script_element.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-209) · [html_script_element.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=en#line-36) · [LMX adapter: document.lm2:31454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31454)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_12478cd0f63b29a0).

  <a id="reading-method-capi_12478cd0f63b29a0"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_script_element_set_flags`](../../docs/core_catalog/bindings/document.lm2#L31436)

  Set the internal node flags

  **Result:** DOM_NO_ERR on success

  **Call shape [`dom_html_script_element_set_flags`](../../docs/core_catalog/bindings/document.lm2#L31436):**

  ```lm2
  document.dom\libdom\dom_html_script_element_set_flags(input_ele input_flags)
  ```

  **C implementation:** [html_script_element.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-305)

  Source: [html_script_element.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-298) · [html_script_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=en#line-30) · [LMX adapter: document.lm2:31427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31427)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_13bcd835af4136e3).

  <a id="reading-method-capi_13bcd835af4136e3"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_script_element_set_html_for`](../../docs/core_catalog/bindings/document.lm2#L31533)

  **Call shape [`dom_html_script_element_set_html_for`](../../docs/core_catalog/bindings/document.lm2#L31533):**

  ```lm2
  document.dom\libdom\dom_html_script_element_set_html_for(input_element input_html_for)
  ```

  **Macro-generated implementation:** [html_script_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-189) · [macro body: html_script_element.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-169)

  Source: [html_script_element.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=en#line-54) · [LMX adapter: document.lm2:31526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31526)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d8ec4c56e86144ff).

  <a id="reading-method-capi_d8ec4c56e86144ff"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_script_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L31511)

  **Call shape [`dom_html_script_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L31511):**

  ```lm2
  document.dom\libdom\dom_html_script_element_set_src(input_ele input_src)
  ```

  **Macro-generated implementation:** [html_script_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-192) · [macro body: html_script_element.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-169)

  Source: [html_script_element.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=en#line-72) · [LMX adapter: document.lm2:31504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31504)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e9d73bd2799da372).

  <a id="reading-method-capi_e9d73bd2799da372"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_script_element_set_text`](../../docs/core_catalog/bindings/document.lm2#L31546)

  Set the text property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_script_element_set_text`](../../docs/core_catalog/bindings/document.lm2#L31546):**

  ```lm2
  document.dom\libdom\dom_html_script_element_set_text(input_element input_text)
  ```

  **C implementation:** [html_script_element.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-272)

  Source: [html_script_element.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-265) · [html_script_element.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=en#line-48) · [LMX adapter: document.lm2:31537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31537)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ed7a68525e8bfe1b).

  <a id="reading-method-capi_ed7a68525e8bfe1b"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_script_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L31522)

  **Call shape [`dom_html_script_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L31522):**

  ```lm2
  document.dom\libdom\dom_html_script_element_set_type(input_ele input_type)
  ```

  **Macro-generated implementation:** [html_script_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-193) · [macro body: html_script_element.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-169)

  Source: [html_script_element.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=en#line-78) · [LMX adapter: document.lm2:31515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31515)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8035f33ac346d87f).

  <a id="reading-method-capi_8035f33ac346d87f"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_style_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L31971)

  Get the disabled property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_style_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L31971):**

  ```lm2
  document.dom\libdom\dom_html_style_element_get_disabled(input_ele input_disabled)
  ```

  **C implementation:** [html_style_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_style_element.c&lang=en#line-193)

  Source: [html_style_element.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_style_element.c&lang=en#line-186) · [html_style_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_style_element.h&lang=en#line-17) · [LMX adapter: document.lm2:31962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31962)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a953227ae1c3ade5).

  <a id="reading-method-capi_a953227ae1c3ade5"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_style_element_get_media`](../../docs/core_catalog/bindings/document.lm2#L31983)

  **Call shape [`dom_html_style_element_get_media`](../../docs/core_catalog/bindings/document.lm2#L31983):**

  ```lm2
  document.dom\libdom\dom_html_style_element_get_media(input_ele input_media)
  ```

  **Macro-generated implementation:** [html_style_element.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_style_element.c&lang=en#line-184) · [macro body: html_style_element.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_style_element.c&lang=en#line-147)

  Source: [html_style_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_style_element.h&lang=en#line-23) · [LMX adapter: document.lm2:31976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31976)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ee8e0c707531e0a7).

  <a id="reading-method-capi_ee8e0c707531e0a7"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_style_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L31994)

  **Call shape [`dom_html_style_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L31994):**

  ```lm2
  document.dom\libdom\dom_html_style_element_get_type(input_ele input_type)
  ```

  **Macro-generated implementation:** [html_style_element.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_style_element.c&lang=en#line-183) · [macro body: html_style_element.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_style_element.c&lang=en#line-147)

  Source: [html_style_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_style_element.h&lang=en#line-29) · [LMX adapter: document.lm2:31987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31987)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6dbfc8a4ece276c1).

  <a id="reading-method-capi_6dbfc8a4ece276c1"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_style_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L31934)

  Set the disabled property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_style_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L31934):**

  ```lm2
  document.dom\libdom\dom_html_style_element_set_disabled(input_ele input_disabled)
  ```

  **C implementation:** [html_style_element.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_style_element.c&lang=en#line-207)

  Source: [html_style_element.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_style_element.c&lang=en#line-200) · [html_style_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_style_element.h&lang=en#line-20) · [LMX adapter: document.lm2:31925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31925)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a126254fad832068).

  <a id="reading-method-capi_a126254fad832068"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_style_element_set_media`](../../docs/core_catalog/bindings/document.lm2#L31946)

  **Call shape [`dom_html_style_element_set_media`](../../docs/core_catalog/bindings/document.lm2#L31946):**

  ```lm2
  document.dom\libdom\dom_html_style_element_set_media(input_ele input_media)
  ```

  **Macro-generated implementation:** [html_style_element.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_style_element.c&lang=en#line-184) · [macro body: html_style_element.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_style_element.c&lang=en#line-164)

  Source: [html_style_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_style_element.h&lang=en#line-26) · [LMX adapter: document.lm2:31939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31939)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_83a5eb617cd907ac).

  <a id="reading-method-capi_83a5eb617cd907ac"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_style_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L31957)

  **Call shape [`dom_html_style_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L31957):**

  ```lm2
  document.dom\libdom\dom_html_style_element_set_type(input_ele input_type)
  ```

  **Macro-generated implementation:** [html_style_element.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_style_element.c&lang=en#line-183) · [macro body: html_style_element.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_style_element.c&lang=en#line-164)

  Source: [html_style_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_style_element.h&lang=en#line-32) · [LMX adapter: document.lm2:31950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31950)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_89ed5f2db4086f3c).

  <a id="reading-method-capi_89ed5f2db4086f3c"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_title_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L33457)

  Get the text of title

  **Result:** DOM_NO_ERR on success, appropriated dom_exception on failure.

  **Call shape [`dom_html_title_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L33457):**

  ```lm2
  document.dom\libdom\dom_html_title_element_get_text(input_ele input_text)
  ```

  **C implementation:** [html_title_element.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_title_element.c&lang=en#line-157)

  Source: [html_title_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_title_element.c&lang=en#line-150) · [html_title_element.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_title_element.h&lang=en#line-16) · [LMX adapter: document.lm2:33448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33448)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_69e11e43ba218a39).

  <a id="reading-method-capi_69e11e43ba218a39"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_title_element_set_text`](../../docs/core_catalog/bindings/document.lm2#L33443)

  Set the text of title

  **Result:** DOM_NO_ERR on success, appropriated dom_exception on failure.

  **Call shape [`dom_html_title_element_set_text`](../../docs/core_catalog/bindings/document.lm2#L33443):**

  ```lm2
  document.dom\libdom\dom_html_title_element_set_text(input_ele input_text)
  ```

  **C implementation:** [html_title_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_title_element.c&lang=en#line-170)

  Source: [html_title_element.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_title_element.c&lang=en#line-163) · [html_title_element.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_title_element.h&lang=en#line-19) · [LMX adapter: document.lm2:33434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33434)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7bc11c7bdbc4f44a).

  <a id="reading-method-capi_7bc11c7bdbc4f44a"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_implementation_create_document`](../../docs/core_catalog/bindings/document.lm2#L35572)

  Create a document node

  **Result:** DOM_NO_ERR on success,
  DOM_INVALID_CHARACTER_ERR if ::qname is invalid,
  DOM_NAMESPACE_ERR         if ::qname is malformed, or if ::qname
  has a prefix and ::namespace is NULL,
  or if ::qname is NULL and ::namespace
  is non-NULL, or if ::qname has a prefix
  "xml" and ::namespace is not
  "http://www.w3.org/XML/1998/namespace",
  or if ::impl does not support the "XML"
  feature and ::namespace is non-NULL,
  DOM_WRONG_DOCUMENT_ERR    if ::doctype is already being used by a
  document, or if it was not created by
  ::impl,
  DOM_NOT_SUPPORTED_ERR     if ::impl does not support the feature
  "XML" and the language exposed through
  Document does not support XML
  namespaces.

  The document will be referenced, so the client need not do this
  explicitly. The client must unref the document once it has
  finished with it.

  **Call shape [`dom_implementation_create_document`](../../docs/core_catalog/bindings/document.lm2#L35572):**

  ```lm2
  document.dom\libdom\dom_implementation_create_document(input_impl_type input_namespace input_qname input_doctype input_daf input_daf_ctx input_doc)
  ```

  **C implementation:** [implementation.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fimplementation.c&lang=en#line-153)

  Source: [implementation.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fimplementation.c&lang=en#line-123) · [implementation.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fimplementation.h&lang=en#line-41) · [LMX adapter: document.lm2:35546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35546)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f40c68b8b1831ab1).

  <a id="reading-method-capi_f40c68b8b1831ab1"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_implementation_create_document_type`](../../docs/core_catalog/bindings/document.lm2#L26509)

  Create a document type node

  **Result:** DOM_NO_ERR on success,
  DOM_INVALID_CHARACTER_ERR if ::qname is invalid,
  DOM_NAMESPACE_ERR         if ::qname is malformed,
  DOM_NOT_SUPPORTED_ERR     if ::impl does not support the feature
  "XML" and the language exposed through
  Document does not support XML
  namespaces.

  The doctype will be referenced, so the client need not do this
  explicitly. The client must unref the doctype once it has
  finished with it.

  **Call shape [`dom_implementation_create_document_type`](../../docs/core_catalog/bindings/document.lm2#L26509):**

  ```lm2
  document.dom\libdom\dom_implementation_create_document_type(input_qname input_public_id input_system_id input_doctype)
  ```

  **C implementation:** [implementation.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fimplementation.c&lang=en#line-60)

  Source: [implementation.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fimplementation.c&lang=en#line-41) · [implementation.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fimplementation.h&lang=en#line-36) · [LMX adapter: document.lm2:26495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26495)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4488c29556c01d7a).

  <a id="reading-method-capi_4488c29556c01d7a"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_implementation_get_feature`](../../docs/core_catalog/bindings/document.lm2#L26559)

  Retrieve a specialized object which implements the specified feature and version

  **Result:** DOM_NO_ERR.

  Any memory allocated by this call should be allocated using
  the provided memory (de)allocation function.

  **Call shape [`dom_implementation_get_feature`](../../docs/core_catalog/bindings/document.lm2#L26559):**

  ```lm2
  document.dom\libdom\dom_implementation_get_feature(input_feature input_version input_object)
  ```

  **C implementation:** [implementation.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fimplementation.c&lang=en#line-286)

  Source: [implementation.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fimplementation.c&lang=en#line-274) · [implementation.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fimplementation.h&lang=en#line-49) · [LMX adapter: document.lm2:26548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26548)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a9a5c73b94d1466f).

  <a id="reading-method-capi_a9a5c73b94d1466f"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_implementation_has_feature`](../../docs/core_catalog/bindings/document.lm2#L26543)

  Test whether a DOM implementation implements a specific feature and version

  **Result:** DOM_NO_ERR.

  **Call shape [`dom_implementation_has_feature`](../../docs/core_catalog/bindings/document.lm2#L26543):**

  ```lm2
  document.dom\libdom\dom_implementation_has_feature(input_feature input_version input_result)
  ```

  **C implementation:** [implementation.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fimplementation.c&lang=en#line-30)

  Source: [implementation.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fimplementation.c&lang=en#line-21) · [implementation.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fimplementation.h&lang=en#line-32) · [LMX adapter: document.lm2:26533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26533)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_57c64d260f55ed06).

  <a id="reading-method-capi_57c64d260f55ed06"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_node_compare_document_position`](../../docs/core_catalog/bindings/document.lm2#L35407)

  **Call shape [`dom_node_compare_document_position`](../../docs/core_catalog/bindings/document.lm2#L35407):**

  ```lm2
  document.dom\libdom\dom_node_compare_document_position(input_node input_other input_result)
  ```

  **Implementation in header:** [node.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-466) · [LMX adapter: document.lm2:35396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35396)

  Source: [node.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-466) · [LMX adapter: document.lm2:35396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35396) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:35396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35396)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_56d8e780256e6cb9).

  <a id="reading-method-capi_56d8e780256e6cb9"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_node_get_owner_document`](../../docs/core_catalog/bindings/document.lm2#L35275)

  **Call shape [`dom_node_get_owner_document`](../../docs/core_catalog/bindings/document.lm2#L35275):**

  ```lm2
  document.dom\libdom\dom_node_get_owner_document(input_node input_result)
  ```

  **Implementation in header:** [node.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-319) · [LMX adapter: document.lm2:35266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35266)

  Source: [node.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-319) · [LMX adapter: document.lm2:35266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35266) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:35266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35266)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b110d6b32efc671e).

  <a id="reading-method-capi_b110d6b32efc671e"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

[All operator groups](../operators.en.md) · [DOM document trees](document-dom.en.md)
