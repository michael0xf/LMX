# Nodes, attributes and tree structure

Nodes, attributes and tree structure — the Apache APR-util and libxml2 libraries.

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\xml`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L107023) | Additional APR services: encoding, containers, XML and data access. |
| libxml2 | [Help](../../docs/core_catalog/bindings/scientific_formats_libxml2.help.lm2) · [Example](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L107358) | XML parsing, creation and editing, XPath queries and document validation. |

<a id="purpose-tree"></a>
## Nodes, attributes and tree structure

The tree connects documents, elements, text and attributes. Create, attach, copy or unlink nodes; release an unlinked node according to its ownership.

### Creating, copying and freeing

| Arguments | Meaning and use |
| --- | --- |
| `doc`, `cur`, `node` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `name`, `content`, `ns`, `value`, `len`, `parent`, `target`, `prefix` | A node/attribute name, text and namespace; len bounds text in bytes. Parent/target selects a new node’s location or a processing-instruction target. |
| `recursive` | Tree-copy/transfer source and destination, clone-result storage and copy depth. Old selects a replaced node; list supplies a node chain to append. |

- [`document\xml\xmlCopyDoc`](../../docs/core_catalog/bindings/document.lm2#L111532)

  Copy a document. If recursive, the content tree will be copied too as well as DTD, namespaces and entities.

  **Result:** the copied document or NULL if a memory allocation
  failed.

  **Call shape [`xmlCopyDoc`](../../docs/core_catalog/bindings/document.lm2#L111532):**

  ```lm2
  document\xml\libxml2\xmlCopyDoc(input_doc input_recursive)
  ```

  **C implementation:** [tree.c:4318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-4318)

  Source: [tree.c:4308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-4308) · [tree.h:1028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1028) · [LMX adapter: document.lm2:111523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111523)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_362d2ee17578207c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCopyNamespace`](../../docs/core_catalog/bindings/document.lm2#L118862)

  Copy a namespace.

  **Result:** the copied namespace or NULL if a memory allocation
  failed.

  **Call shape [`xmlCopyNamespace`](../../docs/core_catalog/bindings/document.lm2#L118862):**

  ```lm2
  document\xml\libxml2\xmlCopyNamespace(input_cur)
  ```

  **C implementation:** [tree.c:3616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-3616)

  Source: [tree.c:3608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-3608) · [tree.h:1198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1198) · [LMX adapter: document.lm2:118855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118855)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9b007b1501d98a2a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCopyNamespaceList`](../../docs/core_catalog/bindings/document.lm2#L118869)

  Copy a namespace list.

  **Result:** the head of the copied list or NULL if a memory
  allocation failed.

  **Call shape [`xmlCopyNamespaceList`](../../docs/core_catalog/bindings/document.lm2#L118869):**

  ```lm2
  document\xml\libxml2\xmlCopyNamespaceList(input_cur)
  ```

  **C implementation:** [tree.c:3638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-3638)

  Source: [tree.c:3630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-3630) · [tree.h:1200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1200) · [LMX adapter: document.lm2:118855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118855)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a687f9584769418f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCopyNode`](../../docs/core_catalog/bindings/document.lm2#L113025)

  Copy a node.

  **Result:** the copied node or NULL if a memory allocation failed.

  **Call shape [`xmlCopyNode`](../../docs/core_catalog/bindings/document.lm2#L113025):**

  ```lm2
  document\xml\libxml2\xmlCopyNode(input_node input_recursive)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `extended` is 0, make a shallow copy.

  If `extended` is 1, make a deep copy (properties, namespaces
  and children when applicable).

  If `extended` is 2, make a shallow copy including properties and
  namespaces of elements.

  Use of this function is DISCOURAGED in favor of #xmlDocCopyNode.

  </details>

  **C implementation:** [tree.c:4146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-4146)

  Source: [tree.c:4128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-4128) · [tree.h:1089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1089) · [LMX adapter: document.lm2:113016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113016)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f6b30f8cf82abf26).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCopyNodeList`](../../docs/core_catalog/bindings/document.lm2#L118741)

  Copy a node list and all children.

  **Result:** the head of the copied list or NULL if a memory
  allocation failed.

  **Call shape [`xmlCopyNodeList`](../../docs/core_catalog/bindings/document.lm2#L118741):**

  ```lm2
  document\xml\libxml2\xmlCopyNodeList(input_node)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Use of this function is DISCOURAGED in favor of #xmlDocCopyNodeList.

  </details>

  **C implementation:** [tree.c:4199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-4199)

  Source: [tree.c:4190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-4190) · [tree.h:1099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1099) · [LMX adapter: document.lm2:118734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118734)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cbfff7a2776f7d24).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCopyProp`](../../docs/core_catalog/bindings/document.lm2#L113223)

  Create a copy of the attribute. This function sets the parent pointer of the copy to `target` but doesn't set the attribute on the target element. Users should consider to set the attribute by calling #xmlAddChild afterwards or reset the parent pointer to NULL.

  **Result:** the copied attribute or NULL if a memory allocation
  failed.

  **Call shape [`xmlCopyProp`](../../docs/core_catalog/bindings/document.lm2#L113223):**

  ```lm2
  document\xml\libxml2\xmlCopyProp(input_target input_cur)
  ```

  **C implementation:** [tree.c:3792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-3792)

  Source: [tree.c:3779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-3779) · [tree.h:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1020) · [LMX adapter: document.lm2:113212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113212)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a1a3aab78f856a88).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCopyPropList`](../../docs/core_catalog/bindings/document.lm2#L113232)

  Create a copy of an attribute list. This function sets the parent pointers of the copied attributes to `target` but doesn't set the attributes on the target element.

  **Result:** the head of the copied list or NULL if a memory
  allocation failed.

  **Call shape [`xmlCopyPropList`](../../docs/core_catalog/bindings/document.lm2#L113232):**

  ```lm2
  document\xml\libxml2\xmlCopyPropList(input_target input_cur)
  ```

  **C implementation:** [tree.c:3807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-3807)

  Source: [tree.c:3796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-3796) · [tree.h:1023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1023) · [LMX adapter: document.lm2:113212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113212)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_decbb92826787090).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeDoc`](../../docs/core_catalog/bindings/document.lm2#L118306)

  Free a document including all children and associated DTDs.

  **Call shape [`xmlFreeDoc`](../../docs/core_catalog/bindings/document.lm2#L118306):**

  ```lm2
  document\xml\libxml2\xmlFreeDoc(input_cur)
  ```

  **C implementation:** [tree.c:923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-923)

  Source: [tree.c:917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-917) · [tree.h:996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-996) · [LMX adapter: document.lm2:118301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118301)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_58eee0b058b54235).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeNode`](../../docs/core_catalog/bindings/document.lm2#L118705)

  Free a node including all the children.

  **Call shape [`xmlFreeNode`](../../docs/core_catalog/bindings/document.lm2#L118705):**

  ```lm2
  document\xml\libxml2\xmlFreeNode(input_cur)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This doesn't unlink the node from the tree. Call #xmlUnlinkNode first
  unless `cur` is a root node.

  </details>

  **C implementation:** [tree.c:3418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-3418)

  Source: [tree.c:3409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-3409) · [tree.h:1168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1168) · [LMX adapter: document.lm2:118700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118700)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cf6bdbf4393c2e37).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeNodeList`](../../docs/core_catalog/bindings/document.lm2#L118711)

  Free a node list including all children.

  **Call shape [`xmlFreeNodeList`](../../docs/core_catalog/bindings/document.lm2#L118711):**

  ```lm2
  document\xml\libxml2\xmlFreeNodeList(input_cur)
  ```

  **C implementation:** [tree.c:3328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-3328)

  Source: [tree.c:3322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-3322) · [tree.h:1166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1166) · [LMX adapter: document.lm2:118700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118700)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_210620a1046dbd97).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeNs`](../../docs/core_catalog/bindings/document.lm2#L118878)

  Free an xmlNs object.

  **Call shape [`xmlFreeNs`](../../docs/core_catalog/bindings/document.lm2#L118878):**

  ```lm2
  document\xml\libxml2\xmlFreeNs(input_cur)
  ```

  **C implementation:** [tree.c:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-595)

  Source: [tree.c:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-589) · [tree.h:990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-990) · [LMX adapter: document.lm2:118873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118873)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fa34eab07bf93660).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeNsList`](../../docs/core_catalog/bindings/document.lm2#L118884)

  Free a list of xmlNs objects.

  **Call shape [`xmlFreeNsList`](../../docs/core_catalog/bindings/document.lm2#L118884):**

  ```lm2
  document\xml\libxml2\xmlFreeNsList(input_cur)
  ```

  **C implementation:** [tree.c:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-610)

  Source: [tree.c:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-604) · [tree.h:992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-992) · [LMX adapter: document.lm2:118873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118873)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_810a66e05e377a6c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreeProp`](../../docs/core_catalog/bindings/document.lm2#L118044)

  Free an attribute including all children.

  **Call shape [`xmlFreeProp`](../../docs/core_catalog/bindings/document.lm2#L118044):**

  ```lm2
  document\xml\libxml2\xmlFreeProp(input_cur)
  ```

  **C implementation:** [tree.c:1684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-1684)

  Source: [tree.c:1678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-1678) · [tree.h:1018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1018) · [LMX adapter: document.lm2:118039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118039)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7c60e24626d7b66a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFreePropList`](../../docs/core_catalog/bindings/document.lm2#L118050)

  Free an attribute list including all children.

  **Call shape [`xmlFreePropList`](../../docs/core_catalog/bindings/document.lm2#L118050):**

  ```lm2
  document\xml\libxml2\xmlFreePropList(input_cur)
  ```

  **C implementation:** [tree.c:1668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-1668)

  Source: [tree.c:1662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-1662) · [tree.h:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1016) · [LMX adapter: document.lm2:118039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118039)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fc5fa3e0cde695c5).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewCDataBlock`](../../docs/core_catalog/bindings/document.lm2#L111690)

  Create a CDATA section node.

  **Result:** a pointer to the new node object or NULL if a memory
  allocation failed.

  **Call shape [`xmlNewCDataBlock`](../../docs/core_catalog/bindings/document.lm2#L111690):**

  ```lm2
  document\xml\libxml2\xmlNewCDataBlock(input_doc input_content input_len)
  ```

  **C implementation:** [tree.c:2380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-2380)

  Source: [tree.c:2370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-2370) · [tree.h:1079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1079) · [LMX adapter: document.lm2:111679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111679)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_643fd01d692fad97).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewCharRef`](../../docs/core_catalog/bindings/document.lm2#L111674)

  Create an empty entity reference node.

  **Result:** a pointer to the new node object or NULL if arguments are
  invalid or a memory allocation failed.

  **Call shape [`xmlNewCharRef`](../../docs/core_catalog/bindings/document.lm2#L111674):**

  ```lm2
  document\xml\libxml2\xmlNewCharRef(input_doc input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function is MISNAMED. It doesn't create a character reference
  but an entity reference.

  This function doesn't attempt to look up the entity in `doc`.

  Entity names like `&entity;` are handled as well.

  </details>

  **C implementation:** [tree.c:2175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-2175)

  Source: [tree.c:2159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-2159) · [tree.h:1083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1083) · [LMX adapter: document.lm2:111665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111665)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6910af5cb1030580).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewChild`](../../docs/core_catalog/bindings/document.lm2#L113366)

  Create a new child element and append it to a parent element.

  **Result:** a pointer to the new node object or NULL if arguments
  are invalid or a memory allocation failed.

  **Call shape [`xmlNewChild`](../../docs/core_catalog/bindings/document.lm2#L113366):**

  ```lm2
  document\xml\libxml2\xmlNewChild(input_parent input_ns input_name input_content)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `ns` is NULL, the newly created element inherits the namespace
  of the parent.

  If provided, `content` is expected to be a valid XML attribute
  value possibly containing character and entity references. Text
  and entity reference node will be added to the child element,
  see #xmlNewDocNode.

  </details>

  **C implementation:** [tree.c:2673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-2673)

  Source: [tree.c:2654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-2654) · [tree.h:1050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1050) · [LMX adapter: document.lm2:113354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113354)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_233de1a197a957ff).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewComment`](../../docs/core_catalog/bindings/document.lm2#L117459)

  Use of this function is DISCOURAGED in favor of #xmlNewDocComment.

  **Result:** a pointer to the new node object or NULL if a memory
  allocation failed.

  **Call shape [`xmlNewComment`](../../docs/core_catalog/bindings/document.lm2#L117459):**

  ```lm2
  document\xml\libxml2\xmlNewComment(input_content)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create a comment node.

  </details>

  **C implementation:** [tree.c:2342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-2342)

  Source: [tree.c:2332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-2332) · [tree.h:1077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1077) · [LMX adapter: document.lm2:117452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117452)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a4f77305ad0a6b04).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewDoc`](../../docs/core_catalog/bindings/document.lm2#L117879)

  Creates a new XML document. If version is NULL, `"1.0"` is used.

  **Result:** a new document or NULL if a memory allocation failed.

  **Call shape [`xmlNewDoc`](../../docs/core_catalog/bindings/document.lm2#L117879):**

  ```lm2
  document\xml\libxml2\xmlNewDoc(input_version)
  ```

  **C implementation:** [tree.c:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-880)

  Source: [tree.c:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-873) · [tree.h:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-994) · [LMX adapter: document.lm2:117872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117872)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_612297b875ffd79a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewDocComment`](../../docs/core_catalog/bindings/document.lm2#L111613)

  Create a comment node.

  **Result:** a pointer to the new node object or NULL if a memory
  allocation failed.

  **Call shape [`xmlNewDocComment`](../../docs/core_catalog/bindings/document.lm2#L111613):**

  ```lm2
  document\xml\libxml2\xmlNewDocComment(input_doc input_content)
  ```

  **C implementation:** [tree.c:2415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-2415)

  Source: [tree.c:2406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-2406) · [tree.h:1074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1074) · [LMX adapter: document.lm2:111604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111604)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bfc52e4f8a7ce335).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewDocFragment`](../../docs/core_catalog/bindings/document.lm2#L118328)

  Create a document fragment node.

  **Result:** a pointer to the new node object or NULL if a memory
  allocation failed.

  **Call shape [`xmlNewDocFragment`](../../docs/core_catalog/bindings/document.lm2#L118328):**

  ```lm2
  document\xml\libxml2\xmlNewDocFragment(input_doc)
  ```

  **C implementation:** [tree.c:2008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-2008)

  Source: [tree.c:2000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-2000) · [tree.h:1111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1111) · [LMX adapter: document.lm2:118321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118321)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_945ac14c1292e53b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewDocNode`](../../docs/core_catalog/bindings/document.lm2#L112209)

  Creating new nodes.

  **Result:** a pointer to the new node object or NULL if arguments are
  invalid or a memory allocation failed.

  **Call shape [`xmlNewDocNode`](../../docs/core_catalog/bindings/document.lm2#L112209):**

  ```lm2
  document\xml\libxml2\xmlNewDocNode(input_doc input_ns input_name input_content)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create an element node.

  If provided, `content` is expected to be a valid XML attribute value
  possibly containing character and entity references. Syntax errors
  and references to undeclared entities are ignored silently.
  Only references are handled, nested elements, comments or PIs are
  not. See #xmlNewDocRawNode for an alternative.

  General notes on object creation:

  Each node and all its children are associated with the same
  document. The document should be provided when creating nodes to
  avoid a performance penalty when adding the node to a document
  tree. Note that a document only owns nodes reachable from the root
  node. Unlinked subtrees must be freed manually.

  </details>

  **C implementation:** [tree.c:1899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-1899)

  Source: [tree.c:1874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-1874) · [tree.h:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1030) · [LMX adapter: document.lm2:112197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112197)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_117267ba699ea44c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewDocNodeEatName`](../../docs/core_catalog/bindings/document.lm2#L112237)

  Create an element node.

  **Result:** a pointer to the new node object or NULL if arguments are
  invalid or a memory allocation failed.

  **Call shape [`xmlNewDocNodeEatName`](../../docs/core_catalog/bindings/document.lm2#L112237):**

  ```lm2
  document\xml\libxml2\xmlNewDocNodeEatName(input_doc input_ns input_name input_content)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Like #xmlNewDocNode, but the `name` string will be used directly
  without making a copy. Takes ownership of `name` which will also
  be freed on error.

  </details>

  **C implementation:** [tree.c:1943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-1943)

  Source: [tree.c:1928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-1928) · [tree.h:1039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1039) · [LMX adapter: document.lm2:112224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112224)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_623c92447acb685b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewDocPI`](../../docs/core_catalog/bindings/document.lm2#L111758)

  Create a processing instruction object.

  **Result:** a pointer to the new node object or NULL if arguments are
  invalid or a memory allocation failed.

  **Call shape [`xmlNewDocPI`](../../docs/core_catalog/bindings/document.lm2#L111758):**

  ```lm2
  document\xml\libxml2\xmlNewDocPI(input_doc input_name input_content)
  ```

  **C implementation:** [tree.c:1753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-1753)

  Source: [tree.c:1743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-1743) · [tree.h:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1060) · [LMX adapter: document.lm2:111748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111748)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_aa7c61aad075ca7d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewDocProp`](../../docs/core_catalog/bindings/document.lm2#L111772)

  Create an attribute node.

  **Result:** a pointer to the attribute or NULL if arguments are invalid
  or a memory allocation failed.

  **Call shape [`xmlNewDocProp`](../../docs/core_catalog/bindings/document.lm2#L111772):**

  ```lm2
  document\xml\libxml2\xmlNewDocProp(input_doc input_name input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If provided, `value` is expected to be a valid XML attribute value
  possibly containing character and entity references. Syntax errors
  and references to undeclared entities are ignored silently.
  If you want to pass a raw string, see #xmlNewProp.

  </details>

  **C implementation:** [tree.c:1621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-1621)

  Source: [tree.c:1606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-1606) · [tree.h:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-998) · [LMX adapter: document.lm2:111762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111762)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8368aa78900eeb54).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewDocRawNode`](../../docs/core_catalog/bindings/document.lm2#L112219)

  Create an element node.

  **Result:** a pointer to the new node object or NULL if arguments are
  invalid or a memory allocation failed.

  **Call shape [`xmlNewDocRawNode`](../../docs/core_catalog/bindings/document.lm2#L112219):**

  ```lm2
  document\xml\libxml2\xmlNewDocRawNode(input_doc input_ns input_name input_content)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If provided, `value` should be a raw, unescaped string.

  </details>

  **C implementation:** [tree.c:1976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-1976)

  Source: [tree.c:1963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-1963) · [tree.h:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1106) · [LMX adapter: document.lm2:112197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112197)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_026fec5d18c4ade0).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewDocText`](../../docs/core_catalog/bindings/document.lm2#L110223)

  Create a new text node.

  **Result:** a pointer to the new node object or NULL if a memory
  allocation failed.

  **Call shape [`xmlNewDocText`](../../docs/core_catalog/bindings/document.lm2#L110223):**

  ```lm2
  document\xml\libxml2\xmlNewDocText(input_doc input_content)
  ```

  **C implementation:** [tree.c:2269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-2269)

  Source: [tree.c:2260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-2260) · [tree.h:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1055) · [LMX adapter: document.lm2:110214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110214)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e3e60398fafe5fec).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewDocTextLen`](../../docs/core_catalog/bindings/document.lm2#L111699)

  Create a new text node.

  **Result:** a pointer to the new node object or NULL if a memory
  allocation failed.

  **Call shape [`xmlNewDocTextLen`](../../docs/core_catalog/bindings/document.lm2#L111699):**

  ```lm2
  document\xml\libxml2\xmlNewDocTextLen(input_doc input_content input_len)
  ```

  **C implementation:** [tree.c:2324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-2324)

  Source: [tree.c:2314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-2314) · [tree.h:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1067) · [LMX adapter: document.lm2:111679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111679)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4806befefb8d720c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewNode`](../../docs/core_catalog/bindings/document.lm2#L113408)

  Create an element node.

  **Result:** a pointer to the new node object or NULL if arguments are
  invalid or a memory allocation failed.

  **Call shape [`xmlNewNode`](../../docs/core_catalog/bindings/document.lm2#L113408):**

  ```lm2
  document\xml\libxml2\xmlNewNode(input_ns input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Use of this function is DISCOURAGED in favor of #xmlNewDocNode.

  </details>

  **C implementation:** [tree.c:1817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-1817)

  Source: [tree.c:1806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-1806) · [tree.h:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1044) · [LMX adapter: document.lm2:113399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113399)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_de4d722575bfbf6d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewNodeEatName`](../../docs/core_catalog/bindings/document.lm2#L113422)

  Create an element node.

  **Result:** a pointer to the new node object or NULL if arguments are
  invalid or a memory allocation failed.

  **Call shape [`xmlNewNodeEatName`](../../docs/core_catalog/bindings/document.lm2#L113422):**

  ```lm2
  document\xml\libxml2\xmlNewNodeEatName(input_ns input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Use of this function is DISCOURAGED in favor of #xmlNewDocNodeEatName.

  Like #xmlNewNode, but the `name` string will be used directly
  without making a copy. Takes ownership of `name` which will also
  be freed on error.

  </details>

  **C implementation:** [tree.c:1836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-1836)

  Source: [tree.c:1821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-1821) · [tree.h:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1047) · [LMX adapter: document.lm2:113413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113413)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_81da2fd7c7441b17).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewNs`](../../docs/core_catalog/bindings/document.lm2#L113184)

  Create a new namespace. For a default namespace, `prefix` should be NULL. The namespace URI in `href` is not checked. You should make sure to pass a valid URI.

  **Result:** a new namespace pointer or NULL if arguments are invalid,
  the prefix is already in use or a memory allocation failed.

  **Call shape [`xmlNewNs`](../../docs/core_catalog/bindings/document.lm2#L113184):**

  ```lm2
  document\xml\libxml2\xmlNewNs(input_node input_href input_prefix)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `node` is provided, it must be an element node. The namespace will
  be appended to the node's namespace declarations. It is an error if
  the node already has a definition for the prefix or default
  namespace.

  </details>

  **C implementation:** [tree.c:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-517)

  Source: [tree.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-500) · [tree.h:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-986) · [LMX adapter: document.lm2:113172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113172)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_85ce1f72e8fc56ca).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewNsProp`](../../docs/core_catalog/bindings/document.lm2#L113340)

  Create an attribute node.

  **Result:** a pointer to the attribute or NULL if arguments are invalid
  or a memory allocation failed.

  **Call shape [`xmlNewNsProp`](../../docs/core_catalog/bindings/document.lm2#L113340):**

  ```lm2
  document\xml\libxml2\xmlNewNsProp(input_node input_ns input_name input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If provided, `value` should be a raw, unescaped string.

  If `node` is provided, the created attribute will be appended without
  checking for duplicate names. It is an error if `node` is not an
  element.

  </details>

  **C implementation:** [tree.c:1571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-1571)

  Source: [tree.c:1554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-1554) · [tree.h:1006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1006) · [LMX adapter: document.lm2:113328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113328)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4ae9c86d7615a1b5).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewNsPropEatName`](../../docs/core_catalog/bindings/document.lm2#L113394)

  Create an attribute node.

  **Result:** a pointer to the attribute or NULL if arguments are invalid
  or a memory allocation failed.

  **Call shape [`xmlNewNsPropEatName`](../../docs/core_catalog/bindings/document.lm2#L113394):**

  ```lm2
  document\xml\libxml2\xmlNewNsPropEatName(input_node input_ns input_name input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Like #xmlNewNsProp, but the `name` string will be used directly
  without making a copy. Takes ownership of `name` which will also
  be freed on error.

  </details>

  **C implementation:** [tree.c:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-1596)

  Source: [tree.c:1581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-1581) · [tree.h:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1011) · [LMX adapter: document.lm2:113381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113381)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1a6ab7d1dfb54753).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewPI`](../../docs/core_catalog/bindings/document.lm2#L117533)

  Create a processing instruction node.

  **Result:** a pointer to the new node object or NULL if arguments are
  invalid or a memory allocation failed.

  **Call shape [`xmlNewPI`](../../docs/core_catalog/bindings/document.lm2#L117533):**

  ```lm2
  document\xml\libxml2\xmlNewPI(input_name input_content)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Use of this function is DISCOURAGED in favor of #xmlNewDocPI.

  </details>

  **C implementation:** [tree.c:1802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-1802)

  Source: [tree.c:1791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-1791) · [tree.h:1064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1064) · [LMX adapter: document.lm2:117525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117525)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fbca59987603ebe6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewProp`](../../docs/core_catalog/bindings/document.lm2#L113198)

  Create an attribute node.

  **Result:** a pointer to the attribute or NULL if arguments are invalid
  or a memory allocation failed.

  **Call shape [`xmlNewProp`](../../docs/core_catalog/bindings/document.lm2#L113198):**

  ```lm2
  document\xml\libxml2\xmlNewProp(input_node input_name input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If provided, `value` should be a raw, unescaped string.

  If `node` is provided, the created attribute will be appended without
  checking for duplicate names. It is an error if `node` is not an
  element.

  </details>

  **C implementation:** [tree.c:1545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-1545)

  Source: [tree.c:1529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-1529) · [tree.h:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1002) · [LMX adapter: document.lm2:113188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113188)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e591237b2c542fda).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewReference`](../../docs/core_catalog/bindings/document.lm2#L110260)

  Create a new entity reference node, linking the result with the entity in `doc` if found.

  **Result:** a pointer to the new node object or NULL if arguments are
  invalid or a memory allocation failed.

  **Call shape [`xmlNewReference`](../../docs/core_catalog/bindings/document.lm2#L110260):**

  ```lm2
  document\xml\libxml2\xmlNewReference(input_doc input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Entity names like `&entity;` are handled as well.

  </details>

  **C implementation:** [tree.c:2209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-2209)

  Source: [tree.c:2197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-2197) · [tree.h:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1086) · [LMX adapter: document.lm2:110251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110251)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7e8d4021d11e9c26).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewText`](../../docs/core_catalog/bindings/document.lm2#L117466)

  Create a text node.

  **Result:** a pointer to the new node object or NULL if a memory
  allocation failed.

  **Call shape [`xmlNewText`](../../docs/core_catalog/bindings/document.lm2#L117466):**

  ```lm2
  document\xml\libxml2\xmlNewText(input_content)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Use of this function is DISCOURAGED in favor of #xmlNewDocText.

  </details>

  **C implementation:** [tree.c:2037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-2037)

  Source: [tree.c:2027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-2027) · [tree.h:1058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1058) · [LMX adapter: document.lm2:117452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117452)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7aa8315f405f0aaa).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewTextChild`](../../docs/core_catalog/bindings/document.lm2#L113376)

  Create a new child element and append it to a parent element.

  **Result:** a pointer to the new node object or NULL if arguments
  are invalid or a memory allocation failed.

  **Call shape [`xmlNewTextChild`](../../docs/core_catalog/bindings/document.lm2#L113376):**

  ```lm2
  document\xml\libxml2\xmlNewTextChild(input_parent input_ns input_name input_content)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `ns` is NULL, the newly created element inherits the namespace
  of the parent.

  If `content` is provided, a text node will be added to the child
  element, see #xmlNewDocRawNode.

  </details>

  **C implementation:** [tree.c:2082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-2082)

  Source: [tree.c:2065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-2065) · [tree.h:1101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1101) · [LMX adapter: document.lm2:113354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113354)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4896354661031693).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNewTextLen`](../../docs/core_catalog/bindings/document.lm2#L109898)

  Create a new text node.

  **Result:** a pointer to the new node object or NULL if a memory
  allocation failed.

  **Call shape [`xmlNewTextLen`](../../docs/core_catalog/bindings/document.lm2#L109898):**

  ```lm2
  document\xml\libxml2\xmlNewTextLen(input_content input_len)
  ```

  <a id="worked-capi_9ca2a367d122b4fb"></a>
  **LMX example · `xmlNewTextLen`**

  Save the address returned by `xmlNewTextLen` and check it before accessing the data.

  ```lm2
  @document\xml\libxml2\xmlNode: address := document\xml\libxml2\xmlNewTextLen(content len)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  Use of this function is DISCOURAGED in favor of #xmlNewDocTextLen.

  </details>

  **C implementation:** [tree.c:2288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-2288)

  Source: [tree.c:2277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-2277) · [tree.h:1071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1071) · [LMX adapter: document.lm2:109889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109889)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9ca2a367d122b4fb).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Links, insertion and removal

| Arguments | Meaning and use |
| --- | --- |
| `cur`, `ctxt`, `doc`, `elem`, `node` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `parent` | A node/attribute name, text and namespace; len bounds text in bytes. Parent/target selects a new node’s location or a processing-instruction target. |
| `options`, `sourceDoc`, `destDoc`, `destParent`, `tree`, `clonedNode`, `deep`, `old` | Tree-copy/transfer source and destination, clone-result storage and copy depth. Old selects a replaced node; list supplies a node chain to append. |

- [`document\xml\xmlAddChild`](../../docs/core_catalog/bindings/document.lm2#L118798)

  Unlink `cur` and append it to the children of `parent`.

  **Result:** `cur` or a sibling if `cur` was merged. Returns NULL
  if arguments are invalid or a memory allocation failed.

  **Call shape [`xmlAddChild`](../../docs/core_catalog/bindings/document.lm2#L118798):**

  ```lm2
  document\xml\libxml2\xmlAddChild(input_parent input_cur)
  ```

  <a id="worked-capi_e810c89c2d8f8eed"></a>
  **LMX example · `xmlAddChild`**

  Save the address returned by `xmlAddChild` and check it before accessing the data.

  ```lm2
  @document\xml\libxml2\xmlNode: address := document\xml\libxml2\xmlAddChild(parent cur)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  If `cur` is a text node, it may be merged with an adjacent text
  node and freed. In this case the text node containing the merged
  content is returned.

  If `cur` is an attribute node, it is appended to the attributes of
  `parent`. If the attribute list contains an attribute with a name
  matching `cur`, the old attribute is destroyed.

  Before version 2.13, this function didn't unlink `cur` before
  moving it. Callers must unlink the node manually if it has
  siblings.

  General notes:

  Move operations like #xmlAddChild can cause element or attribute
  nodes to reference namespaces that aren't declared in one of
  their ancestors. This can lead to use-after-free errors if the
  elements containing the declarations are freed later, especially
  when moving nodes from one document to another. You should
  consider calling #xmlReconciliateNs after a move operation to
  normalize namespaces. Another option is to call
  #xmlDOMWrapAdoptNode with the target parent before moving a node.

  For the most part, move operations don't check whether the
  resulting tree structure is valid. Users must make sure that
  parent nodes only receive children of valid types. Inserted
  child nodes must never be an ancestor of the parent node to
  avoid cycles in the tree structure. In general, only
  document, document fragments, elements and attributes
  should be used as parent nodes.

  When moving a node between documents and a memory allocation
  fails, the node's content will be corrupted and it will be
  unlinked. In this case, the node must be freed manually.

  Moving DTDs between documents isn't supported.

  </details>

  **C implementation:** [tree.c:3098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-3098)

  Source: [tree.c:3052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-3052) · [tree.h:1139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1139) · [LMX adapter: document.lm2:118789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118789)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e810c89c2d8f8eed).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAddChildList`](../../docs/core_catalog/bindings/document.lm2#L118806)

  Append a node list to another node.

  **Result:** the last child or NULL in case of error.

  **Call shape [`xmlAddChildList`](../../docs/core_catalog/bindings/document.lm2#L118806):**

  ```lm2
  document\xml\libxml2\xmlAddChildList(input_parent input_cur)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  See #xmlAddChild.

  </details>

  **C implementation:** [tree.c:2987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-2987)

  Source: [tree.c:2977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-2977) · [tree.h:1142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1142) · [LMX adapter: document.lm2:118789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118789)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a3b623e67a4d18fe).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAddNextSibling`](../../docs/core_catalog/bindings/document.lm2#L118678)

  Unlinks `cur` and inserts it as next sibling after `prev`.

  **Result:** `cur` or a sibling if `cur` was merged. Returns NULL
  if arguments are invalid or a memory allocation failed.

  **Call shape [`xmlAddNextSibling`](../../docs/core_catalog/bindings/document.lm2#L118678):**

  ```lm2
  document\xml\libxml2\xmlAddNextSibling(input_cur input_elem)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Unlike #xmlAddChild this function does not merge text nodes.

  If `cur` is an attribute node, it is inserted after attribute
  `prev`. If the attribute list contains an attribute with a name
  matching `cur`, the old attribute is destroyed.

  See the notes in #xmlAddChild.

  </details>

  **C implementation:** [tree.c:2893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-2893)

  Source: [tree.c:2876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-2876) · [tree.h:1154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1154) · [LMX adapter: document.lm2:118669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118669)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3d022b4a751bace1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAddPrevSibling`](../../docs/core_catalog/bindings/document.lm2#L118687)

  Unlinks `cur` and inserts it as previous sibling before `next`.

  **Result:** `cur` or a sibling if `cur` was merged. Returns NULL
  if arguments are invalid or a memory allocation failed.

  **Call shape [`xmlAddPrevSibling`](../../docs/core_catalog/bindings/document.lm2#L118687):**

  ```lm2
  document\xml\libxml2\xmlAddPrevSibling(input_cur input_elem)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Unlike #xmlAddChild this function does not merge text nodes.

  If `cur` is an attribute node, it is inserted before attribute
  `next`. If the attribute list contains an attribute with a name
  matching `cur`, the old attribute is destroyed.

  See the notes in #xmlAddChild.

  </details>

  **C implementation:** [tree.c:2922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-2922)

  Source: [tree.c:2905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-2905) · [tree.h:1148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1148) · [LMX adapter: document.lm2:118669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118669)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8a7fc318d1ffc2d3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlAddSibling`](../../docs/core_catalog/bindings/document.lm2#L118696)

  Unlinks `cur` and inserts it as last sibling of `node`.

  **Result:** `cur` or a sibling if `cur` was merged. Returns NULL
  if arguments are invalid or a memory allocation failed.

  **Call shape [`xmlAddSibling`](../../docs/core_catalog/bindings/document.lm2#L118696):**

  ```lm2
  document\xml\libxml2\xmlAddSibling(input_cur input_elem)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `cur` is a text node, it may be merged with an adjacent text
  node and freed. In this case the text node containing the merged
  content is returned.

  If `cur` is an attribute node, it is appended to the attribute
  list containing `node`. If the attribute list contains an attribute
  with a name matching `cur`, the old attribute is destroyed.

  See the notes in #xmlAddChild.

  </details>

  **C implementation:** [tree.c:2953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-2953)

  Source: [tree.c:2934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-2934) · [tree.h:1151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1151) · [LMX adapter: document.lm2:118669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118669)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_82ef6d6387bca684).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDOMWrapAdoptNode`](../../docs/core_catalog/bindings/document.lm2#L111411)

  Fix up namespaces before moving a node.

  **Result:** 0 if the operation succeeded,
  1 if a node of unsupported type was given,
  2 if a node of not yet supported type was given and
  -1 on API/internal errors.

  **Call shape [`xmlDOMWrapAdoptNode`](../../docs/core_catalog/bindings/document.lm2#L111411):**

  ```lm2
  document\xml\libxml2\xmlDOMWrapAdoptNode(input_ctxt input_sourceDoc input_node input_destDoc input_destParent input_options)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  References of out-of scope ns-decls are remapped to point to `destDoc`:
  If `destParent` is given, then nsDef entries on element-nodes are used.
  If *no* `destParent` is given, then `destDoc->oldNs` entries are used
  This is the case when you have an unlinked node and just want to move it
  to the context of.

  If `destParent` is given, it ensures that the tree is namespace
  wellformed by creating additional ns-decls where needed.
  Note that, since prefixes of already existent ns-decls can be
  shadowed by this process, it could break QNames in attribute
  values or element content.

  NOTE: This function was not intensively tested.

  </details>

  **C implementation:** [tree.c:8760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-8760)

  Source: [tree.c:8731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-8731) · [tree.h:1441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1441) · [LMX adapter: document.lm2:111393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111393)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f431d60a2e69a6d4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDOMWrapCloneNode`](../../docs/core_catalog/bindings/document.lm2#L111388)

  **Call shape [`xmlDOMWrapCloneNode`](../../docs/core_catalog/bindings/document.lm2#L111388):**

  ```lm2
  document\xml\libxml2\xmlDOMWrapCloneNode(input_ctxt input_sourceDoc input_node input_clonedNode input_destDoc input_destParent input_deep input_options)
  ```

  **C implementation:** [tree.c:8154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-8154)

  Source: [tree.h:1453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1453) · [LMX adapter: document.lm2:111368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111368)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0a45bf50ceda98da).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDOMWrapReconcileNamespaces`](../../docs/core_catalog/bindings/document.lm2#L111426)

  **Call shape [`xmlDOMWrapReconcileNamespaces`](../../docs/core_catalog/bindings/document.lm2#L111426):**

  ```lm2
  document\xml\libxml2\xmlDOMWrapReconcileNamespaces(input_ctxt input_elem input_options)
  ```

  **C implementation:** [tree.c:7609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-7609)

  Source: [tree.h:1437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1437) · [LMX adapter: document.lm2:111416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111416)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_cf53da052fbdc93f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDOMWrapRemoveNode`](../../docs/core_catalog/bindings/document.lm2#L111363)

  **Call shape [`xmlDOMWrapRemoveNode`](../../docs/core_catalog/bindings/document.lm2#L111363):**

  ```lm2
  document\xml\libxml2\xmlDOMWrapRemoveNode(input_ctxt input_doc input_node input_options)
  ```

  **C implementation:** [tree.c:7095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-7095)

  Source: [tree.h:1448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1448) · [LMX adapter: document.lm2:111351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111351)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2d270488828b092c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlReconciliateNs`](../../docs/core_catalog/bindings/document.lm2#L112002)

  Namespace handling.

  **Result:** 0 on success or -1 in case of error.

  **Call shape [`xmlReconciliateNs`](../../docs/core_catalog/bindings/document.lm2#L112002):**

  ```lm2
  document\xml\libxml2\xmlReconciliateNs(input_doc input_tree)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function checks that all the namespaces declared within the given
  tree are properly declared. This is needed for example after copy or cut
  and then paste operations. The subtree may still hold pointers to
  namespace declarations outside the subtree or invalid/masked. As much
  as possible the function tries to reuse the existing namespaces found in
  the new environment. If not possible the new namespaces are redeclared
  on `tree` at the top of the given subtree.

  </details>

  **C implementation:** [tree.c:6003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-6003)

  Source: [tree.c:5989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-5989) · [tree.h:1316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1316) · [LMX adapter: document.lm2:111993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111993)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_154a0b6a8da96057).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlReplaceNode`](../../docs/core_catalog/bindings/document.lm2#L118767)

  Unlink the old node. If `cur` is provided, it is unlinked and inserted in place of `old`.

  **Result:** `old` or NULL if arguments are invalid or a memory
  allocation failed.

  **Call shape [`xmlReplaceNode`](../../docs/core_catalog/bindings/document.lm2#L118767):**

  ```lm2
  document\xml\libxml2\xmlReplaceNode(input_old input_cur)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It is an error if `old` has no parent.

  Unlike #xmlAddChild, this function doesn't merge text nodes or
  delete duplicate attributes.

  See the notes in #xmlAddChild.

  </details>

  **C implementation:** [tree.c:3559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-3559)

  Source: [tree.c:3542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-3542) · [tree.h:1145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1145) · [LMX adapter: document.lm2:118759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118759)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3e14a8dc91065243).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSetListDoc`](../../docs/core_catalog/bindings/document.lm2#L113247)

  Associate all subtrees in `list` with a new document.

  **Result:** 0 on success. If a memory allocation fails, returns -1.
  All subtrees will be updated on failure but some strings
  may be lost.

  **Call shape [`xmlSetListDoc`](../../docs/core_catalog/bindings/document.lm2#L113247):**

  ```lm2
  document\xml\libxml2\xmlSetListDoc(input_list input_doc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Internal function, see #xmlSetTreeDoc.

  </details>

  **C implementation:** [tree.c:2635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-2635)

  Source: [tree.c:2623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-2623) · [tree.h:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1173) · [LMX adapter: document.lm2:113237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113237)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_33d3de11931247e3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSetTreeDoc`](../../docs/core_catalog/bindings/document.lm2#L113261)

  Associate all nodes in a tree with a new document.

  **Result:** 0 on success. If a memory allocation fails, returns -1.
  The whole tree will be updated on failure but some strings
  may be lost.

  **Call shape [`xmlSetTreeDoc`](../../docs/core_catalog/bindings/document.lm2#L113261):**

  ```lm2
  document\xml\libxml2\xmlSetTreeDoc(input_tree input_doc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is an internal function which shouldn't be used. It is
  invoked by functions like #xmlAddChild, #xmlAddSibling or
  #xmlReplaceNode. `tree` must be the root node of an unlinked
  subtree.

  Also copy strings from the old document's dictionary and
  remove ID attributes from the old ID table.

  </details>

  **C implementation:** [tree.c:2587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-2587)

  Source: [tree.c:2569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-2569) · [tree.h:1170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1170) · [LMX adapter: document.lm2:113251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113251)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e58a70a53e13e6f5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlUnlinkNode`](../../docs/core_catalog/bindings/document.lm2#L118717)

  Unlink a node from its tree.

  **Call shape [`xmlUnlinkNode`](../../docs/core_catalog/bindings/document.lm2#L118717):**

  ```lm2
  document\xml\libxml2\xmlUnlinkNode(input_cur)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The node is not freed. Unless it is reinserted, it must be managed
  manually and freed eventually by calling #xmlFreeNode.

  </details>

  **C implementation:** [tree.c:3518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-3518)

  Source: [tree.c:3509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-3509) · [tree.h:1157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1157) · [LMX adapter: document.lm2:118700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118700)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e7632ec53cad426f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Attributes, namespaces and text

| Arguments | Meaning and use |
| --- | --- |
| `node`, `cur`, `doc` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `name`, `content`, `len`, `ns`, `nameSpace`, `value`, `prefix`, `href` | A node/attribute name, text and namespace; len bounds text in bytes. Parent/target selects a new node’s location or a processing-instruction target. |
| `buf`, `buffer`, `data`, `string`, `l` | A text buffer or node/data list. Walker/func traverses it, compare sets ordering, and deallocator releases list contents. |

- [`document\xml\xmlAttrSerializeTxtContent`](../../docs/core_catalog/bindings/document.lm2#L111004)

  **Call shape [`xmlAttrSerializeTxtContent`](../../docs/core_catalog/bindings/document.lm2#L111004):**

  ```lm2
  document\xml\libxml2\xmlAttrSerializeTxtContent(input_buf input_doc input_attr input_string)
  ```

  **C implementation:** [xmlsave.c:2159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fxmlsave.c&lang=en#line-2159)

  Source: [tree.h:1310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1310) · [LMX adapter: document.lm2:110994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110994)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_10b95cb24a3d620a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufContent`](../../docs/core_catalog/bindings/document.lm2#L117378)

  A few public routines for xmlBuf. As those are expected to be used mostly internally the bulk of the routines are internal in buf.h

  **Result:** the internal content or NULL in case of error

  **Call shape [`xmlBufContent`](../../docs/core_catalog/bindings/document.lm2#L117378):**

  ```lm2
  document\xml\libxml2\xmlBufContent(input_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Get pointer into buffer content.

  </details>

  **C implementation:** [buf.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-362)

  Source: [buf.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-355) · [tree.h:1560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1560) · [LMX adapter: document.lm2:117370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117370)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4a27e3ad0e5b2275).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufGetNodeContent`](../../docs/core_catalog/bindings/document.lm2#L110791)

  Append the string value of a node to `buf`. For text nodes, the string value is the text content. Otherwise, the string value is the concatenation of the string values of the node's descendants.

  **Result:** 0 in case of success and -1 in case of error.

  **Call shape [`xmlBufGetNodeContent`](../../docs/core_catalog/bindings/document.lm2#L110791):**

  ```lm2
  document\xml\libxml2\xmlBufGetNodeContent(input_buf input_cur)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Entity references are substituted.

  </details>

  **C implementation:** [tree.c:5204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-5204)

  Source: [tree.c:5191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-5191) · [tree.h:1272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1272) · [LMX adapter: document.lm2:110781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110781)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_38c358ab9c666103).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufferContent`](../../docs/core_catalog/bindings/document.lm2#L117401)

  Get pointer into buffer content.

  **Result:** the internal content

  **Call shape [`xmlBufferContent`](../../docs/core_catalog/bindings/document.lm2#L117401):**

  ```lm2
  document\xml\libxml2\xmlBufferContent(input_buf)
  ```

  **C implementation:** [buf.c:938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-938)

  Source: [buf.c:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-931) · [tree.h:1542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1542) · [LMX adapter: document.lm2:117394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117394)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c9c1519b020cc15a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufferSetAllocationScheme`](../../docs/core_catalog/bindings/document.lm2#L111146)

  **Call shape [`xmlBufferSetAllocationScheme`](../../docs/core_catalog/bindings/document.lm2#L111146):**

  ```lm2
  document\xml\libxml2\xmlBufferSetAllocationScheme(input_buf input_scheme)
  ```

  **C implementation:** [buf.c:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-780)

  Source: [tree.h:1546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1546) · [LMX adapter: document.lm2:111140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111140)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_06d777ba0c1ebf75).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBuildQName`](../../docs/core_catalog/bindings/document.lm2#L110099)

  Build a QName from prefix and local name.

  **Result:** the new string which must be freed by the caller if different from
  `memory` and `ncname` or NULL in case of error

  **Call shape [`xmlBuildQName`](../../docs/core_catalog/bindings/document.lm2#L110099):**

  ```lm2
  document\xml\libxml2\xmlBuildQName(input_ncname input_prefix input_memory input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Builds the QName `prefix:ncname` in `memory` if there is enough space
  and prefix is not NULL nor empty, otherwise allocate a new string.
  If prefix is NULL or empty it returns ncname.

  </details>

  **C implementation:** [tree.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-169)

  Source: [tree.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-154) · [tree.h:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-957) · [LMX adapter: document.lm2:110086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110086)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_31a3ba2f5777c1fb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetBufferAllocationScheme`](../../docs/core_catalog/bindings/document.lm2#L116889)

  Get the buffer allocation scheme.

  **Result:** the current allocation scheme

  **Call shape [`xmlGetBufferAllocationScheme`](../../docs/core_catalog/bindings/document.lm2#L116889):**

  ```lm2
  document\xml\libxml2\xmlGetBufferAllocationScheme()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Allocation schemes were removed.

  </details>

  **C implementation:** [buf.c:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-642)

  Source: [buf.c:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-634) · [tree.h:1499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1499) · [LMX adapter: document.lm2:116882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116882)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a1ad5f505f91d61f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetNoNsProp`](../../docs/core_catalog/bindings/document.lm2#L110424)

  Look up the value of an element's attribute.

  **Result:** the attribute value or NULL if not found or a memory allocation
  failed.

  **Call shape [`xmlGetNoNsProp`](../../docs/core_catalog/bindings/document.lm2#L110424):**

  ```lm2
  document\xml\libxml2\xmlGetNoNsProp(input_node input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Entities are substituted. The returned value must be freed by the
  caller.

  This function looks in DTD attribute declarations for \#FIXED or
  default declaration values.

  This function is similar to #xmlGetProp except it will accept only
  an attribute in no namespace.

  NOTE: This function doesn't allow to distinguish malloc failures from
  missing attributes. It's more robust to use #xmlNodeGetAttrValue.

  </details>

  **C implementation:** [tree.c:6424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-6424)

  Source: [tree.c:6403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-6403) · [tree.h:1220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1220) · [LMX adapter: document.lm2:110415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110415)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f13a976b1f496095).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetNodePath`](../../docs/core_catalog/bindings/document.lm2#L117985)

  Build a structure based Path for the given node

  **Result:** the new path or NULL in case of error. The caller must free
  the returned string

  **Call shape [`xmlGetNodePath`](../../docs/core_catalog/bindings/document.lm2#L117985):**

  ```lm2
  document\xml\libxml2\xmlGetNodePath(input_node)
  ```

  **C implementation:** [tree.c:4458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-4458)

  Source: [tree.c:4450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-4450) · [tree.h:1119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1119) · [LMX adapter: document.lm2:117978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117978)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_20fe6e352dc588d8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetNsList`](../../docs/core_catalog/bindings/document.lm2#L110319)

  Find all in-scope namespaces of a node.

  **Result:** a NULL terminated array of namespace pointers that must
  be freed by the caller or NULL if no namespaces were found or
  a memory allocation failed.

  **Call shape [`xmlGetNsList`](../../docs/core_catalog/bindings/document.lm2#L110319):**

  ```lm2
  document\xml\libxml2\xmlGetNsList(input_doc input_node)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Use #xmlGetNsListSafe for better error reporting.

  </details>

  **C implementation:** [tree.c:5590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-5590)

  Source: [tree.c:5578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-5578) · [tree.h:1191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1191) · [LMX adapter: document.lm2:110309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110309)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a080036cde7666a3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetNsListSafe`](../../docs/core_catalog/bindings/document.lm2#L110349)

  **Call shape [`xmlGetNsListSafe`](../../docs/core_catalog/bindings/document.lm2#L110349):**

  ```lm2
  document\xml\libxml2\xmlGetNsListSafe(input_doc input_node input_out)
  ```

  **C implementation:** [tree.c:5516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-5516)

  Source: [tree.h:1187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1187) · [LMX adapter: document.lm2:110339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110339)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d2b41c5357b82bf4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetNsProp`](../../docs/core_catalog/bindings/document.lm2#L110462)

  Look up the value of an element's attribute.

  **Result:** the attribute value or NULL if not found or a memory allocation
  failed.

  **Call shape [`xmlGetNsProp`](../../docs/core_catalog/bindings/document.lm2#L110462):**

  ```lm2
  document\xml\libxml2\xmlGetNsProp(input_node input_name input_nameSpace)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The attribute has to match the specified namespace. A namespace of
  NULL means that the attribute must have no namespace.

  Entities are substituted. The returned value must be freed by the
  caller.

  This function looks in DTD attribute declaration for \#FIXED or
  default declaration values.

  NOTE: This function doesn't allow to distinguish malloc failures from
  missing attributes. It's more robust to use #xmlNodeGetAttrValue.

  </details>

  **C implementation:** [tree.c:6455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-6455)

  Source: [tree.c:6433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-6433) · [tree.h:1233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1233) · [LMX adapter: document.lm2:110452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110452)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c8281eaee4990e73).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetProp`](../../docs/core_catalog/bindings/document.lm2#L110432)

  Look up the value of an element's attribute.

  **Result:** the attribute value or NULL if not found or a memory allocation
  failed.

  **Call shape [`xmlGetProp`](../../docs/core_catalog/bindings/document.lm2#L110432):**

  ```lm2
  document\xml\libxml2\xmlGetProp(input_node input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Entities are substituted. The returned value must be freed by the
  caller.

  This function looks in DTD attribute declarations for \#FIXED or
  default declaration values.

  NOTE: This function is ignores namespaces. Use #xmlGetNsProp or
  #xmlGetNoNsProp for namespace aware processing.

  NOTE: This function doesn't allow to distinguish malloc failures from
  missing attributes.

  </details>

  **C implementation:** [tree.c:6394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-6394)

  Source: [tree.c:6373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-6373) · [tree.h:1223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1223) · [LMX adapter: document.lm2:110415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110415)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_eda37b504d2f9dd3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHasNsProp`](../../docs/core_catalog/bindings/document.lm2#L110448)

  Search for an attribute of an element.

  **Result:** the attribute or the attribute declaration or NULL if
  neither was found. Also returns NULL if a memory allocation failed
  making this function unreliable.

  **Call shape [`xmlHasNsProp`](../../docs/core_catalog/bindings/document.lm2#L110448):**

  ```lm2
  document\xml\libxml2\xmlHasNsProp(input_node input_name input_nameSpace)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The attribute has to match the specified namespace. A namespace of
  NULL means that the attribute must have no namespace.

  This function also looks in DTD attribute declaration for \#FIXED or
  default declaration values.

  </details>

  **C implementation:** [tree.c:6331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-6331)

  Source: [tree.c:6314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-6314) · [tree.h:1229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1229) · [LMX adapter: document.lm2:110437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110437)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b21980932d1a9fcd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlHasProp`](../../docs/core_catalog/bindings/document.lm2#L110411)

  Search for an attribute of an element.

  **Result:** the attribute or the attribute declaration or NULL if
  neither was found. Also returns NULL if a memory allocation failed,
  making this function unreliable.

  **Call shape [`xmlHasProp`](../../docs/core_catalog/bindings/document.lm2#L110411):**

  ```lm2
  document\xml\libxml2\xmlHasProp(input_node input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function also looks in DTD attribute declaration for \#FIXED or
  default declaration values.

  </details>

  **C implementation:** [tree.c:6277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-6277)

  Source: [tree.c:6264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-6264) · [tree.h:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1226) · [LMX adapter: document.lm2:110401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110401)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3af0b5befaa7e28a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListInsert`](../../docs/core_catalog/bindings/document.lm2#L112880)

  Insert data in the ordered list at the beginning for this value

  **Result:** 0 in case of success, 1 in case of failure

  **Call shape [`xmlListInsert`](../../docs/core_catalog/bindings/document.lm2#L112880):**

  ```lm2
  document\xml\libxml2\xmlListInsert(input_l input_data)
  ```

  **C implementation:** [list.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-251)

  Source: [list.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-243) · [list.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=en#line-77) · [LMX adapter: document.lm2:112863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112863)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8bdb11ba485aaa1c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNodeAddContent`](../../docs/core_catalog/bindings/document.lm2#L113069)

  Append the extra substring to the node content.

  **Result:** 0 on success, 1 on error, -1 if a memory allocation failed.

  **Call shape [`xmlNodeAddContent`](../../docs/core_catalog/bindings/document.lm2#L113069):**

  ```lm2
  document\xml\libxml2\xmlNodeAddContent(input_cur input_content)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: In contrast to #xmlNodeSetContent, `content` is supposed
  to be raw text, so unescaped XML special chars are allowed, entity
  references are not supported.

  This doesn't work on attributes before version 2.15.

  </details>

  **C implementation:** [tree.c:5468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-5468)

  Source: [tree.c:5454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-5454) · [tree.h:1259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1259) · [LMX adapter: document.lm2:113060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113060)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bc0583d9d7c5b24a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNodeAddContentLen`](../../docs/core_catalog/bindings/document.lm2#L113143)

  Append the extra substring to the node content.

  **Result:** 0 on success, 1 on error, -1 if a memory allocation failed.

  **Call shape [`xmlNodeAddContentLen`](../../docs/core_catalog/bindings/document.lm2#L113143):**

  ```lm2
  document\xml\libxml2\xmlNodeAddContentLen(input_cur input_content input_len)
  ```

  <a id="worked-capi_c1a29d6c5171b1e0"></a>
  **LMX example · `xmlNodeAddContentLen`**

  Check whether `xmlNodeAddContentLen` succeeded.

  ```lm2
  int:
      status := document\xml\libxml2\xmlNodeAddContentLen(cur content len)
      succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  <details>
  <summary>Details from the library documentation</summary>

  NOTE: In contrast to #xmlNodeSetContentLen, `content` is supposed
  to be raw text, so unescaped XML special chars are allowed, entity
  references are not supported.

  This doesn't work on attributes before version 2.15.

  </details>

  **C implementation:** [tree.c:5419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-5419)

  Source: [tree.c:5404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-5404) · [tree.h:1262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1262) · [LMX adapter: document.lm2:113132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113132)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c1a29d6c5171b1e0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNodeBufGetContent`](../../docs/core_catalog/bindings/document.lm2#L110949)

  Append the string value of a node to `buffer`. For text nodes, the string value is the text content. Otherwise, the string value is the concatenation of the string values of the node's descendants.

  **Result:** 0 in case of success and -1 in case of error.

  **Call shape [`xmlNodeBufGetContent`](../../docs/core_catalog/bindings/document.lm2#L110949):**

  ```lm2
  document\xml\libxml2\xmlNodeBufGetContent(input_buffer input_cur)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Entity references are substituted.

  </details>

  **C implementation:** [tree.c:5111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-5111)

  Source: [tree.c:5098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-5098) · [tree.h:1269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1269) · [LMX adapter: document.lm2:110939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110939)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e27155650db86d27).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNodeGetBase`](../../docs/core_catalog/bindings/document.lm2#L110305)

  See #xmlNodeGetBaseSafe. This function doesn't allow to distinguish memory allocation failures from a non-existing base.

  **Result:** a pointer to the base URL, or NULL if not found
  It's up to the caller to free the memory with #xmlFree.

  **Call shape [`xmlNodeGetBase`](../../docs/core_catalog/bindings/document.lm2#L110305):**

  ```lm2
  document\xml\libxml2\xmlNodeGetBase(input_doc input_cur)
  ```

  **C implementation:** [tree.c:5091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-5091)

  Source: [tree.c:5081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-5081) · [tree.h:1290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1290) · [LMX adapter: document.lm2:110295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110295)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_68bf15bda58e9a97).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNodeGetBaseSafe`](../../docs/core_catalog/bindings/document.lm2#L110368)

  Searches for the base URI. The code should work on both XML and HTML document even if base mechanisms are completely different. It returns the base as defined in RFC 2396 sections "5.1.1. Base URI within Document Content" and "5.1.2. Base URI from the Encapsulating Entity". However it does not return the document base (5.1.3), use `doc->URL` in this case.

  **Result:** 0 in case of success, 1 if a URI or argument is invalid, -1 if a
  memory allocation failed.

  **Call shape [`xmlNodeGetBaseSafe`](../../docs/core_catalog/bindings/document.lm2#L110368):**

  ```lm2
  document\xml\libxml2\xmlNodeGetBaseSafe(input_doc input_cur input_baseOut)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: 2.13.0

  </details>

  **C implementation:** [tree.c:4982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-4982)

  Source: [tree.c:4965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-4965) · [tree.h:1286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1286) · [LMX adapter: document.lm2:110354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110354)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3ddc52ad64555798).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNodeGetContent`](../../docs/core_catalog/bindings/document.lm2#L117937)

  Returns the string value of a node. For text nodes, the string value is the text content. Otherwise, the string value is the concatenation of the string values of the node's descendants.

  **Result:** a new string or NULL if arguments are invalid or a
  memory allocation failed.

  **Call shape [`xmlNodeGetContent`](../../docs/core_catalog/bindings/document.lm2#L117937):**

  ```lm2
  document\xml\libxml2\xmlNodeGetContent(input_cur)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Entity references are substituted.

  It's up to the caller to free the result with #xmlFree.

  </details>

  **C implementation:** [tree.c:5257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-5257)

  Source: [tree.c:5243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-5243) · [tree.h:1266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1266) · [LMX adapter: document.lm2:117929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117929)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_207febc115002191).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNodeGetLang`](../../docs/core_catalog/bindings/document.lm2#L117945)

  Find the `xml:lang` of a node.

  **Result:** a pointer to the lang value, or NULL if not found
  It's up to the caller to free the memory with #xmlFree.

  **Call shape [`xmlNodeGetLang`](../../docs/core_catalog/bindings/document.lm2#L117945):**

  ```lm2
  document\xml\libxml2\xmlNodeGetLang(input_cur)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Look up the value of the `xml:lang` attribute or the one carried
  by the nearest ancestor.

  </details>

  **C implementation:** [tree.c:4771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-4771)

  Source: [tree.c:4760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-4760) · [tree.h:1276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1276) · [LMX adapter: document.lm2:117929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117929)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9652c9315852e7e5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNodeGetSpacePreserve`](../../docs/core_catalog/bindings/document.lm2#L117925)

  Find the `xml:space` of a node.

  **Result:** -1 if xml:space is not inherited, 0 if "default", 1 if "preserve"

  **Call shape [`xmlNodeGetSpacePreserve`](../../docs/core_catalog/bindings/document.lm2#L117925):**

  ```lm2
  document\xml\libxml2\xmlNodeGetSpacePreserve(input_cur)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Look up the value of the `xml:space` attribute or the one carried
  by the nearest ancestor.

  </details>

  **C implementation:** [tree.c:4837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-4837)

  Source: [tree.c:4827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-4827) · [tree.h:1278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1278) · [LMX adapter: document.lm2:117918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117918)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b0e69b27be3bec73).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNodeIsText`](../../docs/core_catalog/bindings/document.lm2#L117963)

  Check whether the node is a text node.

  **Result:** 1 if yes, 0 if no

  **Call shape [`xmlNodeIsText`](../../docs/core_catalog/bindings/document.lm2#L117963):**

  ```lm2
  document\xml\libxml2\xmlNodeIsText(input_node)
  ```

  **C implementation:** [tree.c:6620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-6620)

  Source: [tree.c:6613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-6613) · [tree.h:1125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1125) · [LMX adapter: document.lm2:117949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117949)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d34cc029fb98d2ef).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNodeSetBase`](../../docs/core_catalog/bindings/document.lm2#L113114)

  Set (or reset) the base URI of a node, i.e. the value of the `xml:base` attribute.

  **Result:** 0 on success, -1 on error.

  **Call shape [`xmlNodeSetBase`](../../docs/core_catalog/bindings/document.lm2#L113114):**

  ```lm2
  document\xml\libxml2\xmlNodeSetBase(input_cur input_uri)
  ```

  **C implementation:** [tree.c:4921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-4921)

  Source: [tree.c:4912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-4912) · [tree.h:1293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1293) · [LMX adapter: document.lm2:113105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113105)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c788e92078ff3b15).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNodeSetContent`](../../docs/core_catalog/bindings/document.lm2#L113077)

  Replace the text content of a node.

  **Result:** 0 on success, 1 on error, -1 if a memory allocation failed.

  **Call shape [`xmlNodeSetContent`](../../docs/core_catalog/bindings/document.lm2#L113077):**

  ```lm2
  document\xml\libxml2\xmlNodeSetContent(input_cur input_content)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Sets the raw text content of text, CDATA, comment or PI nodes.

  For element and attribute nodes, removes all children and
  replaces them by parsing `content` which is expected to be a
  valid XML attribute value possibly containing character and
  entity references. Syntax errors and references to undeclared
  entities are ignored silently. Unfortunately, there isn't an
  API to pass raw content directly. An inefficient work-around
  is to escape the content with #xmlEncodeSpecialChars before
  passing it. A better trick is clearing the old content
  with `xmlNodeSetContent(node, NULL)` first and then calling
  `xmlNodeAddContent(node, content)`. Unlike this function,
  #xmlNodeAddContent accepts raw text.

  </details>

  **C implementation:** [tree.c:5387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-5387)

  Source: [tree.c:5365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-5365) · [tree.h:1252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1252) · [LMX adapter: document.lm2:113060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113060)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_24e421ca2ac13082).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNodeSetContentLen`](../../docs/core_catalog/bindings/document.lm2#L113152)

  See #xmlNodeSetContent.

  **Result:** 0 on success, 1 on error, -1 if a memory allocation failed.

  **Call shape [`xmlNodeSetContentLen`](../../docs/core_catalog/bindings/document.lm2#L113152):**

  ```lm2
  document\xml\libxml2\xmlNodeSetContentLen(input_cur input_content input_len)
  ```

  **C implementation:** [tree.c:5400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-5400)

  Source: [tree.c:5391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-5391) · [tree.h:1255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1255) · [LMX adapter: document.lm2:113132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113132)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4e56e5d873457238).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNodeSetLang`](../../docs/core_catalog/bindings/document.lm2#L113090)

  Set the `xml:lang` attribute of a node.

  **Result:** 0 on success, 1 if arguments are invalid, -1 if a
  memory allocation failed.

  **Call shape [`xmlNodeSetLang`](../../docs/core_catalog/bindings/document.lm2#L113090):**

  ```lm2
  document\xml\libxml2\xmlNodeSetLang(input_cur input_lang)
  ```

  **C implementation:** [tree.c:4742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-4742)

  Source: [tree.c:4733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-4733) · [tree.h:1280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1280) · [LMX adapter: document.lm2:113081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113081)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4874c81071585da8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNodeSetName`](../../docs/core_catalog/bindings/document.lm2#L113101)

  Set (or reset) the name of a node.

  **Call shape [`xmlNodeSetName`](../../docs/core_catalog/bindings/document.lm2#L113101):**

  ```lm2
  document\xml\libxml2\xmlNodeSetName(input_cur input_name)
  ```

  **C implementation:** [tree.c:4874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-4874)

  Source: [tree.c:4867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-4867) · [tree.h:1136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1136) · [LMX adapter: document.lm2:113094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113094)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8aa0507e42beaf94).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNodeSetSpacePreserve`](../../docs/core_catalog/bindings/document.lm2#L113012)

  Set the `xml:space` attribute of a node.

  **Result:** 0 on success, 1 if arguments are invalid, -1 if a
  memory allocation failed.

  **Call shape [`xmlNodeSetSpacePreserve`](../../docs/core_catalog/bindings/document.lm2#L113012):**

  ```lm2
  document\xml\libxml2\xmlNodeSetSpacePreserve(input_cur input_val)
  ```

  **C implementation:** [tree.c:4802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-4802)

  Source: [tree.c:4793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-4793) · [tree.h:1283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1283) · [LMX adapter: document.lm2:113003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113003)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_983d8bc87ba74f8c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNormalizeWindowsPath`](../../docs/core_catalog/bindings/document.lm2#L117565)

  **Result:** a copy of path.

  **Call shape [`xmlNormalizeWindowsPath`](../../docs/core_catalog/bindings/document.lm2#L117565):**

  ```lm2
  document\xml\libxml2\xmlNormalizeWindowsPath(input_path)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: This never really worked.

  </details>

  **C implementation:** [xmlIO.c:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-620)

  Source: [xmlIO.c:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FxmlIO.c&lang=en#line-613) · [xmlIO.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FxmlIO.h&lang=en#line-333) · [LMX adapter: document.lm2:117559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117559)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a0931b0b4a8b8168).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRemoveProp`](../../docs/core_catalog/bindings/document.lm2#L118035)

  Removing content.

  **Result:** 0 on success or -1 if the attribute was not found or
  arguments are invalid.

  **Call shape [`xmlRemoveProp`](../../docs/core_catalog/bindings/document.lm2#L118035):**

  ```lm2
  document\xml\libxml2\xmlRemoveProp(input_cur)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Unlink and free an attribute including all children.

  Note this doesn't work for namespace declarations.

  The attribute must have a non-NULL parent pointer.

  </details>

  **C implementation:** [tree.c:1714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-1714)

  Source: [tree.c:1702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-1702) · [tree.h:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1296) · [LMX adapter: document.lm2:118028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118028)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5887a685a9d9afe4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSearchNs`](../../docs/core_catalog/bindings/document.lm2#L112126)

  Namespaces.

  **Call shape [`xmlSearchNs`](../../docs/core_catalog/bindings/document.lm2#L112126):**

  ```lm2
  document\xml\libxml2\xmlSearchNs(input_doc input_node input_nameSpace)
  ```

  **C implementation:** [tree.c:5743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-5743)

  Source: [tree.h:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1175) · [LMX adapter: document.lm2:112116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112116) · [tree.h:1179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1179) · [LMX adapter: document.lm2:112116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112116)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0d30f49e006b02e6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSearchNsByHref`](../../docs/core_catalog/bindings/document.lm2#L112112)

  **Call shape [`xmlSearchNsByHref`](../../docs/core_catalog/bindings/document.lm2#L112112):**

  ```lm2
  document\xml\libxml2\xmlSearchNsByHref(input_doc input_node input_href)
  ```

  **C implementation:** [tree.c:5892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-5892)

  Source: [tree.h:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1183) · [LMX adapter: document.lm2:112103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112103)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9b55b33478962373).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSetBufferAllocationScheme`](../../docs/core_catalog/bindings/document.lm2#L120516)

  Handling Buffers, the old ones see `xmlBuf` for the new ones.

  **Call shape [`xmlSetBufferAllocationScheme`](../../docs/core_catalog/bindings/document.lm2#L120516):**

  ```lm2
  document\xml\libxml2\xmlSetBufferAllocationScheme(input_scheme)
  ```

  **C implementation:** [buf.c:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-631)

  Source: [tree.h:1490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1490) · [LMX adapter: document.lm2:120510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120510) · [tree.h:1496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1496) · [LMX adapter: document.lm2:120510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120510)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1823b9ed6107343a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSetNs`](../../docs/core_catalog/bindings/document.lm2#L113307)

  Set the namespace of an element or attribute node. Passing a NULL namespace unsets the namespace.

  **Call shape [`xmlSetNs`](../../docs/core_catalog/bindings/document.lm2#L113307):**

  ```lm2
  document\xml\libxml2\xmlSetNs(input_node input_ns)
  ```

  **C implementation:** [tree.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-580)

  Source: [tree.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-572) · [tree.h:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1195) · [LMX adapter: document.lm2:113300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113300)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a7edda7f0eedad58).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSetNsProp`](../../docs/core_catalog/bindings/document.lm2#L113350)

  Set (or reset) an element's attribute.

  **Result:** the attribute pointer.

  **Call shape [`xmlSetNsProp`](../../docs/core_catalog/bindings/document.lm2#L113350):**

  ```lm2
  document\xml\libxml2\xmlSetNsProp(input_node input_ns input_name input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The namespace must be in scope.

  </details>

  **C implementation:** [tree.c:6556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-6556)

  Source: [tree.c:6544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-6544) · [tree.h:1210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1210) · [LMX adapter: document.lm2:113328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113328)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_255eeb24fa1a7c95).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSetProp`](../../docs/core_catalog/bindings/document.lm2#L113207)

  Changing the content.

  **Result:** the attribute pointer.

  **Call shape [`xmlSetProp`](../../docs/core_catalog/bindings/document.lm2#L113207):**

  ```lm2
  document\xml\libxml2\xmlSetProp(input_node input_name input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set (or reset) an element's attribute. If `name` has a prefix,
  the corresponding namespace will be used. It is an error if
  there's no such binding for the prefix in scope.

  </details>

  **C implementation:** [tree.c:6516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-6516)

  Source: [tree.c:6505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-6505) · [tree.h:1202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1202) · [LMX adapter: document.lm2:113188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113188)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bfed8d67ea5aea2a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSplitQName2`](../../docs/core_catalog/bindings/document.lm2#L110129)

  Parse an XML qualified name.

  **Result:** NULL if the name doesn't have a prefix. Otherwise, returns the
  local part, and prefix is updated to get the Prefix. Both the return value
  and the prefix must be freed by the caller.

  **Call shape [`xmlSplitQName2`](../../docs/core_catalog/bindings/document.lm2#L110129):**

  ```lm2
  document\xml\libxml2\xmlSplitQName2(input_name input_prefix)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: This function doesn't report malloc failures.

  [NS 5] QName ::= (Prefix ':')? LocalPart

  [NS 6] Prefix ::= NCName

  [NS 7] LocalPart ::= NCName

  </details>

  **C implementation:** [tree.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-220)

  Source: [tree.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-202) · [tree.h:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-962) · [LMX adapter: document.lm2:110119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110119)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_eac9586dfbb34768).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSplitQName3`](../../docs/core_catalog/bindings/document.lm2#L110114)

  Parse an XML qualified name.

  **Result:** NULL if it is not a Qualified Name, otherwise, update len
  with the length in byte of the prefix and return a pointer
  to the start of the name without the prefix

  **Call shape [`xmlSplitQName3`](../../docs/core_catalog/bindings/document.lm2#L110114):**

  ```lm2
  document\xml\libxml2\xmlSplitQName3(input_name input_len)
  ```

  **C implementation:** [tree.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-268)

  Source: [tree.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-257) · [tree.h:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-965) · [LMX adapter: document.lm2:110104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110104)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c75fcd53c857967b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextConcat`](../../docs/core_catalog/bindings/document.lm2#L113167)

  Concat the given string at the end of the existing node content.

  **Result:** -1 in case of error, 0 otherwise

  **Call shape [`xmlTextConcat`](../../docs/core_catalog/bindings/document.lm2#L113167):**

  ```lm2
  document\xml\libxml2\xmlTextConcat(input_node input_content input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `len` is -1, the string length will be calculated.

  </details>

  **C implementation:** [tree.c:6664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-6664)

  Source: [tree.c:6652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-6652) · [tree.h:1162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1162) · [LMX adapter: document.lm2:113156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113156)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a324026620d48ad4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlTextMerge`](../../docs/core_catalog/bindings/document.lm2#L118730)

  Merge the second text node into the first. If `first` is NULL, `second` is returned. Otherwise, the second node is unlinked and freed.

  **Result:** the first text node augmented or NULL in case of error.

  **Call shape [`xmlTextMerge`](../../docs/core_catalog/bindings/document.lm2#L118730):**

  ```lm2
  document\xml\libxml2\xmlTextMerge(input_first input_second)
  ```

  **C implementation:** [tree.c:5482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-5482)

  Source: [tree.c:5472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-5472) · [tree.h:1159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1159) · [LMX adapter: document.lm2:118721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118721)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2da667415b690500).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlUnsetNsProp`](../../docs/core_catalog/bindings/document.lm2#L113323)

  Remove an attribute of an element.

  **Result:** 0 if successful, -1 if not found

  **Call shape [`xmlUnsetNsProp`](../../docs/core_catalog/bindings/document.lm2#L113323):**

  ```lm2
  document\xml\libxml2\xmlUnsetNsProp(input_node input_ns input_name)
  ```

  **C implementation:** [tree.c:6493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-6493)

  Source: [tree.c:6484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-6484) · [tree.h:1302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1302) · [LMX adapter: document.lm2:113312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113312)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6345106a7104f26b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlUnsetProp`](../../docs/core_catalog/bindings/document.lm2#L113127)

  Remove an attribute of an element. This handles only attributes in no namespace.

  **Result:** 0 if successful, -1 if not found

  **Call shape [`xmlUnsetProp`](../../docs/core_catalog/bindings/document.lm2#L113127):**

  ```lm2
  document\xml\libxml2\xmlUnsetProp(input_node input_name)
  ```

  **C implementation:** [tree.c:6473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-6473)

  Source: [tree.c:6464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-6464) · [tree.h:1306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1306) · [LMX adapter: document.lm2:113118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113118)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_125e676b0fff5e90).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

### Lists, buffers and tree information

| Arguments | Meaning and use |
| --- | --- |
| `doc`, `node`, `cur`, `elem` | A processing context, reader/writer or the document/node acted on. The context retains settings and state between calls. |
| `len`, `parent`, `name` | A node/attribute name, text and namespace; len bounds text in bytes. Parent/target selects a new node’s location or a processing-instruction target. |
| `l`, `buf`, `data`, `str`, `func`, `size`, `string`, `list` | A text buffer or node/data list. Walker/func traverses it, compare sets ordering, and deallocator releases list contents. |

- [`document\xml\xml_empty_elem`](../../docs/core_catalog/bindings/document.lm2#L107227)

  empty XML element

  **Result:** the string that was stored in the XML element

  **Call shape [`apr_xml_empty_elem`](../../docs/core_catalog/bindings/document.lm2#L107227):**

  ```lm2
  document\xml\apr_util\xml_empty_elem(input_p input_elem)
  ```

  **C implementation:** [apr_xml.c:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=en#line-976)

  Source: [apr_xml.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=en#line-298) · [LMX adapter: document.lm2:107218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107218) · [apr_xml.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=en#line-304) · [LMX adapter: document.lm2:107218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107218)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_e46d889bb6962659).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`document\xml\xmlBufEnd`](../../docs/core_catalog/bindings/document.lm2#L118135)

  Return a pointer to the end of the buffer content.

  **Result:** the end of the internal content or NULL in case of error

  **Call shape [`xmlBufEnd`](../../docs/core_catalog/bindings/document.lm2#L118135):**

  ```lm2
  document\xml\libxml2\xmlBufEnd(input_buf)
  ```

  **C implementation:** [buf.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-377)

  Source: [buf.c:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-370) · [tree.h:1565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1565) · [LMX adapter: document.lm2:118128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118128)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_37fe281ae9d9b916).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufShrink`](../../docs/core_catalog/bindings/document.lm2#L110824)

  Discard bytes at the start of a buffer.

  **Result:** the number of bytes removed or 0 in case of failure

  **Call shape [`xmlBufShrink`](../../docs/core_catalog/bindings/document.lm2#L110824):**

  ```lm2
  document\xml\libxml2\xmlBufShrink(input_buf input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NOTE that the return value differs from #xmlBufferShrink
  as it will return 0 on error instead of -1 due to size_t being
  used as the return type.

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [buf.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-245)

  Source: [buf.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-231) · [tree.h:1567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1567) · [LMX adapter: document.lm2:110815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110815)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9fe41b7e9098ea75).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufUse`](../../docs/core_catalog/bindings/document.lm2#L118146)

  Return the size of the buffer content.

  **Result:** size of buffer content in bytes

  **Call shape [`xmlBufUse`](../../docs/core_catalog/bindings/document.lm2#L118146):**

  ```lm2
  document\xml\libxml2\xmlBufUse(input_buf)
  ```

  **C implementation:** [buf.c:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-413)

  Source: [buf.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-406) · [tree.h:1566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1566) · [LMX adapter: document.lm2:118139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118139)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ac33e5f686318138).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufferAdd`](../../docs/core_catalog/bindings/document.lm2#L110925)

  Append bytes to a buffer.

  **Result:** an xmlParserErrors code.

  **Call shape [`xmlBufferAdd`](../../docs/core_catalog/bindings/document.lm2#L110925):**

  ```lm2
  document\xml\libxml2\xmlBufferAdd(input_buf input_str input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `len` is -1, `str` is assumed to be zero-terminated.

  </details>

  **C implementation:** [buf.c:995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-995)

  Source: [buf.c:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-984) · [tree.h:1518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1518) · [LMX adapter: document.lm2:110914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110914)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3fce3b12059354f7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufferAddHead`](../../docs/core_catalog/bindings/document.lm2#L110934)

  Prepend bytes to a buffer.

  **Result:** an xmlParserErrors code.

  **Call shape [`xmlBufferAddHead`](../../docs/core_catalog/bindings/document.lm2#L110934):**

  ```lm2
  document\xml\libxml2\xmlBufferAddHead(input_buf input_str input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `len` is -1, `str` is assumed to be zero-terminated.

  </details>

  **C implementation:** [buf.c:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-1026)

  Source: [buf.c:1015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-1015) · [tree.h:1522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1522) · [LMX adapter: document.lm2:110914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110914)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7caff9283cb21a3f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufferCCat`](../../docs/core_catalog/bindings/document.lm2#L110838)

  Append a zero-terminated C string to a buffer.

  **Result:** an xmlParserErrors code.

  **Call shape [`xmlBufferCCat`](../../docs/core_catalog/bindings/document.lm2#L110838):**

  ```lm2
  document\xml\libxml2\xmlBufferCCat(input_buf input_str)
  ```

  **C implementation:** [buf.c:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-1090)

  Source: [buf.c:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-1082) · [tree.h:1529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1529) · [LMX adapter: document.lm2:110829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110829)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fdd9f8997ebce483).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufferCat`](../../docs/core_catalog/bindings/document.lm2#L110891)

  Append a zero-terminated string to a buffer.

  **Result:** an xmlParserErrors code.

  **Call shape [`xmlBufferCat`](../../docs/core_catalog/bindings/document.lm2#L110891):**

  ```lm2
  document\xml\libxml2\xmlBufferCat(input_buf input_str)
  ```

  **C implementation:** [buf.c:1078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-1078)

  Source: [buf.c:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-1070) · [tree.h:1526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1526) · [LMX adapter: document.lm2:110882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110882)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7cf899629239825b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufferCreate`](../../docs/core_catalog/bindings/document.lm2#L116978)

  Create a buffer.

  **Result:** the new structure.

  **Call shape [`xmlBufferCreate`](../../docs/core_catalog/bindings/document.lm2#L116978):**

  ```lm2
  document\xml\libxml2\xmlBufferCreate()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The default initial size is 256.

  </details>

  **C implementation:** [buf.c:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-654)

  Source: [buf.c:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-646) · [tree.h:1502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1502) · [LMX adapter: document.lm2:116971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116971)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_5ec3676a55289b06).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufferCreateSize`](../../docs/core_catalog/bindings/document.lm2#L120273)

  Create a buffer with an initial size.

  **Result:** the new structure.

  **Call shape [`xmlBufferCreateSize`](../../docs/core_catalog/bindings/document.lm2#L120273):**

  ```lm2
  document\xml\libxml2\xmlBufferCreateSize(input_size)
  ```

  <a id="worked-capi_35caf0a3dea541df"></a>
  **LMX example · `xmlBufferCreateSize`**

  Save the address returned by `xmlBufferCreateSize` and check it before accessing the data.

  ```lm2
  @document\xml\libxml2\xmlBuffer: address := document\xml\libxml2\xmlBufferCreateSize(size)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [buf.c:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-682)

  Source: [buf.c:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-675) · [tree.h:1504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1504) · [LMX adapter: document.lm2:120266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120266)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_35caf0a3dea541df).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufferCreateStatic`](../../docs/core_catalog/bindings/document.lm2#L109725)

  Create a static buffer.

  **Result:** a new buffer

  **Call shape [`xmlBufferCreateStatic`](../../docs/core_catalog/bindings/document.lm2#L109725):**

  ```lm2
  document\xml\libxml2\xmlBufferCreateStatic(input_mem input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The memory must be zero-terminated and not be modified for the
  lifetime of the buffer. A static buffer can't be grown, modified or
  detached, but it can be shrunk.

  </details>

  **C implementation:** [buf.c:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-758)

  Source: [buf.c:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-746) · [tree.h:1506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1506) · [LMX adapter: document.lm2:109716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109716)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_798ecfcbac03192f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufferDetach`](../../docs/core_catalog/bindings/document.lm2#L118158)

  Extract buffer content.

  **Result:** the buffer content

  **Call shape [`xmlBufferDetach`](../../docs/core_catalog/bindings/document.lm2#L118158):**

  ```lm2
  document\xml\libxml2\xmlBufferDetach(input_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Return the contents of the buffer as an `xmlChar` string,
  clearing the buffer.

  This doesn't work with static buffers as they can't be reset.

  </details>

  **C implementation:** [buf.c:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-724)

  Source: [buf.c:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-712) · [tree.h:1544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1544) · [LMX adapter: document.lm2:118151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118151)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_6d3082f9daf68cf8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufferEmpty`](../../docs/core_catalog/bindings/document.lm2#L118167)

  Empty a buffer.

  **Call shape [`xmlBufferEmpty`](../../docs/core_catalog/bindings/document.lm2#L118167):**

  ```lm2
  document\xml\libxml2\xmlBufferEmpty(input_buf)
  ```

  **C implementation:** [buf.c:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-808)

  Source: [buf.c:802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-802) · [tree.h:1540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1540) · [LMX adapter: document.lm2:118162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118162)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f94a80a391745223).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufferFree`](../../docs/core_catalog/bindings/document.lm2#L118173)

  Free a buffer.

  **Call shape [`xmlBufferFree`](../../docs/core_catalog/bindings/document.lm2#L118173):**

  ```lm2
  document\xml\libxml2\xmlBufferFree(input_buf)
  ```

  **C implementation:** [buf.c:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-790)

  Source: [buf.c:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-784) · [tree.h:1513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1513) · [LMX adapter: document.lm2:118162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118162)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_77e0e4a8d590a5da).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufferGrow`](../../docs/core_catalog/bindings/document.lm2#L111114)

  Grow a buffer.

  **Result:** the new available space or -1 in case of error

  **Call shape [`xmlBufferGrow`](../../docs/core_catalog/bindings/document.lm2#L111114):**

  ```lm2
  document\xml\libxml2\xmlBufferGrow(input_buf input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [buf.c:865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-865)

  Source: [buf.c:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-855) · [tree.h:1537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1537) · [LMX adapter: document.lm2:111105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111105)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ca9a772d45800c93).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufferLength`](../../docs/core_catalog/bindings/document.lm2#L117390)

  Get the size of the buffer content.

  **Result:** the size of the buffer content in bytes

  **Call shape [`xmlBufferLength`](../../docs/core_catalog/bindings/document.lm2#L117390):**

  ```lm2
  document\xml\libxml2\xmlBufferLength(input_buf)
  ```

  **C implementation:** [buf.c:953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-953)

  Source: [buf.c:946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-946) · [tree.h:1549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1549) · [LMX adapter: document.lm2:117383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117383)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b8bb7fb377a45fe1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufferResize`](../../docs/core_catalog/bindings/document.lm2#L111135)

  Resize a buffer to a minimum size.

  **Result:** 1 on succes, 0 in case of error

  **Call shape [`xmlBufferResize`](../../docs/core_catalog/bindings/document.lm2#L111135):**

  ```lm2
  document\xml\libxml2\xmlBufferResize(input_buf input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [buf.c:971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-971)

  Source: [buf.c:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-961) · [tree.h:1510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1510) · [LMX adapter: document.lm2:111126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111126)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c4d4505d4304f7ab).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufferShrink`](../../docs/core_catalog/bindings/document.lm2#L111122)

  Discard bytes at the start of a buffer.

  **Result:** the number of bytes removed, or -1 in case of failure.

  **Call shape [`xmlBufferShrink`](../../docs/core_catalog/bindings/document.lm2#L111122):**

  ```lm2
  document\xml\libxml2\xmlBufferShrink(input_buf input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Internal function, don't use.

  </details>

  **C implementation:** [buf.c:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-835)

  Source: [buf.c:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-825) · [tree.h:1533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1533) · [LMX adapter: document.lm2:111105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111105)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_8100bc4227b5dd4f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufferWriteCHAR`](../../docs/core_catalog/bindings/document.lm2#L110902)

  Append a zero-terminated `xmlChar` string to a buffer.

  **Call shape [`xmlBufferWriteCHAR`](../../docs/core_catalog/bindings/document.lm2#L110902):**

  ```lm2
  document\xml\libxml2\xmlBufferWriteCHAR(input_buf input_string)
  ```

  **C implementation:** [buf.c:1101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-1101)

  Source: [buf.c:1094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-1094) · [tree.h:1551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1551) · [LMX adapter: document.lm2:110895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110895)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_df1ac4c71d490c73).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufferWriteChar`](../../docs/core_catalog/bindings/document.lm2#L110849)

  Append a zero-terminated C string to a buffer.

  **Call shape [`xmlBufferWriteChar`](../../docs/core_catalog/bindings/document.lm2#L110849):**

  ```lm2
  document\xml\libxml2\xmlBufferWriteChar(input_buf input_string)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Same as #xmlBufferCCat.

  </details>

  **C implementation:** [buf.c:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-1114)

  Source: [buf.c:1105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-1105) · [tree.h:1554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1554) · [LMX adapter: document.lm2:110842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110842)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_af2df7785542db3f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlBufferWriteQuotedString`](../../docs/core_catalog/bindings/document.lm2#L110909)

  Append a quoted string to a buffer.

  **Call shape [`xmlBufferWriteQuotedString`](../../docs/core_catalog/bindings/document.lm2#L110909):**

  ```lm2
  document\xml\libxml2\xmlBufferWriteQuotedString(input_buf input_string)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Append a string quoted with single or double quotes. If the
  string contains both single and double quotes, double quotes
  are escaped with `"`.

  </details>

  **C implementation:** [buf.c:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-1129)

  Source: [buf.c:1118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fbuf.c&lang=en#line-1118) · [tree.h:1557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1557) · [LMX adapter: document.lm2:110895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110895)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_33d0d91c021e0d75).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlChildElementCount`](../../docs/core_catalog/bindings/document.lm2#L118817)

  5 interfaces from DOM ElementTraversal, but different in entities traversal.

  **Result:** the number of element children or 0 if arguments are
  invalid.

  **Call shape [`xmlChildElementCount`](../../docs/core_catalog/bindings/document.lm2#L118817):**

  ```lm2
  document\xml\libxml2\xmlChildElementCount(input_parent)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Count the number of child nodes which are elements.

  Note that entity references are not expanded.

  </details>

  **C implementation:** [tree.c:3162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-3162)

  Source: [tree.c:3152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-3152) · [tree.h:1462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1462) · [LMX adapter: document.lm2:118810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118810)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f945f92604669908).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlCreateIntSubset`](../../docs/core_catalog/bindings/document.lm2#L111789)

  Creating/freeing new structures.

  **Result:** a pointer to the new or existing DTD object or NULL if
  arguments are invalid or a memory allocation failed.

  **Call shape [`xmlCreateIntSubset`](../../docs/core_catalog/bindings/document.lm2#L111789):**

  ```lm2
  document\xml\libxml2\xmlCreateIntSubset(input_doc input_name input_publicId input_systemId)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create a DTD node.

  If a document is provided and it already has an internal subset,
  the existing DTD object is returned without creating a new object.
  If the document has no internal subset, it will be set to the
  created DTD.

  </details>

  **C implementation:** [tree.c:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-721)

  Source: [tree.c:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-705) · [tree.h:968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-968) · [LMX adapter: document.lm2:111777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111777)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_0e9995ed59ef22fc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDebugCheckDocument`](../../docs/core_catalog/bindings/document.lm2#L109193)

  ************************************************************* * Checking routines * * **************************************************************

  **Result:** the number of errors found

  **Call shape [`xmlDebugCheckDocument`](../../docs/core_catalog/bindings/document.lm2#L109193):**

  ```lm2
  document\xml\libxml2\xmlDebugCheckDocument(input_output input_doc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Check the document for potential content problems, and output
  the errors to `output`

  </details>

  **C implementation:** [debugXML.c:1509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=en#line-1509)

  Source: [debugXML.c:1500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2FdebugXML.c&lang=en#line-1500) · [debugXML.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2FdebugXML.h&lang=en#line-67) · [LMX adapter: document.lm2:109183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-109183)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b97a4c3b8556d9d3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDeregisterNodeDefault`](../../docs/core_catalog/bindings/document.lm2#L120777)

  Registers a callback for node destruction

  **Result:** the previous value of the deregistration function

  **Call shape [`xmlDeregisterNodeDefault`](../../docs/core_catalog/bindings/document.lm2#L120777):**

  ```lm2
  document\xml\libxml2\xmlDeregisterNodeDefault(input_func)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: don't use

  </details>

  **C implementation:** [tree.c:8900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-8900)

  Source: [tree.c:8891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-8891) · [tree.h:1482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1482) · [LMX adapter: document.lm2:120770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120770)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d30e1ca0408e3caf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDocCopyNode`](../../docs/core_catalog/bindings/document.lm2#L113277)

  Copy a node into another document.

  **Result:** the copied node or NULL if a memory allocation failed.

  **Call shape [`xmlDocCopyNode`](../../docs/core_catalog/bindings/document.lm2#L113277):**

  ```lm2
  document\xml\libxml2\xmlDocCopyNode(input_node input_doc input_recursive)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `extended` is 0, make a shallow copy.

  If `extended` is 1, make a deep copy (properties, namespaces
  and children when applicable).

  If `extended` is 2, make a shallow copy including properties and
  namespaces of elements.

  </details>

  **C implementation:** [tree.c:4170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-4170)

  Source: [tree.c:4153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-4153) · [tree.h:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1092) · [LMX adapter: document.lm2:113266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-113266)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_efa3a17c9bbc8fd1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDocCopyNodeList`](../../docs/core_catalog/bindings/document.lm2#L111975)

  Copy a node list and all children into a new document.

  **Result:** the head of the copied list or NULL if a memory
  allocation failed.

  **Call shape [`xmlDocCopyNodeList`](../../docs/core_catalog/bindings/document.lm2#L111975):**

  ```lm2
  document\xml\libxml2\xmlDocCopyNodeList(input_doc input_node)
  ```

  **C implementation:** [tree.c:4185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-4185)

  Source: [tree.c:4177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-4177) · [tree.h:1096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1096) · [LMX adapter: document.lm2:111966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111966)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_46d8362b7bc42e26).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDocGetRootElement`](../../docs/core_catalog/bindings/document.lm2#L117913)

  Get the root element of the document.

  **Result:** the root element or NULL if no element was found.

  **Call shape [`xmlDocGetRootElement`](../../docs/core_catalog/bindings/document.lm2#L117913):**

  ```lm2
  document\xml\libxml2\xmlDocGetRootElement(input_doc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Searches the document's children for the root element. The first
  child is not necessarily the root element, but could also be a
  DTD, comment or PI.

  </details>

  **C implementation:** [tree.c:4674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-4674)

  Source: [tree.c:4663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-4663) · [tree.h:1121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1121) · [LMX adapter: document.lm2:117906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117906)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_efcca4a5c796efa5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlDocSetRootElement`](../../docs/core_catalog/bindings/document.lm2#L111989)

  Changing the structure.

  **Result:** the unlinked old root element or NULL if the document
  didn't have a root element or a memory allocation failed.

  **Call shape [`xmlDocSetRootElement`](../../docs/core_catalog/bindings/document.lm2#L111989):**

  ```lm2
  document\xml\libxml2\xmlDocSetRootElement(input_doc input_root)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `root` is NULL no action is taken. To remove a node from a
  document, use #xmlUnlinkNode instead.

  Set the root element of the document (`doc->children` is a list
  containing possibly comments, PIs, etc ...).

  `root` must be an element node. It is unlinked before insertion.

  </details>

  **C implementation:** [tree.c:4702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-4702)

  Source: [tree.c:4687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-4687) · [tree.h:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1129) · [LMX adapter: document.lm2:111979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111979)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_edb4b4a158c953f3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlFirstElementChild`](../../docs/core_catalog/bindings/document.lm2#L118778)

  Find the first child node which is an element.

  **Result:** the first element or NULL if parent has no children.

  **Call shape [`xmlFirstElementChild`](../../docs/core_catalog/bindings/document.lm2#L118778):**

  ```lm2
  document\xml\libxml2\xmlFirstElementChild(input_parent)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that entity references are not expanded.

  </details>

  **C implementation:** [tree.c:3196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-3196)

  Source: [tree.c:3187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-3187) · [tree.h:1471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1471) · [LMX adapter: document.lm2:118771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118771)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_a85d53356e05ce59).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetCompressMode`](../../docs/core_catalog/bindings/document.lm2#L116774)

  Get the global compression level, ZLIB based.

  **Result:** 0 (uncompressed) to 9 (max compression)

  **Call shape [`xmlGetCompressMode`](../../docs/core_catalog/bindings/document.lm2#L116774):**

  ```lm2
  document\xml\libxml2\xmlGetCompressMode()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use #xmlGetDocCompressMode

  </details>

  **C implementation:** [tree.c:6713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-6713)

  Source: [tree.c:6705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-6705) · [tree.h:1424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1424) · [LMX adapter: document.lm2:116760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116760)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d3b4bb3fcec33fc7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetDocCompressMode`](../../docs/core_catalog/bindings/document.lm2#L117891)

  Compression.

  **Result:** 0 (uncompressed) to 9 (max compression)

  **Call shape [`xmlGetDocCompressMode`](../../docs/core_catalog/bindings/document.lm2#L117891):**

  ```lm2
  document\xml\libxml2\xmlGetDocCompressMode(input_doc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Get the compression level of a document, ZLIB based.

  </details>

  **C implementation:** [tree.c:6684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-6684)

  Source: [tree.c:6677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-6677) · [tree.h:1414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1414) · [LMX adapter: document.lm2:117884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117884)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_de56f59d945a0b40).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetIntSubset`](../../docs/core_catalog/bindings/document.lm2#L117902)

  Get the internal subset of a document.

  **Result:** a pointer to the DTD object or NULL if not found.

  **Call shape [`xmlGetIntSubset`](../../docs/core_catalog/bindings/document.lm2#L117902):**

  ```lm2
  document\xml\libxml2\xmlGetIntSubset(input_doc)
  ```

  **C implementation:** [tree.c:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-691)

  Source: [tree.c:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-684) · [tree.h:982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-982) · [LMX adapter: document.lm2:117895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117895)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7abab45e48a83dc3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetLastChild`](../../docs/core_catalog/bindings/document.lm2#L117996)

  Find the last child of a node.

  **Result:** the last child or NULL if parent has no children.

  **Call shape [`xmlGetLastChild`](../../docs/core_catalog/bindings/document.lm2#L117996):**

  ```lm2
  document\xml\libxml2\xmlGetLastChild(input_parent)
  ```

  **C implementation:** [tree.c:3141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-3141)

  Source: [tree.c:3134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-3134) · [tree.h:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1123) · [LMX adapter: document.lm2:117989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117989)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bc5622246e128726).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlGetLineNo`](../../docs/core_catalog/bindings/document.lm2#L117974)

  Navigating.

  **Result:** the line number if successful, -1 otherwise

  **Call shape [`xmlGetLineNo`](../../docs/core_catalog/bindings/document.lm2#L117974):**

  ```lm2
  document\xml\libxml2\xmlGetLineNo(input_node)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Get line number of `node`. Try to work around the limitation of
  line numbers being stored as 16 bits ints. Requires xmlParserOption
  XML_PARSE_BIG_LINES to be set when parsing.

  </details>

  **C implementation:** [tree.c:4445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-4445)

  Source: [tree.c:4436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-4436) · [tree.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1113) · [LMX adapter: document.lm2:117967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117967)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2ac751e8234a0dff).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIsBlankNode`](../../docs/core_catalog/bindings/document.lm2#L117956)

  Checks whether this node is an empty or whitespace-only text node.

  **Result:** 1 if yes, 0 if no

  **Call shape [`xmlIsBlankNode`](../../docs/core_catalog/bindings/document.lm2#L117956):**

  ```lm2
  document\xml\libxml2\xmlIsBlankNode(input_node)
  ```

  **C implementation:** [tree.c:6635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-6635)

  Source: [tree.c:6627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-6627) · [tree.h:1127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1127) · [LMX adapter: document.lm2:117949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117949)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_7359481f57609280).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlIsXHTML`](../../docs/core_catalog/bindings/document.lm2#L117773)

  XHTML

  **Result:** 1 if true, 0 if not and -1 in case of error

  **Call shape [`xmlIsXHTML`](../../docs/core_catalog/bindings/document.lm2#L117773):**

  ```lm2
  document\xml\libxml2\xmlIsXHTML(input_systemID input_publicID)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Try to find if the document correspond to an XHTML DTD

  </details>

  **C implementation:** [tree.c:8851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-8851)

  Source: [tree.c:8843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-8843) · [tree.h:1407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1407) · [LMX adapter: document.lm2:117765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-117765)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_ce1d550483d97bfb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlLastElementChild`](../../docs/core_catalog/bindings/document.lm2#L118785)

  Find the last child node which is an element.

  **Result:** the last element or NULL if parent has no children.

  **Call shape [`xmlLastElementChild`](../../docs/core_catalog/bindings/document.lm2#L118785):**

  ```lm2
  document\xml\libxml2\xmlLastElementChild(input_parent)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that entity references are not expanded.

  </details>

  **C implementation:** [tree.c:3229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-3229)

  Source: [tree.c:3220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-3220) · [tree.h:1473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1473) · [LMX adapter: document.lm2:118771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118771)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_fcd0b9f31fb59b31).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlLinkGetData`](../../docs/core_catalog/bindings/document.lm2#L118513)

  Link operators

  **Result:** a pointer to the data referenced from this link

  **Call shape [`xmlLinkGetData`](../../docs/core_catalog/bindings/document.lm2#L118513):**

  ```lm2
  document\xml\libxml2\xmlLinkGetData(input_lk)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  See Returns.

  </details>

  **C implementation:** [list.c:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-545)

  Source: [list.c:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-538) · [list.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=en#line-134) · [LMX adapter: document.lm2:118506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118506)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_25ba63f15b6abe4b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListAppend`](../../docs/core_catalog/bindings/document.lm2#L112872)

  Insert data in the ordered list at the end for this value

  **Result:** 0 in case of success, 1 in case of failure

  **Call shape [`xmlListAppend`](../../docs/core_catalog/bindings/document.lm2#L112872):**

  ```lm2
  document\xml\libxml2\xmlListAppend(input_l input_data)
  ```

  **C implementation:** [list.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-278)

  Source: [list.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-271) · [list.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=en#line-80) · [LMX adapter: document.lm2:112863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112863)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d9c1511116b8a62a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListClear`](../../docs/core_catalog/bindings/document.lm2#L118581)

  Remove the all data in the list

  **Call shape [`xmlListClear`](../../docs/core_catalog/bindings/document.lm2#L118581):**

  ```lm2
  document\xml\libxml2\xmlListClear(input_l)
  ```

  **C implementation:** [list.c:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-384)

  Source: [list.c:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-378) · [list.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=en#line-92) · [LMX adapter: document.lm2:118576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118576)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e517b3bfd524ba4b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListCopy`](../../docs/core_catalog/bindings/document.lm2#L118526)

  Move all the element from the old list in the new list

  **Result:** 0 in case of success 1 in case of error

  **Call shape [`xmlListCopy`](../../docs/core_catalog/bindings/document.lm2#L118526):**

  ```lm2
  document\xml\libxml2\xmlListCopy(input_cur input_old)
  ```

  **C implementation:** [list.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-694)

  Source: [list.c:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-686) · [list.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=en#line-132) · [LMX adapter: document.lm2:118518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118518)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d2915a8b2e0be1ae).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListCreate`](../../docs/core_catalog/bindings/document.lm2#L116700)

  Creation/Deletion

  **Result:** the new list or NULL in case of error

  **Call shape [`xmlListCreate`](../../docs/core_catalog/bindings/document.lm2#L116700):**

  ```lm2
  document\xml\libxml2\xmlListCreate(input_deallocator input_compare)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create a new list

  </details>

  **C implementation:** [list.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-175)

  Source: [list.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-167) · [list.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=en#line-62) · [LMX adapter: document.lm2:116691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-116691)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b1cdb64d6e074ee3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListDelete`](../../docs/core_catalog/bindings/document.lm2#L118587)

  Deletes the list and its associated data

  **Call shape [`xmlListDelete`](../../docs/core_catalog/bindings/document.lm2#L118587):**

  ```lm2
  document\xml\libxml2\xmlListDelete(input_l)
  ```

  **C implementation:** [list.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-302)

  Source: [list.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-297) · [list.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=en#line-67) · [LMX adapter: document.lm2:118576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118576)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_3ddf02709b68228b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListDup`](../../docs/core_catalog/bindings/document.lm2#L118622)

  Duplicate the list

  **Result:** a new copy of the list or NULL in case of error

  **Call shape [`xmlListDup`](../../docs/core_catalog/bindings/document.lm2#L118622):**

  ```lm2
  document\xml\libxml2\xmlListDup(input_old)
  ```

  **C implementation:** [list.c:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-666)

  Source: [list.c:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-659) · [list.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=en#line-130) · [LMX adapter: document.lm2:118615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118615)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b05e23c503bb82f7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListEmpty`](../../docs/core_catalog/bindings/document.lm2#L118547)

  Is the list empty ?

  **Result:** 1 if the list is empty, 0 if not empty and -1 in case of error

  **Call shape [`xmlListEmpty`](../../docs/core_catalog/bindings/document.lm2#L118547):**

  ```lm2
  document\xml\libxml2\xmlListEmpty(input_l)
  ```

  **C implementation:** [list.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-406)

  Source: [list.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-399) · [list.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=en#line-94) · [LMX adapter: document.lm2:118540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118540)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_2a928c05878d4772).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListEnd`](../../docs/core_catalog/bindings/document.lm2#L118565)

  Get the last element in the list

  **Result:** the last element in the list, or NULL

  **Call shape [`xmlListEnd`](../../docs/core_catalog/bindings/document.lm2#L118565):**

  ```lm2
  document\xml\libxml2\xmlListEnd(input_l)
  ```

  **C implementation:** [list.c:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-434)

  Source: [list.c:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-427) · [list.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=en#line-98) · [LMX adapter: document.lm2:118558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118558)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_44f8253e70013515).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListFront`](../../docs/core_catalog/bindings/document.lm2#L118572)

  Get the first element in the list

  **Result:** the first element in the list, or NULL

  **Call shape [`xmlListFront`](../../docs/core_catalog/bindings/document.lm2#L118572):**

  ```lm2
  document\xml\libxml2\xmlListFront(input_l)
  ```

  **C implementation:** [list.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-420)

  Source: [list.c:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-413) · [list.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=en#line-96) · [LMX adapter: document.lm2:118558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118558)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b8a2bca09bc70f6f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListMerge`](../../docs/core_catalog/bindings/document.lm2#L118536)

  include all the elements of the second list in the first one and clear the second list

  **Call shape [`xmlListMerge`](../../docs/core_catalog/bindings/document.lm2#L118536):**

  ```lm2
  document\xml\libxml2\xmlListMerge(input_l1 input_l2)
  ```

  **C implementation:** [list.c:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-653)

  Source: [list.c:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-645) · [list.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=en#line-127) · [LMX adapter: document.lm2:118530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118530)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_aa0c8dcd62ab022b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListPopBack`](../../docs/core_catalog/bindings/document.lm2#L118593)

  Removes the last element in the list

  **Call shape [`xmlListPopBack`](../../docs/core_catalog/bindings/document.lm2#L118593):**

  ```lm2
  document\xml\libxml2\xmlListPopBack(input_l)
  ```

  **C implementation:** [list.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-478)

  Source: [list.c:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-472) · [list.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=en#line-105) · [LMX adapter: document.lm2:118576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118576)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9bb4819c59764b94).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListPopFront`](../../docs/core_catalog/bindings/document.lm2#L118599)

  Removes the first element in the list

  **Call shape [`xmlListPopFront`](../../docs/core_catalog/bindings/document.lm2#L118599):**

  ```lm2
  document\xml\libxml2\xmlListPopFront(input_l)
  ```

  **C implementation:** [list.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-466)

  Source: [list.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-460) · [list.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=en#line-103) · [LMX adapter: document.lm2:118576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118576)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1d151ff89bdc870e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListPushBack`](../../docs/core_catalog/bindings/document.lm2#L112888)

  add the new data at the end of the list

  **Result:** 1 if successful, 0 otherwise

  **Call shape [`xmlListPushBack`](../../docs/core_catalog/bindings/document.lm2#L112888):**

  ```lm2
  document\xml\libxml2\xmlListPushBack(input_l input_data)
  ```

  **C implementation:** [list.c:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-519)

  Source: [list.c:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-511) · [list.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=en#line-110) · [LMX adapter: document.lm2:112863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112863)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d66b6b366bd8ac57).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListPushFront`](../../docs/core_catalog/bindings/document.lm2#L112896)

  add the new data at the beginning of the list

  **Result:** 1 if successful, 0 otherwise

  **Call shape [`xmlListPushFront`](../../docs/core_catalog/bindings/document.lm2#L112896):**

  ```lm2
  document\xml\libxml2\xmlListPushFront(input_l input_data)
  ```

  **C implementation:** [list.c:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-492)

  Source: [list.c:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-484) · [list.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=en#line-107) · [LMX adapter: document.lm2:112863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112863)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_53fe4fdaf0d80857).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListRemoveAll`](../../docs/core_catalog/bindings/document.lm2#L112904)

  Remove the all instance associated to data in the list

  **Result:** the number of deallocation, or 0 if not found

  **Call shape [`xmlListRemoveAll`](../../docs/core_catalog/bindings/document.lm2#L112904):**

  ```lm2
  document\xml\libxml2\xmlListRemoveAll(input_l input_data)
  ```

  **C implementation:** [list.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-366)

  Source: [list.c:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-358) · [list.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=en#line-89) · [LMX adapter: document.lm2:112863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112863)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9964e6832b790735).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListRemoveFirst`](../../docs/core_catalog/bindings/document.lm2#L112912)

  Remove the first instance associated to data in the list

  **Result:** 1 if a deallocation occurred, or 0 if not found

  **Call shape [`xmlListRemoveFirst`](../../docs/core_catalog/bindings/document.lm2#L112912):**

  ```lm2
  document\xml\libxml2\xmlListRemoveFirst(input_l input_data)
  ```

  **C implementation:** [list.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-320)

  Source: [list.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-312) · [list.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=en#line-83) · [LMX adapter: document.lm2:112863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112863)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_07fa8117a66ff0ef).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListRemoveLast`](../../docs/core_catalog/bindings/document.lm2#L112920)

  Remove the last instance associated to data in the list

  **Result:** 1 if a deallocation occurred, or 0 if not found

  **Call shape [`xmlListRemoveLast`](../../docs/core_catalog/bindings/document.lm2#L112920):**

  ```lm2
  document\xml\libxml2\xmlListRemoveLast(input_l input_data)
  ```

  **C implementation:** [list.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-343)

  Source: [list.c:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-335) · [list.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=en#line-86) · [LMX adapter: document.lm2:112863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112863)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_aff2217952b0ae4e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListReverse`](../../docs/core_catalog/bindings/document.lm2#L118605)

  Advanced Operators

  **Call shape [`xmlListReverse`](../../docs/core_catalog/bindings/document.lm2#L118605):**

  ```lm2
  document\xml\libxml2\xmlListReverse(input_l)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Reverse the order of the elements in the list

  </details>

  **C implementation:** [list.c:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-558)

  Source: [list.c:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-552) · [list.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=en#line-113) · [LMX adapter: document.lm2:118576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118576)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c3d0263c692fface).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListReverseSearch`](../../docs/core_catalog/bindings/document.lm2#L112933)

  Search the list in reverse order for an existing value of `data`

  **Result:** the value associated to `data` or NULL in case of error

  **Call shape [`xmlListReverseSearch`](../../docs/core_catalog/bindings/document.lm2#L112933):**

  ```lm2
  document\xml\libxml2\xmlListReverseSearch(input_l input_data)
  ```

  **C implementation:** [list.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-232)

  Source: [list.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-224) · [list.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=en#line-74) · [LMX adapter: document.lm2:112924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112924)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_84c5fd96decfcd75).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListReverseWalk`](../../docs/core_catalog/bindings/document.lm2#L112955)

  Walk all the element of the list in reverse order and apply the walker function to it

  **Call shape [`xmlListReverseWalk`](../../docs/core_catalog/bindings/document.lm2#L112955):**

  ```lm2
  document\xml\libxml2\xmlListReverseWalk(input_l input_walker input_user)
  ```

  **C implementation:** [list.c:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-634)

  Source: [list.c:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-625) · [list.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=en#line-123) · [LMX adapter: document.lm2:112946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112946)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_bebdd7bae9e56a3d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListSearch`](../../docs/core_catalog/bindings/document.lm2#L112941)

  Basic Operators

  **Result:** the value associated to `data` or NULL in case of error

  **Call shape [`xmlListSearch`](../../docs/core_catalog/bindings/document.lm2#L112941):**

  ```lm2
  document\xml\libxml2\xmlListSearch(input_l input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Search the list for an existing value of `data`

  </details>

  **C implementation:** [list.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-213)

  Source: [list.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-205) · [list.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=en#line-69) · [LMX adapter: document.lm2:112924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112924)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_4e62dc7e33ef2e39).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListSize`](../../docs/core_catalog/bindings/document.lm2#L118554)

  Get the number of elements in the list

  **Result:** the number of elements in the list or -1 in case of error

  **Call shape [`xmlListSize`](../../docs/core_catalog/bindings/document.lm2#L118554):**

  ```lm2
  document\xml\libxml2\xmlListSize(input_l)
  ```

  **C implementation:** [list.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-448)

  Source: [list.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-441) · [list.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=en#line-100) · [LMX adapter: document.lm2:118540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118540)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_e298523fd350acf0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListSort`](../../docs/core_catalog/bindings/document.lm2#L118611)

  Sort all the elements in the list

  **Call shape [`xmlListSort`](../../docs/core_catalog/bindings/document.lm2#L118611):**

  ```lm2
  document\xml\libxml2\xmlListSort(input_l)
  ```

  **C implementation:** [list.c:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-582)

  Source: [list.c:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-576) · [list.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=en#line-117) · [LMX adapter: document.lm2:118576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118576)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_c5071cd40d29234a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlListWalk`](../../docs/core_catalog/bindings/document.lm2#L112963)

  Walk all the element of the first from first to last and apply the walker function to it

  **Call shape [`xmlListWalk`](../../docs/core_catalog/bindings/document.lm2#L112963):**

  ```lm2
  document\xml\libxml2\xmlListWalk(input_l input_walker input_user)
  ```

  **C implementation:** [list.c:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-614)

  Source: [list.c:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Flist.c&lang=en#line-605) · [list.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Flist.h&lang=en#line-119) · [LMX adapter: document.lm2:112946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-112946)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_f889536a71a16cb6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNextElementSibling`](../../docs/core_catalog/bindings/document.lm2#L118748)

  Find the closest following sibling which is a element.

  **Result:** the sibling or NULL if no sibling was found.

  **Call shape [`xmlNextElementSibling`](../../docs/core_catalog/bindings/document.lm2#L118748):**

  ```lm2
  document\xml\libxml2\xmlNextElementSibling(input_node)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that entity references are not expanded.

  </details>

  **C implementation:** [tree.c:3296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-3296)

  Source: [tree.c:3287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-3287) · [tree.h:1469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1469) · [LMX adapter: document.lm2:118734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118734)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_11d076afb9fd2934).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNodeGetAttrValue`](../../docs/core_catalog/bindings/document.lm2#L110479)

  Look up the value of an element's attribute.

  **Result:** 0 on success, 1 if no attribute was found, -1 if a
  memory allocation failed.

  **Call shape [`xmlNodeGetAttrValue`](../../docs/core_catalog/bindings/document.lm2#L110479):**

  ```lm2
  document\xml\libxml2\xmlNodeGetAttrValue(input_node input_name input_nsUri input_out)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The attribute has to match the specified namespace. A namespace of
  NULL means that the attribute must have no namespace.

  Entities are substituted. The returned value must be freed by the
  caller.

  since: 2.13.0

  </details>

  **C implementation:** [tree.c:6355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-6355)

  Source: [tree.c:6336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-6336) · [tree.h:1215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1215) · [LMX adapter: document.lm2:110467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110467)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_58a3c5d2c8e46b7b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNodeListGetRawString`](../../docs/core_catalog/bindings/document.lm2#L110334)

  **Call shape [`xmlNodeListGetRawString`](../../docs/core_catalog/bindings/document.lm2#L110334):**

  ```lm2
  document\xml\libxml2\xmlNodeListGetRawString(input_doc input_list input_inLine)
  ```

  **C implementation:** [tree.c:1413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-1413)

  Source: [tree.h:1248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1248) · [LMX adapter: document.lm2:110324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-110324)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1b99f6d78876c52c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlNodeListGetString`](../../docs/core_catalog/bindings/document.lm2#L111831)

  Serializes attribute children (text and entity reference nodes) into a string.

  **Result:** a string or NULL if a memory allocation failed.

  **Call shape [`xmlNodeListGetString`](../../docs/core_catalog/bindings/document.lm2#L111831):**

  ```lm2
  document\xml\libxml2\xmlNodeListGetString(input_doc input_list input_inLine)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `inLine` is true, entity references will be substituted.
  Otherwise, entity references will be kept and special characters
  like `&` as well as non-ASCII chars will be escaped. See
  #xmlEncodeEntitiesReentrant for details. If `list` is the child
  of an attribute, escaping rules apply are adjusted.

  See #xmlNodeListGetRawString for an alternative option.

  </details>

  **C implementation:** [tree.c:1373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-1373)

  Source: [tree.c:1355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-1355) · [tree.h:1244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1244) · [LMX adapter: document.lm2:111820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111820)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_b2c0f8e199313aa7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlPreviousElementSibling`](../../docs/core_catalog/bindings/document.lm2#L118755)

  Find the closest preceding sibling which is a element.

  **Result:** the sibling or NULL if no sibling was found.

  **Call shape [`xmlPreviousElementSibling`](../../docs/core_catalog/bindings/document.lm2#L118755):**

  ```lm2
  document\xml\libxml2\xmlPreviousElementSibling(input_node)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that entity references are not expanded.

  </details>

  **C implementation:** [tree.c:3262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-3262)

  Source: [tree.c:3253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-3253) · [tree.h:1475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1475) · [LMX adapter: document.lm2:118734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-118734)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_05f5caae212c3efe).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlRegisterNodeDefault`](../../docs/core_catalog/bindings/document.lm2#L121632)

  Registers a callback for node creation

  **Result:** the old value of the registration function

  **Call shape [`xmlRegisterNodeDefault`](../../docs/core_catalog/bindings/document.lm2#L121632):**

  ```lm2
  document\xml\libxml2\xmlRegisterNodeDefault(input_func)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: don't use

  </details>

  **C implementation:** [tree.c:8882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-8882)

  Source: [tree.c:8873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-8873) · [tree.h:1479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1479) · [LMX adapter: document.lm2:121625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-121625)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_9c320ab06c29508f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSetCompressMode`](../../docs/core_catalog/bindings/document.lm2#L108152)

  Set the global compression level, ZLIB based.

  **Call shape [`xmlSetCompressMode`](../../docs/core_catalog/bindings/document.lm2#L108152):**

  ```lm2
  document\xml\libxml2\xmlSetCompressMode(input_mode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Use #xmlSetDocCompressMode

  Correct values: 0 (uncompressed) to 9 (max compression)

  </details>

  **C implementation:** [tree.c:6728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-6728)

  Source: [tree.c:6718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-6718) · [tree.h:1427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1427) · [LMX adapter: document.lm2:108146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-108146)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_758a2676e851b5fe).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlSetDocCompressMode`](../../docs/core_catalog/bindings/document.lm2#L111519)

  Set the compression level of a document, ZLIB based.

  **Call shape [`xmlSetDocCompressMode`](../../docs/core_catalog/bindings/document.lm2#L111519):**

  ```lm2
  document\xml\libxml2\xmlSetDocCompressMode(input_doc input_mode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Correct values: 0 (uncompressed) to 9 (max compression)

  </details>

  **C implementation:** [tree.c:6698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-6698)

  Source: [tree.c:6689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Ftree.c&lang=en#line-6689) · [tree.h:1420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1420) · [LMX adapter: document.lm2:111512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-111512)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_1c5b10f7c878c64a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlThrDefDeregisterNodeDefault`](../../docs/core_catalog/bindings/document.lm2#L120784)

  Set per-thread default value.

  **Result:** the old value

  **Call shape [`xmlThrDefDeregisterNodeDefault`](../../docs/core_catalog/bindings/document.lm2#L120784):**

  ```lm2
  document\xml\libxml2\xmlThrDefDeregisterNodeDefault(input_func)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: This feature will be removed.

  </details>

  **C implementation:** [globals.c:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=en#line-1093)

  Source: [globals.c:1084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=en#line-1084) · [tree.h:1488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1488) · [LMX adapter: document.lm2:120770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-120770)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_902b576e1bd8f084).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

- [`document\xml\xmlThrDefRegisterNodeDefault`](../../docs/core_catalog/bindings/document.lm2#L121639)

  Set per-thread default value.

  **Result:** the old value

  **Call shape [`xmlThrDefRegisterNodeDefault`](../../docs/core_catalog/bindings/document.lm2#L121639):**

  ```lm2
  document\xml\libxml2\xmlThrDefRegisterNodeDefault(input_func)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: This feature will be removed.

  </details>

  **C implementation:** [globals.c:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=en#line-1070)

  Source: [globals.c:1061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Fglobals.c&lang=en#line-1061) · [tree.h:1485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxml2%2Finclude%2Flibxml%2Ftree.h&lang=en#line-1485) · [LMX adapter: document.lm2:121625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-121625)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_libxml2.md#method-capi_d236397b0d879e62).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Libxml2](https://en.wikipedia.org/wiki/Libxml2) · [Repository: libxml2](https://gitlab.gnome.org/GNOME/libxml2)

[All operator groups](../operators.en.md) · [XML documents](document-xml.en.md)
