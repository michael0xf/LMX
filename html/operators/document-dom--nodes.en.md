# Nodes and elements

Nodes and elements — the LibDOM library.

[All operator groups](../operators.en.md) · [DOM document trees](document-dom.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\dom`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LibDOM | [Help](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lm2) · [Example](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L27070) | Build and inspect DOM objects with reference-counted strings and nodes. |

<a id="purpose-nodes"></a>
## Nodes and elements

A node links parents, children and siblings. Insertion and removal change the tree; character-data operations edit text, while attributes and namespaces belong to elements.

### Node relationships and operations

| Arguments | Meaning and use |
| --- | --- |
| `node` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `result`, `namespace`, `prefix`, `value`, `data`, `content` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `list`, `length` | A collection, item index/name and length-result storage. Classes with n_classes is an array of the element’s class names. |
| `node`, `new_child`, `old_child`, `other`, `ref_child`, `deep` | Nodes for insertion, replacement and comparison. Ref_child selects the position before an existing child; deep includes descendants in a copy. |

- [`document\dom\dom_node_append_child`](../../docs/core_catalog/bindings/document.lm2#L36951)

  **Call shape [`dom_node_append_child`](../../docs/core_catalog/bindings/document.lm2#L36951):**

  ```lm2
  document\dom\libdom\dom_node_append_child(input_node input_new_child input_result)
  ```

  **Implementation in header:** [node.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-368) · [LMX adapter: document.lm2:36940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36940)

  Source: [node.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-368) · [LMX adapter: document.lm2:36940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36940) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:36940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36940)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_571e8ede95aa0197).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: node.h:368 (libdom: dom_node_append_child)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-368) · [LMX adapter: document.lm2:36940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36940)

- [`document\dom\dom_node_clone_node`](../../docs/core_catalog/bindings/document.lm2#L36595)

  **Call shape [`dom_node_clone_node`](../../docs/core_catalog/bindings/document.lm2#L36595):**

  ```lm2
  document\dom\libdom\dom_node_clone_node(input_node input_deep input_result)
  ```

  **Implementation in header:** [node.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-389) · [LMX adapter: document.lm2:36584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36584)

  Source: [node.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-389) · [LMX adapter: document.lm2:36584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36584) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:36584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36584)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b36efe0bf5e2dcb2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: node.h:389 (libdom: dom_node_clone_node)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-389) · [LMX adapter: document.lm2:36584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36584)

- [`document\dom\dom_node_get_attributes`](../../docs/core_catalog/bindings/document.lm2#L36898)

  **Call shape [`dom_node_get_attributes`](../../docs/core_catalog/bindings/document.lm2#L36898):**

  ```lm2
  document\dom\libdom\dom_node_get_attributes(input_node input_result)
  ```

  **Implementation in header:** [node.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-310) · [LMX adapter: document.lm2:36890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36890)

  Source: [node.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-310) · [LMX adapter: document.lm2:36890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36890) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:36890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36890)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1d040cdf9138fd55).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: node.h:310 (libdom: dom_node_get_attributes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-310) · [LMX adapter: document.lm2:36890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36890)

- [`document\dom\dom_node_get_base`](../../docs/core_catalog/bindings/document.lm2#L36828)

  **Call shape [`dom_node_get_base`](../../docs/core_catalog/bindings/document.lm2#L36828):**

  ```lm2
  document\dom\libdom\dom_node_get_base(input_node input_result)
  ```

  **Implementation in header:** [node.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-458) · [LMX adapter: document.lm2:36820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36820)

  Source: [node.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-458) · [LMX adapter: document.lm2:36820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36820) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:36820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36820)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_57e039b328d099c5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: node.h:458 (libdom: dom_node_get_base)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-458) · [LMX adapter: document.lm2:36820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36820)

- [`document\dom\dom_node_get_child_nodes`](../../docs/core_catalog/bindings/document.lm2#L36911)

  **Call shape [`dom_node_get_child_nodes`](../../docs/core_catalog/bindings/document.lm2#L36911):**

  ```lm2
  document\dom\libdom\dom_node_get_child_nodes(input_node input_result)
  ```

  **Implementation in header:** [node.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-260) · [LMX adapter: document.lm2:36903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36903)

  Source: [node.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-260) · [LMX adapter: document.lm2:36903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36903) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:36903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36903)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_080387c3722b13e5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: node.h:260 (libdom: dom_node_get_child_nodes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-260) · [LMX adapter: document.lm2:36903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36903)

- [`document\dom\dom_node_get_feature`](../../docs/core_catalog/bindings/document.lm2#L36701)

  **Call shape [`dom_node_get_feature`](../../docs/core_catalog/bindings/document.lm2#L36701):**

  ```lm2
  document\dom\libdom\dom_node_get_feature(input_node input_feature input_version input_result)
  ```

  **Implementation in header:** [node.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-548) · [LMX adapter: document.lm2:36688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36688)

  Source: [node.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-548) · [LMX adapter: document.lm2:36688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36688) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_fa8f78be67036c4d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: node.h:548 (libdom: dom_node_get_feature)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-548) · [LMX adapter: document.lm2:36688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36688)

- [`document\dom\dom_node_get_first_child`](../../docs/core_catalog/bindings/document.lm2#L36783)

  **Call shape [`dom_node_get_first_child`](../../docs/core_catalog/bindings/document.lm2#L36783):**

  ```lm2
  document\dom\libdom\dom_node_get_first_child(input_node input_result)
  ```

  **Implementation in header:** [node.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-269) · [LMX adapter: document.lm2:36774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36774)

  Source: [node.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-269) · [LMX adapter: document.lm2:36774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36774) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:36774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36774)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0cb5052cd6af8d82).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: node.h:269 (libdom: dom_node_get_first_child)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-269) · [LMX adapter: document.lm2:36774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36774)

- [`document\dom\dom_node_get_last_child`](../../docs/core_catalog/bindings/document.lm2#L36791)

  **Call shape [`dom_node_get_last_child`](../../docs/core_catalog/bindings/document.lm2#L36791):**

  ```lm2
  document\dom\libdom\dom_node_get_last_child(input_node input_result)
  ```

  **Implementation in header:** [node.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-279) · [LMX adapter: document.lm2:36774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36774)

  Source: [node.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-279) · [LMX adapter: document.lm2:36774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36774) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:36774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36774)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ab493a2295c1daad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: node.h:279 (libdom: dom_node_get_last_child)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-279) · [LMX adapter: document.lm2:36774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36774)

- [`document\dom\dom_node_get_local_name`](../../docs/core_catalog/bindings/document.lm2#L36835)

  **Call shape [`dom_node_get_local_name`](../../docs/core_catalog/bindings/document.lm2#L36835):**

  ```lm2
  document\dom\libdom\dom_node_get_local_name(input_node input_result)
  ```

  **Implementation in header:** [node.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-441) · [LMX adapter: document.lm2:36820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36820)

  Source: [node.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-441) · [LMX adapter: document.lm2:36820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36820) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:36820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36820)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1b6d881c26fa5589).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: node.h:441 (libdom: dom_node_get_local_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-441) · [LMX adapter: document.lm2:36820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36820)

- [`document\dom\dom_node_get_namespace`](../../docs/core_catalog/bindings/document.lm2#L36842)

  **Call shape [`dom_node_get_namespace`](../../docs/core_catalog/bindings/document.lm2#L36842):**

  ```lm2
  document\dom\libdom\dom_node_get_namespace(input_node input_result)
  ```

  **Implementation in header:** [node.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-417) · [LMX adapter: document.lm2:36820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36820)

  Source: [node.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-417) · [LMX adapter: document.lm2:36820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36820) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:36820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36820)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e71047728b35284c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: node.h:417 (libdom: dom_node_get_namespace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-417) · [LMX adapter: document.lm2:36820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36820)

- [`document\dom\dom_node_get_next_sibling`](../../docs/core_catalog/bindings/document.lm2#L36799)

  **Call shape [`dom_node_get_next_sibling`](../../docs/core_catalog/bindings/document.lm2#L36799):**

  ```lm2
  document\dom\libdom\dom_node_get_next_sibling(input_node input_result)
  ```

  **Implementation in header:** [node.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-300) · [LMX adapter: document.lm2:36774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36774)

  Source: [node.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-300) · [LMX adapter: document.lm2:36774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36774) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:36774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36774)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_093a9868c9a72bb2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: node.h:300 (libdom: dom_node_get_next_sibling)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-300) · [LMX adapter: document.lm2:36774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36774)

- [`document\dom\dom_node_get_node_name`](../../docs/core_catalog/bindings/document.lm2#L36850)

  All the rest are virtual

  **Call shape [`dom_node_get_node_name`](../../docs/core_catalog/bindings/document.lm2#L36850):**

  ```lm2
  document\dom\libdom\dom_node_get_node_name(input_node input_result)
  ```

  **Implementation in header:** [node.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-215) · [LMX adapter: document.lm2:36820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36820)

  Source: [node.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-213) · [LMX adapter: document.lm2:36820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36820) · [node.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-215) · [LMX adapter: document.lm2:36820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36820)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_210eafb45f91a1c5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: node.h:215 (libdom: dom_node_get_node_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-215) · [LMX adapter: document.lm2:36820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36820)

- [`document\dom\dom_node_get_node_type`](../../docs/core_catalog/bindings/document.lm2#L36608)

  **Call shape [`dom_node_get_node_type`](../../docs/core_catalog/bindings/document.lm2#L36608):**

  ```lm2
  document\dom\libdom\dom_node_get_node_type(input_node input_result)
  ```

  **Implementation in header:** [node.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-241) · [LMX adapter: document.lm2:36600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36600)

  Source: [node.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-241) · [LMX adapter: document.lm2:36600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36600) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:36600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36600)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_73715297532b9ccf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: node.h:241 (libdom: dom_node_get_node_type)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-241) · [LMX adapter: document.lm2:36600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36600)

- [`document\dom\dom_node_get_node_value`](../../docs/core_catalog/bindings/document.lm2#L36857)

  **Call shape [`dom_node_get_node_value`](../../docs/core_catalog/bindings/document.lm2#L36857):**

  ```lm2
  document\dom\libdom\dom_node_get_node_value(input_node input_result)
  ```

  **Implementation in header:** [node.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-223) · [LMX adapter: document.lm2:36820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36820)

  Source: [node.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-223) · [LMX adapter: document.lm2:36820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36820) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:36820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36820)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_fa3cabe12f7f5788).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: node.h:223 (libdom: dom_node_get_node_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-223) · [LMX adapter: document.lm2:36820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36820)

- [`document\dom\dom_node_get_parent_node`](../../docs/core_catalog/bindings/document.lm2#L36807)

  **Call shape [`dom_node_get_parent_node`](../../docs/core_catalog/bindings/document.lm2#L36807):**

  ```lm2
  document\dom\libdom\dom_node_get_parent_node(input_node input_result)
  ```

  **Implementation in header:** [node.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-250) · [LMX adapter: document.lm2:36774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36774)

  Source: [node.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-250) · [LMX adapter: document.lm2:36774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36774) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:36774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36774)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5a25f8615153a5fe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: node.h:250 (libdom: dom_node_get_parent_node)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-250) · [LMX adapter: document.lm2:36774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36774)

- [`document\dom\dom_node_get_prefix`](../../docs/core_catalog/bindings/document.lm2#L36864)

  **Call shape [`dom_node_get_prefix`](../../docs/core_catalog/bindings/document.lm2#L36864):**

  ```lm2
  document\dom\libdom\dom_node_get_prefix(input_node input_result)
  ```

  **Implementation in header:** [node.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-425) · [LMX adapter: document.lm2:36820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36820)

  Source: [node.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-425) · [LMX adapter: document.lm2:36820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36820) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:36820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36820)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1ee5cc551640cbcc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: node.h:425 (libdom: dom_node_get_prefix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-425) · [LMX adapter: document.lm2:36820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36820)

- [`document\dom\dom_node_get_previous_sibling`](../../docs/core_catalog/bindings/document.lm2#L36815)

  **Call shape [`dom_node_get_previous_sibling`](../../docs/core_catalog/bindings/document.lm2#L36815):**

  ```lm2
  document\dom\libdom\dom_node_get_previous_sibling(input_node input_result)
  ```

  **Implementation in header:** [node.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-289) · [LMX adapter: document.lm2:36774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36774)

  Source: [node.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-289) · [LMX adapter: document.lm2:36774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36774) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:36774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36774)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f8d9980dde4276ee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: node.h:289 (libdom: dom_node_get_previous_sibling)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-289) · [LMX adapter: document.lm2:36774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36774)

- [`document\dom\dom_node_get_text_content`](../../docs/core_catalog/bindings/document.lm2#L36871)

  **Call shape [`dom_node_get_text_content`](../../docs/core_catalog/bindings/document.lm2#L36871):**

  ```lm2
  document\dom\libdom\dom_node_get_text_content(input_node input_result)
  ```

  **Implementation in header:** [node.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-479) · [LMX adapter: document.lm2:36820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36820)

  Source: [node.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-479) · [LMX adapter: document.lm2:36820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36820) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:36820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36820)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b8c3e80beea1d95b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: node.h:479 (libdom: dom_node_get_text_content)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-479) · [LMX adapter: document.lm2:36820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36820)

- [`document\dom\dom_node_get_user_data`](../../docs/core_catalog/bindings/document.lm2#L28283)

  **Call shape [`dom_node_get_user_data`](../../docs/core_catalog/bindings/document.lm2#L28283):**

  ```lm2
  document\dom\libdom\dom_node_get_user_data(input_node input_key input_result)
  ```

  **Implementation in header:** [node.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-570) · [LMX adapter: document.lm2:28272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28272)

  Source: [node.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-570) · [LMX adapter: document.lm2:28272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28272) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0693377e376b43fe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: node.h:570 (libdom: dom_node_get_user_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-570) · [LMX adapter: document.lm2:28272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28272)

- [`document\dom\dom_node_has_attributes`](../../docs/core_catalog/bindings/document.lm2#L36762)

  **Call shape [`dom_node_has_attributes`](../../docs/core_catalog/bindings/document.lm2#L36762):**

  ```lm2
  document\dom\libdom\dom_node_has_attributes(input_node input_result)
  ```

  **Implementation in header:** [node.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-449) · [LMX adapter: document.lm2:36754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36754)

  Source: [node.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-449) · [LMX adapter: document.lm2:36754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36754) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:36754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36754)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c606949e6cd29336).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: node.h:449 (libdom: dom_node_has_attributes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-449) · [LMX adapter: document.lm2:36754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36754)

- [`document\dom\dom_node_has_child_nodes`](../../docs/core_catalog/bindings/document.lm2#L36769)

  **Call shape [`dom_node_has_child_nodes`](../../docs/core_catalog/bindings/document.lm2#L36769):**

  ```lm2
  document\dom\libdom\dom_node_has_child_nodes(input_node input_result)
  ```

  **Implementation in header:** [node.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-380) · [LMX adapter: document.lm2:36754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36754)

  Source: [node.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-380) · [LMX adapter: document.lm2:36754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36754) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:36754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36754)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_08e217eec0ca2921).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: node.h:380 (libdom: dom_node_has_child_nodes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-380) · [LMX adapter: document.lm2:36754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36754)

- [`document\dom\dom_node_insert_before`](../../docs/core_catalog/bindings/document.lm2#L37001)

  **Call shape [`dom_node_insert_before`](../../docs/core_catalog/bindings/document.lm2#L37001):**

  ```lm2
  document\dom\libdom\dom_node_insert_before(input_node input_new_child input_ref_child input_result)
  ```

  **Implementation in header:** [node.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-328) · [LMX adapter: document.lm2:36988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36988)

  Source: [node.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-328) · [LMX adapter: document.lm2:36988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36988) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:36988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36988)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_38b714e2c2f613c0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: node.h:328 (libdom: dom_node_insert_before)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-328) · [LMX adapter: document.lm2:36988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36988)

- [`document\dom\dom_node_is_default_namespace`](../../docs/core_catalog/bindings/document.lm2#L36717)

  **Call shape [`dom_node_is_default_namespace`](../../docs/core_catalog/bindings/document.lm2#L36717):**

  ```lm2
  document\dom\libdom\dom_node_is_default_namespace(input_node input_namespace input_result)
  ```

  **Implementation in header:** [node.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-517) · [LMX adapter: document.lm2:36706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36706)

  Source: [node.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-517) · [LMX adapter: document.lm2:36706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36706) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6256046e78004e45).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: node.h:517 (libdom: dom_node_is_default_namespace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-517) · [LMX adapter: document.lm2:36706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36706)

- [`document\dom\dom_node_is_equal`](../../docs/core_catalog/bindings/document.lm2#L36926)

  **Call shape [`dom_node_is_equal`](../../docs/core_catalog/bindings/document.lm2#L36926):**

  ```lm2
  document\dom\libdom\dom_node_is_equal(input_node input_other input_result)
  ```

  **Implementation in header:** [node.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-537) · [LMX adapter: document.lm2:36916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36916)

  Source: [node.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-537) · [LMX adapter: document.lm2:36916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36916) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:36916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36916)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9d2b6275dd0e2497).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: node.h:537 (libdom: dom_node_is_equal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-537) · [LMX adapter: document.lm2:36916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36916)

- [`document\dom\dom_node_is_same`](../../docs/core_catalog/bindings/document.lm2#L36935)

  **Call shape [`dom_node_is_same`](../../docs/core_catalog/bindings/document.lm2#L36935):**

  ```lm2
  document\dom\libdom\dom_node_is_same(input_node input_other input_result)
  ```

  **Implementation in header:** [node.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-497) · [LMX adapter: document.lm2:36916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36916)

  Source: [node.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-497) · [LMX adapter: document.lm2:36916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36916) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:36916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36916)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b39dfce6d99f001d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: node.h:497 (libdom: dom_node_is_same)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-497) · [LMX adapter: document.lm2:36916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36916)

- [`document\dom\dom_node_is_supported`](../../docs/core_catalog/bindings/document.lm2#L36683)

  **Call shape [`dom_node_is_supported`](../../docs/core_catalog/bindings/document.lm2#L36683):**

  ```lm2
  document\dom\libdom\dom_node_is_supported(input_node input_feature input_version input_result)
  ```

  **Implementation in header:** [node.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-406) · [LMX adapter: document.lm2:36670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36670)

  Source: [node.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-406) · [LMX adapter: document.lm2:36670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36670) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2c168c97ae03f719).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: node.h:406 (libdom: dom_node_is_supported)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-406) · [LMX adapter: document.lm2:36670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36670)

- [`document\dom\dom_node_lookup_namespace`](../../docs/core_catalog/bindings/document.lm2#L36749)

  **Call shape [`dom_node_lookup_namespace`](../../docs/core_catalog/bindings/document.lm2#L36749):**

  ```lm2
  document\dom\libdom\dom_node_lookup_namespace(input_node input_prefix input_result)
  ```

  **Implementation in header:** [node.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-528) · [LMX adapter: document.lm2:36738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36738)

  Source: [node.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-528) · [LMX adapter: document.lm2:36738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36738) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:36738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36738)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a94184cedc083eb4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: node.h:528 (libdom: dom_node_lookup_namespace)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-528) · [LMX adapter: document.lm2:36738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36738)

- [`document\dom\dom_node_lookup_prefix`](../../docs/core_catalog/bindings/document.lm2#L36734)

  **Call shape [`dom_node_lookup_prefix`](../../docs/core_catalog/bindings/document.lm2#L36734):**

  ```lm2
  document\dom\libdom\dom_node_lookup_prefix(input_node input_namespace input_result)
  ```

  **Implementation in header:** [node.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-508) · [LMX adapter: document.lm2:36722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36722)

  Source: [node.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-508) · [LMX adapter: document.lm2:36722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36722) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1b974f96c24c5b2f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: node.h:508 (libdom: dom_node_lookup_prefix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-508) · [LMX adapter: document.lm2:36722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36722)

- [`document\dom\dom_node_normalize`](../../docs/core_catalog/bindings/document.lm2#L37616)

  **Call shape [`dom_node_normalize`](../../docs/core_catalog/bindings/document.lm2#L37616):**

  ```lm2
  document\dom\libdom\dom_node_normalize(input_node)
  ```

  **Implementation in header:** [node.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-399) · [LMX adapter: document.lm2:37610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-37610)

  Source: [node.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-399) · [LMX adapter: document.lm2:37610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-37610) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:37610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-37610)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2fbd6617412bfa2e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: node.h:399 (libdom: dom_node_normalize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-399) · [LMX adapter: document.lm2:37610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-37610)

- [`document\dom\dom_node_ref`](../../docs/core_catalog/bindings/document.lm2#L37476)

  The ref/unref methods define

  **Call shape [`dom_node_ref`](../../docs/core_catalog/bindings/document.lm2#L37476):**

  ```lm2
  document\dom\libdom\dom_node_ref(input_node)
  ```

  **Implementation in header:** [node.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-178) · [LMX adapter: document.lm2:37469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-37469)

  Source: [node.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-176) · [LMX adapter: document.lm2:37469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-37469) · [node.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-178) · [LMX adapter: document.lm2:37469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-37469)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_823b3836420dc3d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: node.h:178 (libdom: dom_node_ref)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-178) · [LMX adapter: document.lm2:37469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-37469)

- [`document\dom\dom_node_remove_child`](../../docs/core_catalog/bindings/document.lm2#L36966)

  **Call shape [`dom_node_remove_child`](../../docs/core_catalog/bindings/document.lm2#L36966):**

  ```lm2
  document\dom\libdom\dom_node_remove_child(input_node input_old_child input_result)
  ```

  **Implementation in header:** [node.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-356) · [LMX adapter: document.lm2:36955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36955)

  Source: [node.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-356) · [LMX adapter: document.lm2:36955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36955) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:36955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36955)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_19e327571e16c6d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: node.h:356 (libdom: dom_node_remove_child)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-356) · [LMX adapter: document.lm2:36955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36955)

- [`document\dom\dom_node_replace_child`](../../docs/core_catalog/bindings/document.lm2#L36984)

  **Call shape [`dom_node_replace_child`](../../docs/core_catalog/bindings/document.lm2#L36984):**

  ```lm2
  document\dom\libdom\dom_node_replace_child(input_node input_new_child input_old_child input_result)
  ```

  **Implementation in header:** [node.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-342) · [LMX adapter: document.lm2:36971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36971)

  Source: [node.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-342) · [LMX adapter: document.lm2:36971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36971) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:36971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36971)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e02c5e957c94f6c1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: node.h:342 (libdom: dom_node_replace_child)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-342) · [LMX adapter: document.lm2:36971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36971)

- [`document\dom\dom_node_set_node_value`](../../docs/core_catalog/bindings/document.lm2#L36645)

  **Call shape [`dom_node_set_node_value`](../../docs/core_catalog/bindings/document.lm2#L36645):**

  ```lm2
  document\dom\libdom\dom_node_set_node_value(input_node input_value)
  ```

  **Implementation in header:** [node.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-232) · [LMX adapter: document.lm2:36637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36637)

  Source: [node.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-232) · [LMX adapter: document.lm2:36637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36637) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:36637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36637)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_88cb3652d4196b50).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: node.h:232 (libdom: dom_node_set_node_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-232) · [LMX adapter: document.lm2:36637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36637)

- [`document\dom\dom_node_set_prefix`](../../docs/core_catalog/bindings/document.lm2#L36633)

  **Call shape [`dom_node_set_prefix`](../../docs/core_catalog/bindings/document.lm2#L36633):**

  ```lm2
  document\dom\libdom\dom_node_set_prefix(input_node input_prefix)
  ```

  **Implementation in header:** [node.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-433) · [LMX adapter: document.lm2:36625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36625)

  Source: [node.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-433) · [LMX adapter: document.lm2:36625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36625) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:36625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36625)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_fdd8d890e9ca551b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: node.h:433 (libdom: dom_node_set_prefix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-433) · [LMX adapter: document.lm2:36625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36625)

- [`document\dom\dom_node_set_text_content`](../../docs/core_catalog/bindings/document.lm2#L36621)

  **Call shape [`dom_node_set_text_content`](../../docs/core_catalog/bindings/document.lm2#L36621):**

  ```lm2
  document\dom\libdom\dom_node_set_text_content(input_node input_content)
  ```

  **Implementation in header:** [node.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-488) · [LMX adapter: document.lm2:36613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36613)

  Source: [node.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-488) · [LMX adapter: document.lm2:36613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36613) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:36613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36613)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_55e6c234f11bfffb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: node.h:488 (libdom: dom_node_set_text_content)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-488) · [LMX adapter: document.lm2:36613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36613)

- [`document\dom\dom_node_set_user_data`](../../docs/core_catalog/bindings/document.lm2#L36665)

  **Call shape [`dom_node_set_user_data`](../../docs/core_catalog/bindings/document.lm2#L36665):**

  ```lm2
  document\dom\libdom\dom_node_set_user_data(input_node input_key input_data input_handler input_result)
  ```

  **Implementation in header:** [node.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-558) · [LMX adapter: document.lm2:36650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36650)

  Source: [node.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-558) · [LMX adapter: document.lm2:36650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36650) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_97fea49bd15a7131).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: node.h:558 (libdom: dom_node_set_user_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-558) · [LMX adapter: document.lm2:36650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36650)

- [`document\dom\dom_node_try_destroy`](../../docs/core_catalog/bindings/document.lm2#L37486)

  **Call shape [`dom_node_try_destroy`](../../docs/core_catalog/bindings/document.lm2#L37486):**

  ```lm2
  document\dom\libdom\dom_node_try_destroy(input_node)
  ```

  **Implementation in header:** [node.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-188) · [LMX adapter: document.lm2:37480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-37480)

  Source: [node.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-188) · [LMX adapter: document.lm2:37480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-37480) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:37480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-37480)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ade14346b2c68f1a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: node.h:188 (libdom: dom_node_try_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-188) · [LMX adapter: document.lm2:37480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-37480)

- [`document\dom\dom_node_unref`](../../docs/core_catalog/bindings/document.lm2#L37495)

  **Call shape [`dom_node_unref`](../../docs/core_catalog/bindings/document.lm2#L37495):**

  ```lm2
  document\dom\libdom\dom_node_unref(input_node)
  ```

  **Implementation in header:** [node.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-195) · [LMX adapter: document.lm2:37490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-37490)

  Source: [node.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-195) · [LMX adapter: document.lm2:37490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-37490) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:37490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-37490)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_38cef618b3afd847).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [C source: node.h:195 (libdom: dom_node_unref)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-195) · [LMX adapter: document.lm2:37490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-37490)

- [`document\dom\dom_nodelist_get_length`](../../docs/core_catalog/bindings/document.lm2#L37029)

  **Call shape [`dom_nodelist_get_length`](../../docs/core_catalog/bindings/document.lm2#L37029):**

  ```lm2
  document\dom\libdom\dom_nodelist_get_length(input_list input_length)
  ```

  <a id="worked-capi_b5511ea8dacd187f"></a>
  **LMX example · `dom_nodelist_get_length`**

  Call `dom_nodelist_get_length` once and compare the status with the one expected for this case.

  ```lm2
  document\dom\libdom\dom_exception: observed := document\dom\libdom\dom_nodelist_get_length(list length)
  int: matched := observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [nodelist.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnodelist.c&lang=en#line-199)

  Source: [nodelist.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnodelist.h&lang=en#line-20) · [LMX adapter: document.lm2:37022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-37022)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b5511ea8dacd187f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_nodelist_ref`](../../docs/core_catalog/bindings/document.lm2#L37625)

  **Call shape [`dom_nodelist_ref`](../../docs/core_catalog/bindings/document.lm2#L37625):**

  ```lm2
  document\dom\libdom\dom_nodelist_ref(input_list)
  ```

  **C implementation:** [nodelist.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnodelist.c&lang=en#line-138)

  Source: [nodelist.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnodelist.h&lang=en#line-17) · [LMX adapter: document.lm2:37621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-37621)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4acd69265d3223a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_nodelist_unref`](../../docs/core_catalog/bindings/document.lm2#L37630)

  **Call shape [`dom_nodelist_unref`](../../docs/core_catalog/bindings/document.lm2#L37630):**

  ```lm2
  document\dom\libdom\dom_nodelist_unref(input_list)
  ```

  **C implementation:** [nodelist.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnodelist.c&lang=en#line-152)

  Source: [nodelist.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnodelist.h&lang=en#line-18) · [LMX adapter: document.lm2:37621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-37621)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_aa536c721f5306ff).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

### Elements, attributes and namespaces

| Arguments | Meaning and use |
| --- | --- |
| `element`, `attr` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `result`, `name`, `namespace`, `localname`, `value`, `qname` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `name`, `map`, `length`, `classes`, `n_classes` | A collection, item index/name and length-result storage. Classes with n_classes is an array of the element’s class names. |

- [`document\dom\dom_attr_get_owner_element`](../../docs/core_catalog/bindings/document.lm2#L35448)

  **Call shape [`dom_attr_get_owner_element`](../../docs/core_catalog/bindings/document.lm2#L35448):**

  ```lm2
  document\dom\libdom\dom_attr_get_owner_element(input_attr input_result)
  ```

  **Implementation in header:** [attr.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=en#line-86) · [LMX adapter: document.lm2:35439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35439)

  Source: [attr.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=en#line-86) · [LMX adapter: document.lm2:35439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35439) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=en#line-27) · [LMX adapter: document.lm2:35439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35439)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0c3e374991e68880).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_get_attribute`](../../docs/core_catalog/bindings/document.lm2#L36243)

  **Call shape [`dom_element_get_attribute`](../../docs/core_catalog/bindings/document.lm2#L36243):**

  ```lm2
  document\dom\libdom\dom_element_get_attribute(input_element input_name input_value)
  ```

  **Implementation in header:** [element.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-110) · [LMX adapter: document.lm2:36232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36232)

  Source: [element.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-110) · [LMX adapter: document.lm2:36232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36232) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=en#line-27) · [LMX adapter: document.lm2:36232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36232)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_63b27f49a256f409).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_get_attribute_node`](../../docs/core_catalog/bindings/document.lm2#L36258)

  **Call shape [`dom_element_get_attribute_node`](../../docs/core_catalog/bindings/document.lm2#L36258):**

  ```lm2
  document\dom\libdom\dom_element_get_attribute_node(input_element input_name input_result)
  ```

  **Implementation in header:** [element.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-139) · [LMX adapter: document.lm2:36248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36248)

  Source: [element.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-139) · [LMX adapter: document.lm2:36248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36248) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=en#line-27) · [LMX adapter: document.lm2:36248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36248)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_506af204a507df65).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_get_attribute_node_ns`](../../docs/core_catalog/bindings/document.lm2#L36194)

  **Call shape [`dom_element_get_attribute_node_ns`](../../docs/core_catalog/bindings/document.lm2#L36194):**

  ```lm2
  document\dom\libdom\dom_element_get_attribute_node_ns(input_element input_namespace input_localname input_result)
  ```

  **Implementation in header:** [element.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-224) · [LMX adapter: document.lm2:36181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36181)

  Source: [element.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-224) · [LMX adapter: document.lm2:36181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36181) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=en#line-27) · [LMX adapter: document.lm2:36181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36181)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a779cd9203e83f6d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_get_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L36176)

  **Call shape [`dom_element_get_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L36176):**

  ```lm2
  document\dom\libdom\dom_element_get_attribute_ns(input_element input_namespace input_localname input_value)
  ```

  **Implementation in header:** [element.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-186) · [LMX adapter: document.lm2:36162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36162)

  Source: [element.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-186) · [LMX adapter: document.lm2:36162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36162) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=en#line-27) · [LMX adapter: document.lm2:36162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36162)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_bb9371a2e72ae775).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_get_classes`](../../docs/core_catalog/bindings/document.lm2#L36316)

  **Call shape [`dom_element_get_classes`](../../docs/core_catalog/bindings/document.lm2#L36316):**

  ```lm2
  document\dom\libdom\dom_element_get_classes(input_element input_classes input_n_classes)
  ```

  **Implementation in header:** [element.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-327) · [LMX adapter: document.lm2:36306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36306)

  Source: [element.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-327) · [LMX adapter: document.lm2:36306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36306) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=en#line-27) · [LMX adapter: document.lm2:36306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36306)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_97674c07cd1f7721).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_get_elements_by_tag_name`](../../docs/core_catalog/bindings/document.lm2#L36273)

  **Call shape [`dom_element_get_elements_by_tag_name`](../../docs/core_catalog/bindings/document.lm2#L36273):**

  ```lm2
  document\dom\libdom\dom_element_get_elements_by_tag_name(input_element input_name input_result)
  ```

  **Implementation in header:** [element.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-174) · [LMX adapter: document.lm2:36263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36263)

  Source: [element.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-174) · [LMX adapter: document.lm2:36263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36263) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=en#line-27) · [LMX adapter: document.lm2:36263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36263)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e7d4e7f1bedd051d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_get_elements_by_tag_name_ns`](../../docs/core_catalog/bindings/document.lm2#L36212)

  **Call shape [`dom_element_get_elements_by_tag_name_ns`](../../docs/core_catalog/bindings/document.lm2#L36212):**

  ```lm2
  document\dom\libdom\dom_element_get_elements_by_tag_name_ns(input_element input_namespace input_localname input_result)
  ```

  **Implementation in header:** [element.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-249) · [LMX adapter: document.lm2:36199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36199)

  Source: [element.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-249) · [LMX adapter: document.lm2:36199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36199) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=en#line-27) · [LMX adapter: document.lm2:36199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36199)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_178471c2c100863d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_get_schema_type_info`](../../docs/core_catalog/bindings/document.lm2#L36329)

  **Call shape [`dom_element_get_schema_type_info`](../../docs/core_catalog/bindings/document.lm2#L36329):**

  ```lm2
  document\dom\libdom\dom_element_get_schema_type_info(input_element input_result)
  ```

  **Implementation in header:** [element.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-282) · [LMX adapter: document.lm2:36321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36321)

  Source: [element.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-282) · [LMX adapter: document.lm2:36321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36321) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=en#line-27) · [LMX adapter: document.lm2:36321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36321)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_55fff20364cef41d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_get_tag_name`](../../docs/core_catalog/bindings/document.lm2#L36301)

  **Call shape [`dom_element_get_tag_name`](../../docs/core_catalog/bindings/document.lm2#L36301):**

  ```lm2
  document\dom\libdom\dom_element_get_tag_name(input_element input_name)
  ```

  **Implementation in header:** [element.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-101) · [LMX adapter: document.lm2:36293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36293)

  Source: [element.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-101) · [LMX adapter: document.lm2:36293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36293) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=en#line-27) · [LMX adapter: document.lm2:36293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36293)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f891be09c8fdb3a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_has_attribute`](../../docs/core_catalog/bindings/document.lm2#L36227)

  **Call shape [`dom_element_has_attribute`](../../docs/core_catalog/bindings/document.lm2#L36227):**

  ```lm2
  document\dom\libdom\dom_element_has_attribute(input_element input_name input_result)
  ```

  **Implementation in header:** [element.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-261) · [LMX adapter: document.lm2:36217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36217)

  Source: [element.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-261) · [LMX adapter: document.lm2:36217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36217) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=en#line-27) · [LMX adapter: document.lm2:36217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36217)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1e133bc47d52fd59).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_has_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L36157)

  **Call shape [`dom_element_has_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L36157):**

  ```lm2
  document\dom\libdom\dom_element_has_attribute_ns(input_element input_namespace input_localname input_result)
  ```

  **Implementation in header:** [element.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-271) · [LMX adapter: document.lm2:36144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36144)

  Source: [element.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-271) · [LMX adapter: document.lm2:36144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36144) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=en#line-27) · [LMX adapter: document.lm2:36144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36144)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2a1592bf093689cb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_has_class`](../../docs/core_catalog/bindings/document.lm2#L36288)

  **Call shape [`dom_element_has_class`](../../docs/core_catalog/bindings/document.lm2#L36288):**

  ```lm2
  document\dom\libdom\dom_element_has_class(input_element input_name input_match)
  ```

  **Implementation in header:** [element.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-338) · [LMX adapter: document.lm2:36278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36278)

  Source: [element.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-338) · [LMX adapter: document.lm2:36278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36278) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=en#line-27) · [LMX adapter: document.lm2:36278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36278)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d6bc549fae862c4b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_named_ancestor_node`](../../docs/core_catalog/bindings/document.lm2#L28414)

  Functions for implementing some libcss selection callbacks. Note that they don't take a reference to the returned element, as such they are UNSAFE if you require the returned element to live beyond the next time the DOM gets a chance to change.

  **Result:** DOM_NO_ERR.

  **Call shape [`dom_element_named_ancestor_node`](../../docs/core_catalog/bindings/document.lm2#L28414):**

  ```lm2
  document\dom\libdom\dom_element_named_ancestor_node(input_element input_name input_ancestor)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Get a named ancestor node

  The caller is responsible for unreffing the returned node.

  </details>

  **C implementation:** [element.c:1242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.c&lang=en#line-1242)

  Source: [element.c:1232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.c&lang=en#line-1232) · [element.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-349) · [LMX adapter: document.lm2:28401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28401)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_fab0ecfb28b3dca3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_named_parent_node`](../../docs/core_catalog/bindings/document.lm2#L28429)

  Get a named parent node

  **Result:** DOM_NO_ERR.

  **Call shape [`dom_element_named_parent_node`](../../docs/core_catalog/bindings/document.lm2#L28429):**

  ```lm2
  document\dom\libdom\dom_element_named_parent_node(input_element input_name input_parent)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The caller is responsible for unreffing the returned node.

  </details>

  **C implementation:** [element.c:1274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.c&lang=en#line-1274)

  Source: [element.c:1264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.c&lang=en#line-1264) · [element.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-355) · [LMX adapter: document.lm2:28418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28418)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_777111b93bb54270).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_parent_node`](../../docs/core_catalog/bindings/document.lm2#L28443)

  Get a named parent node

  **Result:** DOM_NO_ERR.

  **Call shape [`dom_element_parent_node`](../../docs/core_catalog/bindings/document.lm2#L28443):**

  ```lm2
  document\dom\libdom\dom_element_parent_node(input_element input_parent)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The caller is responsible for unreffing the returned node.

  </details>

  **C implementation:** [element.c:1306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.c&lang=en#line-1306)

  Source: [element.c:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.c&lang=en#line-1296) · [element.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-357) · [LMX adapter: document.lm2:28434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28434)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_33c5b23bb0129325).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_remove_attribute`](../../docs/core_catalog/bindings/document.lm2#L36061)

  **Call shape [`dom_element_remove_attribute`](../../docs/core_catalog/bindings/document.lm2#L36061):**

  ```lm2
  document\dom\libdom\dom_element_remove_attribute(input_element input_name)
  ```

  **Implementation in header:** [element.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-130) · [LMX adapter: document.lm2:36053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36053)

  Source: [element.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-130) · [LMX adapter: document.lm2:36053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36053) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=en#line-27) · [LMX adapter: document.lm2:36053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36053)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7ad16409dcfd34ee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_remove_attribute_node`](../../docs/core_catalog/bindings/document.lm2#L36361)

  **Call shape [`dom_element_remove_attribute_node`](../../docs/core_catalog/bindings/document.lm2#L36361):**

  ```lm2
  document\dom\libdom\dom_element_remove_attribute_node(input_element input_attr input_result)
  ```

  **Implementation in header:** [element.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-161) · [LMX adapter: document.lm2:36350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36350)

  Source: [element.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-161) · [LMX adapter: document.lm2:36350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36350) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=en#line-27) · [LMX adapter: document.lm2:36350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36350)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_77a855e42aa6513a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_remove_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L36105)

  **Call shape [`dom_element_remove_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L36105):**

  ```lm2
  document\dom\libdom\dom_element_remove_attribute_ns(input_element input_namespace input_localname)
  ```

  **Implementation in header:** [element.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-211) · [LMX adapter: document.lm2:36094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36094)

  Source: [element.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-211) · [LMX adapter: document.lm2:36094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36094) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=en#line-27) · [LMX adapter: document.lm2:36094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36094)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4610e6cd31d21006).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_set_attribute`](../../docs/core_catalog/bindings/document.lm2#L36090)

  **Call shape [`dom_element_set_attribute`](../../docs/core_catalog/bindings/document.lm2#L36090):**

  ```lm2
  document\dom\libdom\dom_element_set_attribute(input_element input_name input_value)
  ```

  **Implementation in header:** [element.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-120) · [LMX adapter: document.lm2:36081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36081)

  Source: [element.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-120) · [LMX adapter: document.lm2:36081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36081) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=en#line-27) · [LMX adapter: document.lm2:36081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36081)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0d065530cba1f768).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_set_attribute_node`](../../docs/core_catalog/bindings/document.lm2#L36371)

  **Call shape [`dom_element_set_attribute_node`](../../docs/core_catalog/bindings/document.lm2#L36371):**

  ```lm2
  document\dom\libdom\dom_element_set_attribute_node(input_element input_attr input_result)
  ```

  **Implementation in header:** [element.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-150) · [LMX adapter: document.lm2:36350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36350)

  Source: [element.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-150) · [LMX adapter: document.lm2:36350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36350) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=en#line-27) · [LMX adapter: document.lm2:36350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36350)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b4802ee0d0c1a0a1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_set_attribute_node_ns`](../../docs/core_catalog/bindings/document.lm2#L36381)

  **Call shape [`dom_element_set_attribute_node_ns`](../../docs/core_catalog/bindings/document.lm2#L36381):**

  ```lm2
  document\dom\libdom\dom_element_set_attribute_node_ns(input_element input_attr input_result)
  ```

  **Implementation in header:** [element.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-237) · [LMX adapter: document.lm2:36350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36350)

  Source: [element.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-237) · [LMX adapter: document.lm2:36350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36350) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=en#line-27) · [LMX adapter: document.lm2:36350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36350)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d754cc492c3e88c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_set_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L36139)

  **Call shape [`dom_element_set_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L36139):**

  ```lm2
  document\dom\libdom\dom_element_set_attribute_ns(input_element input_namespace input_qname input_value)
  ```

  **Implementation in header:** [element.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-198) · [LMX adapter: document.lm2:36128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36128)

  Source: [element.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-198) · [LMX adapter: document.lm2:36128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36128) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=en#line-27) · [LMX adapter: document.lm2:36128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36128)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d1b23f59e8844280).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_set_id_attribute`](../../docs/core_catalog/bindings/document.lm2#L36076)

  **Call shape [`dom_element_set_id_attribute`](../../docs/core_catalog/bindings/document.lm2#L36076):**

  ```lm2
  document\dom\libdom\dom_element_set_id_attribute(input_element input_name input_is_id)
  ```

  **Implementation in header:** [element.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-292) · [LMX adapter: document.lm2:36066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36066)

  Source: [element.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-292) · [LMX adapter: document.lm2:36066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36066) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=en#line-27) · [LMX adapter: document.lm2:36066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36066)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_85765c2336835ef0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_set_id_attribute_node`](../../docs/core_catalog/bindings/document.lm2#L36345)

  **Call shape [`dom_element_set_id_attribute_node`](../../docs/core_catalog/bindings/document.lm2#L36345):**

  ```lm2
  document\dom\libdom\dom_element_set_id_attribute_node(input_element input_id_attr input_is_id)
  ```

  **Implementation in header:** [element.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-315) · [LMX adapter: document.lm2:36334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36334)

  Source: [element.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-315) · [LMX adapter: document.lm2:36334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36334) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=en#line-27) · [LMX adapter: document.lm2:36334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36334)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_be09fde8d9fc661d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_element_set_id_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L36123)

  **Call shape [`dom_element_set_id_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L36123):**

  ```lm2
  document\dom\libdom\dom_element_set_id_attribute_ns(input_element input_namespace input_localname input_is_id)
  ```

  **Implementation in header:** [element.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-303) · [LMX adapter: document.lm2:36110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36110)

  Source: [element.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-303) · [LMX adapter: document.lm2:36110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36110) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=en#line-27) · [LMX adapter: document.lm2:36110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36110)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_31ec81eed244b2f3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_namednodemap_get_length`](../../docs/core_catalog/bindings/document.lm2#L36579)

  **Call shape [`dom_namednodemap_get_length`](../../docs/core_catalog/bindings/document.lm2#L36579):**

  ```lm2
  document\dom\libdom\dom_namednodemap_get_length(input_map input_length)
  ```

  <a id="worked-capi_a47c62e8957481e9"></a>
  **LMX example · `dom_namednodemap_get_length`**

  Call `dom_namednodemap_get_length` once and compare the status with the one expected for this case.

  ```lm2
  document\dom\libdom\dom_exception: observed := document\dom\libdom\dom_namednodemap_get_length(map length)
  int: matched := observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [namednodemap.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnamednodemap.c&lang=en#line-119)

  Source: [namednodemap.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnamednodemap.h&lang=en#line-22) · [LMX adapter: document.lm2:36572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36572)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a47c62e8957481e9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_namednodemap_ref`](../../docs/core_catalog/bindings/document.lm2#L37600)

  **Call shape [`dom_namednodemap_ref`](../../docs/core_catalog/bindings/document.lm2#L37600):**

  ```lm2
  document\dom\libdom\dom_namednodemap_ref(input_map)
  ```

  **C implementation:** [namednodemap.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnamednodemap.c&lang=en#line-84)

  Source: [namednodemap.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnamednodemap.h&lang=en#line-19) · [LMX adapter: document.lm2:37596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-37596)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_67b8bb3e99d85297).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_namednodemap_unref`](../../docs/core_catalog/bindings/document.lm2#L37605)

  **Call shape [`dom_namednodemap_unref`](../../docs/core_catalog/bindings/document.lm2#L37605):**

  ```lm2
  document\dom\libdom\dom_namednodemap_unref(input_map)
  ```

  **C implementation:** [namednodemap.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnamednodemap.c&lang=en#line-98)

  Source: [namednodemap.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnamednodemap.h&lang=en#line-20) · [LMX adapter: document.lm2:37596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-37596)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f7ff4f9866357609).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

### Text, comments and character data

| Arguments | Meaning and use |
| --- | --- |
| `cdata` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `data`, `result`, `text`, `content` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `offset`, `count`, `length` | A position and character count in character data. Insert/delete/replace selects a text range; length receives the current length. |

- [`document\dom\dom_characterdata_append_data`](../../docs/core_catalog/bindings/document.lm2#L35474)

  **Call shape [`dom_characterdata_append_data`](../../docs/core_catalog/bindings/document.lm2#L35474):**

  ```lm2
  document\dom\libdom\dom_characterdata_append_data(input_cdata input_data)
  ```

  **Implementation in header:** [characterdata.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=en#line-88) · [LMX adapter: document.lm2:35466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35466)

  Source: [characterdata.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=en#line-88) · [LMX adapter: document.lm2:35466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35466) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1d6d073720039507).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_characterdata_delete_data`](../../docs/core_catalog/bindings/document.lm2#L35537)

  **Call shape [`dom_characterdata_delete_data`](../../docs/core_catalog/bindings/document.lm2#L35537):**

  ```lm2
  document\dom\libdom\dom_characterdata_delete_data(input_cdata input_offset input_count)
  ```

  **Implementation in header:** [characterdata.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=en#line-107) · [LMX adapter: document.lm2:35527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35527)

  Source: [characterdata.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=en#line-107) · [LMX adapter: document.lm2:35527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35527)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_94f5e5c5ccb9a247).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_characterdata_get_data`](../../docs/core_catalog/bindings/document.lm2#L35507)

  **Call shape [`dom_characterdata_get_data`](../../docs/core_catalog/bindings/document.lm2#L35507):**

  ```lm2
  document\dom\libdom\dom_characterdata_get_data(input_cdata input_data)
  ```

  **Implementation in header:** [characterdata.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=en#line-48) · [LMX adapter: document.lm2:35499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35499)

  Source: [characterdata.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=en#line-48) · [LMX adapter: document.lm2:35499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35499)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0af4432eb7753e86).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_characterdata_get_length`](../../docs/core_catalog/bindings/document.lm2#L35494)

  **Call shape [`dom_characterdata_get_length`](../../docs/core_catalog/bindings/document.lm2#L35494):**

  ```lm2
  document\dom\libdom\dom_characterdata_get_length(input_cdata input_length)
  ```

  <a id="worked-capi_1194f2b573e84593"></a>
  **LMX example · `dom_characterdata_get_length`**

  Call `dom_characterdata_get_length` once and compare the status with the one expected for this case.

  ```lm2
  document\dom\libdom\dom_exception: observed := document\dom\libdom\dom_characterdata_get_length(cdata length)
  int: matched := observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **Implementation in header:** [characterdata.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=en#line-66) · [LMX adapter: document.lm2:35486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35486)

  Source: [characterdata.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=en#line-66) · [LMX adapter: document.lm2:35486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35486)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1194f2b573e84593).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_characterdata_insert_data`](../../docs/core_catalog/bindings/document.lm2#L35522)

  **Call shape [`dom_characterdata_insert_data`](../../docs/core_catalog/bindings/document.lm2#L35522):**

  ```lm2
  document\dom\libdom\dom_characterdata_insert_data(input_cdata input_offset input_data)
  ```

  **Implementation in header:** [characterdata.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=en#line-97) · [LMX adapter: document.lm2:35512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35512)

  Source: [characterdata.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=en#line-97) · [LMX adapter: document.lm2:35512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35512) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d64ac7982c61ce89).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_characterdata_replace_data`](../../docs/core_catalog/bindings/document.lm2#L35554)

  **Call shape [`dom_characterdata_replace_data`](../../docs/core_catalog/bindings/document.lm2#L35554):**

  ```lm2
  document\dom\libdom\dom_characterdata_replace_data(input_cdata input_offset input_count input_data)
  ```

  **Implementation in header:** [characterdata.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=en#line-118) · [LMX adapter: document.lm2:35542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35542)

  Source: [characterdata.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=en#line-118) · [LMX adapter: document.lm2:35542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35542) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4f46d35ec78ba941).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_characterdata_set_data`](../../docs/core_catalog/bindings/document.lm2#L35481)

  **Call shape [`dom_characterdata_set_data`](../../docs/core_catalog/bindings/document.lm2#L35481):**

  ```lm2
  document\dom\libdom\dom_characterdata_set_data(input_cdata input_data)
  ```

  **Implementation in header:** [characterdata.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=en#line-57) · [LMX adapter: document.lm2:35466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35466)

  Source: [characterdata.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=en#line-57) · [LMX adapter: document.lm2:35466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35466)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2e0c709e54be2d98).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_characterdata_substring_data`](../../docs/core_catalog/bindings/document.lm2#L35571)

  **Call shape [`dom_characterdata_substring_data`](../../docs/core_catalog/bindings/document.lm2#L35571):**

  ```lm2
  document\dom\libdom\dom_characterdata_substring_data(input_cdata input_offset input_count input_data)
  ```

  **Implementation in header:** [characterdata.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=en#line-75) · [LMX adapter: document.lm2:35559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35559)

  Source: [characterdata.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=en#line-75) · [LMX adapter: document.lm2:35559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35559) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5678a36a5da6eeb7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_text_get_is_element_content_whitespace`](../../docs/core_catalog/bindings/document.lm2#L37058)

  **Call shape [`dom_text_get_is_element_content_whitespace`](../../docs/core_catalog/bindings/document.lm2#L37058):**

  ```lm2
  document\dom\libdom\dom_text_get_is_element_content_whitespace(input_text input_result)
  ```

  **Implementation in header:** [text.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftext.h&lang=en#line-42) · [LMX adapter: document.lm2:37050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-37050)

  Source: [text.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftext.h&lang=en#line-42) · [LMX adapter: document.lm2:37050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-37050)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3f378121215aeb05).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_text_get_whole_text`](../../docs/core_catalog/bindings/document.lm2#L37071)

  **Call shape [`dom_text_get_whole_text`](../../docs/core_catalog/bindings/document.lm2#L37071):**

  ```lm2
  document\dom\libdom\dom_text_get_whole_text(input_text input_result)
  ```

  **Implementation in header:** [text.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftext.h&lang=en#line-53) · [LMX adapter: document.lm2:37063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-37063)

  Source: [text.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftext.h&lang=en#line-53) · [LMX adapter: document.lm2:37063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-37063)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7c86af1b45672283).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_text_replace_whole_text`](../../docs/core_catalog/bindings/document.lm2#L37045)

  **Call shape [`dom_text_replace_whole_text`](../../docs/core_catalog/bindings/document.lm2#L37045):**

  ```lm2
  document\dom\libdom\dom_text_replace_whole_text(input_text input_content input_result)
  ```

  **Implementation in header:** [text.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftext.h&lang=en#line-61) · [LMX adapter: document.lm2:37034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-37034)

  Source: [text.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftext.h&lang=en#line-61) · [LMX adapter: document.lm2:37034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-37034) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a8d42cd875f5abd9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_text_split_text`](../../docs/core_catalog/bindings/document.lm2#L37086)

  **Call shape [`dom_text_split_text`](../../docs/core_catalog/bindings/document.lm2#L37086):**

  ```lm2
  document\dom\libdom\dom_text_split_text(input_text input_offset input_result)
  ```

  **Implementation in header:** [text.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftext.h&lang=en#line-33) · [LMX adapter: document.lm2:37076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-37076)

  Source: [text.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftext.h&lang=en#line-33) · [LMX adapter: document.lm2:37076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-37076)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d04e245d860c7aed).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

### Specialized HTML elements

| Arguments | Meaning and use |
| --- | --- |
| `ele`, `element`, `object` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `value` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `align`, `compact`, `size`, `width`, `type`, `color`, `face`, `height` | Properties of the specific HTML element; get reads and set changes them. During traversal, root/mask selects the root and node set, and cb/pw supplies a handler and state. |

- [`document\dom\dom_html_base_font_element_get_color`](../../docs/core_catalog/bindings/document.lm2#L29314)

  **Call shape [`dom_html_base_font_element_get_color`](../../docs/core_catalog/bindings/document.lm2#L29314):**

  ```lm2
  document\dom\libdom\dom_html_base_font_element_get_color(input_element input_color)
  ```

  **Macro-generated implementation:** [html_basefont_element.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_basefont_element.c&lang=en#line-210) · [macro body: html_basefont_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_basefont_element.c&lang=en#line-174)

  Source: [html_basefont_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_basefont_element.h&lang=en#line-23) · [LMX adapter: document.lm2:29306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29306)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0edc7dc2d3bcf1a1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_base_font_element_get_face`](../../docs/core_catalog/bindings/document.lm2#L29326)

  **Call shape [`dom_html_base_font_element_get_face`](../../docs/core_catalog/bindings/document.lm2#L29326):**

  ```lm2
  document\dom\libdom\dom_html_base_font_element_get_face(input_element input_face)
  ```

  **Macro-generated implementation:** [html_basefont_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_basefont_element.c&lang=en#line-211) · [macro body: html_basefont_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_basefont_element.c&lang=en#line-174)

  Source: [html_basefont_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_basefont_element.h&lang=en#line-29) · [LMX adapter: document.lm2:29318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29318)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_07d69b9359414724).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_base_font_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L29301)

  Get the width Property

  **Call shape [`dom_html_base_font_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L29301):**

  ```lm2
  document\dom\libdom\dom_html_base_font_element_get_size(input_element input_size)
  ```

  **C implementation:** [html_basefont_element.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_basefont_element.c&lang=en#line-92)

  Source: [html_basefont_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_basefont_element.c&lang=en#line-87) · [html_basefont_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_basefont_element.h&lang=en#line-17) · [LMX adapter: document.lm2:29293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29293)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4bb710229128f42f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_base_font_element_set_color`](../../docs/core_catalog/bindings/document.lm2#L29276)

  **Call shape [`dom_html_base_font_element_set_color`](../../docs/core_catalog/bindings/document.lm2#L29276):**

  ```lm2
  document\dom\libdom\dom_html_base_font_element_set_color(input_element input_color)
  ```

  **Macro-generated implementation:** [html_basefont_element.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_basefont_element.c&lang=en#line-210) · [macro body: html_basefont_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_basefont_element.c&lang=en#line-191)

  Source: [html_basefont_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_basefont_element.h&lang=en#line-26) · [LMX adapter: document.lm2:29268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29268)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0a9aa90cf2bd5587).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_base_font_element_set_face`](../../docs/core_catalog/bindings/document.lm2#L29288)

  **Call shape [`dom_html_base_font_element_set_face`](../../docs/core_catalog/bindings/document.lm2#L29288):**

  ```lm2
  document\dom\libdom\dom_html_base_font_element_set_face(input_element input_face)
  ```

  **Macro-generated implementation:** [html_basefont_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_basefont_element.c&lang=en#line-211) · [macro body: html_basefont_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_basefont_element.c&lang=en#line-191)

  Source: [html_basefont_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_basefont_element.h&lang=en#line-32) · [LMX adapter: document.lm2:29280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29280)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_74f486afd300f24d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_base_font_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L29339)

  Set the width Property

  **Call shape [`dom_html_base_font_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L29339):**

  ```lm2
  document\dom\libdom\dom_html_base_font_element_set_size(input_element input_size)
  ```

  <a id="worked-capi_4f78f3014bcacf6b"></a>
  **LMX example · `dom_html_base_font_element_set_size`**

  Call `dom_html_base_font_element_set_size` once and compare the status with the one expected for this case.

  ```lm2
  document\dom\libdom\dom_exception: observed := document\dom\libdom\dom_html_base_font_element_set_size(element size)
  int: matched := observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [html_basefont_element.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_basefont_element.c&lang=en#line-104)

  Source: [html_basefont_element.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_basefont_element.c&lang=en#line-99) · [html_basefont_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_basefont_element.h&lang=en#line-20) · [LMX adapter: document.lm2:29331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29331)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4f78f3014bcacf6b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_br_element_get_clear`](../../docs/core_catalog/bindings/document.lm2#L29497)

  **Call shape [`dom_html_br_element_get_clear`](../../docs/core_catalog/bindings/document.lm2#L29497):**

  ```lm2
  document\dom\libdom\dom_html_br_element_get_clear(input_ele input_clear)
  ```

  **Macro-generated implementation:** [html_br_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_br_element.c&lang=en#line-188) · [macro body: html_br_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_br_element.c&lang=en#line-151)

  Source: [html_br_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_br_element.h&lang=en#line-17) · [LMX adapter: document.lm2:29490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29490)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_52f2fff9419da087).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_br_element_set_clear`](../../docs/core_catalog/bindings/document.lm2#L29485)

  **Call shape [`dom_html_br_element_set_clear`](../../docs/core_catalog/bindings/document.lm2#L29485):**

  ```lm2
  document\dom\libdom\dom_html_br_element_set_clear(input_ele input_clear)
  ```

  **Macro-generated implementation:** [html_br_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_br_element.c&lang=en#line-188) · [macro body: html_br_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_br_element.c&lang=en#line-168)

  Source: [html_br_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_br_element.h&lang=en#line-20) · [LMX adapter: document.lm2:29478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29478)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a59a8367e7a42c29).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_canvas_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L29675)

  **Call shape [`dom_html_canvas_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L29675):**

  ```lm2
  document\dom\libdom\dom_html_canvas_element_get_height(input_object input_height)
  ```

  **C implementation:** [html_canvas_element.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_canvas_element.c&lang=en#line-184)

  Source: [html_canvas_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_canvas_element.h&lang=en#line-24) · [LMX adapter: document.lm2:29668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29668)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7506bc762961fdf0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_canvas_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L29687)

  API functions

  **Call shape [`dom_html_canvas_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L29687):**

  ```lm2
  document\dom\libdom\dom_html_canvas_element_get_width(input_object input_width)
  ```

  **C implementation:** [html_canvas_element.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_canvas_element.c&lang=en#line-152)

  Source: [html_canvas_element.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_canvas_element.c&lang=en#line-148) · [html_canvas_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_canvas_element.h&lang=en#line-18) · [LMX adapter: document.lm2:29679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29679)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3bdd9f33eab8b617).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_canvas_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L29652)

  **Call shape [`dom_html_canvas_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L29652):**

  ```lm2
  document\dom\libdom\dom_html_canvas_element_set_height(input_object input_height)
  ```

  **C implementation:** [html_canvas_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_canvas_element.c&lang=en#line-206)

  Source: [html_canvas_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_canvas_element.h&lang=en#line-27) · [LMX adapter: document.lm2:29645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29645)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_43cb1eeaa0103340).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_canvas_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L29663)

  **Call shape [`dom_html_canvas_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L29663):**

  ```lm2
  document\dom\libdom\dom_html_canvas_element_set_width(input_object input_width)
  ```

  **C implementation:** [html_canvas_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_canvas_element.c&lang=en#line-174)

  Source: [html_canvas_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_canvas_element.h&lang=en#line-21) · [LMX adapter: document.lm2:29656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29656)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1262434212fc57ac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_directory_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L29761)

  Get the compact property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_directory_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L29761):**

  ```lm2
  document\dom\libdom\dom_html_directory_element_get_compact(input_ele input_compact)
  ```

  **C implementation:** [html_directory_element.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_directory_element.c&lang=en#line-94)

  Source: [html_directory_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_directory_element.c&lang=en#line-87) · [html_directory_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_directory_element.h&lang=en#line-17) · [LMX adapter: document.lm2:29752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29752)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_30bb81c92eebf48d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_directory_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L29747)

  Set the compact property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_directory_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L29747):**

  ```lm2
  document\dom\libdom\dom_html_directory_element_set_compact(input_ele input_compact)
  ```

  **C implementation:** [html_directory_element.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_directory_element.c&lang=en#line-108)

  Source: [html_directory_element.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_directory_element.c&lang=en#line-101) · [html_directory_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_directory_element.h&lang=en#line-20) · [LMX adapter: document.lm2:29738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29738)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0541ef510d5f5a79).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_div_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L29785)

  **Call shape [`dom_html_div_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L29785):**

  ```lm2
  document\dom\libdom\dom_html_div_element_get_align(input_element input_align)
  ```

  **Macro-generated implementation:** [html_div_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_div_element.c&lang=en#line-187) · [macro body: html_div_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_div_element.c&lang=en#line-150)

  Source: [html_div_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_div_element.h&lang=en#line-17) · [LMX adapter: document.lm2:29778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29778)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1034ffc9327b81f8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_div_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L29773)

  **Call shape [`dom_html_div_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L29773):**

  ```lm2
  document\dom\libdom\dom_html_div_element_set_align(input_element input_align)
  ```

  **Macro-generated implementation:** [html_div_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_div_element.c&lang=en#line-187) · [macro body: html_div_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_div_element.c&lang=en#line-167)

  Source: [html_div_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_div_element.h&lang=en#line-20) · [LMX adapter: document.lm2:29766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29766)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8b573cc7c1b2bf65).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_dlist_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L29813)

  Get the compact property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_dlist_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L29813):**

  ```lm2
  document\dom\libdom\dom_html_dlist_element_get_compact(input_ele input_compact)
  ```

  **C implementation:** [html_dlist_element.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_dlist_element.c&lang=en#line-94)

  Source: [html_dlist_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_dlist_element.c&lang=en#line-87) · [html_dlist_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_dlist_element.h&lang=en#line-17) · [LMX adapter: document.lm2:29804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29804)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7734260b7dfbc7c7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_dlist_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L29799)

  Set the compact property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_dlist_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L29799):**

  ```lm2
  document\dom\libdom\dom_html_dlist_element_set_compact(input_ele input_compact)
  ```

  **C implementation:** [html_dlist_element.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_dlist_element.c&lang=en#line-108)

  Source: [html_dlist_element.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_dlist_element.c&lang=en#line-101) · [html_dlist_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_dlist_element.h&lang=en#line-20) · [LMX adapter: document.lm2:29790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29790)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0571ac96515a62ae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_font_element_get_color`](../../docs/core_catalog/bindings/document.lm2#L30043)

  **Call shape [`dom_html_font_element_get_color`](../../docs/core_catalog/bindings/document.lm2#L30043):**

  ```lm2
  document\dom\libdom\dom_html_font_element_get_color(input_ele input_color)
  ```

  **Macro-generated implementation:** [html_font_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_font_element.c&lang=en#line-188) · [macro body: html_font_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_font_element.c&lang=en#line-151)

  Source: [html_font_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_font_element.h&lang=en#line-17) · [LMX adapter: document.lm2:30036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30036)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ccd0616aff9f3258).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_font_element_get_face`](../../docs/core_catalog/bindings/document.lm2#L30054)

  **Call shape [`dom_html_font_element_get_face`](../../docs/core_catalog/bindings/document.lm2#L30054):**

  ```lm2
  document\dom\libdom\dom_html_font_element_get_face(input_ele input_face)
  ```

  **Macro-generated implementation:** [html_font_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_font_element.c&lang=en#line-189) · [macro body: html_font_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_font_element.c&lang=en#line-151)

  Source: [html_font_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_font_element.h&lang=en#line-23) · [LMX adapter: document.lm2:30047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30047)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5d14c0149a7e3d9b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_font_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L30065)

  **Call shape [`dom_html_font_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L30065):**

  ```lm2
  document\dom\libdom\dom_html_font_element_get_size(input_ele input_size)
  ```

  **Macro-generated implementation:** [html_font_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_font_element.c&lang=en#line-190) · [macro body: html_font_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_font_element.c&lang=en#line-151)

  Source: [html_font_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_font_element.h&lang=en#line-29) · [LMX adapter: document.lm2:30058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30058)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c6615621f33c405b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_font_element_set_color`](../../docs/core_catalog/bindings/document.lm2#L30009)

  **Call shape [`dom_html_font_element_set_color`](../../docs/core_catalog/bindings/document.lm2#L30009):**

  ```lm2
  document\dom\libdom\dom_html_font_element_set_color(input_ele input_color)
  ```

  **Macro-generated implementation:** [html_font_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_font_element.c&lang=en#line-188) · [macro body: html_font_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_font_element.c&lang=en#line-168)

  Source: [html_font_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_font_element.h&lang=en#line-20) · [LMX adapter: document.lm2:30002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30002)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e47ac0d09da1a4d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_font_element_set_face`](../../docs/core_catalog/bindings/document.lm2#L30020)

  **Call shape [`dom_html_font_element_set_face`](../../docs/core_catalog/bindings/document.lm2#L30020):**

  ```lm2
  document\dom\libdom\dom_html_font_element_set_face(input_ele input_face)
  ```

  **Macro-generated implementation:** [html_font_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_font_element.c&lang=en#line-189) · [macro body: html_font_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_font_element.c&lang=en#line-168)

  Source: [html_font_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_font_element.h&lang=en#line-26) · [LMX adapter: document.lm2:30013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30013)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e8f7589cf5ffd6df).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_font_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L30031)

  **Call shape [`dom_html_font_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L30031):**

  ```lm2
  document\dom\libdom\dom_html_font_element_set_size(input_ele input_size)
  ```

  **Macro-generated implementation:** [html_font_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_font_element.c&lang=en#line-190) · [macro body: html_font_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_font_element.c&lang=en#line-168)

  Source: [html_font_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_font_element.h&lang=en#line-32) · [LMX adapter: document.lm2:30024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30024)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d3a50cd451e126ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_heading_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L30476)

  **Call shape [`dom_html_heading_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L30476):**

  ```lm2
  document\dom\libdom\dom_html_heading_element_get_align(input_element input_align)
  ```

  **Macro-generated implementation:** [html_heading_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_heading_element.c&lang=en#line-187) · [macro body: html_heading_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_heading_element.c&lang=en#line-150)

  Source: [html_heading_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_heading_element.h&lang=en#line-17) · [LMX adapter: document.lm2:30469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30469)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2d1656782be4e8c1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_heading_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L30464)

  **Call shape [`dom_html_heading_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L30464):**

  ```lm2
  document\dom\libdom\dom_html_heading_element_set_align(input_element input_align)
  ```

  **Macro-generated implementation:** [html_heading_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_heading_element.c&lang=en#line-187) · [macro body: html_heading_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_heading_element.c&lang=en#line-167)

  Source: [html_heading_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_heading_element.h&lang=en#line-20) · [LMX adapter: document.lm2:30457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30457)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3a7a6024aa0629e6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_hr_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L30561)

  **Call shape [`dom_html_hr_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L30561):**

  ```lm2
  document\dom\libdom\dom_html_hr_element_get_align(input_element input_align)
  ```

  **Macro-generated implementation:** [html_hr_element.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=en#line-216) · [macro body: html_hr_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=en#line-178)

  Source: [html_hr_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_hr_element.h&lang=en#line-23) · [LMX adapter: document.lm2:30554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30554)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1abaed40a53ea318).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_hr_element_get_no_shade`](../../docs/core_catalog/bindings/document.lm2#L30538)

  Get the no_shade property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_hr_element_get_no_shade`](../../docs/core_catalog/bindings/document.lm2#L30538):**

  ```lm2
  document\dom\libdom\dom_html_hr_element_get_no_shade(input_ele input_no_shade)
  ```

  **C implementation:** [html_hr_element.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=en#line-94)

  Source: [html_hr_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=en#line-87) · [html_hr_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_hr_element.h&lang=en#line-17) · [LMX adapter: document.lm2:30529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30529)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2bff823caddce32d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_hr_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L30572)

  **Call shape [`dom_html_hr_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L30572):**

  ```lm2
  document\dom\libdom\dom_html_hr_element_get_size(input_element input_size)
  ```

  **Macro-generated implementation:** [html_hr_element.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=en#line-215) · [macro body: html_hr_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=en#line-178)

  Source: [html_hr_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_hr_element.h&lang=en#line-29) · [LMX adapter: document.lm2:30565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30565)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ec9ee0c6585beed3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_hr_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L30550)

  **Call shape [`dom_html_hr_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L30550):**

  ```lm2
  document\dom\libdom\dom_html_hr_element_get_width(input_ele input_width)
  ```

  **Macro-generated implementation:** [html_hr_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=en#line-217) · [macro body: html_hr_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=en#line-178)

  Source: [html_hr_element.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_hr_element.h&lang=en#line-35) · [LMX adapter: document.lm2:30543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30543)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_12ea7eb98d1cfbc2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_hr_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L30524)

  **Call shape [`dom_html_hr_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L30524):**

  ```lm2
  document\dom\libdom\dom_html_hr_element_set_align(input_element input_align)
  ```

  **Macro-generated implementation:** [html_hr_element.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=en#line-216) · [macro body: html_hr_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=en#line-195)

  Source: [html_hr_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_hr_element.h&lang=en#line-26) · [LMX adapter: document.lm2:30517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30517)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6f954e5e74ae7a70).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_hr_element_set_no_shade`](../../docs/core_catalog/bindings/document.lm2#L30490)

  Set the no_shade property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_hr_element_set_no_shade`](../../docs/core_catalog/bindings/document.lm2#L30490):**

  ```lm2
  document\dom\libdom\dom_html_hr_element_set_no_shade(input_ele input_no_shade)
  ```

  **C implementation:** [html_hr_element.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=en#line-108)

  Source: [html_hr_element.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=en#line-101) · [html_hr_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_hr_element.h&lang=en#line-20) · [LMX adapter: document.lm2:30481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30481)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c9827d1b750fce76).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_hr_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L30502)

  **Call shape [`dom_html_hr_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L30502):**

  ```lm2
  document\dom\libdom\dom_html_hr_element_set_size(input_ele input_size)
  ```

  **Macro-generated implementation:** [html_hr_element.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=en#line-215) · [macro body: html_hr_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=en#line-195)

  Source: [html_hr_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_hr_element.h&lang=en#line-32) · [LMX adapter: document.lm2:30495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30495)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6b2d5728f392a516).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_hr_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L30513)

  **Call shape [`dom_html_hr_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L30513):**

  ```lm2
  document\dom\libdom\dom_html_hr_element_set_width(input_ele input_width)
  ```

  **Macro-generated implementation:** [html_hr_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=en#line-217) · [macro body: html_hr_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=en#line-195)

  Source: [html_hr_element.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_hr_element.h&lang=en#line-38) · [LMX adapter: document.lm2:30506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30506)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a84edb39711baccc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_isindex_element_get_prompt`](../../docs/core_catalog/bindings/document.lm2#L31509)

  **Call shape [`dom_html_isindex_element_get_prompt`](../../docs/core_catalog/bindings/document.lm2#L31509):**

  ```lm2
  document\dom\libdom\dom_html_isindex_element_get_prompt(input_ele input_prompt)
  ```

  **Macro-generated implementation:** [html_isindex_element.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_isindex_element.c&lang=en#line-184) · [macro body: html_isindex_element.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_isindex_element.c&lang=en#line-148)

  Source: [html_isindex_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_isindex_element.h&lang=en#line-26) · [LMX adapter: document.lm2:31502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31502)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9293c2578e0adf88).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_isindex_element_set_prompt`](../../docs/core_catalog/bindings/document.lm2#L31497)

  **Call shape [`dom_html_isindex_element_set_prompt`](../../docs/core_catalog/bindings/document.lm2#L31497):**

  ```lm2
  document\dom\libdom\dom_html_isindex_element_set_prompt(input_ele input_prompt)
  ```

  **Macro-generated implementation:** [html_isindex_element.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_isindex_element.c&lang=en#line-184) · [macro body: html_isindex_element.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_isindex_element.c&lang=en#line-165)

  Source: [html_isindex_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_isindex_element.h&lang=en#line-29) · [LMX adapter: document.lm2:31490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31490)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f2f515a745ad74de).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_legend_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L31632)

  **Call shape [`dom_html_legend_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L31632):**

  ```lm2
  document\dom\libdom\dom_html_legend_element_get_access_key(input_element input_access_key)
  ```

  **Macro-generated implementation:** [html_legend_element.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_legend_element.c&lang=en#line-222) · [macro body: html_legend_element.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_legend_element.c&lang=en#line-185)

  Source: [html_legend_element.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_legend_element.h&lang=en#line-22) · [LMX adapter: document.lm2:31625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31625)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b409000bba9f9df5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_legend_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L31643)

  **Call shape [`dom_html_legend_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L31643):**

  ```lm2
  document\dom\libdom\dom_html_legend_element_get_align(input_element input_align)
  ```

  **C implementation:** [html_legend_element.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_legend_element.c&lang=en#line-225)

  Source: [html_legend_element.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_legend_element.h&lang=en#line-28) · [LMX adapter: document.lm2:31636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31636)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e46ffbce9863e02a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_legend_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L31606)

  **Call shape [`dom_html_legend_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L31606):**

  ```lm2
  document\dom\libdom\dom_html_legend_element_set_access_key(input_element input_access_key)
  ```

  **Macro-generated implementation:** [html_legend_element.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_legend_element.c&lang=en#line-222) · [macro body: html_legend_element.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_legend_element.c&lang=en#line-202)

  Source: [html_legend_element.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_legend_element.h&lang=en#line-25) · [LMX adapter: document.lm2:31599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31599)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_70b2d557b411a381).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_legend_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L31595)

  **Call shape [`dom_html_legend_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L31595):**

  ```lm2
  document\dom\libdom\dom_html_legend_element_set_align(input_ele input_align)
  ```

  **Macro-generated implementation:** [html_legend_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_legend_element.c&lang=en#line-223) · [macro body: html_legend_element.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_legend_element.c&lang=en#line-202)

  Source: [html_legend_element.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_legend_element.h&lang=en#line-31) · [LMX adapter: document.lm2:31588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31588)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_36d3b3942eee1b96).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_li_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L31693)

  **Call shape [`dom_html_li_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L31693):**

  ```lm2
  document\dom\libdom\dom_html_li_element_get_type(input_ele input_type)
  ```

  **Macro-generated implementation:** [html_li_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_li_element.c&lang=en#line-211) · [macro body: html_li_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_li_element.c&lang=en#line-174)

  Source: [html_li_element.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_li_element.h&lang=en#line-25) · [LMX adapter: document.lm2:31686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31686)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_bb6078bd07e44dbf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_li_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L31669)

  Get the value Property

  **Call shape [`dom_html_li_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L31669):**

  ```lm2
  document\dom\libdom\dom_html_li_element_get_value(input_ele input_value)
  ```

  **C implementation:** [html_li_element.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_li_element.c&lang=en#line-92)

  Source: [html_li_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_li_element.c&lang=en#line-87) · [html_li_element.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_li_element.h&lang=en#line-19) · [LMX adapter: document.lm2:31661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31661)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0521480ab0582fd7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_li_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L31681)

  **Call shape [`dom_html_li_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L31681):**

  ```lm2
  document\dom\libdom\dom_html_li_element_set_type(input_ele input_type)
  ```

  **Macro-generated implementation:** [html_li_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_li_element.c&lang=en#line-211) · [macro body: html_li_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_li_element.c&lang=en#line-191)

  Source: [html_li_element.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_li_element.h&lang=en#line-28) · [LMX adapter: document.lm2:31674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31674)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2cab307926b1f108).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_li_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L31656)

  Set the value Property

  **Call shape [`dom_html_li_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L31656):**

  ```lm2
  document\dom\libdom\dom_html_li_element_set_value(input_ele input_value)
  ```

  **C implementation:** [html_li_element.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_li_element.c&lang=en#line-104)

  Source: [html_li_element.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_li_element.c&lang=en#line-99) · [html_li_element.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_li_element.h&lang=en#line-22) · [LMX adapter: document.lm2:31648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31648)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0c1556691d23648a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_menu_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L31965)

  Get the compact property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_menu_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L31965):**

  ```lm2
  document\dom\libdom\dom_html_menu_element_get_compact(input_ele input_compact)
  ```

  **C implementation:** [html_menu_element.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_menu_element.c&lang=en#line-94)

  Source: [html_menu_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_menu_element.c&lang=en#line-87) · [html_menu_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_menu_element.h&lang=en#line-17) · [LMX adapter: document.lm2:31956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31956)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_31025f73f526ada3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_menu_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L31951)

  Set the compact property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_menu_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L31951):**

  ```lm2
  document\dom\libdom\dom_html_menu_element_set_compact(input_ele input_compact)
  ```

  **C implementation:** [html_menu_element.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_menu_element.c&lang=en#line-108)

  Source: [html_menu_element.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_menu_element.c&lang=en#line-101) · [html_menu_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_menu_element.h&lang=en#line-20) · [LMX adapter: document.lm2:31942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31942)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6b3e802bbe7b39a0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_mod_element_get_cite`](../../docs/core_catalog/bindings/document.lm2#L32090)

  **Call shape [`dom_html_mod_element_get_cite`](../../docs/core_catalog/bindings/document.lm2#L32090):**

  ```lm2
  document\dom\libdom\dom_html_mod_element_get_cite(input_ele input_cite)
  ```

  **Macro-generated implementation:** [html_mod_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_mod_element.c&lang=en#line-188) · [macro body: html_mod_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_mod_element.c&lang=en#line-151)

  Source: [html_mod_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_mod_element.h&lang=en#line-17) · [LMX adapter: document.lm2:32083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32083)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_83bb31acadd4ec2f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_mod_element_get_date_time`](../../docs/core_catalog/bindings/document.lm2#L32101)

  **Call shape [`dom_html_mod_element_get_date_time`](../../docs/core_catalog/bindings/document.lm2#L32101):**

  ```lm2
  document\dom\libdom\dom_html_mod_element_get_date_time(input_ele input_date_time)
  ```

  **Macro-generated implementation:** [html_mod_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_mod_element.c&lang=en#line-189) · [macro body: html_mod_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_mod_element.c&lang=en#line-151)

  Source: [html_mod_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_mod_element.h&lang=en#line-23) · [LMX adapter: document.lm2:32094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32094)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e19d3891d29e9588).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_mod_element_set_cite`](../../docs/core_catalog/bindings/document.lm2#L32067)

  **Call shape [`dom_html_mod_element_set_cite`](../../docs/core_catalog/bindings/document.lm2#L32067):**

  ```lm2
  document\dom\libdom\dom_html_mod_element_set_cite(input_ele input_cite)
  ```

  **Macro-generated implementation:** [html_mod_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_mod_element.c&lang=en#line-188) · [macro body: html_mod_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_mod_element.c&lang=en#line-168)

  Source: [html_mod_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_mod_element.h&lang=en#line-20) · [LMX adapter: document.lm2:32060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32060)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b25532eca33301d4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_mod_element_set_date_time`](../../docs/core_catalog/bindings/document.lm2#L32078)

  **Call shape [`dom_html_mod_element_set_date_time`](../../docs/core_catalog/bindings/document.lm2#L32078):**

  ```lm2
  document\dom\libdom\dom_html_mod_element_set_date_time(input_ele input_date_time)
  ```

  **Macro-generated implementation:** [html_mod_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_mod_element.c&lang=en#line-189) · [macro body: html_mod_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_mod_element.c&lang=en#line-168)

  Source: [html_mod_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_mod_element.h&lang=en#line-26) · [LMX adapter: document.lm2:32071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32071)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c34e5c5b5f949d95).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_olist_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L32570)

  Get the compact Property

  **Call shape [`dom_html_olist_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L32570):**

  ```lm2
  document\dom\libdom\dom_html_olist_element_get_compact(input_ele input_compact)
  ```

  **C implementation:** [html_olist_element.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_olist_element.c&lang=en#line-92)

  Source: [html_olist_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_olist_element.c&lang=en#line-87) · [html_olist_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_olist_element.h&lang=en#line-18) · [LMX adapter: document.lm2:32562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32562)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_627845216757a3d8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_olist_element_get_start`](../../docs/core_catalog/bindings/document.lm2#L32545)

  Get the start Property

  **Call shape [`dom_html_olist_element_get_start`](../../docs/core_catalog/bindings/document.lm2#L32545):**

  ```lm2
  document\dom\libdom\dom_html_olist_element_get_start(input_ele input_start)
  ```

  **C implementation:** [html_olist_element.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_olist_element.c&lang=en#line-116)

  Source: [html_olist_element.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_olist_element.c&lang=en#line-111) · [html_olist_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_olist_element.h&lang=en#line-24) · [LMX adapter: document.lm2:32537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32537)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_23a36ed829811be4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_olist_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L32582)

  **Call shape [`dom_html_olist_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L32582):**

  ```lm2
  document\dom\libdom\dom_html_olist_element_get_type(input_ele input_type)
  ```

  **Macro-generated implementation:** [html_olist_element.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_olist_element.c&lang=en#line-235) · [macro body: html_olist_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_olist_element.c&lang=en#line-198)

  Source: [html_olist_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_olist_element.h&lang=en#line-30) · [LMX adapter: document.lm2:32575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32575)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_84c97fa240693846).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_olist_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L32532)

  Set the compact Property

  **Call shape [`dom_html_olist_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L32532):**

  ```lm2
  document\dom\libdom\dom_html_olist_element_set_compact(input_ele input_compact)
  ```

  **C implementation:** [html_olist_element.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_olist_element.c&lang=en#line-104)

  Source: [html_olist_element.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_olist_element.c&lang=en#line-99) · [html_olist_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_olist_element.h&lang=en#line-21) · [LMX adapter: document.lm2:32524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32524)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8608881e7ec0779b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_olist_element_set_start`](../../docs/core_catalog/bindings/document.lm2#L32519)

  Set the start Property

  **Call shape [`dom_html_olist_element_set_start`](../../docs/core_catalog/bindings/document.lm2#L32519):**

  ```lm2
  document\dom\libdom\dom_html_olist_element_set_start(input_ele input_start)
  ```

  **C implementation:** [html_olist_element.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_olist_element.c&lang=en#line-128)

  Source: [html_olist_element.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_olist_element.c&lang=en#line-123) · [html_olist_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_olist_element.h&lang=en#line-27) · [LMX adapter: document.lm2:32511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32511)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8edcbe65c25e0f9e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_olist_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L32557)

  **Call shape [`dom_html_olist_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L32557):**

  ```lm2
  document\dom\libdom\dom_html_olist_element_set_type(input_ele input_type)
  ```

  **Macro-generated implementation:** [html_olist_element.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_olist_element.c&lang=en#line-235) · [macro body: html_olist_element.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_olist_element.c&lang=en#line-215)

  Source: [html_olist_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_olist_element.h&lang=en#line-33) · [LMX adapter: document.lm2:32550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32550)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_56028b3332958680).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_opt_group_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L32622)

  Get the disabled property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_opt_group_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L32622):**

  ```lm2
  document\dom\libdom\dom_html_opt_group_element_get_disabled(input_opt_group input_disabled)
  ```

  **C implementation:** [html_opt_group_element.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_opt_group_element.c&lang=en#line-97)

  Source: [html_opt_group_element.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_opt_group_element.c&lang=en#line-90) · [html_opt_group_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_opt_group_element.h&lang=en#line-21) · [LMX adapter: document.lm2:32613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32613)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2809e42120f79bc3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_opt_group_element_get_label`](../../docs/core_catalog/bindings/document.lm2#L32634)

  **Call shape [`dom_html_opt_group_element_get_label`](../../docs/core_catalog/bindings/document.lm2#L32634):**

  ```lm2
  document\dom\libdom\dom_html_opt_group_element_get_label(input_opt_group input_label)
  ```

  **Macro-generated implementation:** [html_opt_group_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_opt_group_element.c&lang=en#line-218) · [macro body: html_opt_group_element.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_opt_group_element.c&lang=en#line-181)

  Source: [html_opt_group_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_opt_group_element.h&lang=en#line-27) · [LMX adapter: document.lm2:32627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32627)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4d80d1b6826934ae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_opt_group_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L32596)

  Set the disabled property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_opt_group_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L32596):**

  ```lm2
  document\dom\libdom\dom_html_opt_group_element_set_disabled(input_opt_group input_disabled)
  ```

  **C implementation:** [html_opt_group_element.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_opt_group_element.c&lang=en#line-111)

  Source: [html_opt_group_element.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_opt_group_element.c&lang=en#line-104) · [html_opt_group_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_opt_group_element.h&lang=en#line-24) · [LMX adapter: document.lm2:32587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32587)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_711d37fbaef524e9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_opt_group_element_set_label`](../../docs/core_catalog/bindings/document.lm2#L32608)

  **Call shape [`dom_html_opt_group_element_set_label`](../../docs/core_catalog/bindings/document.lm2#L32608):**

  ```lm2
  document\dom\libdom\dom_html_opt_group_element_set_label(input_opt_group input_label)
  ```

  **Macro-generated implementation:** [html_opt_group_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_opt_group_element.c&lang=en#line-218) · [macro body: html_opt_group_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_opt_group_element.c&lang=en#line-198)

  Source: [html_opt_group_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_opt_group_element.h&lang=en#line-30) · [LMX adapter: document.lm2:32601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32601)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0900db0ebfb5e66d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_paragraph_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L32892)

  **Call shape [`dom_html_paragraph_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L32892):**

  ```lm2
  document\dom\libdom\dom_html_paragraph_element_get_align(input_element input_align)
  ```

  **Macro-generated implementation:** [html_paragraph_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_paragraph_element.c&lang=en#line-187) · [macro body: html_paragraph_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_paragraph_element.c&lang=en#line-150)

  Source: [html_paragraph_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_paragraph_element.h&lang=en#line-17) · [LMX adapter: document.lm2:32885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32885)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d331d9a9e74d1387).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_paragraph_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L32880)

  **Call shape [`dom_html_paragraph_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L32880):**

  ```lm2
  document\dom\libdom\dom_html_paragraph_element_set_align(input_element input_align)
  ```

  **Macro-generated implementation:** [html_paragraph_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_paragraph_element.c&lang=en#line-187) · [macro body: html_paragraph_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_paragraph_element.c&lang=en#line-167)

  Source: [html_paragraph_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_paragraph_element.h&lang=en#line-20) · [LMX adapter: document.lm2:32873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32873)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_24853993c2922203).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_pre_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L33008)

  Get the width Property

  **Call shape [`dom_html_pre_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L33008):**

  ```lm2
  document\dom\libdom\dom_html_pre_element_get_width(input_element input_width)
  ```

  **C implementation:** [html_pre_element.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_pre_element.c&lang=en#line-92)

  Source: [html_pre_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_pre_element.c&lang=en#line-87) · [html_pre_element.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_pre_element.h&lang=en#line-19) · [LMX adapter: document.lm2:33000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33000)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_59e9bc499e30e9f1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_pre_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L32995)

  Set the width Property

  **Call shape [`dom_html_pre_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L32995):**

  ```lm2
  document\dom\libdom\dom_html_pre_element_set_width(input_element input_width)
  ```

  **C implementation:** [html_pre_element.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_pre_element.c&lang=en#line-104)

  Source: [html_pre_element.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_pre_element.c&lang=en#line-99) · [html_pre_element.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_pre_element.h&lang=en#line-22) · [LMX adapter: document.lm2:32987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32987)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8e8e71714324d2a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_quote_element_get_cite`](../../docs/core_catalog/bindings/document.lm2#L33032)

  **Call shape [`dom_html_quote_element_get_cite`](../../docs/core_catalog/bindings/document.lm2#L33032):**

  ```lm2
  document\dom\libdom\dom_html_quote_element_get_cite(input_element input_cite)
  ```

  **Macro-generated implementation:** [html_quote_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_quote_element.c&lang=en#line-187) · [macro body: html_quote_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_quote_element.c&lang=en#line-150)

  Source: [html_quote_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_quote_element.h&lang=en#line-17) · [LMX adapter: document.lm2:33025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33025)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_bf03b70c1c4007fe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_quote_element_set_cite`](../../docs/core_catalog/bindings/document.lm2#L33020)

  **Call shape [`dom_html_quote_element_set_cite`](../../docs/core_catalog/bindings/document.lm2#L33020):**

  ```lm2
  document\dom\libdom\dom_html_quote_element_set_cite(input_element input_cite)
  ```

  **Macro-generated implementation:** [html_quote_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_quote_element.c&lang=en#line-187) · [macro body: html_quote_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_quote_element.c&lang=en#line-167)

  Source: [html_quote_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_quote_element.h&lang=en#line-20) · [LMX adapter: document.lm2:33013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33013)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2e34944334faae38).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_u_list_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L35105)

  Get the compact Property

  **Call shape [`dom_html_u_list_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L35105):**

  ```lm2
  document\dom\libdom\dom_html_u_list_element_get_compact(input_ele input_compact)
  ```

  **C implementation:** [html_ulist_element.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_ulist_element.c&lang=en#line-92)

  Source: [html_ulist_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_ulist_element.c&lang=en#line-87) · [html_ulist_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_ulist_element.h&lang=en#line-17) · [LMX adapter: document.lm2:35097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35097)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5a21269799c0bc0f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_u_list_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L35117)

  **Call shape [`dom_html_u_list_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L35117):**

  ```lm2
  document\dom\libdom\dom_html_u_list_element_get_type(input_ele input_type)
  ```

  **Macro-generated implementation:** [html_ulist_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_ulist_element.c&lang=en#line-211) · [macro body: html_ulist_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_ulist_element.c&lang=en#line-174)

  Source: [html_ulist_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_ulist_element.h&lang=en#line-23) · [LMX adapter: document.lm2:35110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35110)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0b4dad24fbf5bdd1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_u_list_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L35080)

  Set the compact Property

  **Call shape [`dom_html_u_list_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L35080):**

  ```lm2
  document\dom\libdom\dom_html_u_list_element_set_compact(input_ele input_compact)
  ```

  **C implementation:** [html_ulist_element.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_ulist_element.c&lang=en#line-104)

  Source: [html_ulist_element.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_ulist_element.c&lang=en#line-99) · [html_ulist_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_ulist_element.h&lang=en#line-20) · [LMX adapter: document.lm2:35072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35072)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_421dbc6c33a34347).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_u_list_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L35092)

  **Call shape [`dom_html_u_list_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L35092):**

  ```lm2
  document\dom\libdom\dom_html_u_list_element_set_type(input_ele input_type)
  ```

  **Macro-generated implementation:** [html_ulist_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_ulist_element.c&lang=en#line-211) · [macro body: html_ulist_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_ulist_element.c&lang=en#line-191)

  Source: [html_ulist_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_ulist_element.h&lang=en#line-26) · [LMX adapter: document.lm2:35085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35085)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_99a536cc6e6a2cc9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\libdom_treewalk`](../../docs/core_catalog/bindings/document.lm2#L28216)

  Walk a DOM subtree.

  **Result:** false for early termination of walk, true otherwise.

  **Call shape [`libdom_treewalk`](../../docs/core_catalog/bindings/document.lm2#L28216):**

  ```lm2
  document\dom\libdom\libdom_treewalk(input_mask input_cb input_root input_pw)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  exported interface documented in include/dom/walk.h

  </details>

  **C implementation:** [walk.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Futils%2Fwalk.c&lang=en#line-50)

  Source: [walk.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Futils%2Fwalk.c&lang=en#line-49) · [walk.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fwalk.h&lang=en#line-50) · [LMX adapter: document.lm2:28203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28203)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8a40613bca4daeaf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

[All operator groups](../operators.en.md) · [DOM document trees](document-dom.en.md)
