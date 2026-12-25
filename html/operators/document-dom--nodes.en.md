# Nodes and elements

Nodes and elements — the LibDOM library.

[All operator groups](../operators.en.md) · [DOM document trees](document-dom.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document.dom`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LibDOM | [Help](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lm2) · [Example](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L26491) | Build and inspect DOM objects with reference-counted strings and nodes. |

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

- [`document.dom\dom_node_append_child`](../../docs/core_catalog/bindings/document.lm2#L35341)

  **Call shape [`dom_node_append_child`](../../docs/core_catalog/bindings/document.lm2#L35341):**

  ```lm2
  document.dom\libdom\dom_node_append_child(input_node input_new_child input_result)
  ```

  **Implementation in header:** [node.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-368) · [LMX adapter: document.lm2:35330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35330)

  Source: [node.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-368) · [LMX adapter: document.lm2:35330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35330) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:35330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35330)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_571e8ede95aa0197).

  <a id="reading-method-capi_571e8ede95aa0197"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_node_clone_node`](../../docs/core_catalog/bindings/document.lm2#L34985)

  **Call shape [`dom_node_clone_node`](../../docs/core_catalog/bindings/document.lm2#L34985):**

  ```lm2
  document.dom\libdom\dom_node_clone_node(input_node input_deep input_result)
  ```

  **Implementation in header:** [node.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-389) · [LMX adapter: document.lm2:34974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34974)

  Source: [node.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-389) · [LMX adapter: document.lm2:34974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34974) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:34974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34974)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b36efe0bf5e2dcb2).

  <a id="reading-method-capi_b36efe0bf5e2dcb2"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_node_get_attributes`](../../docs/core_catalog/bindings/document.lm2#L35288)

  **Call shape [`dom_node_get_attributes`](../../docs/core_catalog/bindings/document.lm2#L35288):**

  ```lm2
  document.dom\libdom\dom_node_get_attributes(input_node input_result)
  ```

  **Implementation in header:** [node.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-310) · [LMX adapter: document.lm2:35280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35280)

  Source: [node.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-310) · [LMX adapter: document.lm2:35280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35280) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:35280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35280)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1d040cdf9138fd55).

  <a id="reading-method-capi_1d040cdf9138fd55"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_node_get_base`](../../docs/core_catalog/bindings/document.lm2#L35218)

  **Call shape [`dom_node_get_base`](../../docs/core_catalog/bindings/document.lm2#L35218):**

  ```lm2
  document.dom\libdom\dom_node_get_base(input_node input_result)
  ```

  **Implementation in header:** [node.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-458) · [LMX adapter: document.lm2:35210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35210)

  Source: [node.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-458) · [LMX adapter: document.lm2:35210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35210) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:35210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35210)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_57e039b328d099c5).

  <a id="reading-method-capi_57e039b328d099c5"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_node_get_child_nodes`](../../docs/core_catalog/bindings/document.lm2#L35301)

  **Call shape [`dom_node_get_child_nodes`](../../docs/core_catalog/bindings/document.lm2#L35301):**

  ```lm2
  document.dom\libdom\dom_node_get_child_nodes(input_node input_result)
  ```

  **Implementation in header:** [node.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-260) · [LMX adapter: document.lm2:35293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35293)

  Source: [node.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-260) · [LMX adapter: document.lm2:35293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35293) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:35293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35293)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_080387c3722b13e5).

  <a id="reading-method-capi_080387c3722b13e5"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_node_get_feature`](../../docs/core_catalog/bindings/document.lm2#L35091)

  **Call shape [`dom_node_get_feature`](../../docs/core_catalog/bindings/document.lm2#L35091):**

  ```lm2
  document.dom\libdom\dom_node_get_feature(input_node input_feature input_version input_result)
  ```

  **Implementation in header:** [node.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-548) · [LMX adapter: document.lm2:35078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35078)

  Source: [node.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-548) · [LMX adapter: document.lm2:35078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35078) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_fa8f78be67036c4d).

  <a id="reading-method-capi_fa8f78be67036c4d"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_node_get_first_child`](../../docs/core_catalog/bindings/document.lm2#L35173)

  **Call shape [`dom_node_get_first_child`](../../docs/core_catalog/bindings/document.lm2#L35173):**

  ```lm2
  document.dom\libdom\dom_node_get_first_child(input_node input_result)
  ```

  **Implementation in header:** [node.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-269) · [LMX adapter: document.lm2:35164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35164)

  Source: [node.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-269) · [LMX adapter: document.lm2:35164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35164) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:35164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35164)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0cb5052cd6af8d82).

  <a id="reading-method-capi_0cb5052cd6af8d82"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_node_get_last_child`](../../docs/core_catalog/bindings/document.lm2#L35181)

  **Call shape [`dom_node_get_last_child`](../../docs/core_catalog/bindings/document.lm2#L35181):**

  ```lm2
  document.dom\libdom\dom_node_get_last_child(input_node input_result)
  ```

  **Implementation in header:** [node.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-279) · [LMX adapter: document.lm2:35164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35164)

  Source: [node.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-279) · [LMX adapter: document.lm2:35164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35164) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:35164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35164)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ab493a2295c1daad).

  <a id="reading-method-capi_ab493a2295c1daad"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_node_get_local_name`](../../docs/core_catalog/bindings/document.lm2#L35225)

  **Call shape [`dom_node_get_local_name`](../../docs/core_catalog/bindings/document.lm2#L35225):**

  ```lm2
  document.dom\libdom\dom_node_get_local_name(input_node input_result)
  ```

  **Implementation in header:** [node.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-441) · [LMX adapter: document.lm2:35210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35210)

  Source: [node.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-441) · [LMX adapter: document.lm2:35210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35210) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:35210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35210)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1b6d881c26fa5589).

  <a id="reading-method-capi_1b6d881c26fa5589"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_node_get_namespace`](../../docs/core_catalog/bindings/document.lm2#L35232)

  **Call shape [`dom_node_get_namespace`](../../docs/core_catalog/bindings/document.lm2#L35232):**

  ```lm2
  document.dom\libdom\dom_node_get_namespace(input_node input_result)
  ```

  **Implementation in header:** [node.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-417) · [LMX adapter: document.lm2:35210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35210)

  Source: [node.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-417) · [LMX adapter: document.lm2:35210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35210) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:35210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35210)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e71047728b35284c).

  <a id="reading-method-capi_e71047728b35284c"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_node_get_next_sibling`](../../docs/core_catalog/bindings/document.lm2#L35189)

  **Call shape [`dom_node_get_next_sibling`](../../docs/core_catalog/bindings/document.lm2#L35189):**

  ```lm2
  document.dom\libdom\dom_node_get_next_sibling(input_node input_result)
  ```

  **Implementation in header:** [node.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-300) · [LMX adapter: document.lm2:35164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35164)

  Source: [node.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-300) · [LMX adapter: document.lm2:35164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35164) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:35164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35164)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_093a9868c9a72bb2).

  <a id="reading-method-capi_093a9868c9a72bb2"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_node_get_node_name`](../../docs/core_catalog/bindings/document.lm2#L35240)

  All the rest are virtual

  **Call shape [`dom_node_get_node_name`](../../docs/core_catalog/bindings/document.lm2#L35240):**

  ```lm2
  document.dom\libdom\dom_node_get_node_name(input_node input_result)
  ```

  **Implementation in header:** [node.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-215) · [LMX adapter: document.lm2:35210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35210)

  Source: [node.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-213) · [LMX adapter: document.lm2:35210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35210) · [node.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-215) · [LMX adapter: document.lm2:35210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35210)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_210eafb45f91a1c5).

  <a id="reading-method-capi_210eafb45f91a1c5"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_node_get_node_type`](../../docs/core_catalog/bindings/document.lm2#L34998)

  **Call shape [`dom_node_get_node_type`](../../docs/core_catalog/bindings/document.lm2#L34998):**

  ```lm2
  document.dom\libdom\dom_node_get_node_type(input_node input_result)
  ```

  **Implementation in header:** [node.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-241) · [LMX adapter: document.lm2:34990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34990)

  Source: [node.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-241) · [LMX adapter: document.lm2:34990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34990) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:34990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34990)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_73715297532b9ccf).

  <a id="reading-method-capi_73715297532b9ccf"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_node_get_node_value`](../../docs/core_catalog/bindings/document.lm2#L35247)

  **Call shape [`dom_node_get_node_value`](../../docs/core_catalog/bindings/document.lm2#L35247):**

  ```lm2
  document.dom\libdom\dom_node_get_node_value(input_node input_result)
  ```

  **Implementation in header:** [node.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-223) · [LMX adapter: document.lm2:35210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35210)

  Source: [node.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-223) · [LMX adapter: document.lm2:35210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35210) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:35210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35210)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_fa3cabe12f7f5788).

  <a id="reading-method-capi_fa3cabe12f7f5788"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_node_get_parent_node`](../../docs/core_catalog/bindings/document.lm2#L35197)

  **Call shape [`dom_node_get_parent_node`](../../docs/core_catalog/bindings/document.lm2#L35197):**

  ```lm2
  document.dom\libdom\dom_node_get_parent_node(input_node input_result)
  ```

  **Implementation in header:** [node.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-250) · [LMX adapter: document.lm2:35164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35164)

  Source: [node.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-250) · [LMX adapter: document.lm2:35164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35164) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:35164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35164)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5a25f8615153a5fe).

  <a id="reading-method-capi_5a25f8615153a5fe"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_node_get_prefix`](../../docs/core_catalog/bindings/document.lm2#L35254)

  **Call shape [`dom_node_get_prefix`](../../docs/core_catalog/bindings/document.lm2#L35254):**

  ```lm2
  document.dom\libdom\dom_node_get_prefix(input_node input_result)
  ```

  **Implementation in header:** [node.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-425) · [LMX adapter: document.lm2:35210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35210)

  Source: [node.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-425) · [LMX adapter: document.lm2:35210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35210) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:35210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35210)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1ee5cc551640cbcc).

  <a id="reading-method-capi_1ee5cc551640cbcc"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_node_get_previous_sibling`](../../docs/core_catalog/bindings/document.lm2#L35205)

  **Call shape [`dom_node_get_previous_sibling`](../../docs/core_catalog/bindings/document.lm2#L35205):**

  ```lm2
  document.dom\libdom\dom_node_get_previous_sibling(input_node input_result)
  ```

  **Implementation in header:** [node.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-289) · [LMX adapter: document.lm2:35164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35164)

  Source: [node.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-289) · [LMX adapter: document.lm2:35164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35164) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:35164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35164)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f8d9980dde4276ee).

  <a id="reading-method-capi_f8d9980dde4276ee"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_node_get_text_content`](../../docs/core_catalog/bindings/document.lm2#L35261)

  **Call shape [`dom_node_get_text_content`](../../docs/core_catalog/bindings/document.lm2#L35261):**

  ```lm2
  document.dom\libdom\dom_node_get_text_content(input_node input_result)
  ```

  **Implementation in header:** [node.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-479) · [LMX adapter: document.lm2:35210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35210)

  Source: [node.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-479) · [LMX adapter: document.lm2:35210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35210) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:35210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35210)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b8c3e80beea1d95b).

  <a id="reading-method-capi_b8c3e80beea1d95b"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_node_get_user_data`](../../docs/core_catalog/bindings/document.lm2#L26673)

  **Call shape [`dom_node_get_user_data`](../../docs/core_catalog/bindings/document.lm2#L26673):**

  ```lm2
  document.dom\libdom\dom_node_get_user_data(input_node input_key input_result)
  ```

  **Implementation in header:** [node.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-570) · [LMX adapter: document.lm2:26662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26662)

  Source: [node.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-570) · [LMX adapter: document.lm2:26662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26662) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0693377e376b43fe).

  <a id="reading-method-capi_0693377e376b43fe"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_node_has_attributes`](../../docs/core_catalog/bindings/document.lm2#L35152)

  **Call shape [`dom_node_has_attributes`](../../docs/core_catalog/bindings/document.lm2#L35152):**

  ```lm2
  document.dom\libdom\dom_node_has_attributes(input_node input_result)
  ```

  **Implementation in header:** [node.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-449) · [LMX adapter: document.lm2:35144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35144)

  Source: [node.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-449) · [LMX adapter: document.lm2:35144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35144) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:35144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35144)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c606949e6cd29336).

  <a id="reading-method-capi_c606949e6cd29336"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_node_has_child_nodes`](../../docs/core_catalog/bindings/document.lm2#L35159)

  **Call shape [`dom_node_has_child_nodes`](../../docs/core_catalog/bindings/document.lm2#L35159):**

  ```lm2
  document.dom\libdom\dom_node_has_child_nodes(input_node input_result)
  ```

  **Implementation in header:** [node.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-380) · [LMX adapter: document.lm2:35144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35144)

  Source: [node.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-380) · [LMX adapter: document.lm2:35144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35144) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:35144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35144)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_08e217eec0ca2921).

  <a id="reading-method-capi_08e217eec0ca2921"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_node_insert_before`](../../docs/core_catalog/bindings/document.lm2#L35391)

  **Call shape [`dom_node_insert_before`](../../docs/core_catalog/bindings/document.lm2#L35391):**

  ```lm2
  document.dom\libdom\dom_node_insert_before(input_node input_new_child input_ref_child input_result)
  ```

  **Implementation in header:** [node.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-328) · [LMX adapter: document.lm2:35378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35378)

  Source: [node.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-328) · [LMX adapter: document.lm2:35378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35378) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:35378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35378)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_38b714e2c2f613c0).

  <a id="reading-method-capi_38b714e2c2f613c0"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_node_is_default_namespace`](../../docs/core_catalog/bindings/document.lm2#L35107)

  **Call shape [`dom_node_is_default_namespace`](../../docs/core_catalog/bindings/document.lm2#L35107):**

  ```lm2
  document.dom\libdom\dom_node_is_default_namespace(input_node input_namespace input_result)
  ```

  **Implementation in header:** [node.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-517) · [LMX adapter: document.lm2:35096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35096)

  Source: [node.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-517) · [LMX adapter: document.lm2:35096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35096) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6256046e78004e45).

  <a id="reading-method-capi_6256046e78004e45"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_node_is_equal`](../../docs/core_catalog/bindings/document.lm2#L35316)

  **Call shape [`dom_node_is_equal`](../../docs/core_catalog/bindings/document.lm2#L35316):**

  ```lm2
  document.dom\libdom\dom_node_is_equal(input_node input_other input_result)
  ```

  **Implementation in header:** [node.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-537) · [LMX adapter: document.lm2:35306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35306)

  Source: [node.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-537) · [LMX adapter: document.lm2:35306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35306) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:35306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35306)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9d2b6275dd0e2497).

  <a id="reading-method-capi_9d2b6275dd0e2497"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_node_is_same`](../../docs/core_catalog/bindings/document.lm2#L35325)

  **Call shape [`dom_node_is_same`](../../docs/core_catalog/bindings/document.lm2#L35325):**

  ```lm2
  document.dom\libdom\dom_node_is_same(input_node input_other input_result)
  ```

  **Implementation in header:** [node.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-497) · [LMX adapter: document.lm2:35306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35306)

  Source: [node.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-497) · [LMX adapter: document.lm2:35306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35306) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:35306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35306)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b39dfce6d99f001d).

  <a id="reading-method-capi_b39dfce6d99f001d"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_node_is_supported`](../../docs/core_catalog/bindings/document.lm2#L35073)

  **Call shape [`dom_node_is_supported`](../../docs/core_catalog/bindings/document.lm2#L35073):**

  ```lm2
  document.dom\libdom\dom_node_is_supported(input_node input_feature input_version input_result)
  ```

  **Implementation in header:** [node.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-406) · [LMX adapter: document.lm2:35060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35060)

  Source: [node.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-406) · [LMX adapter: document.lm2:35060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35060) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2c168c97ae03f719).

  <a id="reading-method-capi_2c168c97ae03f719"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_node_lookup_namespace`](../../docs/core_catalog/bindings/document.lm2#L35139)

  **Call shape [`dom_node_lookup_namespace`](../../docs/core_catalog/bindings/document.lm2#L35139):**

  ```lm2
  document.dom\libdom\dom_node_lookup_namespace(input_node input_prefix input_result)
  ```

  **Implementation in header:** [node.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-528) · [LMX adapter: document.lm2:35128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35128)

  Source: [node.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-528) · [LMX adapter: document.lm2:35128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35128) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:35128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35128)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a94184cedc083eb4).

  <a id="reading-method-capi_a94184cedc083eb4"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_node_lookup_prefix`](../../docs/core_catalog/bindings/document.lm2#L35124)

  **Call shape [`dom_node_lookup_prefix`](../../docs/core_catalog/bindings/document.lm2#L35124):**

  ```lm2
  document.dom\libdom\dom_node_lookup_prefix(input_node input_namespace input_result)
  ```

  **Implementation in header:** [node.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-508) · [LMX adapter: document.lm2:35112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35112)

  Source: [node.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-508) · [LMX adapter: document.lm2:35112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35112) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1b974f96c24c5b2f).

  <a id="reading-method-capi_1b974f96c24c5b2f"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_node_normalize`](../../docs/core_catalog/bindings/document.lm2#L36006)

  **Call shape [`dom_node_normalize`](../../docs/core_catalog/bindings/document.lm2#L36006):**

  ```lm2
  document.dom\libdom\dom_node_normalize(input_node)
  ```

  **Implementation in header:** [node.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-399) · [LMX adapter: document.lm2:36000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36000)

  Source: [node.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-399) · [LMX adapter: document.lm2:36000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36000) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:36000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36000)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2fbd6617412bfa2e).

  <a id="reading-method-capi_2fbd6617412bfa2e"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_node_ref`](../../docs/core_catalog/bindings/document.lm2#L35866)

  The ref/unref methods define

  **Call shape [`dom_node_ref`](../../docs/core_catalog/bindings/document.lm2#L35866):**

  ```lm2
  document.dom\libdom\dom_node_ref(input_node)
  ```

  **Implementation in header:** [node.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-178) · [LMX adapter: document.lm2:35859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35859)

  Source: [node.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-176) · [LMX adapter: document.lm2:35859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35859) · [node.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-178) · [LMX adapter: document.lm2:35859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35859)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_823b3836420dc3d7).

  <a id="reading-method-capi_823b3836420dc3d7"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_node_remove_child`](../../docs/core_catalog/bindings/document.lm2#L35356)

  **Call shape [`dom_node_remove_child`](../../docs/core_catalog/bindings/document.lm2#L35356):**

  ```lm2
  document.dom\libdom\dom_node_remove_child(input_node input_old_child input_result)
  ```

  **Implementation in header:** [node.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-356) · [LMX adapter: document.lm2:35345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35345)

  Source: [node.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-356) · [LMX adapter: document.lm2:35345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35345) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:35345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35345)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_19e327571e16c6d6).

  <a id="reading-method-capi_19e327571e16c6d6"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_node_replace_child`](../../docs/core_catalog/bindings/document.lm2#L35374)

  **Call shape [`dom_node_replace_child`](../../docs/core_catalog/bindings/document.lm2#L35374):**

  ```lm2
  document.dom\libdom\dom_node_replace_child(input_node input_new_child input_old_child input_result)
  ```

  **Implementation in header:** [node.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-342) · [LMX adapter: document.lm2:35361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35361)

  Source: [node.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-342) · [LMX adapter: document.lm2:35361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35361) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:35361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35361)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e02c5e957c94f6c1).

  <a id="reading-method-capi_e02c5e957c94f6c1"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_node_set_node_value`](../../docs/core_catalog/bindings/document.lm2#L35035)

  **Call shape [`dom_node_set_node_value`](../../docs/core_catalog/bindings/document.lm2#L35035):**

  ```lm2
  document.dom\libdom\dom_node_set_node_value(input_node input_value)
  ```

  **Implementation in header:** [node.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-232) · [LMX adapter: document.lm2:35027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35027)

  Source: [node.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-232) · [LMX adapter: document.lm2:35027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35027) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:35027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35027)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_88cb3652d4196b50).

  <a id="reading-method-capi_88cb3652d4196b50"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_node_set_prefix`](../../docs/core_catalog/bindings/document.lm2#L35023)

  **Call shape [`dom_node_set_prefix`](../../docs/core_catalog/bindings/document.lm2#L35023):**

  ```lm2
  document.dom\libdom\dom_node_set_prefix(input_node input_prefix)
  ```

  **Implementation in header:** [node.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-433) · [LMX adapter: document.lm2:35015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35015)

  Source: [node.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-433) · [LMX adapter: document.lm2:35015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35015) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:35015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35015)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_fdd8d890e9ca551b).

  <a id="reading-method-capi_fdd8d890e9ca551b"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_node_set_text_content`](../../docs/core_catalog/bindings/document.lm2#L35011)

  **Call shape [`dom_node_set_text_content`](../../docs/core_catalog/bindings/document.lm2#L35011):**

  ```lm2
  document.dom\libdom\dom_node_set_text_content(input_node input_content)
  ```

  **Implementation in header:** [node.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-488) · [LMX adapter: document.lm2:35003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35003)

  Source: [node.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-488) · [LMX adapter: document.lm2:35003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35003) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:35003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35003)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_55e6c234f11bfffb).

  <a id="reading-method-capi_55e6c234f11bfffb"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_node_set_user_data`](../../docs/core_catalog/bindings/document.lm2#L35055)

  **Call shape [`dom_node_set_user_data`](../../docs/core_catalog/bindings/document.lm2#L35055):**

  ```lm2
  document.dom\libdom\dom_node_set_user_data(input_node input_key input_data input_handler input_result)
  ```

  **Implementation in header:** [node.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-558) · [LMX adapter: document.lm2:35040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35040)

  Source: [node.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-558) · [LMX adapter: document.lm2:35040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35040) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_97fea49bd15a7131).

  <a id="reading-method-capi_97fea49bd15a7131"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_node_try_destroy`](../../docs/core_catalog/bindings/document.lm2#L35876)

  **Call shape [`dom_node_try_destroy`](../../docs/core_catalog/bindings/document.lm2#L35876):**

  ```lm2
  document.dom\libdom\dom_node_try_destroy(input_node)
  ```

  **Implementation in header:** [node.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-188) · [LMX adapter: document.lm2:35870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35870)

  Source: [node.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-188) · [LMX adapter: document.lm2:35870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35870) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:35870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35870)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ade14346b2c68f1a).

  <a id="reading-method-capi_ade14346b2c68f1a"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_node_unref`](../../docs/core_catalog/bindings/document.lm2#L35885)

  **Call shape [`dom_node_unref`](../../docs/core_catalog/bindings/document.lm2#L35885):**

  ```lm2
  document.dom\libdom\dom_node_unref(input_node)
  ```

  **Implementation in header:** [node.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-195) · [LMX adapter: document.lm2:35880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35880)

  Source: [node.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnode.h&lang=en#line-195) · [LMX adapter: document.lm2:35880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35880) · [node.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnode.h&lang=en#line-50) · [LMX adapter: document.lm2:35880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35880)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_38cef618b3afd847).

  <a id="reading-method-capi_38cef618b3afd847"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_nodelist_get_length`](../../docs/core_catalog/bindings/document.lm2#L35419)

  **Call shape [`dom_nodelist_get_length`](../../docs/core_catalog/bindings/document.lm2#L35419):**

  ```lm2
  document.dom\libdom\dom_nodelist_get_length(input_list input_length)
  ```

  <a id="worked-capi_b5511ea8dacd187f"></a>
  **LMX example · `dom_nodelist_get_length`**

  Call `dom_nodelist_get_length` once and compare the status with the one expected for this case.

  ```lm2
  observed :document.dom\libdom\dom_exception document.dom\libdom\dom_nodelist_get_length(list length)
  matched :int (observed = expectedStatus)
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [nodelist.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnodelist.c&lang=en#line-199)

  Source: [nodelist.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnodelist.h&lang=en#line-20) · [LMX adapter: document.lm2:35412](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35412)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b5511ea8dacd187f).

  <a id="reading-method-capi_b5511ea8dacd187f"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_nodelist_ref`](../../docs/core_catalog/bindings/document.lm2#L36015)

  **Call shape [`dom_nodelist_ref`](../../docs/core_catalog/bindings/document.lm2#L36015):**

  ```lm2
  document.dom\libdom\dom_nodelist_ref(input_list)
  ```

  **C implementation:** [nodelist.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnodelist.c&lang=en#line-138)

  Source: [nodelist.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnodelist.h&lang=en#line-17) · [LMX adapter: document.lm2:36011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36011)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4acd69265d3223a8).

  <a id="reading-method-capi_4acd69265d3223a8"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_nodelist_unref`](../../docs/core_catalog/bindings/document.lm2#L36020)

  **Call shape [`dom_nodelist_unref`](../../docs/core_catalog/bindings/document.lm2#L36020):**

  ```lm2
  document.dom\libdom\dom_nodelist_unref(input_list)
  ```

  **C implementation:** [nodelist.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnodelist.c&lang=en#line-152)

  Source: [nodelist.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnodelist.h&lang=en#line-18) · [LMX adapter: document.lm2:36011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36011)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_aa536c721f5306ff).

  <a id="reading-method-capi_aa536c721f5306ff"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

### Elements, attributes and namespaces

| Arguments | Meaning and use |
| --- | --- |
| `element`, `attr` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `result`, `name`, `namespace`, `localname`, `value`, `qname` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `name`, `map`, `length`, `classes`, `n_classes` | A collection, item index/name and length-result storage. Classes with n_classes is an array of the element’s class names. |

- [`document.dom\dom_attr_get_owner_element`](../../docs/core_catalog/bindings/document.lm2#L33838)

  **Call shape [`dom_attr_get_owner_element`](../../docs/core_catalog/bindings/document.lm2#L33838):**

  ```lm2
  document.dom\libdom\dom_attr_get_owner_element(input_attr input_result)
  ```

  **Implementation in header:** [attr.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=en#line-86) · [LMX adapter: document.lm2:33829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33829)

  Source: [attr.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fattr.h&lang=en#line-86) · [LMX adapter: document.lm2:33829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33829) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=en#line-27) · [LMX adapter: document.lm2:33829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33829)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0c3e374991e68880).

  <a id="reading-method-capi_0c3e374991e68880"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_element_get_attribute`](../../docs/core_catalog/bindings/document.lm2#L34633)

  **Call shape [`dom_element_get_attribute`](../../docs/core_catalog/bindings/document.lm2#L34633):**

  ```lm2
  document.dom\libdom\dom_element_get_attribute(input_element input_name input_value)
  ```

  **Implementation in header:** [element.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-110) · [LMX adapter: document.lm2:34622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34622)

  Source: [element.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-110) · [LMX adapter: document.lm2:34622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34622) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=en#line-27) · [LMX adapter: document.lm2:34622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34622)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_63b27f49a256f409).

  <a id="reading-method-capi_63b27f49a256f409"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_element_get_attribute_node`](../../docs/core_catalog/bindings/document.lm2#L34648)

  **Call shape [`dom_element_get_attribute_node`](../../docs/core_catalog/bindings/document.lm2#L34648):**

  ```lm2
  document.dom\libdom\dom_element_get_attribute_node(input_element input_name input_result)
  ```

  **Implementation in header:** [element.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-139) · [LMX adapter: document.lm2:34638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34638)

  Source: [element.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-139) · [LMX adapter: document.lm2:34638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34638) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=en#line-27) · [LMX adapter: document.lm2:34638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34638)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_506af204a507df65).

  <a id="reading-method-capi_506af204a507df65"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_element_get_attribute_node_ns`](../../docs/core_catalog/bindings/document.lm2#L34584)

  **Call shape [`dom_element_get_attribute_node_ns`](../../docs/core_catalog/bindings/document.lm2#L34584):**

  ```lm2
  document.dom\libdom\dom_element_get_attribute_node_ns(input_element input_namespace input_localname input_result)
  ```

  **Implementation in header:** [element.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-224) · [LMX adapter: document.lm2:34571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34571)

  Source: [element.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-224) · [LMX adapter: document.lm2:34571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34571) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=en#line-27) · [LMX adapter: document.lm2:34571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34571)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a779cd9203e83f6d).

  <a id="reading-method-capi_a779cd9203e83f6d"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_element_get_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L34566)

  **Call shape [`dom_element_get_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L34566):**

  ```lm2
  document.dom\libdom\dom_element_get_attribute_ns(input_element input_namespace input_localname input_value)
  ```

  **Implementation in header:** [element.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-186) · [LMX adapter: document.lm2:34552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34552)

  Source: [element.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-186) · [LMX adapter: document.lm2:34552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34552) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=en#line-27) · [LMX adapter: document.lm2:34552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34552)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_bb9371a2e72ae775).

  <a id="reading-method-capi_bb9371a2e72ae775"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_element_get_classes`](../../docs/core_catalog/bindings/document.lm2#L34706)

  **Call shape [`dom_element_get_classes`](../../docs/core_catalog/bindings/document.lm2#L34706):**

  ```lm2
  document.dom\libdom\dom_element_get_classes(input_element input_classes input_n_classes)
  ```

  **Implementation in header:** [element.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-327) · [LMX adapter: document.lm2:34696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34696)

  Source: [element.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-327) · [LMX adapter: document.lm2:34696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34696) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=en#line-27) · [LMX adapter: document.lm2:34696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34696)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_97674c07cd1f7721).

  <a id="reading-method-capi_97674c07cd1f7721"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_element_get_elements_by_tag_name`](../../docs/core_catalog/bindings/document.lm2#L34663)

  **Call shape [`dom_element_get_elements_by_tag_name`](../../docs/core_catalog/bindings/document.lm2#L34663):**

  ```lm2
  document.dom\libdom\dom_element_get_elements_by_tag_name(input_element input_name input_result)
  ```

  **Implementation in header:** [element.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-174) · [LMX adapter: document.lm2:34653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34653)

  Source: [element.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-174) · [LMX adapter: document.lm2:34653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34653) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=en#line-27) · [LMX adapter: document.lm2:34653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34653)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e7d4e7f1bedd051d).

  <a id="reading-method-capi_e7d4e7f1bedd051d"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_element_get_elements_by_tag_name_ns`](../../docs/core_catalog/bindings/document.lm2#L34602)

  **Call shape [`dom_element_get_elements_by_tag_name_ns`](../../docs/core_catalog/bindings/document.lm2#L34602):**

  ```lm2
  document.dom\libdom\dom_element_get_elements_by_tag_name_ns(input_element input_namespace input_localname input_result)
  ```

  **Implementation in header:** [element.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-249) · [LMX adapter: document.lm2:34589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34589)

  Source: [element.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-249) · [LMX adapter: document.lm2:34589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34589) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=en#line-27) · [LMX adapter: document.lm2:34589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34589)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_178471c2c100863d).

  <a id="reading-method-capi_178471c2c100863d"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_element_get_schema_type_info`](../../docs/core_catalog/bindings/document.lm2#L34719)

  **Call shape [`dom_element_get_schema_type_info`](../../docs/core_catalog/bindings/document.lm2#L34719):**

  ```lm2
  document.dom\libdom\dom_element_get_schema_type_info(input_element input_result)
  ```

  **Implementation in header:** [element.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-282) · [LMX adapter: document.lm2:34711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34711)

  Source: [element.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-282) · [LMX adapter: document.lm2:34711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34711) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=en#line-27) · [LMX adapter: document.lm2:34711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34711)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_55fff20364cef41d).

  <a id="reading-method-capi_55fff20364cef41d"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_element_get_tag_name`](../../docs/core_catalog/bindings/document.lm2#L34691)

  **Call shape [`dom_element_get_tag_name`](../../docs/core_catalog/bindings/document.lm2#L34691):**

  ```lm2
  document.dom\libdom\dom_element_get_tag_name(input_element input_name)
  ```

  **Implementation in header:** [element.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-101) · [LMX adapter: document.lm2:34683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34683)

  Source: [element.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-101) · [LMX adapter: document.lm2:34683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34683) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=en#line-27) · [LMX adapter: document.lm2:34683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34683)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f891be09c8fdb3a9).

  <a id="reading-method-capi_f891be09c8fdb3a9"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_element_has_attribute`](../../docs/core_catalog/bindings/document.lm2#L34617)

  **Call shape [`dom_element_has_attribute`](../../docs/core_catalog/bindings/document.lm2#L34617):**

  ```lm2
  document.dom\libdom\dom_element_has_attribute(input_element input_name input_result)
  ```

  **Implementation in header:** [element.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-261) · [LMX adapter: document.lm2:34607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34607)

  Source: [element.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-261) · [LMX adapter: document.lm2:34607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34607) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=en#line-27) · [LMX adapter: document.lm2:34607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34607)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1e133bc47d52fd59).

  <a id="reading-method-capi_1e133bc47d52fd59"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_element_has_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L34547)

  **Call shape [`dom_element_has_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L34547):**

  ```lm2
  document.dom\libdom\dom_element_has_attribute_ns(input_element input_namespace input_localname input_result)
  ```

  **Implementation in header:** [element.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-271) · [LMX adapter: document.lm2:34534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34534)

  Source: [element.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-271) · [LMX adapter: document.lm2:34534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34534) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=en#line-27) · [LMX adapter: document.lm2:34534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34534)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2a1592bf093689cb).

  <a id="reading-method-capi_2a1592bf093689cb"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_element_has_class`](../../docs/core_catalog/bindings/document.lm2#L34678)

  **Call shape [`dom_element_has_class`](../../docs/core_catalog/bindings/document.lm2#L34678):**

  ```lm2
  document.dom\libdom\dom_element_has_class(input_element input_name input_match)
  ```

  **Implementation in header:** [element.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-338) · [LMX adapter: document.lm2:34668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34668)

  Source: [element.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-338) · [LMX adapter: document.lm2:34668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34668) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=en#line-27) · [LMX adapter: document.lm2:34668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34668)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d6bc549fae862c4b).

  <a id="reading-method-capi_d6bc549fae862c4b"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_element_named_ancestor_node`](../../docs/core_catalog/bindings/document.lm2#L26804)

  Functions for implementing some libcss selection callbacks. Note that they don't take a reference to the returned element, as such they are UNSAFE if you require the returned element to live beyond the next time the DOM gets a chance to change.

  **Result:** DOM_NO_ERR.

  **Call shape [`dom_element_named_ancestor_node`](../../docs/core_catalog/bindings/document.lm2#L26804):**

  ```lm2
  document.dom\libdom\dom_element_named_ancestor_node(input_element input_name input_ancestor)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Get a named ancestor node

  The caller is responsible for unreffing the returned node.

  </details>

  **C implementation:** [element.c:1242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.c&lang=en#line-1242)

  Source: [element.c:1232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.c&lang=en#line-1232) · [element.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-349) · [LMX adapter: document.lm2:26791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26791)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_fab0ecfb28b3dca3).

  <a id="reading-method-capi_fab0ecfb28b3dca3"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_element_named_parent_node`](../../docs/core_catalog/bindings/document.lm2#L26819)

  Get a named parent node

  **Result:** DOM_NO_ERR.

  **Call shape [`dom_element_named_parent_node`](../../docs/core_catalog/bindings/document.lm2#L26819):**

  ```lm2
  document.dom\libdom\dom_element_named_parent_node(input_element input_name input_parent)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The caller is responsible for unreffing the returned node.

  </details>

  **C implementation:** [element.c:1274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.c&lang=en#line-1274)

  Source: [element.c:1264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.c&lang=en#line-1264) · [element.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-355) · [LMX adapter: document.lm2:26808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26808)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_777111b93bb54270).

  <a id="reading-method-capi_777111b93bb54270"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_element_parent_node`](../../docs/core_catalog/bindings/document.lm2#L26833)

  Get a named parent node

  **Result:** DOM_NO_ERR.

  **Call shape [`dom_element_parent_node`](../../docs/core_catalog/bindings/document.lm2#L26833):**

  ```lm2
  document.dom\libdom\dom_element_parent_node(input_element input_parent)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The caller is responsible for unreffing the returned node.

  </details>

  **C implementation:** [element.c:1306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.c&lang=en#line-1306)

  Source: [element.c:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.c&lang=en#line-1296) · [element.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-357) · [LMX adapter: document.lm2:26824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26824)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_33c5b23bb0129325).

  <a id="reading-method-capi_33c5b23bb0129325"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_element_remove_attribute`](../../docs/core_catalog/bindings/document.lm2#L34451)

  **Call shape [`dom_element_remove_attribute`](../../docs/core_catalog/bindings/document.lm2#L34451):**

  ```lm2
  document.dom\libdom\dom_element_remove_attribute(input_element input_name)
  ```

  **Implementation in header:** [element.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-130) · [LMX adapter: document.lm2:34443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34443)

  Source: [element.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-130) · [LMX adapter: document.lm2:34443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34443) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=en#line-27) · [LMX adapter: document.lm2:34443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34443)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7ad16409dcfd34ee).

  <a id="reading-method-capi_7ad16409dcfd34ee"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_element_remove_attribute_node`](../../docs/core_catalog/bindings/document.lm2#L34751)

  **Call shape [`dom_element_remove_attribute_node`](../../docs/core_catalog/bindings/document.lm2#L34751):**

  ```lm2
  document.dom\libdom\dom_element_remove_attribute_node(input_element input_attr input_result)
  ```

  **Implementation in header:** [element.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-161) · [LMX adapter: document.lm2:34740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34740)

  Source: [element.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-161) · [LMX adapter: document.lm2:34740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34740) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=en#line-27) · [LMX adapter: document.lm2:34740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34740)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_77a855e42aa6513a).

  <a id="reading-method-capi_77a855e42aa6513a"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_element_remove_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L34495)

  **Call shape [`dom_element_remove_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L34495):**

  ```lm2
  document.dom\libdom\dom_element_remove_attribute_ns(input_element input_namespace input_localname)
  ```

  **Implementation in header:** [element.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-211) · [LMX adapter: document.lm2:34484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34484)

  Source: [element.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-211) · [LMX adapter: document.lm2:34484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34484) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=en#line-27) · [LMX adapter: document.lm2:34484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34484)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4610e6cd31d21006).

  <a id="reading-method-capi_4610e6cd31d21006"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_element_set_attribute`](../../docs/core_catalog/bindings/document.lm2#L34480)

  **Call shape [`dom_element_set_attribute`](../../docs/core_catalog/bindings/document.lm2#L34480):**

  ```lm2
  document.dom\libdom\dom_element_set_attribute(input_element input_name input_value)
  ```

  **Implementation in header:** [element.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-120) · [LMX adapter: document.lm2:34471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34471)

  Source: [element.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-120) · [LMX adapter: document.lm2:34471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34471) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=en#line-27) · [LMX adapter: document.lm2:34471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34471)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0d065530cba1f768).

  <a id="reading-method-capi_0d065530cba1f768"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_element_set_attribute_node`](../../docs/core_catalog/bindings/document.lm2#L34761)

  **Call shape [`dom_element_set_attribute_node`](../../docs/core_catalog/bindings/document.lm2#L34761):**

  ```lm2
  document.dom\libdom\dom_element_set_attribute_node(input_element input_attr input_result)
  ```

  **Implementation in header:** [element.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-150) · [LMX adapter: document.lm2:34740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34740)

  Source: [element.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-150) · [LMX adapter: document.lm2:34740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34740) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=en#line-27) · [LMX adapter: document.lm2:34740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34740)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b4802ee0d0c1a0a1).

  <a id="reading-method-capi_b4802ee0d0c1a0a1"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_element_set_attribute_node_ns`](../../docs/core_catalog/bindings/document.lm2#L34771)

  **Call shape [`dom_element_set_attribute_node_ns`](../../docs/core_catalog/bindings/document.lm2#L34771):**

  ```lm2
  document.dom\libdom\dom_element_set_attribute_node_ns(input_element input_attr input_result)
  ```

  **Implementation in header:** [element.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-237) · [LMX adapter: document.lm2:34740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34740)

  Source: [element.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-237) · [LMX adapter: document.lm2:34740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34740) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=en#line-27) · [LMX adapter: document.lm2:34740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34740)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d754cc492c3e88c7).

  <a id="reading-method-capi_d754cc492c3e88c7"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_element_set_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L34529)

  **Call shape [`dom_element_set_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L34529):**

  ```lm2
  document.dom\libdom\dom_element_set_attribute_ns(input_element input_namespace input_qname input_value)
  ```

  **Implementation in header:** [element.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-198) · [LMX adapter: document.lm2:34518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34518)

  Source: [element.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-198) · [LMX adapter: document.lm2:34518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34518) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=en#line-27) · [LMX adapter: document.lm2:34518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34518)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d1b23f59e8844280).

  <a id="reading-method-capi_d1b23f59e8844280"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_element_set_id_attribute`](../../docs/core_catalog/bindings/document.lm2#L34466)

  **Call shape [`dom_element_set_id_attribute`](../../docs/core_catalog/bindings/document.lm2#L34466):**

  ```lm2
  document.dom\libdom\dom_element_set_id_attribute(input_element input_name input_is_id)
  ```

  **Implementation in header:** [element.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-292) · [LMX adapter: document.lm2:34456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34456)

  Source: [element.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-292) · [LMX adapter: document.lm2:34456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34456) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=en#line-27) · [LMX adapter: document.lm2:34456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34456)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_85765c2336835ef0).

  <a id="reading-method-capi_85765c2336835ef0"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_element_set_id_attribute_node`](../../docs/core_catalog/bindings/document.lm2#L34735)

  **Call shape [`dom_element_set_id_attribute_node`](../../docs/core_catalog/bindings/document.lm2#L34735):**

  ```lm2
  document.dom\libdom\dom_element_set_id_attribute_node(input_element input_id_attr input_is_id)
  ```

  **Implementation in header:** [element.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-315) · [LMX adapter: document.lm2:34724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34724)

  Source: [element.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-315) · [LMX adapter: document.lm2:34724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34724) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=en#line-27) · [LMX adapter: document.lm2:34724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34724)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_be09fde8d9fc661d).

  <a id="reading-method-capi_be09fde8d9fc661d"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_element_set_id_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L34513)

  **Call shape [`dom_element_set_id_attribute_ns`](../../docs/core_catalog/bindings/document.lm2#L34513):**

  ```lm2
  document.dom\libdom\dom_element_set_id_attribute_ns(input_element input_namespace input_localname input_is_id)
  ```

  **Implementation in header:** [element.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-303) · [LMX adapter: document.lm2:34500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34500)

  Source: [element.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Felement.h&lang=en#line-303) · [LMX adapter: document.lm2:34500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34500) · [element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Felement.h&lang=en#line-27) · [LMX adapter: document.lm2:34500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34500)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_31ec81eed244b2f3).

  <a id="reading-method-capi_31ec81eed244b2f3"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_namednodemap_get_length`](../../docs/core_catalog/bindings/document.lm2#L34969)

  **Call shape [`dom_namednodemap_get_length`](../../docs/core_catalog/bindings/document.lm2#L34969):**

  ```lm2
  document.dom\libdom\dom_namednodemap_get_length(input_map input_length)
  ```

  <a id="worked-capi_a47c62e8957481e9"></a>
  **LMX example · `dom_namednodemap_get_length`**

  Call `dom_namednodemap_get_length` once and compare the status with the one expected for this case.

  ```lm2
  observed :document.dom\libdom\dom_exception document.dom\libdom\dom_namednodemap_get_length(map length)
  matched :int (observed = expectedStatus)
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [namednodemap.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnamednodemap.c&lang=en#line-119)

  Source: [namednodemap.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnamednodemap.h&lang=en#line-22) · [LMX adapter: document.lm2:34962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34962)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a47c62e8957481e9).

  <a id="reading-method-capi_a47c62e8957481e9"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_namednodemap_ref`](../../docs/core_catalog/bindings/document.lm2#L35990)

  **Call shape [`dom_namednodemap_ref`](../../docs/core_catalog/bindings/document.lm2#L35990):**

  ```lm2
  document.dom\libdom\dom_namednodemap_ref(input_map)
  ```

  **C implementation:** [namednodemap.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnamednodemap.c&lang=en#line-84)

  Source: [namednodemap.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnamednodemap.h&lang=en#line-19) · [LMX adapter: document.lm2:35986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35986)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_67b8bb3e99d85297).

  <a id="reading-method-capi_67b8bb3e99d85297"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_namednodemap_unref`](../../docs/core_catalog/bindings/document.lm2#L35995)

  **Call shape [`dom_namednodemap_unref`](../../docs/core_catalog/bindings/document.lm2#L35995):**

  ```lm2
  document.dom\libdom\dom_namednodemap_unref(input_map)
  ```

  **C implementation:** [namednodemap.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fnamednodemap.c&lang=en#line-98)

  Source: [namednodemap.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fnamednodemap.h&lang=en#line-20) · [LMX adapter: document.lm2:35986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35986)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f7ff4f9866357609).

  <a id="reading-method-capi_f7ff4f9866357609"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

### Text, comments and character data

| Arguments | Meaning and use |
| --- | --- |
| `cdata` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `data`, `result`, `text`, `content` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `offset`, `count`, `length` | A position and character count in character data. Insert/delete/replace selects a text range; length receives the current length. |

- [`document.dom\dom_characterdata_append_data`](../../docs/core_catalog/bindings/document.lm2#L33864)

  **Call shape [`dom_characterdata_append_data`](../../docs/core_catalog/bindings/document.lm2#L33864):**

  ```lm2
  document.dom\libdom\dom_characterdata_append_data(input_cdata input_data)
  ```

  **Implementation in header:** [characterdata.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=en#line-88) · [LMX adapter: document.lm2:33856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33856)

  Source: [characterdata.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=en#line-88) · [LMX adapter: document.lm2:33856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33856) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1d6d073720039507).

  <a id="reading-method-capi_1d6d073720039507"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_characterdata_delete_data`](../../docs/core_catalog/bindings/document.lm2#L33927)

  **Call shape [`dom_characterdata_delete_data`](../../docs/core_catalog/bindings/document.lm2#L33927):**

  ```lm2
  document.dom\libdom\dom_characterdata_delete_data(input_cdata input_offset input_count)
  ```

  **Implementation in header:** [characterdata.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=en#line-107) · [LMX adapter: document.lm2:33917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33917)

  Source: [characterdata.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=en#line-107) · [LMX adapter: document.lm2:33917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33917)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_94f5e5c5ccb9a247).

  <a id="reading-method-capi_94f5e5c5ccb9a247"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_characterdata_get_data`](../../docs/core_catalog/bindings/document.lm2#L33897)

  **Call shape [`dom_characterdata_get_data`](../../docs/core_catalog/bindings/document.lm2#L33897):**

  ```lm2
  document.dom\libdom\dom_characterdata_get_data(input_cdata input_data)
  ```

  **Implementation in header:** [characterdata.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=en#line-48) · [LMX adapter: document.lm2:33889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33889)

  Source: [characterdata.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=en#line-48) · [LMX adapter: document.lm2:33889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33889)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0af4432eb7753e86).

  <a id="reading-method-capi_0af4432eb7753e86"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_characterdata_get_length`](../../docs/core_catalog/bindings/document.lm2#L33884)

  **Call shape [`dom_characterdata_get_length`](../../docs/core_catalog/bindings/document.lm2#L33884):**

  ```lm2
  document.dom\libdom\dom_characterdata_get_length(input_cdata input_length)
  ```

  <a id="worked-capi_1194f2b573e84593"></a>
  **LMX example · `dom_characterdata_get_length`**

  Call `dom_characterdata_get_length` once and compare the status with the one expected for this case.

  ```lm2
  observed :document.dom\libdom\dom_exception document.dom\libdom\dom_characterdata_get_length(cdata length)
  matched :int (observed = expectedStatus)
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **Implementation in header:** [characterdata.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=en#line-66) · [LMX adapter: document.lm2:33876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33876)

  Source: [characterdata.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=en#line-66) · [LMX adapter: document.lm2:33876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33876)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1194f2b573e84593).

  <a id="reading-method-capi_1194f2b573e84593"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_characterdata_insert_data`](../../docs/core_catalog/bindings/document.lm2#L33912)

  **Call shape [`dom_characterdata_insert_data`](../../docs/core_catalog/bindings/document.lm2#L33912):**

  ```lm2
  document.dom\libdom\dom_characterdata_insert_data(input_cdata input_offset input_data)
  ```

  **Implementation in header:** [characterdata.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=en#line-97) · [LMX adapter: document.lm2:33902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33902)

  Source: [characterdata.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=en#line-97) · [LMX adapter: document.lm2:33902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33902) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d64ac7982c61ce89).

  <a id="reading-method-capi_d64ac7982c61ce89"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_characterdata_replace_data`](../../docs/core_catalog/bindings/document.lm2#L33944)

  **Call shape [`dom_characterdata_replace_data`](../../docs/core_catalog/bindings/document.lm2#L33944):**

  ```lm2
  document.dom\libdom\dom_characterdata_replace_data(input_cdata input_offset input_count input_data)
  ```

  **Implementation in header:** [characterdata.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=en#line-118) · [LMX adapter: document.lm2:33932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33932)

  Source: [characterdata.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=en#line-118) · [LMX adapter: document.lm2:33932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33932) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4f46d35ec78ba941).

  <a id="reading-method-capi_4f46d35ec78ba941"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_characterdata_set_data`](../../docs/core_catalog/bindings/document.lm2#L33871)

  **Call shape [`dom_characterdata_set_data`](../../docs/core_catalog/bindings/document.lm2#L33871):**

  ```lm2
  document.dom\libdom\dom_characterdata_set_data(input_cdata input_data)
  ```

  **Implementation in header:** [characterdata.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=en#line-57) · [LMX adapter: document.lm2:33856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33856)

  Source: [characterdata.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=en#line-57) · [LMX adapter: document.lm2:33856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33856)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2e0c709e54be2d98).

  <a id="reading-method-capi_2e0c709e54be2d98"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_characterdata_substring_data`](../../docs/core_catalog/bindings/document.lm2#L33961)

  **Call shape [`dom_characterdata_substring_data`](../../docs/core_catalog/bindings/document.lm2#L33961):**

  ```lm2
  document.dom\libdom\dom_characterdata_substring_data(input_cdata input_offset input_count input_data)
  ```

  **Implementation in header:** [characterdata.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=en#line-75) · [LMX adapter: document.lm2:33949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33949)

  Source: [characterdata.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Fcharacterdata.h&lang=en#line-75) · [LMX adapter: document.lm2:33949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33949) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5678a36a5da6eeb7).

  <a id="reading-method-capi_5678a36a5da6eeb7"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_text_get_is_element_content_whitespace`](../../docs/core_catalog/bindings/document.lm2#L35448)

  **Call shape [`dom_text_get_is_element_content_whitespace`](../../docs/core_catalog/bindings/document.lm2#L35448):**

  ```lm2
  document.dom\libdom\dom_text_get_is_element_content_whitespace(input_text input_result)
  ```

  **Implementation in header:** [text.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftext.h&lang=en#line-42) · [LMX adapter: document.lm2:35440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35440)

  Source: [text.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftext.h&lang=en#line-42) · [LMX adapter: document.lm2:35440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35440)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3f378121215aeb05).

  <a id="reading-method-capi_3f378121215aeb05"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_text_get_whole_text`](../../docs/core_catalog/bindings/document.lm2#L35461)

  **Call shape [`dom_text_get_whole_text`](../../docs/core_catalog/bindings/document.lm2#L35461):**

  ```lm2
  document.dom\libdom\dom_text_get_whole_text(input_text input_result)
  ```

  **Implementation in header:** [text.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftext.h&lang=en#line-53) · [LMX adapter: document.lm2:35453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35453)

  Source: [text.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftext.h&lang=en#line-53) · [LMX adapter: document.lm2:35453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35453)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7c86af1b45672283).

  <a id="reading-method-capi_7c86af1b45672283"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_text_replace_whole_text`](../../docs/core_catalog/bindings/document.lm2#L35435)

  **Call shape [`dom_text_replace_whole_text`](../../docs/core_catalog/bindings/document.lm2#L35435):**

  ```lm2
  document.dom\libdom\dom_text_replace_whole_text(input_text input_content input_result)
  ```

  **Implementation in header:** [text.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftext.h&lang=en#line-61) · [LMX adapter: document.lm2:35424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35424)

  Source: [text.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftext.h&lang=en#line-61) · [LMX adapter: document.lm2:35424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35424) · [string.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fcore%2Fstring.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a8d42cd875f5abd9).

  <a id="reading-method-capi_a8d42cd875f5abd9"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_text_split_text`](../../docs/core_catalog/bindings/document.lm2#L35476)

  **Call shape [`dom_text_split_text`](../../docs/core_catalog/bindings/document.lm2#L35476):**

  ```lm2
  document.dom\libdom\dom_text_split_text(input_text input_offset input_result)
  ```

  **Implementation in header:** [text.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftext.h&lang=en#line-33) · [LMX adapter: document.lm2:35466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35466)

  Source: [text.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fcore%2Ftext.h&lang=en#line-33) · [LMX adapter: document.lm2:35466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35466)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d04e245d860c7aed).

  <a id="reading-method-capi_d04e245d860c7aed"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

### Specialized HTML elements

| Arguments | Meaning and use |
| --- | --- |
| `ele`, `element`, `object` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `value` | A name, namespace, text or property value. Get methods write the retrieved property through a result parameter; set methods receive its new value. |
| `align`, `compact`, `size`, `width`, `type`, `color`, `face`, `height` | Properties of the specific HTML element; get reads and set changes them. During traversal, root/mask selects the root and node set, and cb/pw supplies a handler and state. |

- [`document.dom\dom_html_base_font_element_get_color`](../../docs/core_catalog/bindings/document.lm2#L27704)

  **Call shape [`dom_html_base_font_element_get_color`](../../docs/core_catalog/bindings/document.lm2#L27704):**

  ```lm2
  document.dom\libdom\dom_html_base_font_element_get_color(input_element input_color)
  ```

  **Macro-generated implementation:** [html_basefont_element.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_basefont_element.c&lang=en#line-210) · [macro body: html_basefont_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_basefont_element.c&lang=en#line-174)

  Source: [html_basefont_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_basefont_element.h&lang=en#line-23) · [LMX adapter: document.lm2:27696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27696)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0edc7dc2d3bcf1a1).

  <a id="reading-method-capi_0edc7dc2d3bcf1a1"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_base_font_element_get_face`](../../docs/core_catalog/bindings/document.lm2#L27716)

  **Call shape [`dom_html_base_font_element_get_face`](../../docs/core_catalog/bindings/document.lm2#L27716):**

  ```lm2
  document.dom\libdom\dom_html_base_font_element_get_face(input_element input_face)
  ```

  **Macro-generated implementation:** [html_basefont_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_basefont_element.c&lang=en#line-211) · [macro body: html_basefont_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_basefont_element.c&lang=en#line-174)

  Source: [html_basefont_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_basefont_element.h&lang=en#line-29) · [LMX adapter: document.lm2:27708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27708)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_07d69b9359414724).

  <a id="reading-method-capi_07d69b9359414724"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_base_font_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L27691)

  Get the width Property

  **Call shape [`dom_html_base_font_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L27691):**

  ```lm2
  document.dom\libdom\dom_html_base_font_element_get_size(input_element input_size)
  ```

  **C implementation:** [html_basefont_element.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_basefont_element.c&lang=en#line-92)

  Source: [html_basefont_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_basefont_element.c&lang=en#line-87) · [html_basefont_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_basefont_element.h&lang=en#line-17) · [LMX adapter: document.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27683)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4bb710229128f42f).

  <a id="reading-method-capi_4bb710229128f42f"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_base_font_element_set_color`](../../docs/core_catalog/bindings/document.lm2#L27666)

  **Call shape [`dom_html_base_font_element_set_color`](../../docs/core_catalog/bindings/document.lm2#L27666):**

  ```lm2
  document.dom\libdom\dom_html_base_font_element_set_color(input_element input_color)
  ```

  **Macro-generated implementation:** [html_basefont_element.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_basefont_element.c&lang=en#line-210) · [macro body: html_basefont_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_basefont_element.c&lang=en#line-191)

  Source: [html_basefont_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_basefont_element.h&lang=en#line-26) · [LMX adapter: document.lm2:27658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27658)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0a9aa90cf2bd5587).

  <a id="reading-method-capi_0a9aa90cf2bd5587"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_base_font_element_set_face`](../../docs/core_catalog/bindings/document.lm2#L27678)

  **Call shape [`dom_html_base_font_element_set_face`](../../docs/core_catalog/bindings/document.lm2#L27678):**

  ```lm2
  document.dom\libdom\dom_html_base_font_element_set_face(input_element input_face)
  ```

  **Macro-generated implementation:** [html_basefont_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_basefont_element.c&lang=en#line-211) · [macro body: html_basefont_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_basefont_element.c&lang=en#line-191)

  Source: [html_basefont_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_basefont_element.h&lang=en#line-32) · [LMX adapter: document.lm2:27670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27670)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_74f486afd300f24d).

  <a id="reading-method-capi_74f486afd300f24d"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_base_font_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L27729)

  Set the width Property

  **Call shape [`dom_html_base_font_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L27729):**

  ```lm2
  document.dom\libdom\dom_html_base_font_element_set_size(input_element input_size)
  ```

  <a id="worked-capi_4f78f3014bcacf6b"></a>
  **LMX example · `dom_html_base_font_element_set_size`**

  Call `dom_html_base_font_element_set_size` once and compare the status with the one expected for this case.

  ```lm2
  observed :document.dom\libdom\dom_exception document.dom\libdom\dom_html_base_font_element_set_size(element size)
  matched :int (observed = expectedStatus)
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [html_basefont_element.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_basefont_element.c&lang=en#line-104)

  Source: [html_basefont_element.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_basefont_element.c&lang=en#line-99) · [html_basefont_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_basefont_element.h&lang=en#line-20) · [LMX adapter: document.lm2:27721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27721)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4f78f3014bcacf6b).

  <a id="reading-method-capi_4f78f3014bcacf6b"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_br_element_get_clear`](../../docs/core_catalog/bindings/document.lm2#L27887)

  **Call shape [`dom_html_br_element_get_clear`](../../docs/core_catalog/bindings/document.lm2#L27887):**

  ```lm2
  document.dom\libdom\dom_html_br_element_get_clear(input_ele input_clear)
  ```

  **Macro-generated implementation:** [html_br_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_br_element.c&lang=en#line-188) · [macro body: html_br_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_br_element.c&lang=en#line-151)

  Source: [html_br_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_br_element.h&lang=en#line-17) · [LMX adapter: document.lm2:27880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27880)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_52f2fff9419da087).

  <a id="reading-method-capi_52f2fff9419da087"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_br_element_set_clear`](../../docs/core_catalog/bindings/document.lm2#L27875)

  **Call shape [`dom_html_br_element_set_clear`](../../docs/core_catalog/bindings/document.lm2#L27875):**

  ```lm2
  document.dom\libdom\dom_html_br_element_set_clear(input_ele input_clear)
  ```

  **Macro-generated implementation:** [html_br_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_br_element.c&lang=en#line-188) · [macro body: html_br_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_br_element.c&lang=en#line-168)

  Source: [html_br_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_br_element.h&lang=en#line-20) · [LMX adapter: document.lm2:27868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-27868)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a59a8367e7a42c29).

  <a id="reading-method-capi_a59a8367e7a42c29"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_canvas_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L28065)

  **Call shape [`dom_html_canvas_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L28065):**

  ```lm2
  document.dom\libdom\dom_html_canvas_element_get_height(input_object input_height)
  ```

  **C implementation:** [html_canvas_element.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_canvas_element.c&lang=en#line-184)

  Source: [html_canvas_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_canvas_element.h&lang=en#line-24) · [LMX adapter: document.lm2:28058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28058)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7506bc762961fdf0).

  <a id="reading-method-capi_7506bc762961fdf0"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_canvas_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L28077)

  API functions

  **Call shape [`dom_html_canvas_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L28077):**

  ```lm2
  document.dom\libdom\dom_html_canvas_element_get_width(input_object input_width)
  ```

  **C implementation:** [html_canvas_element.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_canvas_element.c&lang=en#line-152)

  Source: [html_canvas_element.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_canvas_element.c&lang=en#line-148) · [html_canvas_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_canvas_element.h&lang=en#line-18) · [LMX adapter: document.lm2:28069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28069)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3bdd9f33eab8b617).

  <a id="reading-method-capi_3bdd9f33eab8b617"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_canvas_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L28042)

  **Call shape [`dom_html_canvas_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L28042):**

  ```lm2
  document.dom\libdom\dom_html_canvas_element_set_height(input_object input_height)
  ```

  **C implementation:** [html_canvas_element.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_canvas_element.c&lang=en#line-206)

  Source: [html_canvas_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_canvas_element.h&lang=en#line-27) · [LMX adapter: document.lm2:28035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28035)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_43cb1eeaa0103340).

  <a id="reading-method-capi_43cb1eeaa0103340"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_canvas_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L28053)

  **Call shape [`dom_html_canvas_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L28053):**

  ```lm2
  document.dom\libdom\dom_html_canvas_element_set_width(input_object input_width)
  ```

  **C implementation:** [html_canvas_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_canvas_element.c&lang=en#line-174)

  Source: [html_canvas_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_canvas_element.h&lang=en#line-21) · [LMX adapter: document.lm2:28046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28046)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1262434212fc57ac).

  <a id="reading-method-capi_1262434212fc57ac"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_directory_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L28151)

  Get the compact property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_directory_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L28151):**

  ```lm2
  document.dom\libdom\dom_html_directory_element_get_compact(input_ele input_compact)
  ```

  **C implementation:** [html_directory_element.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_directory_element.c&lang=en#line-94)

  Source: [html_directory_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_directory_element.c&lang=en#line-87) · [html_directory_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_directory_element.h&lang=en#line-17) · [LMX adapter: document.lm2:28142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28142)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_30bb81c92eebf48d).

  <a id="reading-method-capi_30bb81c92eebf48d"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_directory_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L28137)

  Set the compact property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_directory_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L28137):**

  ```lm2
  document.dom\libdom\dom_html_directory_element_set_compact(input_ele input_compact)
  ```

  **C implementation:** [html_directory_element.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_directory_element.c&lang=en#line-108)

  Source: [html_directory_element.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_directory_element.c&lang=en#line-101) · [html_directory_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_directory_element.h&lang=en#line-20) · [LMX adapter: document.lm2:28128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28128)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0541ef510d5f5a79).

  <a id="reading-method-capi_0541ef510d5f5a79"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_div_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L28175)

  **Call shape [`dom_html_div_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L28175):**

  ```lm2
  document.dom\libdom\dom_html_div_element_get_align(input_element input_align)
  ```

  **Macro-generated implementation:** [html_div_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_div_element.c&lang=en#line-187) · [macro body: html_div_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_div_element.c&lang=en#line-150)

  Source: [html_div_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_div_element.h&lang=en#line-17) · [LMX adapter: document.lm2:28168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28168)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1034ffc9327b81f8).

  <a id="reading-method-capi_1034ffc9327b81f8"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_div_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L28163)

  **Call shape [`dom_html_div_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L28163):**

  ```lm2
  document.dom\libdom\dom_html_div_element_set_align(input_element input_align)
  ```

  **Macro-generated implementation:** [html_div_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_div_element.c&lang=en#line-187) · [macro body: html_div_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_div_element.c&lang=en#line-167)

  Source: [html_div_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_div_element.h&lang=en#line-20) · [LMX adapter: document.lm2:28156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28156)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8b573cc7c1b2bf65).

  <a id="reading-method-capi_8b573cc7c1b2bf65"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_dlist_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L28203)

  Get the compact property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_dlist_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L28203):**

  ```lm2
  document.dom\libdom\dom_html_dlist_element_get_compact(input_ele input_compact)
  ```

  **C implementation:** [html_dlist_element.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_dlist_element.c&lang=en#line-94)

  Source: [html_dlist_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_dlist_element.c&lang=en#line-87) · [html_dlist_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_dlist_element.h&lang=en#line-17) · [LMX adapter: document.lm2:28194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28194)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7734260b7dfbc7c7).

  <a id="reading-method-capi_7734260b7dfbc7c7"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_dlist_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L28189)

  Set the compact property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_dlist_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L28189):**

  ```lm2
  document.dom\libdom\dom_html_dlist_element_set_compact(input_ele input_compact)
  ```

  **C implementation:** [html_dlist_element.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_dlist_element.c&lang=en#line-108)

  Source: [html_dlist_element.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_dlist_element.c&lang=en#line-101) · [html_dlist_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_dlist_element.h&lang=en#line-20) · [LMX adapter: document.lm2:28180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28180)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0571ac96515a62ae).

  <a id="reading-method-capi_0571ac96515a62ae"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_font_element_get_color`](../../docs/core_catalog/bindings/document.lm2#L28433)

  **Call shape [`dom_html_font_element_get_color`](../../docs/core_catalog/bindings/document.lm2#L28433):**

  ```lm2
  document.dom\libdom\dom_html_font_element_get_color(input_ele input_color)
  ```

  **Macro-generated implementation:** [html_font_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_font_element.c&lang=en#line-188) · [macro body: html_font_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_font_element.c&lang=en#line-151)

  Source: [html_font_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_font_element.h&lang=en#line-17) · [LMX adapter: document.lm2:28426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28426)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ccd0616aff9f3258).

  <a id="reading-method-capi_ccd0616aff9f3258"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_font_element_get_face`](../../docs/core_catalog/bindings/document.lm2#L28444)

  **Call shape [`dom_html_font_element_get_face`](../../docs/core_catalog/bindings/document.lm2#L28444):**

  ```lm2
  document.dom\libdom\dom_html_font_element_get_face(input_ele input_face)
  ```

  **Macro-generated implementation:** [html_font_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_font_element.c&lang=en#line-189) · [macro body: html_font_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_font_element.c&lang=en#line-151)

  Source: [html_font_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_font_element.h&lang=en#line-23) · [LMX adapter: document.lm2:28437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28437)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5d14c0149a7e3d9b).

  <a id="reading-method-capi_5d14c0149a7e3d9b"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_font_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L28455)

  **Call shape [`dom_html_font_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L28455):**

  ```lm2
  document.dom\libdom\dom_html_font_element_get_size(input_ele input_size)
  ```

  **Macro-generated implementation:** [html_font_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_font_element.c&lang=en#line-190) · [macro body: html_font_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_font_element.c&lang=en#line-151)

  Source: [html_font_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_font_element.h&lang=en#line-29) · [LMX adapter: document.lm2:28448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28448)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c6615621f33c405b).

  <a id="reading-method-capi_c6615621f33c405b"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_font_element_set_color`](../../docs/core_catalog/bindings/document.lm2#L28399)

  **Call shape [`dom_html_font_element_set_color`](../../docs/core_catalog/bindings/document.lm2#L28399):**

  ```lm2
  document.dom\libdom\dom_html_font_element_set_color(input_ele input_color)
  ```

  **Macro-generated implementation:** [html_font_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_font_element.c&lang=en#line-188) · [macro body: html_font_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_font_element.c&lang=en#line-168)

  Source: [html_font_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_font_element.h&lang=en#line-20) · [LMX adapter: document.lm2:28392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28392)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e47ac0d09da1a4d7).

  <a id="reading-method-capi_e47ac0d09da1a4d7"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_font_element_set_face`](../../docs/core_catalog/bindings/document.lm2#L28410)

  **Call shape [`dom_html_font_element_set_face`](../../docs/core_catalog/bindings/document.lm2#L28410):**

  ```lm2
  document.dom\libdom\dom_html_font_element_set_face(input_ele input_face)
  ```

  **Macro-generated implementation:** [html_font_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_font_element.c&lang=en#line-189) · [macro body: html_font_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_font_element.c&lang=en#line-168)

  Source: [html_font_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_font_element.h&lang=en#line-26) · [LMX adapter: document.lm2:28403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28403)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e8f7589cf5ffd6df).

  <a id="reading-method-capi_e8f7589cf5ffd6df"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_font_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L28421)

  **Call shape [`dom_html_font_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L28421):**

  ```lm2
  document.dom\libdom\dom_html_font_element_set_size(input_ele input_size)
  ```

  **Macro-generated implementation:** [html_font_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_font_element.c&lang=en#line-190) · [macro body: html_font_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_font_element.c&lang=en#line-168)

  Source: [html_font_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_font_element.h&lang=en#line-32) · [LMX adapter: document.lm2:28414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28414)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d3a50cd451e126ca).

  <a id="reading-method-capi_d3a50cd451e126ca"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_heading_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L28866)

  **Call shape [`dom_html_heading_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L28866):**

  ```lm2
  document.dom\libdom\dom_html_heading_element_get_align(input_element input_align)
  ```

  **Macro-generated implementation:** [html_heading_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_heading_element.c&lang=en#line-187) · [macro body: html_heading_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_heading_element.c&lang=en#line-150)

  Source: [html_heading_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_heading_element.h&lang=en#line-17) · [LMX adapter: document.lm2:28859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28859)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2d1656782be4e8c1).

  <a id="reading-method-capi_2d1656782be4e8c1"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_heading_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L28854)

  **Call shape [`dom_html_heading_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L28854):**

  ```lm2
  document.dom\libdom\dom_html_heading_element_set_align(input_element input_align)
  ```

  **Macro-generated implementation:** [html_heading_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_heading_element.c&lang=en#line-187) · [macro body: html_heading_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_heading_element.c&lang=en#line-167)

  Source: [html_heading_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_heading_element.h&lang=en#line-20) · [LMX adapter: document.lm2:28847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28847)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3a7a6024aa0629e6).

  <a id="reading-method-capi_3a7a6024aa0629e6"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_hr_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L28951)

  **Call shape [`dom_html_hr_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L28951):**

  ```lm2
  document.dom\libdom\dom_html_hr_element_get_align(input_element input_align)
  ```

  **Macro-generated implementation:** [html_hr_element.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=en#line-216) · [macro body: html_hr_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=en#line-178)

  Source: [html_hr_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_hr_element.h&lang=en#line-23) · [LMX adapter: document.lm2:28944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28944)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1abaed40a53ea318).

  <a id="reading-method-capi_1abaed40a53ea318"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_hr_element_get_no_shade`](../../docs/core_catalog/bindings/document.lm2#L28928)

  Get the no_shade property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_hr_element_get_no_shade`](../../docs/core_catalog/bindings/document.lm2#L28928):**

  ```lm2
  document.dom\libdom\dom_html_hr_element_get_no_shade(input_ele input_no_shade)
  ```

  **C implementation:** [html_hr_element.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=en#line-94)

  Source: [html_hr_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=en#line-87) · [html_hr_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_hr_element.h&lang=en#line-17) · [LMX adapter: document.lm2:28919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28919)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2bff823caddce32d).

  <a id="reading-method-capi_2bff823caddce32d"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_hr_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L28962)

  **Call shape [`dom_html_hr_element_get_size`](../../docs/core_catalog/bindings/document.lm2#L28962):**

  ```lm2
  document.dom\libdom\dom_html_hr_element_get_size(input_element input_size)
  ```

  **Macro-generated implementation:** [html_hr_element.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=en#line-215) · [macro body: html_hr_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=en#line-178)

  Source: [html_hr_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_hr_element.h&lang=en#line-29) · [LMX adapter: document.lm2:28955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28955)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ec9ee0c6585beed3).

  <a id="reading-method-capi_ec9ee0c6585beed3"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_hr_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L28940)

  **Call shape [`dom_html_hr_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L28940):**

  ```lm2
  document.dom\libdom\dom_html_hr_element_get_width(input_ele input_width)
  ```

  **Macro-generated implementation:** [html_hr_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=en#line-217) · [macro body: html_hr_element.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=en#line-178)

  Source: [html_hr_element.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_hr_element.h&lang=en#line-35) · [LMX adapter: document.lm2:28933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28933)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_12ea7eb98d1cfbc2).

  <a id="reading-method-capi_12ea7eb98d1cfbc2"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_hr_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L28914)

  **Call shape [`dom_html_hr_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L28914):**

  ```lm2
  document.dom\libdom\dom_html_hr_element_set_align(input_element input_align)
  ```

  **Macro-generated implementation:** [html_hr_element.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=en#line-216) · [macro body: html_hr_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=en#line-195)

  Source: [html_hr_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_hr_element.h&lang=en#line-26) · [LMX adapter: document.lm2:28907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28907)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6f954e5e74ae7a70).

  <a id="reading-method-capi_6f954e5e74ae7a70"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_hr_element_set_no_shade`](../../docs/core_catalog/bindings/document.lm2#L28880)

  Set the no_shade property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_hr_element_set_no_shade`](../../docs/core_catalog/bindings/document.lm2#L28880):**

  ```lm2
  document.dom\libdom\dom_html_hr_element_set_no_shade(input_ele input_no_shade)
  ```

  **C implementation:** [html_hr_element.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=en#line-108)

  Source: [html_hr_element.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=en#line-101) · [html_hr_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_hr_element.h&lang=en#line-20) · [LMX adapter: document.lm2:28871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28871)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c9827d1b750fce76).

  <a id="reading-method-capi_c9827d1b750fce76"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_hr_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L28892)

  **Call shape [`dom_html_hr_element_set_size`](../../docs/core_catalog/bindings/document.lm2#L28892):**

  ```lm2
  document.dom\libdom\dom_html_hr_element_set_size(input_ele input_size)
  ```

  **Macro-generated implementation:** [html_hr_element.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=en#line-215) · [macro body: html_hr_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=en#line-195)

  Source: [html_hr_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_hr_element.h&lang=en#line-32) · [LMX adapter: document.lm2:28885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28885)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6b2d5728f392a516).

  <a id="reading-method-capi_6b2d5728f392a516"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_hr_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L28903)

  **Call shape [`dom_html_hr_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L28903):**

  ```lm2
  document.dom\libdom\dom_html_hr_element_set_width(input_ele input_width)
  ```

  **Macro-generated implementation:** [html_hr_element.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=en#line-217) · [macro body: html_hr_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_hr_element.c&lang=en#line-195)

  Source: [html_hr_element.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_hr_element.h&lang=en#line-38) · [LMX adapter: document.lm2:28896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-28896)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a84edb39711baccc).

  <a id="reading-method-capi_a84edb39711baccc"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_isindex_element_get_prompt`](../../docs/core_catalog/bindings/document.lm2#L29899)

  **Call shape [`dom_html_isindex_element_get_prompt`](../../docs/core_catalog/bindings/document.lm2#L29899):**

  ```lm2
  document.dom\libdom\dom_html_isindex_element_get_prompt(input_ele input_prompt)
  ```

  **Macro-generated implementation:** [html_isindex_element.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_isindex_element.c&lang=en#line-184) · [macro body: html_isindex_element.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_isindex_element.c&lang=en#line-148)

  Source: [html_isindex_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_isindex_element.h&lang=en#line-26) · [LMX adapter: document.lm2:29892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29892)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9293c2578e0adf88).

  <a id="reading-method-capi_9293c2578e0adf88"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_isindex_element_set_prompt`](../../docs/core_catalog/bindings/document.lm2#L29887)

  **Call shape [`dom_html_isindex_element_set_prompt`](../../docs/core_catalog/bindings/document.lm2#L29887):**

  ```lm2
  document.dom\libdom\dom_html_isindex_element_set_prompt(input_ele input_prompt)
  ```

  **Macro-generated implementation:** [html_isindex_element.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_isindex_element.c&lang=en#line-184) · [macro body: html_isindex_element.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_isindex_element.c&lang=en#line-165)

  Source: [html_isindex_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_isindex_element.h&lang=en#line-29) · [LMX adapter: document.lm2:29880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29880)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f2f515a745ad74de).

  <a id="reading-method-capi_f2f515a745ad74de"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_legend_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L30022)

  **Call shape [`dom_html_legend_element_get_access_key`](../../docs/core_catalog/bindings/document.lm2#L30022):**

  ```lm2
  document.dom\libdom\dom_html_legend_element_get_access_key(input_element input_access_key)
  ```

  **Macro-generated implementation:** [html_legend_element.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_legend_element.c&lang=en#line-222) · [macro body: html_legend_element.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_legend_element.c&lang=en#line-185)

  Source: [html_legend_element.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_legend_element.h&lang=en#line-22) · [LMX adapter: document.lm2:30015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30015)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b409000bba9f9df5).

  <a id="reading-method-capi_b409000bba9f9df5"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_legend_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L30033)

  **Call shape [`dom_html_legend_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L30033):**

  ```lm2
  document.dom\libdom\dom_html_legend_element_get_align(input_element input_align)
  ```

  **C implementation:** [html_legend_element.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_legend_element.c&lang=en#line-225)

  Source: [html_legend_element.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_legend_element.h&lang=en#line-28) · [LMX adapter: document.lm2:30026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30026)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e46ffbce9863e02a).

  <a id="reading-method-capi_e46ffbce9863e02a"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_legend_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L29996)

  **Call shape [`dom_html_legend_element_set_access_key`](../../docs/core_catalog/bindings/document.lm2#L29996):**

  ```lm2
  document.dom\libdom\dom_html_legend_element_set_access_key(input_element input_access_key)
  ```

  **Macro-generated implementation:** [html_legend_element.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_legend_element.c&lang=en#line-222) · [macro body: html_legend_element.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_legend_element.c&lang=en#line-202)

  Source: [html_legend_element.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_legend_element.h&lang=en#line-25) · [LMX adapter: document.lm2:29989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29989)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_70b2d557b411a381).

  <a id="reading-method-capi_70b2d557b411a381"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_legend_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L29985)

  **Call shape [`dom_html_legend_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L29985):**

  ```lm2
  document.dom\libdom\dom_html_legend_element_set_align(input_ele input_align)
  ```

  **Macro-generated implementation:** [html_legend_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_legend_element.c&lang=en#line-223) · [macro body: html_legend_element.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_legend_element.c&lang=en#line-202)

  Source: [html_legend_element.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_legend_element.h&lang=en#line-31) · [LMX adapter: document.lm2:29978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-29978)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_36d3b3942eee1b96).

  <a id="reading-method-capi_36d3b3942eee1b96"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_li_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L30083)

  **Call shape [`dom_html_li_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L30083):**

  ```lm2
  document.dom\libdom\dom_html_li_element_get_type(input_ele input_type)
  ```

  **Macro-generated implementation:** [html_li_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_li_element.c&lang=en#line-211) · [macro body: html_li_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_li_element.c&lang=en#line-174)

  Source: [html_li_element.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_li_element.h&lang=en#line-25) · [LMX adapter: document.lm2:30076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30076)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_bb6078bd07e44dbf).

  <a id="reading-method-capi_bb6078bd07e44dbf"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_li_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L30059)

  Get the value Property

  **Call shape [`dom_html_li_element_get_value`](../../docs/core_catalog/bindings/document.lm2#L30059):**

  ```lm2
  document.dom\libdom\dom_html_li_element_get_value(input_ele input_value)
  ```

  **C implementation:** [html_li_element.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_li_element.c&lang=en#line-92)

  Source: [html_li_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_li_element.c&lang=en#line-87) · [html_li_element.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_li_element.h&lang=en#line-19) · [LMX adapter: document.lm2:30051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30051)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0521480ab0582fd7).

  <a id="reading-method-capi_0521480ab0582fd7"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_li_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L30071)

  **Call shape [`dom_html_li_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L30071):**

  ```lm2
  document.dom\libdom\dom_html_li_element_set_type(input_ele input_type)
  ```

  **Macro-generated implementation:** [html_li_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_li_element.c&lang=en#line-211) · [macro body: html_li_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_li_element.c&lang=en#line-191)

  Source: [html_li_element.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_li_element.h&lang=en#line-28) · [LMX adapter: document.lm2:30064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30064)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2cab307926b1f108).

  <a id="reading-method-capi_2cab307926b1f108"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_li_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L30046)

  Set the value Property

  **Call shape [`dom_html_li_element_set_value`](../../docs/core_catalog/bindings/document.lm2#L30046):**

  ```lm2
  document.dom\libdom\dom_html_li_element_set_value(input_ele input_value)
  ```

  **C implementation:** [html_li_element.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_li_element.c&lang=en#line-104)

  Source: [html_li_element.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_li_element.c&lang=en#line-99) · [html_li_element.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_li_element.h&lang=en#line-22) · [LMX adapter: document.lm2:30038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30038)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0c1556691d23648a).

  <a id="reading-method-capi_0c1556691d23648a"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_menu_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L30355)

  Get the compact property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_menu_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L30355):**

  ```lm2
  document.dom\libdom\dom_html_menu_element_get_compact(input_ele input_compact)
  ```

  **C implementation:** [html_menu_element.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_menu_element.c&lang=en#line-94)

  Source: [html_menu_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_menu_element.c&lang=en#line-87) · [html_menu_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_menu_element.h&lang=en#line-17) · [LMX adapter: document.lm2:30346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30346)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_31025f73f526ada3).

  <a id="reading-method-capi_31025f73f526ada3"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_menu_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L30341)

  Set the compact property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_menu_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L30341):**

  ```lm2
  document.dom\libdom\dom_html_menu_element_set_compact(input_ele input_compact)
  ```

  **C implementation:** [html_menu_element.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_menu_element.c&lang=en#line-108)

  Source: [html_menu_element.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_menu_element.c&lang=en#line-101) · [html_menu_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_menu_element.h&lang=en#line-20) · [LMX adapter: document.lm2:30332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30332)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6b3e802bbe7b39a0).

  <a id="reading-method-capi_6b3e802bbe7b39a0"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_mod_element_get_cite`](../../docs/core_catalog/bindings/document.lm2#L30480)

  **Call shape [`dom_html_mod_element_get_cite`](../../docs/core_catalog/bindings/document.lm2#L30480):**

  ```lm2
  document.dom\libdom\dom_html_mod_element_get_cite(input_ele input_cite)
  ```

  **Macro-generated implementation:** [html_mod_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_mod_element.c&lang=en#line-188) · [macro body: html_mod_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_mod_element.c&lang=en#line-151)

  Source: [html_mod_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_mod_element.h&lang=en#line-17) · [LMX adapter: document.lm2:30473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30473)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_83bb31acadd4ec2f).

  <a id="reading-method-capi_83bb31acadd4ec2f"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_mod_element_get_date_time`](../../docs/core_catalog/bindings/document.lm2#L30491)

  **Call shape [`dom_html_mod_element_get_date_time`](../../docs/core_catalog/bindings/document.lm2#L30491):**

  ```lm2
  document.dom\libdom\dom_html_mod_element_get_date_time(input_ele input_date_time)
  ```

  **Macro-generated implementation:** [html_mod_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_mod_element.c&lang=en#line-189) · [macro body: html_mod_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_mod_element.c&lang=en#line-151)

  Source: [html_mod_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_mod_element.h&lang=en#line-23) · [LMX adapter: document.lm2:30484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30484)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e19d3891d29e9588).

  <a id="reading-method-capi_e19d3891d29e9588"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_mod_element_set_cite`](../../docs/core_catalog/bindings/document.lm2#L30457)

  **Call shape [`dom_html_mod_element_set_cite`](../../docs/core_catalog/bindings/document.lm2#L30457):**

  ```lm2
  document.dom\libdom\dom_html_mod_element_set_cite(input_ele input_cite)
  ```

  **Macro-generated implementation:** [html_mod_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_mod_element.c&lang=en#line-188) · [macro body: html_mod_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_mod_element.c&lang=en#line-168)

  Source: [html_mod_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_mod_element.h&lang=en#line-20) · [LMX adapter: document.lm2:30450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30450)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b25532eca33301d4).

  <a id="reading-method-capi_b25532eca33301d4"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_mod_element_set_date_time`](../../docs/core_catalog/bindings/document.lm2#L30468)

  **Call shape [`dom_html_mod_element_set_date_time`](../../docs/core_catalog/bindings/document.lm2#L30468):**

  ```lm2
  document.dom\libdom\dom_html_mod_element_set_date_time(input_ele input_date_time)
  ```

  **Macro-generated implementation:** [html_mod_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_mod_element.c&lang=en#line-189) · [macro body: html_mod_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_mod_element.c&lang=en#line-168)

  Source: [html_mod_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_mod_element.h&lang=en#line-26) · [LMX adapter: document.lm2:30461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30461)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c34e5c5b5f949d95).

  <a id="reading-method-capi_c34e5c5b5f949d95"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_olist_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L30960)

  Get the compact Property

  **Call shape [`dom_html_olist_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L30960):**

  ```lm2
  document.dom\libdom\dom_html_olist_element_get_compact(input_ele input_compact)
  ```

  **C implementation:** [html_olist_element.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_olist_element.c&lang=en#line-92)

  Source: [html_olist_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_olist_element.c&lang=en#line-87) · [html_olist_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_olist_element.h&lang=en#line-18) · [LMX adapter: document.lm2:30952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30952)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_627845216757a3d8).

  <a id="reading-method-capi_627845216757a3d8"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_olist_element_get_start`](../../docs/core_catalog/bindings/document.lm2#L30935)

  Get the start Property

  **Call shape [`dom_html_olist_element_get_start`](../../docs/core_catalog/bindings/document.lm2#L30935):**

  ```lm2
  document.dom\libdom\dom_html_olist_element_get_start(input_ele input_start)
  ```

  **C implementation:** [html_olist_element.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_olist_element.c&lang=en#line-116)

  Source: [html_olist_element.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_olist_element.c&lang=en#line-111) · [html_olist_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_olist_element.h&lang=en#line-24) · [LMX adapter: document.lm2:30927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30927)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_23a36ed829811be4).

  <a id="reading-method-capi_23a36ed829811be4"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_olist_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L30972)

  **Call shape [`dom_html_olist_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L30972):**

  ```lm2
  document.dom\libdom\dom_html_olist_element_get_type(input_ele input_type)
  ```

  **Macro-generated implementation:** [html_olist_element.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_olist_element.c&lang=en#line-235) · [macro body: html_olist_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_olist_element.c&lang=en#line-198)

  Source: [html_olist_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_olist_element.h&lang=en#line-30) · [LMX adapter: document.lm2:30965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30965)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_84c97fa240693846).

  <a id="reading-method-capi_84c97fa240693846"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_olist_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L30922)

  Set the compact Property

  **Call shape [`dom_html_olist_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L30922):**

  ```lm2
  document.dom\libdom\dom_html_olist_element_set_compact(input_ele input_compact)
  ```

  **C implementation:** [html_olist_element.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_olist_element.c&lang=en#line-104)

  Source: [html_olist_element.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_olist_element.c&lang=en#line-99) · [html_olist_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_olist_element.h&lang=en#line-21) · [LMX adapter: document.lm2:30914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30914)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8608881e7ec0779b).

  <a id="reading-method-capi_8608881e7ec0779b"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_olist_element_set_start`](../../docs/core_catalog/bindings/document.lm2#L30909)

  Set the start Property

  **Call shape [`dom_html_olist_element_set_start`](../../docs/core_catalog/bindings/document.lm2#L30909):**

  ```lm2
  document.dom\libdom\dom_html_olist_element_set_start(input_ele input_start)
  ```

  **C implementation:** [html_olist_element.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_olist_element.c&lang=en#line-128)

  Source: [html_olist_element.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_olist_element.c&lang=en#line-123) · [html_olist_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_olist_element.h&lang=en#line-27) · [LMX adapter: document.lm2:30901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30901)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8edcbe65c25e0f9e).

  <a id="reading-method-capi_8edcbe65c25e0f9e"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_olist_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L30947)

  **Call shape [`dom_html_olist_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L30947):**

  ```lm2
  document.dom\libdom\dom_html_olist_element_set_type(input_ele input_type)
  ```

  **Macro-generated implementation:** [html_olist_element.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_olist_element.c&lang=en#line-235) · [macro body: html_olist_element.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_olist_element.c&lang=en#line-215)

  Source: [html_olist_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_olist_element.h&lang=en#line-33) · [LMX adapter: document.lm2:30940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30940)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_56028b3332958680).

  <a id="reading-method-capi_56028b3332958680"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_opt_group_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L31012)

  Get the disabled property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_opt_group_element_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L31012):**

  ```lm2
  document.dom\libdom\dom_html_opt_group_element_get_disabled(input_opt_group input_disabled)
  ```

  **C implementation:** [html_opt_group_element.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_opt_group_element.c&lang=en#line-97)

  Source: [html_opt_group_element.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_opt_group_element.c&lang=en#line-90) · [html_opt_group_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_opt_group_element.h&lang=en#line-21) · [LMX adapter: document.lm2:31003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31003)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2809e42120f79bc3).

  <a id="reading-method-capi_2809e42120f79bc3"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_opt_group_element_get_label`](../../docs/core_catalog/bindings/document.lm2#L31024)

  **Call shape [`dom_html_opt_group_element_get_label`](../../docs/core_catalog/bindings/document.lm2#L31024):**

  ```lm2
  document.dom\libdom\dom_html_opt_group_element_get_label(input_opt_group input_label)
  ```

  **Macro-generated implementation:** [html_opt_group_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_opt_group_element.c&lang=en#line-218) · [macro body: html_opt_group_element.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_opt_group_element.c&lang=en#line-181)

  Source: [html_opt_group_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_opt_group_element.h&lang=en#line-27) · [LMX adapter: document.lm2:31017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31017)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4d80d1b6826934ae).

  <a id="reading-method-capi_4d80d1b6826934ae"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_opt_group_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L30986)

  Set the disabled property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_opt_group_element_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L30986):**

  ```lm2
  document.dom\libdom\dom_html_opt_group_element_set_disabled(input_opt_group input_disabled)
  ```

  **C implementation:** [html_opt_group_element.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_opt_group_element.c&lang=en#line-111)

  Source: [html_opt_group_element.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_opt_group_element.c&lang=en#line-104) · [html_opt_group_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_opt_group_element.h&lang=en#line-24) · [LMX adapter: document.lm2:30977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30977)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_711d37fbaef524e9).

  <a id="reading-method-capi_711d37fbaef524e9"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_opt_group_element_set_label`](../../docs/core_catalog/bindings/document.lm2#L30998)

  **Call shape [`dom_html_opt_group_element_set_label`](../../docs/core_catalog/bindings/document.lm2#L30998):**

  ```lm2
  document.dom\libdom\dom_html_opt_group_element_set_label(input_opt_group input_label)
  ```

  **Macro-generated implementation:** [html_opt_group_element.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_opt_group_element.c&lang=en#line-218) · [macro body: html_opt_group_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_opt_group_element.c&lang=en#line-198)

  Source: [html_opt_group_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_opt_group_element.h&lang=en#line-30) · [LMX adapter: document.lm2:30991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-30991)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0900db0ebfb5e66d).

  <a id="reading-method-capi_0900db0ebfb5e66d"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_paragraph_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L31282)

  **Call shape [`dom_html_paragraph_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L31282):**

  ```lm2
  document.dom\libdom\dom_html_paragraph_element_get_align(input_element input_align)
  ```

  **Macro-generated implementation:** [html_paragraph_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_paragraph_element.c&lang=en#line-187) · [macro body: html_paragraph_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_paragraph_element.c&lang=en#line-150)

  Source: [html_paragraph_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_paragraph_element.h&lang=en#line-17) · [LMX adapter: document.lm2:31275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31275)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d331d9a9e74d1387).

  <a id="reading-method-capi_d331d9a9e74d1387"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_paragraph_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L31270)

  **Call shape [`dom_html_paragraph_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L31270):**

  ```lm2
  document.dom\libdom\dom_html_paragraph_element_set_align(input_element input_align)
  ```

  **Macro-generated implementation:** [html_paragraph_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_paragraph_element.c&lang=en#line-187) · [macro body: html_paragraph_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_paragraph_element.c&lang=en#line-167)

  Source: [html_paragraph_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_paragraph_element.h&lang=en#line-20) · [LMX adapter: document.lm2:31263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31263)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_24853993c2922203).

  <a id="reading-method-capi_24853993c2922203"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_pre_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L31398)

  Get the width Property

  **Call shape [`dom_html_pre_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L31398):**

  ```lm2
  document.dom\libdom\dom_html_pre_element_get_width(input_element input_width)
  ```

  **C implementation:** [html_pre_element.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_pre_element.c&lang=en#line-92)

  Source: [html_pre_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_pre_element.c&lang=en#line-87) · [html_pre_element.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_pre_element.h&lang=en#line-19) · [LMX adapter: document.lm2:31390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31390)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_59e9bc499e30e9f1).

  <a id="reading-method-capi_59e9bc499e30e9f1"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_pre_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L31385)

  Set the width Property

  **Call shape [`dom_html_pre_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L31385):**

  ```lm2
  document.dom\libdom\dom_html_pre_element_set_width(input_element input_width)
  ```

  **C implementation:** [html_pre_element.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_pre_element.c&lang=en#line-104)

  Source: [html_pre_element.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_pre_element.c&lang=en#line-99) · [html_pre_element.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_pre_element.h&lang=en#line-22) · [LMX adapter: document.lm2:31377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31377)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8e8e71714324d2a8).

  <a id="reading-method-capi_8e8e71714324d2a8"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_quote_element_get_cite`](../../docs/core_catalog/bindings/document.lm2#L31422)

  **Call shape [`dom_html_quote_element_get_cite`](../../docs/core_catalog/bindings/document.lm2#L31422):**

  ```lm2
  document.dom\libdom\dom_html_quote_element_get_cite(input_element input_cite)
  ```

  **Macro-generated implementation:** [html_quote_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_quote_element.c&lang=en#line-187) · [macro body: html_quote_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_quote_element.c&lang=en#line-150)

  Source: [html_quote_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_quote_element.h&lang=en#line-17) · [LMX adapter: document.lm2:31415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31415)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_bf03b70c1c4007fe).

  <a id="reading-method-capi_bf03b70c1c4007fe"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_quote_element_set_cite`](../../docs/core_catalog/bindings/document.lm2#L31410)

  **Call shape [`dom_html_quote_element_set_cite`](../../docs/core_catalog/bindings/document.lm2#L31410):**

  ```lm2
  document.dom\libdom\dom_html_quote_element_set_cite(input_element input_cite)
  ```

  **Macro-generated implementation:** [html_quote_element.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_quote_element.c&lang=en#line-187) · [macro body: html_quote_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_quote_element.c&lang=en#line-167)

  Source: [html_quote_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_quote_element.h&lang=en#line-20) · [LMX adapter: document.lm2:31403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31403)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2e34944334faae38).

  <a id="reading-method-capi_2e34944334faae38"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_u_list_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L33495)

  Get the compact Property

  **Call shape [`dom_html_u_list_element_get_compact`](../../docs/core_catalog/bindings/document.lm2#L33495):**

  ```lm2
  document.dom\libdom\dom_html_u_list_element_get_compact(input_ele input_compact)
  ```

  **C implementation:** [html_ulist_element.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_ulist_element.c&lang=en#line-92)

  Source: [html_ulist_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_ulist_element.c&lang=en#line-87) · [html_ulist_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_ulist_element.h&lang=en#line-17) · [LMX adapter: document.lm2:33487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33487)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5a21269799c0bc0f).

  <a id="reading-method-capi_5a21269799c0bc0f"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_u_list_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L33507)

  **Call shape [`dom_html_u_list_element_get_type`](../../docs/core_catalog/bindings/document.lm2#L33507):**

  ```lm2
  document.dom\libdom\dom_html_u_list_element_get_type(input_ele input_type)
  ```

  **Macro-generated implementation:** [html_ulist_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_ulist_element.c&lang=en#line-211) · [macro body: html_ulist_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_ulist_element.c&lang=en#line-174)

  Source: [html_ulist_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_ulist_element.h&lang=en#line-23) · [LMX adapter: document.lm2:33500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33500)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0b4dad24fbf5bdd1).

  <a id="reading-method-capi_0b4dad24fbf5bdd1"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_u_list_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L33470)

  Set the compact Property

  **Call shape [`dom_html_u_list_element_set_compact`](../../docs/core_catalog/bindings/document.lm2#L33470):**

  ```lm2
  document.dom\libdom\dom_html_u_list_element_set_compact(input_ele input_compact)
  ```

  **C implementation:** [html_ulist_element.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_ulist_element.c&lang=en#line-104)

  Source: [html_ulist_element.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_ulist_element.c&lang=en#line-99) · [html_ulist_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_ulist_element.h&lang=en#line-20) · [LMX adapter: document.lm2:33462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33462)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_421dbc6c33a34347).

  <a id="reading-method-capi_421dbc6c33a34347"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_u_list_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L33482)

  **Call shape [`dom_html_u_list_element_set_type`](../../docs/core_catalog/bindings/document.lm2#L33482):**

  ```lm2
  document.dom\libdom\dom_html_u_list_element_set_type(input_ele input_type)
  ```

  **Macro-generated implementation:** [html_ulist_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_ulist_element.c&lang=en#line-211) · [macro body: html_ulist_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_ulist_element.c&lang=en#line-191)

  Source: [html_ulist_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_ulist_element.h&lang=en#line-26) · [LMX adapter: document.lm2:33475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33475)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_99a536cc6e6a2cc9).

  <a id="reading-method-capi_99a536cc6e6a2cc9"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\libdom_treewalk`](../../docs/core_catalog/bindings/document.lm2#L26606)

  Walk a DOM subtree.

  **Result:** false for early termination of walk, true otherwise.

  **Call shape [`libdom_treewalk`](../../docs/core_catalog/bindings/document.lm2#L26606):**

  ```lm2
  document.dom\libdom\libdom_treewalk(input_mask input_cb input_root input_pw)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  exported interface documented in include/dom/walk.h

  </details>

  **C implementation:** [walk.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Futils%2Fwalk.c&lang=en#line-50)

  Source: [walk.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Futils%2Fwalk.c&lang=en#line-49) · [walk.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fwalk.h&lang=en#line-50) · [LMX adapter: document.lm2:26593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-26593)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8a40613bca4daeaf).

  <a id="reading-method-capi_8a40613bca4daeaf"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

[All operator groups](../operators.en.md) · [DOM document trees](document-dom.en.md)
