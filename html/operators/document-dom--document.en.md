# Documents and page structure

Documents and page structure — the LibDOM library.

[All operator groups](../operators.en.md) · [DOM document trees](document-dom.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\dom`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LibDOM | [Help](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lm2) · [Example](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L26587) | Build and inspect DOM objects with reference-counted strings and nodes. |

<a id="purpose-document"></a>
## Documents and page structure

A document creates its elements, text and attributes. Import copies a node from another document; adopt changes its document ownership. HTML-document properties have separate accessors.

### Creating document nodes

| Arguments | Meaning and use |
| --- | --- |
| `doc` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `result`, `data`, `name`, `namespace`, `qname`, `tag_name` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |

- [`document\dom\dom_document_create_attribute`](../../docs/core_catalog/bindings/document.lm2#L35070)

  **Call shape [`dom_document_create_attribute`](../../docs/core_catalog/bindings/document.lm2#L35070):**

  ```lm2
  document\dom\libdom\dom_document_create_attribute(input_doc input_name input_result)
  ```

  **Implementation in header:** [document.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-230) · [LMX adapter: document.lm2:35060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35060)

  Source: [document.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-230) · [LMX adapter: document.lm2:35060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35060) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:35060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35060)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ddc4f6b345b30f69).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_create_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L35017)

  **Call shape [`dom_document_create_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L35017):**

  ```lm2
  document\dom\libdom\dom_document_create_attribute_ns(input_doc input_namespace input_qname input_result)
  ```

  **Implementation in header:** [document.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-288) · [LMX adapter: document.lm2:35004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35004)

  Source: [document.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-288) · [LMX adapter: document.lm2:35004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35004) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:35004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35004)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a2028d0e47ba53fb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_create_cdata_section`](../../docs/core_catalog/bindings/document.lm2#L35086)

  **Call shape [`dom_document_create_cdata_section`](../../docs/core_catalog/bindings/document.lm2#L35086):**

  ```lm2
  document\dom\libdom\dom_document_create_cdata_section(input_doc input_data input_result)
  ```

  **Implementation in header:** [document.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-205) · [LMX adapter: document.lm2:35075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35075)

  Source: [document.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-205) · [LMX adapter: document.lm2:35075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35075) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8bd5fdfe3b73597a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_create_comment`](../../docs/core_catalog/bindings/document.lm2#L35101)

  **Call shape [`dom_document_create_comment`](../../docs/core_catalog/bindings/document.lm2#L35101):**

  ```lm2
  document\dom\libdom\dom_document_create_comment(input_doc input_data input_result)
  ```

  **Implementation in header:** [document.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-194) · [LMX adapter: document.lm2:35091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35091)

  Source: [document.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-194) · [LMX adapter: document.lm2:35091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35091) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_98fc7a2ee51d86b5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_create_document_fragment`](../../docs/core_catalog/bindings/document.lm2#L35274)

  **Call shape [`dom_document_create_document_fragment`](../../docs/core_catalog/bindings/document.lm2#L35274):**

  ```lm2
  document\dom\libdom\dom_document_create_document_fragment(input_doc input_result)
  ```

  <a id="worked-capi_9b60990a77d2353f"></a>
  **LMX example · `dom_document_create_document_fragment`**

  Call `dom_document_create_document_fragment` once and compare the status with the one expected for this case.

  ```lm2
  document\dom\libdom\dom_exception: observed := document\dom\libdom\dom_document_create_document_fragment(doc givenResult)
  int: matched := observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **Implementation in header:** [document.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-172) · [LMX adapter: document.lm2:35265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35265)

  Source: [document.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-172) · [LMX adapter: document.lm2:35265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35265) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:35265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35265)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9b60990a77d2353f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_create_element`](../../docs/core_catalog/bindings/document.lm2#L35133)

  **Call shape [`dom_document_create_element`](../../docs/core_catalog/bindings/document.lm2#L35133):**

  ```lm2
  document\dom\libdom\dom_document_create_element(input_doc input_tag_name input_result)
  ```

  **Implementation in header:** [document.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-161) · [LMX adapter: document.lm2:35121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35121)

  Source: [document.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-161) · [LMX adapter: document.lm2:35121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35121) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:35121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35121)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1851bbb85c0840cf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_create_element_ns`](../../docs/core_catalog/bindings/document.lm2#L35036)

  **Call shape [`dom_document_create_element_ns`](../../docs/core_catalog/bindings/document.lm2#L35036):**

  ```lm2
  document\dom\libdom\dom_document_create_element_ns(input_doc input_namespace input_qname input_result)
  ```

  **Implementation in header:** [document.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-275) · [LMX adapter: document.lm2:35022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35022)

  Source: [document.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-275) · [LMX adapter: document.lm2:35022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35022) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:35022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35022)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f247e4be0e7e1059).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_create_entity_reference`](../../docs/core_catalog/bindings/document.lm2#L35149)

  **Call shape [`dom_document_create_entity_reference`](../../docs/core_catalog/bindings/document.lm2#L35149):**

  ```lm2
  document\dom\libdom\dom_document_create_entity_reference(input_doc input_name input_result)
  ```

  **Implementation in header:** [document.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-241) · [LMX adapter: document.lm2:35138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35138)

  Source: [document.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-241) · [LMX adapter: document.lm2:35138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35138) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:35138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35138)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4263f8b82ae56667).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_create_processing_instruction`](../../docs/core_catalog/bindings/document.lm2#L34999)

  **Call shape [`dom_document_create_processing_instruction`](../../docs/core_catalog/bindings/document.lm2#L34999):**

  ```lm2
  document\dom\libdom\dom_document_create_processing_instruction(input_doc input_target input_data input_result)
  ```

  **Implementation in header:** [document.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-216) · [LMX adapter: document.lm2:34986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34986)

  Source: [document.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-216) · [LMX adapter: document.lm2:34986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34986) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2d6e868d2ac76a12).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_create_text_node`](../../docs/core_catalog/bindings/document.lm2#L35180)

  **Call shape [`dom_document_create_text_node`](../../docs/core_catalog/bindings/document.lm2#L35180):**

  ```lm2
  document\dom\libdom\dom_document_create_text_node(input_doc input_data input_result)
  ```

  **Implementation in header:** [document.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-183) · [LMX adapter: document.lm2:35170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35170)

  Source: [document.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-183) · [LMX adapter: document.lm2:35170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35170) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_71d1970be4014ea5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

### Lookup, import and ownership

| Arguments | Meaning and use |
| --- | --- |
| `doc`, `node` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `result`, `namespace`, `localname`, `qname`, `tagname` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `node`, `deep` | Nodes for insertion, replacement and comparison. Ref_child selects the position before an existing child; deep includes descendants in a copy. |

- [`document\dom\dom_document_adopt_node`](../../docs/core_catalog/bindings/document.lm2#L35359)

  **Call shape [`dom_document_adopt_node`](../../docs/core_catalog/bindings/document.lm2#L35359):**

  ```lm2
  document\dom\libdom\dom_document_adopt_node(input_doc input_node input_result)
  ```

  **Implementation in header:** [document.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-415) · [LMX adapter: document.lm2:35347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35347)

  Source: [document.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-415) · [LMX adapter: document.lm2:35347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35347) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:35347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35347)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f653a5e9efb81b41).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_get_element_by_id`](../../docs/core_catalog/bindings/document.lm2#L35117)

  **Call shape [`dom_document_get_element_by_id`](../../docs/core_catalog/bindings/document.lm2#L35117):**

  ```lm2
  document\dom\libdom\dom_document_get_element_by_id(input_doc input_id input_result)
  ```

  **Implementation in header:** [document.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-312) · [LMX adapter: document.lm2:35106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35106)

  Source: [document.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-312) · [LMX adapter: document.lm2:35106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35106) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:35106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35106)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c598ba829fec7a78).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_get_elements_by_tag_name`](../../docs/core_catalog/bindings/document.lm2#L35165)

  **Call shape [`dom_document_get_elements_by_tag_name`](../../docs/core_catalog/bindings/document.lm2#L35165):**

  ```lm2
  document\dom\libdom\dom_document_get_elements_by_tag_name(input_doc input_tagname input_result)
  ```

  **Implementation in header:** [document.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-253) · [LMX adapter: document.lm2:35154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35154)

  Source: [document.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-253) · [LMX adapter: document.lm2:35154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35154) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:35154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35154)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3678ac13be0273d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_get_elements_by_tag_name_ns`](../../docs/core_catalog/bindings/document.lm2#L35055)

  **Call shape [`dom_document_get_elements_by_tag_name_ns`](../../docs/core_catalog/bindings/document.lm2#L35055):**

  ```lm2
  document\dom\libdom\dom_document_get_elements_by_tag_name_ns(input_doc input_namespace input_localname input_result)
  ```

  **Implementation in header:** [document.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-300) · [LMX adapter: document.lm2:35041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35041)

  Source: [document.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-300) · [LMX adapter: document.lm2:35041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35041) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:35041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35041)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1b33e7599c79e20e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_import_node`](../../docs/core_catalog/bindings/document.lm2#L35320)

  **Call shape [`dom_document_import_node`](../../docs/core_catalog/bindings/document.lm2#L35320):**

  ```lm2
  document\dom\libdom\dom_document_import_node(input_doc input_node input_deep input_result)
  ```

  **Implementation in header:** [document.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-265) · [LMX adapter: document.lm2:35306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35306)

  Source: [document.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-265) · [LMX adapter: document.lm2:35306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35306) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:35306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35306)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7204e295937a1fcf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_normalize`](../../docs/core_catalog/bindings/document.lm2#L36958)

  **Call shape [`dom_document_normalize`](../../docs/core_catalog/bindings/document.lm2#L36958):**

  ```lm2
  document\dom\libdom\dom_document_normalize(input_doc)
  ```

  <a id="worked-capi_ebbf5e7047cfd6d0"></a>
  **LMX example · `dom_document_normalize`**

  Call `dom_document_normalize` once and compare the status with the one expected for this case.

  ```lm2
  document\dom\libdom\dom_exception: observed := document\dom\libdom\dom_document_normalize(doc)
  int: matched := observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **Implementation in header:** [document.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-433) · [LMX adapter: document.lm2:36952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36952)

  Source: [document.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-433) · [LMX adapter: document.lm2:36952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36952) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:36952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36952)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ebbf5e7047cfd6d0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_rename_node`](../../docs/core_catalog/bindings/document.lm2#L35342)

  **Call shape [`dom_document_rename_node`](../../docs/core_catalog/bindings/document.lm2#L35342):**

  ```lm2
  document\dom\libdom\dom_document_rename_node(input_doc input_node input_namespace input_qname input_result)
  ```

  **Implementation in header:** [document.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-440) · [LMX adapter: document.lm2:35325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35325)

  Source: [document.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-440) · [LMX adapter: document.lm2:35325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35325) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:35325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35325)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b157ca2889c79eee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

### Document metadata and properties

| Arguments | Meaning and use |
| --- | --- |
| `doc` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `result`, `text`, `title`, `name` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `body`, `cookie`, `title`, `uri`, `url`, `version`, `domain`, `strict` | Document/element properties: body, cookie, address, version, language and identifiers. In a get/set pair, the same name denotes the retrieved or assigned property. |

- [`document\dom\dom_document_get_doctype`](../../docs/core_catalog/bindings/document.lm2#L35287)

  **Call shape [`dom_document_get_doctype`](../../docs/core_catalog/bindings/document.lm2#L35287):**

  ```lm2
  document\dom\libdom\dom_document_get_doctype(input_doc input_result)
  ```

  **Implementation in header:** [document.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-133) · [LMX adapter: document.lm2:35279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35279)

  Source: [document.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-133) · [LMX adapter: document.lm2:35279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35279) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:35279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35279)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0fada98327dd9abe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_get_document_element`](../../docs/core_catalog/bindings/document.lm2#L35301)

  **Call shape [`dom_document_get_document_element`](../../docs/core_catalog/bindings/document.lm2#L35301):**

  ```lm2
  document\dom\libdom\dom_document_get_document_element(input_doc input_result)
  ```

  **Implementation in header:** [document.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-151) · [LMX adapter: document.lm2:35292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35292)

  Source: [document.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-151) · [LMX adapter: document.lm2:35292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35292) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:35292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35292)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1bf897f0e0832027).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_get_dom_config`](../../docs/core_catalog/bindings/document.lm2#L35260)

  **Call shape [`dom_document_get_dom_config`](../../docs/core_catalog/bindings/document.lm2#L35260):**

  ```lm2
  document\dom\libdom\dom_document_get_dom_config(input_doc input_result)
  ```

  **Implementation in header:** [document.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-424) · [LMX adapter: document.lm2:35252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35252)

  Source: [document.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-424) · [LMX adapter: document.lm2:35252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35252) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:35252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35252)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c9ee7995830edae0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_get_implementation`](../../docs/core_catalog/bindings/document.lm2#L35213)

  **Call shape [`dom_document_get_implementation`](../../docs/core_catalog/bindings/document.lm2#L35213):**

  ```lm2
  document\dom\libdom\dom_document_get_implementation(input_doc input_result)
  ```

  **Implementation in header:** [document.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-142) · [LMX adapter: document.lm2:35205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35205)

  Source: [document.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-142) · [LMX adapter: document.lm2:35205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35205) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:35205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35205)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cae7e7e37a15303e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_get_quirks_mode`](../../docs/core_catalog/bindings/document.lm2#L27746)

  **Call shape [`dom_document_get_quirks_mode`](../../docs/core_catalog/bindings/document.lm2#L27746):**

  ```lm2
  document\dom\libdom\dom_document_get_quirks_mode(input_doc input_result)
  ```

  **Implementation in header:** [document.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-453) · [LMX adapter: document.lm2:27738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27738)

  Source: [document.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-453) · [LMX adapter: document.lm2:27738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27738) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:27738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27738)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a1ebfcbe4a5ad8a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_get_strict_error_checking`](../../docs/core_catalog/bindings/document.lm2#L35193)

  **Call shape [`dom_document_get_strict_error_checking`](../../docs/core_catalog/bindings/document.lm2#L35193):**

  ```lm2
  document\dom\libdom\dom_document_get_strict_error_checking(input_doc input_result)
  ```

  **Implementation in header:** [document.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-377) · [LMX adapter: document.lm2:35185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35185)

  Source: [document.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-377) · [LMX adapter: document.lm2:35185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35185) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:35185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35185)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6efa0295ddc79b0e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_get_uri`](../../docs/core_catalog/bindings/document.lm2#L35233)

  **Call shape [`dom_document_get_uri`](../../docs/core_catalog/bindings/document.lm2#L35233):**

  ```lm2
  document\dom\libdom\dom_document_get_uri(input_doc input_result)
  ```

  **Implementation in header:** [document.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-397) · [LMX adapter: document.lm2:35218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35218)

  Source: [document.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-397) · [LMX adapter: document.lm2:35218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35218) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:35218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35218)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_255d1a837001c499).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_get_xml_encoding`](../../docs/core_catalog/bindings/document.lm2#L35240)

  **Call shape [`dom_document_get_xml_encoding`](../../docs/core_catalog/bindings/document.lm2#L35240):**

  ```lm2
  document\dom\libdom\dom_document_get_xml_encoding(input_doc input_result)
  ```

  **Implementation in header:** [document.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-332) · [LMX adapter: document.lm2:35218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35218)

  Source: [document.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-332) · [LMX adapter: document.lm2:35218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35218) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:35218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35218)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b67da83fdb406b51).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_get_xml_standalone`](../../docs/core_catalog/bindings/document.lm2#L35200)

  **Call shape [`dom_document_get_xml_standalone`](../../docs/core_catalog/bindings/document.lm2#L35200):**

  ```lm2
  document\dom\libdom\dom_document_get_xml_standalone(input_doc input_result)
  ```

  **Implementation in header:** [document.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-341) · [LMX adapter: document.lm2:35185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35185)

  Source: [document.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-341) · [LMX adapter: document.lm2:35185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35185) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:35185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35185)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b8400e25db2c1d57).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_get_xml_version`](../../docs/core_catalog/bindings/document.lm2#L35247)

  **Call shape [`dom_document_get_xml_version`](../../docs/core_catalog/bindings/document.lm2#L35247):**

  ```lm2
  document\dom\libdom\dom_document_get_xml_version(input_doc input_result)
  ```

  <a id="worked-capi_67077679e279ca23"></a>
  **LMX example · `dom_document_get_xml_version`**

  Call `dom_document_get_xml_version` once and compare the status with the one expected for this case.

  ```lm2
  document\dom\libdom\dom_exception: observed := document\dom\libdom\dom_document_get_xml_version(doc givenResult)
  int: matched := observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **Implementation in header:** [document.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-359) · [LMX adapter: document.lm2:35218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35218)

  Source: [document.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-359) · [LMX adapter: document.lm2:35218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35218) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:35218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35218)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_67077679e279ca23).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_set_quirks_mode`](../../docs/core_catalog/bindings/document.lm2#L27733)

  **Call shape [`dom_document_set_quirks_mode`](../../docs/core_catalog/bindings/document.lm2#L27733):**

  ```lm2
  document\dom\libdom\dom_document_set_quirks_mode(input_doc input_quirks)
  ```

  **Implementation in header:** [document.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-462) · [LMX adapter: document.lm2:27725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27725)

  Source: [document.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-462) · [LMX adapter: document.lm2:27725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27725) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:27725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27725)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d9925e1343040494).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_set_strict_error_checking`](../../docs/core_catalog/bindings/document.lm2#L34956)

  **Call shape [`dom_document_set_strict_error_checking`](../../docs/core_catalog/bindings/document.lm2#L34956):**

  ```lm2
  document\dom\libdom\dom_document_set_strict_error_checking(input_doc input_strict)
  ```

  **Implementation in header:** [document.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-387) · [LMX adapter: document.lm2:34948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34948)

  Source: [document.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-387) · [LMX adapter: document.lm2:34948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34948) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:34948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34948)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e118e5a4d721a82e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_set_uri`](../../docs/core_catalog/bindings/document.lm2#L34969)

  **Call shape [`dom_document_set_uri`](../../docs/core_catalog/bindings/document.lm2#L34969):**

  ```lm2
  document\dom\libdom\dom_document_set_uri(input_doc input_uri)
  ```

  **Implementation in header:** [document.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-406) · [LMX adapter: document.lm2:34961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34961)

  Source: [document.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-406) · [LMX adapter: document.lm2:34961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34961) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:34961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34961)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d4ea939e7bf0e3f1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_set_xml_standalone`](../../docs/core_catalog/bindings/document.lm2#L34944)

  **Call shape [`dom_document_set_xml_standalone`](../../docs/core_catalog/bindings/document.lm2#L34944):**

  ```lm2
  document\dom\libdom\dom_document_set_xml_standalone(input_doc input_standalone)
  ```

  **Implementation in header:** [document.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-350) · [LMX adapter: document.lm2:34936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34936)

  Source: [document.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-350) · [LMX adapter: document.lm2:34936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34936) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:34936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34936)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a3d47652c366015f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_set_xml_version`](../../docs/core_catalog/bindings/document.lm2#L34981)

  **Call shape [`dom_document_set_xml_version`](../../docs/core_catalog/bindings/document.lm2#L34981):**

  ```lm2
  document\dom\libdom\dom_document_set_xml_version(input_doc input_version)
  ```

  **Implementation in header:** [document.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-368) · [LMX adapter: document.lm2:34973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34973)

  Source: [document.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument.h&lang=en#line-368) · [LMX adapter: document.lm2:34973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34973) · [document.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fdocument.h&lang=en#line-39) · [LMX adapter: document.lm2:34973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34973)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2a7ceae207b74be8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_type_get_entities`](../../docs/core_catalog/bindings/document.lm2#L35406)

  **Call shape [`dom_document_type_get_entities`](../../docs/core_catalog/bindings/document.lm2#L35406):**

  ```lm2
  document\dom\libdom\dom_document_type_get_entities(input_doc_type input_result)
  ```

  **Implementation in header:** [document_type.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument_type.h&lang=en#line-51) · [LMX adapter: document.lm2:35398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35398)

  Source: [document_type.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument_type.h&lang=en#line-51) · [LMX adapter: document.lm2:35398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35398)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2cc7b6e4246aa76e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_type_get_internal_subset`](../../docs/core_catalog/bindings/document.lm2#L35372)

  **Call shape [`dom_document_type_get_internal_subset`](../../docs/core_catalog/bindings/document.lm2#L35372):**

  ```lm2
  document\dom\libdom\dom_document_type_get_internal_subset(input_doc_type input_result)
  ```

  **Implementation in header:** [document_type.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument_type.h&lang=en#line-93) · [LMX adapter: document.lm2:35364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35364)

  Source: [document_type.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument_type.h&lang=en#line-93) · [LMX adapter: document.lm2:35364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35364)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ed9678d10db7a547).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_type_get_name`](../../docs/core_catalog/bindings/document.lm2#L35379)

  **Call shape [`dom_document_type_get_name`](../../docs/core_catalog/bindings/document.lm2#L35379):**

  ```lm2
  document\dom\libdom\dom_document_type_get_name(input_doc_type input_result)
  ```

  **Implementation in header:** [document_type.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument_type.h&lang=en#line-42) · [LMX adapter: document.lm2:35364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35364)

  Source: [document_type.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument_type.h&lang=en#line-42) · [LMX adapter: document.lm2:35364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35364)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e3dc42a6f6df72fa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_type_get_notations`](../../docs/core_catalog/bindings/document.lm2#L35413)

  **Call shape [`dom_document_type_get_notations`](../../docs/core_catalog/bindings/document.lm2#L35413):**

  ```lm2
  document\dom\libdom\dom_document_type_get_notations(input_doc_type input_result)
  ```

  **Implementation in header:** [document_type.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument_type.h&lang=en#line-61) · [LMX adapter: document.lm2:35398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35398)

  Source: [document_type.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument_type.h&lang=en#line-61) · [LMX adapter: document.lm2:35398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35398)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a73cc3ddfe24f92d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_type_get_public_id`](../../docs/core_catalog/bindings/document.lm2#L35386)

  **Call shape [`dom_document_type_get_public_id`](../../docs/core_catalog/bindings/document.lm2#L35386):**

  ```lm2
  document\dom\libdom\dom_document_type_get_public_id(input_doc_type input_result)
  ```

  **Implementation in header:** [document_type.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument_type.h&lang=en#line-71) · [LMX adapter: document.lm2:35364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35364)

  Source: [document_type.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument_type.h&lang=en#line-71) · [LMX adapter: document.lm2:35364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35364)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5833d6487a7f1125).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_document_type_get_system_id`](../../docs/core_catalog/bindings/document.lm2#L35393)

  **Call shape [`dom_document_type_get_system_id`](../../docs/core_catalog/bindings/document.lm2#L35393):**

  ```lm2
  document\dom\libdom\dom_document_type_get_system_id(input_doc_type input_result)
  ```

  **Implementation in header:** [document_type.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument_type.h&lang=en#line-82) · [LMX adapter: document.lm2:35364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35364)

  Source: [document_type.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fdocument_type.h&lang=en#line-82) · [LMX adapter: document.lm2:35364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35364)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ee51f25d9647870c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_document_close`](../../docs/core_catalog/bindings/document.lm2#L36703)

  **Call shape [`dom_html_document_close`](../../docs/core_catalog/bindings/document.lm2#L36703):**

  ```lm2
  document\dom\libdom\dom_html_document_close(input_doc)
  ```

  **Implementation in header:** [html_document.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-207) · [LMX adapter: document.lm2:36698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36698)

  Source: [html_document.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-207) · [LMX adapter: document.lm2:36698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36698)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2d6042ca4a9a953a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_document_get_body`](../../docs/core_catalog/bindings/document.lm2#L29322)

  **Call shape [`dom_html_document_get_body`](../../docs/core_catalog/bindings/document.lm2#L29322):**

  ```lm2
  document\dom\libdom\dom_html_document_get_body(input_doc input_body)
  ```

  **Implementation in header:** [html_document.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-110) · [LMX adapter: document.lm2:29315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29315)

  Source: [html_document.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-110) · [LMX adapter: document.lm2:29315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29315)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_56d95ac8aa64b198).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_document_get_cookie`](../../docs/core_catalog/bindings/document.lm2#L29230)

  **Call shape [`dom_html_document_get_cookie`](../../docs/core_catalog/bindings/document.lm2#L29230):**

  ```lm2
  document\dom\libdom\dom_html_document_get_cookie(input_doc input_cookie)
  ```

  **Implementation in header:** [html_document.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-180) · [LMX adapter: document.lm2:29223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29223)

  Source: [html_document.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-180) · [LMX adapter: document.lm2:29223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29223)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b34e55e1ee395d36).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_document_get_domain`](../../docs/core_catalog/bindings/document.lm2#L29241)

  **Call shape [`dom_html_document_get_domain`](../../docs/core_catalog/bindings/document.lm2#L29241):**

  ```lm2
  document\dom\libdom\dom_html_document_get_domain(input_doc input_domain)
  ```

  **Implementation in header:** [html_document.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-92) · [LMX adapter: document.lm2:29234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29234)

  Source: [html_document.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-92) · [LMX adapter: document.lm2:29234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29234)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a71fc049f61d4f06).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_document_get_elements_by_name`](../../docs/core_catalog/bindings/document.lm2#L29218)

  **Call shape [`dom_html_document_get_elements_by_name`](../../docs/core_catalog/bindings/document.lm2#L29218):**

  ```lm2
  document\dom\libdom\dom_html_document_get_elements_by_name(input_doc input_name input_list)
  ```

  **Implementation in header:** [html_document.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-234) · [LMX adapter: document.lm2:29209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29209)

  Source: [html_document.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-234) · [LMX adapter: document.lm2:29209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29209) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1a0b65d6f670348a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_document_get_links`](../../docs/core_catalog/bindings/document.lm2#L29310)

  **Call shape [`dom_html_document_get_links`](../../docs/core_catalog/bindings/document.lm2#L29310):**

  ```lm2
  document\dom\libdom\dom_html_document_get_links(input_doc input_col)
  ```

  **Implementation in header:** [html_document.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-150) · [LMX adapter: document.lm2:29279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29279)

  Source: [html_document.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-150) · [LMX adapter: document.lm2:29279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29279)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c7f1e860cde6bd7b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_document_get_referrer`](../../docs/core_catalog/bindings/document.lm2#L29252)

  **Call shape [`dom_html_document_get_referrer`](../../docs/core_catalog/bindings/document.lm2#L29252):**

  ```lm2
  document\dom\libdom\dom_html_document_get_referrer(input_doc input_referrer)
  ```

  **Implementation in header:** [html_document.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-83) · [LMX adapter: document.lm2:29245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29245)

  Source: [html_document.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-83) · [LMX adapter: document.lm2:29245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29245)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c31774732d48d57b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_document_get_title`](../../docs/core_catalog/bindings/document.lm2#L29263)

  **Call shape [`dom_html_document_get_title`](../../docs/core_catalog/bindings/document.lm2#L29263):**

  ```lm2
  document\dom\libdom\dom_html_document_get_title(input_doc input_title)
  ```

  **Implementation in header:** [html_document.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-65) · [LMX adapter: document.lm2:29256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29256)

  Source: [html_document.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-65) · [LMX adapter: document.lm2:29256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29256)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2266bd3d818feb4f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_document_get_url`](../../docs/core_catalog/bindings/document.lm2#L29274)

  **Call shape [`dom_html_document_get_url`](../../docs/core_catalog/bindings/document.lm2#L29274):**

  ```lm2
  document\dom\libdom\dom_html_document_get_url(input_doc input_url)
  ```

  **Implementation in header:** [html_document.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-101) · [LMX adapter: document.lm2:29267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29267)

  Source: [html_document.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-101) · [LMX adapter: document.lm2:29267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29267)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_40974c8e2e7ba94e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_document_open`](../../docs/core_catalog/bindings/document.lm2#L36708)

  **Call shape [`dom_html_document_open`](../../docs/core_catalog/bindings/document.lm2#L36708):**

  ```lm2
  document\dom\libdom\dom_html_document_open(input_doc)
  ```

  **Implementation in header:** [html_document.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-199) · [LMX adapter: document.lm2:36698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36698)

  Source: [html_document.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-199) · [LMX adapter: document.lm2:36698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36698)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_79a280436ef449d3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_document_set_body`](../../docs/core_catalog/bindings/document.lm2#L29334)

  **Call shape [`dom_html_document_set_body`](../../docs/core_catalog/bindings/document.lm2#L29334):**

  ```lm2
  document\dom\libdom\dom_html_document_set_body(input_doc input_body)
  ```

  **Implementation in header:** [html_document.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-120) · [LMX adapter: document.lm2:29327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29327)

  Source: [html_document.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-120) · [LMX adapter: document.lm2:29327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29327)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_745ecf98400d488e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_document_set_cookie`](../../docs/core_catalog/bindings/document.lm2#L29176)

  **Call shape [`dom_html_document_set_cookie`](../../docs/core_catalog/bindings/document.lm2#L29176):**

  ```lm2
  document\dom\libdom\dom_html_document_set_cookie(input_doc input_cookie)
  ```

  **Implementation in header:** [html_document.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-189) · [LMX adapter: document.lm2:29169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29169)

  Source: [html_document.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-189) · [LMX adapter: document.lm2:29169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29169)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cd5438b90f324930).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_document_set_title`](../../docs/core_catalog/bindings/document.lm2#L29204)

  **Call shape [`dom_html_document_set_title`](../../docs/core_catalog/bindings/document.lm2#L29204):**

  ```lm2
  document\dom\libdom\dom_html_document_set_title(input_doc input_title)
  ```

  **Implementation in header:** [html_document.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-74) · [LMX adapter: document.lm2:29197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29197)

  Source: [html_document.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-74) · [LMX adapter: document.lm2:29197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29197)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d593904c4ce769ef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_document_write`](../../docs/core_catalog/bindings/document.lm2#L29187)

  **Call shape [`dom_html_document_write`](../../docs/core_catalog/bindings/document.lm2#L29187):**

  ```lm2
  document\dom\libdom\dom_html_document_write(input_doc input_text)
  ```

  **Implementation in header:** [html_document.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-216) · [LMX adapter: document.lm2:29180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29180)

  Source: [html_document.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-216) · [LMX adapter: document.lm2:29180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29180) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_83eaad055c43b203).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_document_writeln`](../../docs/core_catalog/bindings/document.lm2#L29193)

  **Call shape [`dom_html_document_writeln`](../../docs/core_catalog/bindings/document.lm2#L29193):**

  ```lm2
  document\dom\libdom\dom_html_document_writeln(input_doc input_text)
  ```

  **Implementation in header:** [html_document.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-225) · [LMX adapter: document.lm2:29180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29180)

  Source: [html_document.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_document.h&lang=en#line-225) · [LMX adapter: document.lm2:29180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29180) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8d22767131226816).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

### Page structure elements

| Arguments | Meaning and use |
| --- | --- |
| `ele`, `element`, `node`, `doc`, `object` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `text`, `result`, `content`, `title`, `name`, `qname`, `namespace` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `version`, `title`, `dir`, `id`, `lang`, `class_name` | Document/element properties: body, cookie, address, version, language and identifiers. In a get/set pair, the same name denotes the retrieved or assigned property. |

- [`document\dom\dom_html_base_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L28603)

  **Call shape [`dom_html_base_element_get_href`](../../docs/core_catalog/bindings/document.lm2#L28603):**

  ```lm2
  document\dom\libdom\dom_html_base_element_get_href(input_element input_href)
  ```

  **Macro-generated implementation:** [html_base_element.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_base_element.c&lang=en#line-183) · [macro body: html_base_element.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_base_element.c&lang=en#line-146)

  Source: [html_base_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_base_element.h&lang=en#line-17) · [LMX adapter: document.lm2:28596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28596)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_19dd6a0c35ae7ec1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_base_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L28614)

  **Call shape [`dom_html_base_element_get_target`](../../docs/core_catalog/bindings/document.lm2#L28614):**

  ```lm2
  document\dom\libdom\dom_html_base_element_get_target(input_element input_target)
  ```

  **Macro-generated implementation:** [html_base_element.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_base_element.c&lang=en#line-184) · [macro body: html_base_element.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_base_element.c&lang=en#line-146)

  Source: [html_base_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_base_element.h&lang=en#line-23) · [LMX adapter: document.lm2:28607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28607)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1408a9bad95dd18c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_base_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L28580)

  **Call shape [`dom_html_base_element_set_href`](../../docs/core_catalog/bindings/document.lm2#L28580):**

  ```lm2
  document\dom\libdom\dom_html_base_element_set_href(input_element input_href)
  ```

  **Macro-generated implementation:** [html_base_element.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_base_element.c&lang=en#line-183) · [macro body: html_base_element.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_base_element.c&lang=en#line-163)

  Source: [html_base_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_base_element.h&lang=en#line-20) · [LMX adapter: document.lm2:28573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28573)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4a409fd6f1294959).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_base_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L28591)

  **Call shape [`dom_html_base_element_set_target`](../../docs/core_catalog/bindings/document.lm2#L28591):**

  ```lm2
  document\dom\libdom\dom_html_base_element_set_target(input_element input_target)
  ```

  **Macro-generated implementation:** [html_base_element.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_base_element.c&lang=en#line-184) · [macro body: html_base_element.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_base_element.c&lang=en#line-163)

  Source: [html_base_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_base_element.h&lang=en#line-26) · [LMX adapter: document.lm2:28584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28584)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_53d5854f8f5e6929).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_body_element_get_a_link`](../../docs/core_catalog/bindings/document.lm2#L28769)

  **Call shape [`dom_html_body_element_get_a_link`](../../docs/core_catalog/bindings/document.lm2#L28769):**

  ```lm2
  document\dom\libdom\dom_html_body_element_get_a_link(input_ele input_a_link)
  ```

  **Macro-generated implementation:** [html_body_element.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=en#line-185) · [macro body: html_body_element.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=en#line-148)

  Source: [html_body_element.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_body_element.h&lang=en#line-16) · [LMX adapter: document.lm2:28762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28762)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7e1039fad3743f41).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_body_element_get_background`](../../docs/core_catalog/bindings/document.lm2#L28780)

  **Call shape [`dom_html_body_element_get_background`](../../docs/core_catalog/bindings/document.lm2#L28780):**

  ```lm2
  document\dom\libdom\dom_html_body_element_get_background(input_ele input_background)
  ```

  **Macro-generated implementation:** [html_body_element.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=en#line-186) · [macro body: html_body_element.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=en#line-148)

  Source: [html_body_element.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_body_element.h&lang=en#line-28) · [LMX adapter: document.lm2:28773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28773)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_bba7c04a10b3d898).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_body_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L28791)

  **Call shape [`dom_html_body_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L28791):**

  ```lm2
  document\dom\libdom\dom_html_body_element_get_bg_color(input_ele input_bg_color)
  ```

  **Macro-generated implementation:** [html_body_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=en#line-187) · [macro body: html_body_element.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=en#line-148)

  Source: [html_body_element.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_body_element.h&lang=en#line-34) · [LMX adapter: document.lm2:28784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28784)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_94aed3daebf1b13f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_body_element_get_link`](../../docs/core_catalog/bindings/document.lm2#L28802)

  **Call shape [`dom_html_body_element_get_link`](../../docs/core_catalog/bindings/document.lm2#L28802):**

  ```lm2
  document\dom\libdom\dom_html_body_element_get_link(input_ele input_link)
  ```

  **Macro-generated implementation:** [html_body_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=en#line-188) · [macro body: html_body_element.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=en#line-148)

  Source: [html_body_element.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_body_element.h&lang=en#line-40) · [LMX adapter: document.lm2:28795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28795)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_72fd89a7a796a468).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_body_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L28813)

  **Call shape [`dom_html_body_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L28813):**

  ```lm2
  document\dom\libdom\dom_html_body_element_get_text(input_ele input_text)
  ```

  **Macro-generated implementation:** [html_body_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=en#line-189) · [macro body: html_body_element.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=en#line-148)

  Source: [html_body_element.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_body_element.h&lang=en#line-46) · [LMX adapter: document.lm2:28806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28806)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b78e80036c8c3c9a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_body_element_get_v_link`](../../docs/core_catalog/bindings/document.lm2#L28824)

  **Call shape [`dom_html_body_element_get_v_link`](../../docs/core_catalog/bindings/document.lm2#L28824):**

  ```lm2
  document\dom\libdom\dom_html_body_element_get_v_link(input_ele input_v_link)
  ```

  **Macro-generated implementation:** [html_body_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=en#line-190) · [macro body: html_body_element.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=en#line-148)

  Source: [html_body_element.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_body_element.h&lang=en#line-22) · [LMX adapter: document.lm2:28817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28817)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_457ba65d8a110718).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_body_element_set_a_link`](../../docs/core_catalog/bindings/document.lm2#L28702)

  **Call shape [`dom_html_body_element_set_a_link`](../../docs/core_catalog/bindings/document.lm2#L28702):**

  ```lm2
  document\dom\libdom\dom_html_body_element_set_a_link(input_ele input_a_link)
  ```

  **Macro-generated implementation:** [html_body_element.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=en#line-185) · [macro body: html_body_element.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=en#line-165)

  Source: [html_body_element.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_body_element.h&lang=en#line-19) · [LMX adapter: document.lm2:28695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28695)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8e32b466b0a75950).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_body_element_set_background`](../../docs/core_catalog/bindings/document.lm2#L28713)

  **Call shape [`dom_html_body_element_set_background`](../../docs/core_catalog/bindings/document.lm2#L28713):**

  ```lm2
  document\dom\libdom\dom_html_body_element_set_background(input_ele input_background)
  ```

  **Macro-generated implementation:** [html_body_element.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=en#line-186) · [macro body: html_body_element.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=en#line-165)

  Source: [html_body_element.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_body_element.h&lang=en#line-31) · [LMX adapter: document.lm2:28706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28706)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f2f0ae64158fb7d9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_body_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L28724)

  **Call shape [`dom_html_body_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L28724):**

  ```lm2
  document\dom\libdom\dom_html_body_element_set_bg_color(input_ele input_bg_color)
  ```

  **Macro-generated implementation:** [html_body_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=en#line-187) · [macro body: html_body_element.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=en#line-165)

  Source: [html_body_element.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_body_element.h&lang=en#line-37) · [LMX adapter: document.lm2:28717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28717)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_46dffe23a80333bc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_body_element_set_link`](../../docs/core_catalog/bindings/document.lm2#L28735)

  **Call shape [`dom_html_body_element_set_link`](../../docs/core_catalog/bindings/document.lm2#L28735):**

  ```lm2
  document\dom\libdom\dom_html_body_element_set_link(input_ele input_link)
  ```

  **Macro-generated implementation:** [html_body_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=en#line-188) · [macro body: html_body_element.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=en#line-165)

  Source: [html_body_element.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_body_element.h&lang=en#line-43) · [LMX adapter: document.lm2:28728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28728)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2258a054e7af04dd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_body_element_set_text`](../../docs/core_catalog/bindings/document.lm2#L28746)

  **Call shape [`dom_html_body_element_set_text`](../../docs/core_catalog/bindings/document.lm2#L28746):**

  ```lm2
  document\dom\libdom\dom_html_body_element_set_text(input_ele input_text)
  ```

  **Macro-generated implementation:** [html_body_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=en#line-189) · [macro body: html_body_element.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=en#line-165)

  Source: [html_body_element.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_body_element.h&lang=en#line-49) · [LMX adapter: document.lm2:28739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28739)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_edf560074a2de5c1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_body_element_set_v_link`](../../docs/core_catalog/bindings/document.lm2#L28757)

  **Call shape [`dom_html_body_element_set_v_link`](../../docs/core_catalog/bindings/document.lm2#L28757):**

  ```lm2
  document\dom\libdom\dom_html_body_element_set_v_link(input_ele input_v_link)
  ```

  **Macro-generated implementation:** [html_body_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=en#line-190) · [macro body: html_body_element.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_body_element.c&lang=en#line-165)

  Source: [html_body_element.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_body_element.h&lang=en#line-25) · [LMX adapter: document.lm2:28750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28750)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7581ab1f1024b9db).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_element_get_class_name`](../../docs/core_catalog/bindings/document.lm2#L35845)

  **Call shape [`dom_html_element_get_class_name`](../../docs/core_catalog/bindings/document.lm2#L35845):**

  ```lm2
  document\dom\libdom\dom_html_element_get_class_name(input_element input_class_name)
  ```

  **Implementation in header:** [html_element.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=en#line-129) · [LMX adapter: document.lm2:35837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35837)

  Source: [html_element.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=en#line-129) · [LMX adapter: document.lm2:35837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35837)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5d7b89e1938a1080).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_element_get_dir`](../../docs/core_catalog/bindings/document.lm2#L35857)

  **Call shape [`dom_html_element_get_dir`](../../docs/core_catalog/bindings/document.lm2#L35857):**

  ```lm2
  document\dom\libdom\dom_html_element_get_dir(input_element input_dir)
  ```

  **Implementation in header:** [html_element.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=en#line-111) · [LMX adapter: document.lm2:35849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35849)

  Source: [html_element.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=en#line-111) · [LMX adapter: document.lm2:35849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35849)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5f8ab384c83a01a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_element_get_id`](../../docs/core_catalog/bindings/document.lm2#L35869)

  **Call shape [`dom_html_element_get_id`](../../docs/core_catalog/bindings/document.lm2#L35869):**

  ```lm2
  document\dom\libdom\dom_html_element_get_id(input_element input_id)
  ```

  **Implementation in header:** [html_element.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=en#line-57) · [LMX adapter: document.lm2:35861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35861)

  Source: [html_element.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=en#line-57) · [LMX adapter: document.lm2:35861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35861)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_efc529c4d165a2d3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_element_get_lang`](../../docs/core_catalog/bindings/document.lm2#L35881)

  **Call shape [`dom_html_element_get_lang`](../../docs/core_catalog/bindings/document.lm2#L35881):**

  ```lm2
  document\dom\libdom\dom_html_element_get_lang(input_element input_lang)
  ```

  **Implementation in header:** [html_element.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=en#line-93) · [LMX adapter: document.lm2:35873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35873)

  Source: [html_element.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=en#line-93) · [LMX adapter: document.lm2:35873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35873)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cea6d9c57a485848).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_element_get_tag_type`](../../docs/core_catalog/bindings/document.lm2#L27617)

  **Call shape [`dom_html_element_get_tag_type`](../../docs/core_catalog/bindings/document.lm2#L27617):**

  ```lm2
  document\dom\libdom\dom_html_element_get_tag_type(input_element input_type)
  ```

  **Implementation in header:** [html_element.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=en#line-149) · [LMX adapter: document.lm2:27609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27609)

  Source: [html_element.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=en#line-149) · [LMX adapter: document.lm2:27609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27609)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_838ea88fa33e7c3f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_element_get_title`](../../docs/core_catalog/bindings/document.lm2#L35893)

  **Call shape [`dom_html_element_get_title`](../../docs/core_catalog/bindings/document.lm2#L35893):**

  ```lm2
  document\dom\libdom\dom_html_element_get_title(input_element input_title)
  ```

  **Implementation in header:** [html_element.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=en#line-75) · [LMX adapter: document.lm2:35885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35885)

  Source: [html_element.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=en#line-75) · [LMX adapter: document.lm2:35885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35885)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b0b3157715cea927).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_element_set_class_name`](../../docs/core_catalog/bindings/document.lm2#L35784)

  **Call shape [`dom_html_element_set_class_name`](../../docs/core_catalog/bindings/document.lm2#L35784):**

  ```lm2
  document\dom\libdom\dom_html_element_set_class_name(input_element input_class_name)
  ```

  **Implementation in header:** [html_element.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=en#line-139) · [LMX adapter: document.lm2:35776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35776)

  Source: [html_element.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=en#line-139) · [LMX adapter: document.lm2:35776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35776)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8c84e56bda071e8f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_element_set_dir`](../../docs/core_catalog/bindings/document.lm2#L35796)

  **Call shape [`dom_html_element_set_dir`](../../docs/core_catalog/bindings/document.lm2#L35796):**

  ```lm2
  document\dom\libdom\dom_html_element_set_dir(input_element input_dir)
  ```

  **Implementation in header:** [html_element.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=en#line-120) · [LMX adapter: document.lm2:35788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35788)

  Source: [html_element.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=en#line-120) · [LMX adapter: document.lm2:35788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35788)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_faa5bbbf4169e4b6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_element_set_id`](../../docs/core_catalog/bindings/document.lm2#L35808)

  **Call shape [`dom_html_element_set_id`](../../docs/core_catalog/bindings/document.lm2#L35808):**

  ```lm2
  document\dom\libdom\dom_html_element_set_id(input_element input_id)
  ```

  **Implementation in header:** [html_element.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=en#line-66) · [LMX adapter: document.lm2:35800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35800)

  Source: [html_element.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=en#line-66) · [LMX adapter: document.lm2:35800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35800)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c511003290f86e7d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_element_set_lang`](../../docs/core_catalog/bindings/document.lm2#L35820)

  **Call shape [`dom_html_element_set_lang`](../../docs/core_catalog/bindings/document.lm2#L35820):**

  ```lm2
  document\dom\libdom\dom_html_element_set_lang(input_element input_lang)
  ```

  **Implementation in header:** [html_element.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=en#line-102) · [LMX adapter: document.lm2:35812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35812)

  Source: [html_element.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=en#line-102) · [LMX adapter: document.lm2:35812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35812)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b8988dd36e8f1fde).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_element_set_title`](../../docs/core_catalog/bindings/document.lm2#L35832)

  **Call shape [`dom_html_element_set_title`](../../docs/core_catalog/bindings/document.lm2#L35832):**

  ```lm2
  document\dom\libdom\dom_html_element_set_title(input_element input_title)
  ```

  **Implementation in header:** [html_element.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=en#line-84) · [LMX adapter: document.lm2:35824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35824)

  Source: [html_element.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_element.h&lang=en#line-84) · [LMX adapter: document.lm2:35824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35824)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2a359cd288f3e06b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_head_element_get_profile`](../../docs/core_catalog/bindings/document.lm2#L35917)

  **Call shape [`dom_html_head_element_get_profile`](../../docs/core_catalog/bindings/document.lm2#L35917):**

  ```lm2
  document\dom\libdom\dom_html_head_element_get_profile(input_element input_profile)
  ```

  **C implementation:** [html_head_element.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_head_element.c&lang=en#line-146)

  Source: [html_head_element.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_head_element.h&lang=en#line-15) · [LMX adapter: document.lm2:35910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35910)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4c6774ccef3fffde).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_head_element_set_profile`](../../docs/core_catalog/bindings/document.lm2#L35905)

  **Call shape [`dom_html_head_element_set_profile`](../../docs/core_catalog/bindings/document.lm2#L35905):**

  ```lm2
  document\dom\libdom\dom_html_head_element_set_profile(input_element input_profile)
  ```

  **C implementation:** [html_head_element.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_head_element.c&lang=en#line-161)

  Source: [html_head_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_head_element.h&lang=en#line-17) · [LMX adapter: document.lm2:35898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35898)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_85027bce02526144).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_html_element_get_version`](../../docs/core_catalog/bindings/document.lm2#L35941)

  **Call shape [`dom_html_html_element_get_version`](../../docs/core_catalog/bindings/document.lm2#L35941):**

  ```lm2
  document\dom\libdom\dom_html_html_element_get_version(input_element input_version)
  ```

  <a id="worked-capi_7b6dee0ec45cb7dc"></a>
  **LMX example · `dom_html_html_element_get_version`**

  Call `dom_html_html_element_get_version` once and compare the status with the one expected for this case.

  ```lm2
  document\dom\libdom\dom_exception: observed := document\dom\libdom\dom_html_html_element_get_version(element version)
  int: matched := observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [html_html_element.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_html_element.c&lang=en#line-147)

  Source: [html_html_element.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_html_element.h&lang=en#line-15) · [LMX adapter: document.lm2:35934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35934)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7b6dee0ec45cb7dc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_html_element_set_version`](../../docs/core_catalog/bindings/document.lm2#L35929)

  **Call shape [`dom_html_html_element_set_version`](../../docs/core_catalog/bindings/document.lm2#L35929):**

  ```lm2
  document\dom\libdom\dom_html_html_element_set_version(input_element input_version)
  ```

  **C implementation:** [html_html_element.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_html_element.c&lang=en#line-162)

  Source: [html_html_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_html_element.h&lang=en#line-17) · [LMX adapter: document.lm2:35922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35922)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e2c650457db8d7ed).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_meta_element_get_content`](../../docs/core_catalog/bindings/document.lm2#L31373)

  **Call shape [`dom_html_meta_element_get_content`](../../docs/core_catalog/bindings/document.lm2#L31373):**

  ```lm2
  document\dom\libdom\dom_html_meta_element_get_content(input_ele input_content)
  ```

  **Macro-generated implementation:** [html_meta_element.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=en#line-181) · [macro body: html_meta_element.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=en#line-146)

  Source: [html_meta_element.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_meta_element.h&lang=en#line-15) · [LMX adapter: document.lm2:31366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31366)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5af734f40497c23d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_meta_element_get_http_equiv`](../../docs/core_catalog/bindings/document.lm2#L31384)

  **Call shape [`dom_html_meta_element_get_http_equiv`](../../docs/core_catalog/bindings/document.lm2#L31384):**

  ```lm2
  document\dom\libdom\dom_html_meta_element_get_http_equiv(input_ele input_http_equiv)
  ```

  **Macro-generated implementation:** [html_meta_element.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=en#line-182) · [macro body: html_meta_element.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=en#line-146)

  Source: [html_meta_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_meta_element.h&lang=en#line-21) · [LMX adapter: document.lm2:31377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31377)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_004bc4421db0f779).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_meta_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L31395)

  **Call shape [`dom_html_meta_element_get_name`](../../docs/core_catalog/bindings/document.lm2#L31395):**

  ```lm2
  document\dom\libdom\dom_html_meta_element_get_name(input_ele input_name)
  ```

  **Macro-generated implementation:** [html_meta_element.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=en#line-183) · [macro body: html_meta_element.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=en#line-146)

  Source: [html_meta_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_meta_element.h&lang=en#line-27) · [LMX adapter: document.lm2:31388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31388)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7cbdca6dab67646a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_meta_element_get_scheme`](../../docs/core_catalog/bindings/document.lm2#L31406)

  **Call shape [`dom_html_meta_element_get_scheme`](../../docs/core_catalog/bindings/document.lm2#L31406):**

  ```lm2
  document\dom\libdom\dom_html_meta_element_get_scheme(input_ele input_scheme)
  ```

  **Macro-generated implementation:** [html_meta_element.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=en#line-184) · [macro body: html_meta_element.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=en#line-146)

  Source: [html_meta_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_meta_element.h&lang=en#line-33) · [LMX adapter: document.lm2:31399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31399)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_eb3171381a113d44).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_meta_element_set_content`](../../docs/core_catalog/bindings/document.lm2#L31328)

  **Call shape [`dom_html_meta_element_set_content`](../../docs/core_catalog/bindings/document.lm2#L31328):**

  ```lm2
  document\dom\libdom\dom_html_meta_element_set_content(input_ele input_content)
  ```

  **Macro-generated implementation:** [html_meta_element.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=en#line-181) · [macro body: html_meta_element.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=en#line-146)

  Source: [html_meta_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_meta_element.h&lang=en#line-18) · [LMX adapter: document.lm2:31321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31321)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c119d16d02f9cb56).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_meta_element_set_http_equiv`](../../docs/core_catalog/bindings/document.lm2#L31339)

  **Call shape [`dom_html_meta_element_set_http_equiv`](../../docs/core_catalog/bindings/document.lm2#L31339):**

  ```lm2
  document\dom\libdom\dom_html_meta_element_set_http_equiv(input_ele input_http_equiv)
  ```

  **Macro-generated implementation:** [html_meta_element.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=en#line-182) · [macro body: html_meta_element.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=en#line-146)

  Source: [html_meta_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_meta_element.h&lang=en#line-24) · [LMX adapter: document.lm2:31332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31332)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_64cab9d07cabad98).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_meta_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L31350)

  **Call shape [`dom_html_meta_element_set_name`](../../docs/core_catalog/bindings/document.lm2#L31350):**

  ```lm2
  document\dom\libdom\dom_html_meta_element_set_name(input_ele input_name)
  ```

  **Macro-generated implementation:** [html_meta_element.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=en#line-183) · [macro body: html_meta_element.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=en#line-146)

  Source: [html_meta_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_meta_element.h&lang=en#line-30) · [LMX adapter: document.lm2:31343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31343)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_25f46a2611f526b8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_meta_element_set_scheme`](../../docs/core_catalog/bindings/document.lm2#L31361)

  **Call shape [`dom_html_meta_element_set_scheme`](../../docs/core_catalog/bindings/document.lm2#L31361):**

  ```lm2
  document\dom\libdom\dom_html_meta_element_set_scheme(input_ele input_scheme)
  ```

  **Macro-generated implementation:** [html_meta_element.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=en#line-184) · [macro body: html_meta_element.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_meta_element.c&lang=en#line-146)

  Source: [html_meta_element.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_meta_element.h&lang=en#line-36) · [LMX adapter: document.lm2:31354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31354)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6f8d1c4c5877f752).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_script_element_get_async`](../../docs/core_catalog/bindings/document.lm2#L32521)

  Get the async property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_script_element_get_async`](../../docs/core_catalog/bindings/document.lm2#L32521):**

  ```lm2
  document\dom\libdom\dom_html_script_element_get_async(input_ele input_async)
  ```

  **C implementation:** [html_script_element.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-230)

  Source: [html_script_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-223) · [html_script_element.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=en#line-39) · [LMX adapter: document.lm2:32512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32512)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_14d70a3053cc4998).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_script_element_get_charset`](../../docs/core_catalog/bindings/document.lm2#L32546)

  **Call shape [`dom_html_script_element_get_charset`](../../docs/core_catalog/bindings/document.lm2#L32546):**

  ```lm2
  document\dom\libdom\dom_html_script_element_get_charset(input_ele input_charset)
  ```

  **Macro-generated implementation:** [html_script_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-191) · [macro body: html_script_element.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-152)

  Source: [html_script_element.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=en#line-63) · [LMX adapter: document.lm2:32539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32539)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_140eb60c24f406d1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_script_element_get_defer`](../../docs/core_catalog/bindings/document.lm2#L32534)

  Get the defer property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_script_element_get_defer`](../../docs/core_catalog/bindings/document.lm2#L32534):**

  ```lm2
  document\dom\libdom\dom_html_script_element_get_defer(input_ele input_defer)
  ```

  **C implementation:** [html_script_element.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-202)

  Source: [html_script_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-195) · [html_script_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=en#line-33) · [LMX adapter: document.lm2:32525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32525)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d91acd652e37defc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_script_element_get_flags`](../../docs/core_catalog/bindings/document.lm2#L32438)

  Read the internal node flags

  **Result:** DOM_NO_ERR on success

  **Call shape [`dom_html_script_element_get_flags`](../../docs/core_catalog/bindings/document.lm2#L32438):**

  ```lm2
  document\dom\libdom\dom_html_script_element_get_flags(input_ele input_flags)
  ```

  **C implementation:** [html_script_element.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-286)

  Source: [html_script_element.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-279) · [html_script_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=en#line-27) · [LMX adapter: document.lm2:32429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32429)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0bebd2df0553fb1a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_script_element_get_html_for`](../../docs/core_catalog/bindings/document.lm2#L32590)

  **Call shape [`dom_html_script_element_get_html_for`](../../docs/core_catalog/bindings/document.lm2#L32590):**

  ```lm2
  document\dom\libdom\dom_html_script_element_get_html_for(input_element input_html_for)
  ```

  **Macro-generated implementation:** [html_script_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-189) · [macro body: html_script_element.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-152)

  Source: [html_script_element.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=en#line-51) · [LMX adapter: document.lm2:32583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32583)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2efbf7ca99e61e2e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_script_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L32557)

  **Call shape [`dom_html_script_element_get_src`](../../docs/core_catalog/bindings/document.lm2#L32557):**

  ```lm2
  document\dom\libdom\dom_html_script_element_get_src(input_ele input_src)
  ```

  **Macro-generated implementation:** [html_script_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-192) · [macro body: html_script_element.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-152)

  Source: [html_script_element.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=en#line-69) · [LMX adapter: document.lm2:32550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32550)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c1a785346584cae6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_script_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L32603)

  Get the text property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_script_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L32603):**

  ```lm2
  document\dom\libdom\dom_html_script_element_get_text(input_element input_text)
  ```

  **C implementation:** [html_script_element.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-258)

  Source: [html_script_element.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-251) · [html_script_element.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=en#line-45) · [LMX adapter: document.lm2:32594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32594)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a18aef44e8a5188b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_script_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L32568)

  **Call shape [`dom_html_script_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L32568):**

  ```lm2
  document\dom\libdom\dom_html_script_element_get_type(input_ele input_type)
  ```

  **Macro-generated implementation:** [html_script_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-193) · [macro body: html_script_element.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-152)

  Source: [html_script_element.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=en#line-75) · [LMX adapter: document.lm2:32561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32561)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_35b32f9fbc35b974).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_script_element_set_async`](../../docs/core_catalog/bindings/document.lm2#L32411)

  Set the async property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_script_element_set_async`](../../docs/core_catalog/bindings/document.lm2#L32411):**

  ```lm2
  document\dom\libdom\dom_html_script_element_set_async(input_ele input_async)
  ```

  **C implementation:** [html_script_element.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-244)

  Source: [html_script_element.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-237) · [html_script_element.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=en#line-42) · [LMX adapter: document.lm2:32402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32402)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9d7db2515ec738fa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_script_element_set_charset`](../../docs/core_catalog/bindings/document.lm2#L32450)

  **Call shape [`dom_html_script_element_set_charset`](../../docs/core_catalog/bindings/document.lm2#L32450):**

  ```lm2
  document\dom\libdom\dom_html_script_element_set_charset(input_ele input_charset)
  ```

  **Macro-generated implementation:** [html_script_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-191) · [macro body: html_script_element.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-169)

  Source: [html_script_element.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=en#line-66) · [LMX adapter: document.lm2:32443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32443)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_31d803238e17a5d8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_script_element_set_defer`](../../docs/core_catalog/bindings/document.lm2#L32424)

  Set the defer property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_script_element_set_defer`](../../docs/core_catalog/bindings/document.lm2#L32424):**

  ```lm2
  document\dom\libdom\dom_html_script_element_set_defer(input_ele input_defer)
  ```

  **C implementation:** [html_script_element.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-216)

  Source: [html_script_element.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-209) · [html_script_element.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=en#line-36) · [LMX adapter: document.lm2:32415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32415)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_12478cd0f63b29a0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_script_element_set_flags`](../../docs/core_catalog/bindings/document.lm2#L32397)

  Set the internal node flags

  **Result:** DOM_NO_ERR on success

  **Call shape [`dom_html_script_element_set_flags`](../../docs/core_catalog/bindings/document.lm2#L32397):**

  ```lm2
  document\dom\libdom\dom_html_script_element_set_flags(input_ele input_flags)
  ```

  **C implementation:** [html_script_element.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-305)

  Source: [html_script_element.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-298) · [html_script_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=en#line-30) · [LMX adapter: document.lm2:32388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32388)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_13bcd835af4136e3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_script_element_set_html_for`](../../docs/core_catalog/bindings/document.lm2#L32494)

  **Call shape [`dom_html_script_element_set_html_for`](../../docs/core_catalog/bindings/document.lm2#L32494):**

  ```lm2
  document\dom\libdom\dom_html_script_element_set_html_for(input_element input_html_for)
  ```

  **Macro-generated implementation:** [html_script_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-189) · [macro body: html_script_element.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-169)

  Source: [html_script_element.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=en#line-54) · [LMX adapter: document.lm2:32487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32487)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d8ec4c56e86144ff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_script_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L32472)

  **Call shape [`dom_html_script_element_set_src`](../../docs/core_catalog/bindings/document.lm2#L32472):**

  ```lm2
  document\dom\libdom\dom_html_script_element_set_src(input_ele input_src)
  ```

  **Macro-generated implementation:** [html_script_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-192) · [macro body: html_script_element.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-169)

  Source: [html_script_element.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=en#line-72) · [LMX adapter: document.lm2:32465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32465)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e9d73bd2799da372).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_script_element_set_text`](../../docs/core_catalog/bindings/document.lm2#L32507)

  Set the text property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_script_element_set_text`](../../docs/core_catalog/bindings/document.lm2#L32507):**

  ```lm2
  document\dom\libdom\dom_html_script_element_set_text(input_element input_text)
  ```

  **C implementation:** [html_script_element.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-272)

  Source: [html_script_element.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-265) · [html_script_element.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=en#line-48) · [LMX adapter: document.lm2:32498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32498)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ed7a68525e8bfe1b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_script_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L32483)

  **Call shape [`dom_html_script_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L32483):**

  ```lm2
  document\dom\libdom\dom_html_script_element_set_type(input_ele input_type)
  ```

  **Macro-generated implementation:** [html_script_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-193) · [macro body: html_script_element.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_script_element.c&lang=en#line-169)

  Source: [html_script_element.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_script_element.h&lang=en#line-78) · [LMX adapter: document.lm2:32476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32476)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8035f33ac346d87f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_style_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L32933)

  Get the disabled property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_style_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L32933):**

  ```lm2
  document\dom\libdom\dom_html_style_element_get_disabled(input_ele input_disabled)
  ```

  **C implementation:** [html_style_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_style_element.c&lang=en#line-193)

  Source: [html_style_element.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_style_element.c&lang=en#line-186) · [html_style_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_style_element.h&lang=en#line-17) · [LMX adapter: document.lm2:32924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32924)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a953227ae1c3ade5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_style_element_get_media`](../../docs/core_catalog/bindings/document.lm2#L32945)

  **Call shape [`dom_html_style_element_get_media`](../../docs/core_catalog/bindings/document.lm2#L32945):**

  ```lm2
  document\dom\libdom\dom_html_style_element_get_media(input_ele input_media)
  ```

  **Macro-generated implementation:** [html_style_element.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_style_element.c&lang=en#line-184) · [macro body: html_style_element.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_style_element.c&lang=en#line-147)

  Source: [html_style_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_style_element.h&lang=en#line-23) · [LMX adapter: document.lm2:32938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32938)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ee8e0c707531e0a7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_style_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L32956)

  **Call shape [`dom_html_style_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L32956):**

  ```lm2
  document\dom\libdom\dom_html_style_element_get_type(input_ele input_type)
  ```

  **Macro-generated implementation:** [html_style_element.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_style_element.c&lang=en#line-183) · [macro body: html_style_element.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_style_element.c&lang=en#line-147)

  Source: [html_style_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_style_element.h&lang=en#line-29) · [LMX adapter: document.lm2:32949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32949)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6dbfc8a4ece276c1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_style_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L32896)

  Set the disabled property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_style_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L32896):**

  ```lm2
  document\dom\libdom\dom_html_style_element_set_disabled(input_ele input_disabled)
  ```

  **C implementation:** [html_style_element.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_style_element.c&lang=en#line-207)

  Source: [html_style_element.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_style_element.c&lang=en#line-200) · [html_style_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_style_element.h&lang=en#line-20) · [LMX adapter: document.lm2:32887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32887)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a126254fad832068).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_style_element_set_media`](../../docs/core_catalog/bindings/document.lm2#L32908)

  **Call shape [`dom_html_style_element_set_media`](../../docs/core_catalog/bindings/document.lm2#L32908):**

  ```lm2
  document\dom\libdom\dom_html_style_element_set_media(input_ele input_media)
  ```

  **Macro-generated implementation:** [html_style_element.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_style_element.c&lang=en#line-184) · [macro body: html_style_element.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_style_element.c&lang=en#line-164)

  Source: [html_style_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_style_element.h&lang=en#line-26) · [LMX adapter: document.lm2:32901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32901)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_83a5eb617cd907ac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_style_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L32919)

  **Call shape [`dom_html_style_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L32919):**

  ```lm2
  document\dom\libdom\dom_html_style_element_set_type(input_ele input_type)
  ```

  **Macro-generated implementation:** [html_style_element.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_style_element.c&lang=en#line-183) · [macro body: html_style_element.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_style_element.c&lang=en#line-164)

  Source: [html_style_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_style_element.h&lang=en#line-32) · [LMX adapter: document.lm2:32912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32912)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_89ed5f2db4086f3c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_title_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L34419)

  Get the text of title

  **Result:** DOM_NO_ERR on success, appropriated dom_exception on failure.

  **Call shape [`dom_html_title_element_get_text`](../../docs/core_catalog/bindings/document.lm2#L34419):**

  ```lm2
  document\dom\libdom\dom_html_title_element_get_text(input_ele input_text)
  ```

  **C implementation:** [html_title_element.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_title_element.c&lang=en#line-157)

  Source: [html_title_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_title_element.c&lang=en#line-150) · [html_title_element.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_title_element.h&lang=en#line-16) · [LMX adapter: document.lm2:34410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34410)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_69e11e43ba218a39).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_title_element_set_text`](../../docs/core_catalog/bindings/document.lm2#L34405)

  Set the text of title

  **Result:** DOM_NO_ERR on success, appropriated dom_exception on failure.

  **Call shape [`dom_html_title_element_set_text`](../../docs/core_catalog/bindings/document.lm2#L34405):**

  ```lm2
  document\dom\libdom\dom_html_title_element_set_text(input_ele input_text)
  ```

  **C implementation:** [html_title_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_title_element.c&lang=en#line-170)

  Source: [html_title_element.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_title_element.c&lang=en#line-163) · [html_title_element.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_title_element.h&lang=en#line-19) · [LMX adapter: document.lm2:34396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34396)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7bc11c7bdbc4f44a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_implementation_create_document`](../../docs/core_catalog/bindings/document.lm2#L36567)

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

  **Call shape [`dom_implementation_create_document`](../../docs/core_catalog/bindings/document.lm2#L36567):**

  ```lm2
  document\dom\libdom\dom_implementation_create_document(input_impl_type input_namespace input_qname input_doctype input_daf input_daf_ctx input_doc)
  ```

  **C implementation:** [implementation.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fimplementation.c&lang=en#line-153)

  Source: [implementation.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fimplementation.c&lang=en#line-123) · [implementation.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fimplementation.h&lang=en#line-41) · [LMX adapter: document.lm2:36540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36540)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f40c68b8b1831ab1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_implementation_create_document_type`](../../docs/core_catalog/bindings/document.lm2#L27466)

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

  **Call shape [`dom_implementation_create_document_type`](../../docs/core_catalog/bindings/document.lm2#L27466):**

  ```lm2
  document\dom\libdom\dom_implementation_create_document_type(input_qname input_public_id input_system_id input_doctype)
  ```

  **C implementation:** [implementation.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fimplementation.c&lang=en#line-60)

  Source: [implementation.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fimplementation.c&lang=en#line-41) · [implementation.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fimplementation.h&lang=en#line-36) · [LMX adapter: document.lm2:27450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27450)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4488c29556c01d7a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_implementation_get_feature`](../../docs/core_catalog/bindings/document.lm2#L27519)

  Retrieve a specialized object which implements the specified feature and version

  **Result:** DOM_NO_ERR.

  Any memory allocated by this call should be allocated using
  the provided memory (de)allocation function.

  **Call shape [`dom_implementation_get_feature`](../../docs/core_catalog/bindings/document.lm2#L27519):**

  ```lm2
  document\dom\libdom\dom_implementation_get_feature(input_feature input_version input_object)
  ```

  **C implementation:** [implementation.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fimplementation.c&lang=en#line-286)

  Source: [implementation.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fimplementation.c&lang=en#line-274) · [implementation.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fimplementation.h&lang=en#line-49) · [LMX adapter: document.lm2:27507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27507)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a9a5c73b94d1466f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_implementation_has_feature`](../../docs/core_catalog/bindings/document.lm2#L27502)

  Test whether a DOM implementation implements a specific feature and version

  **Result:** DOM_NO_ERR.

  **Call shape [`dom_implementation_has_feature`](../../docs/core_catalog/bindings/document.lm2#L27502):**

  ```lm2
  document\dom\libdom\dom_implementation_has_feature(input_feature input_version input_result)
  ```

  **C implementation:** [implementation.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fimplementation.c&lang=en#line-30)

  Source: [implementation.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fimplementation.c&lang=en#line-21) · [implementation.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fimplementation.h&lang=en#line-32) · [LMX adapter: document.lm2:27491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27491)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_57c64d260f55ed06).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_node_compare_document_position`](../../docs/core_catalog/bindings/document.lm2#L36401)

  **Call shape [`dom_node_compare_document_position`](../../docs/core_catalog/bindings/document.lm2#L36401):**

  ```lm2
  document\dom\libdom\dom_node_compare_document_position(input_node input_other input_result)
  ```

  **Implementation in header:** [node.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-466) · [LMX adapter: document.lm2:36389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36389)

  Source: [node.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-466) · [LMX adapter: document.lm2:36389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36389) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:36389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36389)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_56d8e780256e6cb9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: node.h:466 (libdom: dom_node_compare_document_position)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-466) · [LMX adapter: document.lm2:36389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36389)

- [`document\dom\dom_node_get_owner_document`](../../docs/core_catalog/bindings/document.lm2#L36261)

  **Call shape [`dom_node_get_owner_document`](../../docs/core_catalog/bindings/document.lm2#L36261):**

  ```lm2
  document\dom\libdom\dom_node_get_owner_document(input_node input_result)
  ```

  **Implementation in header:** [node.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-319) · [LMX adapter: document.lm2:36252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36252)

  Source: [node.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-319) · [LMX adapter: document.lm2:36252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36252) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:36252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36252)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b110d6b32efc671e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: node.h:319 (libdom: dom_node_get_owner_document)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-319) · [LMX adapter: document.lm2:36252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36252)

[All operator groups](../operators.en.md) · [DOM document trees](document-dom.en.md)
