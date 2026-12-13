# Tables

Tables — the LibDOM library.

[All operator groups](../operators.en.md) · [DOM document trees](document-dom.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\dom`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LibDOM | [Help](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lm2) · [Example](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L26587) | Build and inspect DOM objects with reference-counted strings and nodes. |

<a id="purpose-tables"></a>
## Tables

A DOM table contains sections, rows and cells. Insertion changes its structure; cell and column properties describe spanning, alignment and presentation.

### Tables and sections

| Arguments | Meaning and use |
| --- | --- |
| `element`, `table`, `table_section` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `index`, `caption`, `t_head`, `t_foot`, `rows`, `row_out`, `new_row`, `t_bodies` | The position of an inserted/deleted row or cell and the resulting node/collection. Caption, t_head and t_foot identify their table sections. |
| `align`, `v_align`, `ch`, `ch_off`, `width`, `bg_color`, `border`, `cell_padding` | Alignment, dimensions, spans and cell/column presentation. Get/set pairs return or assign the corresponding DOM property. |

- [`document\dom\dom_html_table_caption_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L32980)

  **Call shape [`dom_html_table_caption_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L32980):**

  ```lm2
  document\dom\libdom\dom_html_table_caption_element_get_align(input_element input_align)
  ```

  **Macro-generated implementation:** [html_tablecaption_element.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecaption_element.c&lang=en#line-186) · [macro body: html_tablecaption_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecaption_element.c&lang=en#line-150)

  Source: [html_tablecaption_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecaption_element.h&lang=en#line-17) · [LMX adapter: document.lm2:32973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32973)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_92c26a22fb15da4d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_caption_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L32968)

  **Call shape [`dom_html_table_caption_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L32968):**

  ```lm2
  document\dom\libdom\dom_html_table_caption_element_set_align(input_element input_align)
  ```

  **Macro-generated implementation:** [html_tablecaption_element.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecaption_element.c&lang=en#line-186) · [macro body: html_tablecaption_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecaption_element.c&lang=en#line-167)

  Source: [html_tablecaption_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecaption_element.h&lang=en#line-20) · [LMX adapter: document.lm2:32961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32961)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_37ceaa49e088f954).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_create_caption`](../../docs/core_catalog/bindings/document.lm2#L33667)

  Get or Create the table caption

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_element_create_caption`](../../docs/core_catalog/bindings/document.lm2#L33667):**

  ```lm2
  document\dom\libdom\dom_html_table_element_create_caption(input_element input_caption)
  ```

  **C implementation:** [html_table_element.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-452)

  Source: [html_table_element.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-445) · [html_table_element.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-100) · [LMX adapter: document.lm2:33658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33658)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_187f090cba1fc744).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_create_t_foot`](../../docs/core_catalog/bindings/document.lm2#L33680)

  Get or Create the table Foot

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_element_create_t_foot`](../../docs/core_catalog/bindings/document.lm2#L33680):**

  ```lm2
  document\dom\libdom\dom_html_table_element_create_t_foot(input_element input_t_foot)
  ```

  **C implementation:** [html_table_element.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-525)

  Source: [html_table_element.c:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-518) · [html_table_element.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-114) · [LMX adapter: document.lm2:33671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33671)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cb193551fd4a003f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_create_t_head`](../../docs/core_catalog/bindings/document.lm2#L33693)

  Get or Create the table Head

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_element_create_t_head`](../../docs/core_catalog/bindings/document.lm2#L33693):**

  ```lm2
  document\dom\libdom\dom_html_table_element_create_t_head(input_element input_t_head)
  ```

  **C implementation:** [html_table_element.c:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-601)

  Source: [html_table_element.c:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-594) · [html_table_element.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-107) · [LMX adapter: document.lm2:33684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33684)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0f8b6e8b5e9792ac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_delete_caption`](../../docs/core_catalog/bindings/document.lm2#L36788)

  Delete the table caption, if one exists

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_element_delete_caption`](../../docs/core_catalog/bindings/document.lm2#L36788):**

  ```lm2
  document\dom\libdom\dom_html_table_element_delete_caption(input_element)
  ```

  **C implementation:** [html_table_element.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-497)

  Source: [html_table_element.c:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-491) · [html_table_element.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-104) · [LMX adapter: document.lm2:36781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36781)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_bc91010144783839).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_delete_row`](../../docs/core_catalog/bindings/document.lm2#L33472)

  Delete the table Head, if one exists

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_element_delete_row`](../../docs/core_catalog/bindings/document.lm2#L33472):**

  ```lm2
  document\dom\libdom\dom_html_table_element_delete_row(input_element input_index)
  ```

  **C implementation:** [html_table_element.c:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-909)

  Source: [html_table_element.c:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-903) · [html_table_element.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-125) · [LMX adapter: document.lm2:33463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33463)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_087ff465031dc21e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_delete_t_foot`](../../docs/core_catalog/bindings/document.lm2#L36795)

  Delete the table Foot, if one exists

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_element_delete_t_foot`](../../docs/core_catalog/bindings/document.lm2#L36795):**

  ```lm2
  document\dom\libdom\dom_html_table_element_delete_t_foot(input_element)
  ```

  **C implementation:** [html_table_element.c:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-573)

  Source: [html_table_element.c:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-567) · [html_table_element.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-118) · [LMX adapter: document.lm2:36781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36781)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_980c7403605c795e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_delete_t_head`](../../docs/core_catalog/bindings/document.lm2#L36802)

  Delete the table Head, if one exists

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_element_delete_t_head`](../../docs/core_catalog/bindings/document.lm2#L36802):**

  ```lm2
  document\dom\libdom\dom_html_table_element_delete_t_head(input_element)
  ```

  **C implementation:** [html_table_element.c:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-650)

  Source: [html_table_element.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-644) · [html_table_element.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-111) · [LMX adapter: document.lm2:36781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-36781)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4e0dc51d82d56e0c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L33743)

  **Call shape [`dom_html_table_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L33743):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_align(input_table input_align)
  ```

  **Macro-generated implementation:** [html_table_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-190) · [macro body: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-154)

  Source: [html_table_element.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-46) · [LMX adapter: document.lm2:33736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33736)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b473a89a2c0656dc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L33754)

  **Call shape [`dom_html_table_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L33754):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_bg_color(input_table input_bg_color)
  ```

  **Macro-generated implementation:** [html_table_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-191) · [macro body: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-154)

  Source: [html_table_element.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-52) · [LMX adapter: document.lm2:33747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33747)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_fa1a17cafd19030d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_border`](../../docs/core_catalog/bindings/document.lm2#L33765)

  **Call shape [`dom_html_table_element_get_border`](../../docs/core_catalog/bindings/document.lm2#L33765):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_border(input_table input_border)
  ```

  **Macro-generated implementation:** [html_table_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-192) · [macro body: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-154)

  Source: [html_table_element.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-58) · [LMX adapter: document.lm2:33758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33758)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_90388615679fec09).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_caption`](../../docs/core_catalog/bindings/document.lm2#L33706)

  Get the caption Attribute

  **Call shape [`dom_html_table_element_get_caption`](../../docs/core_catalog/bindings/document.lm2#L33706):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_caption(input_element input_caption)
  ```

  **C implementation:** [html_table_element.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-205)

  Source: [html_table_element.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-200) · [html_table_element.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-22) · [LMX adapter: document.lm2:33698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33698)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8d1da6617797d345).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_cell_padding`](../../docs/core_catalog/bindings/document.lm2#L33776)

  **Call shape [`dom_html_table_element_get_cell_padding`](../../docs/core_catalog/bindings/document.lm2#L33776):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_cell_padding(input_table input_cell_padding)
  ```

  **Macro-generated implementation:** [html_table_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-193) · [macro body: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-154)

  Source: [html_table_element.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-64) · [LMX adapter: document.lm2:33769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33769)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9fd8d3487d0075ad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_cell_spacing`](../../docs/core_catalog/bindings/document.lm2#L33787)

  **Call shape [`dom_html_table_element_get_cell_spacing`](../../docs/core_catalog/bindings/document.lm2#L33787):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_cell_spacing(input_table input_cell_spacing)
  ```

  **Macro-generated implementation:** [html_table_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-194) · [macro body: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-154)

  Source: [html_table_element.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-70) · [LMX adapter: document.lm2:33780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33780)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e271bbf4f3079bac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_frame`](../../docs/core_catalog/bindings/document.lm2#L33798)

  **Call shape [`dom_html_table_element_get_frame`](../../docs/core_catalog/bindings/document.lm2#L33798):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_frame(input_table input_frame)
  ```

  **Macro-generated implementation:** [html_table_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-195) · [macro body: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-154)

  Source: [html_table_element.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-76) · [LMX adapter: document.lm2:33791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33791)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0bd4003bc448b5b9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L33640)

  Get the rows collection

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L33640):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_rows(input_element input_rows)
  ```

  <a id="worked-capi_35a323ac58e0482d"></a>
  **LMX example · `dom_html_table_element_get_rows`**

  Call `dom_html_table_element_get_rows` once and compare the status with the one expected for this case.

  ```lm2
  document\dom\libdom\dom_exception: observed := document\dom\libdom\dom_html_table_element_get_rows(element rows)
  int: matched := observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [html_table_element.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-401)

  Source: [html_table_element.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-394) · [html_table_element.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-40) · [LMX adapter: document.lm2:33631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33631)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_35a323ac58e0482d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_rules`](../../docs/core_catalog/bindings/document.lm2#L33809)

  **Call shape [`dom_html_table_element_get_rules`](../../docs/core_catalog/bindings/document.lm2#L33809):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_rules(input_table input_rules)
  ```

  **Macro-generated implementation:** [html_table_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-196) · [macro body: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-154)

  Source: [html_table_element.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-82) · [LMX adapter: document.lm2:33802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33802)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_db010afe0722d046).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_summary`](../../docs/core_catalog/bindings/document.lm2#L33820)

  **Call shape [`dom_html_table_element_get_summary`](../../docs/core_catalog/bindings/document.lm2#L33820):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_summary(input_table input_summary)
  ```

  **Macro-generated implementation:** [html_table_element.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-197) · [macro body: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-154)

  Source: [html_table_element.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-88) · [LMX adapter: document.lm2:33813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33813)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8a2c8a5712c40c54).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_t_bodies`](../../docs/core_catalog/bindings/document.lm2#L33653)

  Get the tBodies collection

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_element_get_t_bodies`](../../docs/core_catalog/bindings/document.lm2#L33653):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_t_bodies(input_element input_t_bodies)
  ```

  **C implementation:** [html_table_element.c:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-436)

  Source: [html_table_element.c:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-428) · [html_table_element.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-43) · [LMX adapter: document.lm2:33644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33644)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7a372078298c5183).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_t_foot`](../../docs/core_catalog/bindings/document.lm2#L33719)

  Get the t_foot Attribute

  **Call shape [`dom_html_table_element_get_t_foot`](../../docs/core_catalog/bindings/document.lm2#L33719):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_t_foot(input_element input_t_foot)
  ```

  **C implementation:** [html_table_element.c:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-322)

  Source: [html_table_element.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-317) · [html_table_element.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-34) · [LMX adapter: document.lm2:33711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33711)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3c9bc747b814e911).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_t_head`](../../docs/core_catalog/bindings/document.lm2#L33731)

  Get the t_head Attribute

  **Call shape [`dom_html_table_element_get_t_head`](../../docs/core_catalog/bindings/document.lm2#L33731):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_t_head(input_element input_t_head)
  ```

  **C implementation:** [html_table_element.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-264)

  Source: [html_table_element.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-259) · [html_table_element.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-28) · [LMX adapter: document.lm2:33723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33723)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ffcb674566d17226).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L33831)

  **Call shape [`dom_html_table_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L33831):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_width(input_table input_width)
  ```

  **Macro-generated implementation:** [html_table_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-198) · [macro body: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-154)

  Source: [html_table_element.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-94) · [LMX adapter: document.lm2:33824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33824)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1f627f46348f578d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_insert_row`](../../docs/core_catalog/bindings/document.lm2#L33488)

  Insert a new Row into the table

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_element_insert_row`](../../docs/core_catalog/bindings/document.lm2#L33488):**

  ```lm2
  document\dom\libdom\dom_html_table_element_insert_row(input_element input_index input_row_out)
  ```

  **C implementation:** [html_table_element.c:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-737)

  Source: [html_table_element.c:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-730) · [html_table_element.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-121) · [LMX adapter: document.lm2:33477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33477)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ff26a79e893e6a8b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L33538)

  **Call shape [`dom_html_table_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L33538):**

  ```lm2
  document\dom\libdom\dom_html_table_element_set_align(input_table input_align)
  ```

  **Macro-generated implementation:** [html_table_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-190) · [macro body: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-171)

  Source: [html_table_element.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-49) · [LMX adapter: document.lm2:33531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33531)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9a401d3645173c02).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L33549)

  **Call shape [`dom_html_table_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L33549):**

  ```lm2
  document\dom\libdom\dom_html_table_element_set_bg_color(input_table input_bg_color)
  ```

  **Macro-generated implementation:** [html_table_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-191) · [macro body: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-171)

  Source: [html_table_element.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-55) · [LMX adapter: document.lm2:33542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33542)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f174fe0a00aa70e8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_set_border`](../../docs/core_catalog/bindings/document.lm2#L33560)

  **Call shape [`dom_html_table_element_set_border`](../../docs/core_catalog/bindings/document.lm2#L33560):**

  ```lm2
  document\dom\libdom\dom_html_table_element_set_border(input_table input_border)
  ```

  **Macro-generated implementation:** [html_table_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-192) · [macro body: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-171)

  Source: [html_table_element.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-61) · [LMX adapter: document.lm2:33553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33553)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_aa170241b3748787).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_set_caption`](../../docs/core_catalog/bindings/document.lm2#L33501)

  Set the caption Attribute

  **Call shape [`dom_html_table_element_set_caption`](../../docs/core_catalog/bindings/document.lm2#L33501):**

  ```lm2
  document\dom\libdom\dom_html_table_element_set_caption(input_element input_caption)
  ```

  **C implementation:** [html_table_element.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-233)

  Source: [html_table_element.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-227) · [html_table_element.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-25) · [LMX adapter: document.lm2:33493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33493)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3e7f265a2a9f1dc4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_set_cell_padding`](../../docs/core_catalog/bindings/document.lm2#L33571)

  **Call shape [`dom_html_table_element_set_cell_padding`](../../docs/core_catalog/bindings/document.lm2#L33571):**

  ```lm2
  document\dom\libdom\dom_html_table_element_set_cell_padding(input_table input_cell_padding)
  ```

  **Macro-generated implementation:** [html_table_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-193) · [macro body: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-171)

  Source: [html_table_element.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-67) · [LMX adapter: document.lm2:33564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33564)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e081becaa0e2ce3b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_set_cell_spacing`](../../docs/core_catalog/bindings/document.lm2#L33582)

  **Call shape [`dom_html_table_element_set_cell_spacing`](../../docs/core_catalog/bindings/document.lm2#L33582):**

  ```lm2
  document\dom\libdom\dom_html_table_element_set_cell_spacing(input_table input_cell_spacing)
  ```

  **Macro-generated implementation:** [html_table_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-194) · [macro body: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-171)

  Source: [html_table_element.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-73) · [LMX adapter: document.lm2:33575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33575)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e7c9642e4723831b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_set_frame`](../../docs/core_catalog/bindings/document.lm2#L33593)

  **Call shape [`dom_html_table_element_set_frame`](../../docs/core_catalog/bindings/document.lm2#L33593):**

  ```lm2
  document\dom\libdom\dom_html_table_element_set_frame(input_table input_frame)
  ```

  **Macro-generated implementation:** [html_table_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-195) · [macro body: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-171)

  Source: [html_table_element.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-79) · [LMX adapter: document.lm2:33586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33586)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_34592fcfe5e17ddf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_set_rules`](../../docs/core_catalog/bindings/document.lm2#L33604)

  **Call shape [`dom_html_table_element_set_rules`](../../docs/core_catalog/bindings/document.lm2#L33604):**

  ```lm2
  document\dom\libdom\dom_html_table_element_set_rules(input_table input_rules)
  ```

  **Macro-generated implementation:** [html_table_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-196) · [macro body: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-171)

  Source: [html_table_element.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-85) · [LMX adapter: document.lm2:33597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33597)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cb8e3b130c8d8b36).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_set_summary`](../../docs/core_catalog/bindings/document.lm2#L33615)

  **Call shape [`dom_html_table_element_set_summary`](../../docs/core_catalog/bindings/document.lm2#L33615):**

  ```lm2
  document\dom\libdom\dom_html_table_element_set_summary(input_table input_summary)
  ```

  **Macro-generated implementation:** [html_table_element.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-197) · [macro body: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-171)

  Source: [html_table_element.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-91) · [LMX adapter: document.lm2:33608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33608)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8eda634145b9bc91).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_set_t_foot`](../../docs/core_catalog/bindings/document.lm2#L33514)

  Set the t_foot Attribute

  **Call shape [`dom_html_table_element_set_t_foot`](../../docs/core_catalog/bindings/document.lm2#L33514):**

  ```lm2
  document\dom\libdom\dom_html_table_element_set_t_foot(input_element input_t_foot)
  ```

  **C implementation:** [html_table_element.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-349)

  Source: [html_table_element.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-344) · [html_table_element.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-37) · [LMX adapter: document.lm2:33506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33506)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5d850e5c0c7eb62e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_set_t_head`](../../docs/core_catalog/bindings/document.lm2#L33526)

  Set the t_head Attribute

  **Call shape [`dom_html_table_element_set_t_head`](../../docs/core_catalog/bindings/document.lm2#L33526):**

  ```lm2
  document\dom\libdom\dom_html_table_element_set_t_head(input_element input_t_head)
  ```

  **C implementation:** [html_table_element.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-291)

  Source: [html_table_element.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-285) · [html_table_element.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-31) · [LMX adapter: document.lm2:33518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33518)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0e37df86724cf993).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L33626)

  **Call shape [`dom_html_table_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L33626):**

  ```lm2
  document\dom\libdom\dom_html_table_element_set_width(input_table input_width)
  ```

  **Macro-generated implementation:** [html_table_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-198) · [macro body: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-171)

  Source: [html_table_element.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-97) · [LMX adapter: document.lm2:33619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33619)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b730a65f92bf55cb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_section_element_delete_row`](../../docs/core_catalog/bindings/document.lm2#L34028)

  Delete Row at given Index

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_section_element_delete_row`](../../docs/core_catalog/bindings/document.lm2#L34028):**

  ```lm2
  document\dom\libdom\dom_html_table_section_element_delete_row(input_element input_index)
  ```

  **C implementation:** [html_tablesection_element.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-297)

  Source: [html_tablesection_element.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-290) · [html_tablesection_element.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=en#line-54) · [LMX adapter: document.lm2:34019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34019)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4e3d4fee4b93ab51).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_section_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L34115)

  **Call shape [`dom_html_table_section_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L34115):**

  ```lm2
  document\dom\libdom\dom_html_table_section_element_get_align(input_table_section input_align)
  ```

  **Macro-generated implementation:** [html_tablesection_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-190) · [macro body: html_tablesection_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-154)

  Source: [html_tablesection_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=en#line-23) · [LMX adapter: document.lm2:34108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34108)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_20d7c17124f43f22).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_section_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L34137)

  **Call shape [`dom_html_table_section_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L34137):**

  ```lm2
  document\dom\libdom\dom_html_table_section_element_get_ch(input_table_section input_ch)
  ```

  **Macro-generated implementation:** [html_tablesection_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-191) · [macro body: html_tablesection_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-154)

  Source: [html_tablesection_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=en#line-29) · [LMX adapter: document.lm2:34130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34130)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_986b151785d76786).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_section_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L34126)

  **Call shape [`dom_html_table_section_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L34126):**

  ```lm2
  document\dom\libdom\dom_html_table_section_element_get_ch_off(input_table_section input_ch_off)
  ```

  **Macro-generated implementation:** [html_tablesection_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-192) · [macro body: html_tablesection_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-154)

  Source: [html_tablesection_element.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=en#line-35) · [LMX adapter: document.lm2:34119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34119)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_43d5d72ddba8fd81).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_section_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L34103)

  Get the rows collection

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_section_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L34103):**

  ```lm2
  document\dom\libdom\dom_html_table_section_element_get_rows(input_table_section input_rows)
  ```

  **C implementation:** [html_tablesection_element.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-214)

  Source: [html_tablesection_element.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-207) · [html_tablesection_element.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=en#line-47) · [LMX adapter: document.lm2:34094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34094)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_93dd0a21d9ba0bc3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_section_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L34148)

  **Call shape [`dom_html_table_section_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L34148):**

  ```lm2
  document\dom\libdom\dom_html_table_section_element_get_v_align(input_table_section input_v_align)
  ```

  **Macro-generated implementation:** [html_tablesection_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-193) · [macro body: html_tablesection_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-154)

  Source: [html_tablesection_element.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=en#line-41) · [LMX adapter: document.lm2:34141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34141)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8062387995cf464d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_section_element_insert_row`](../../docs/core_catalog/bindings/document.lm2#L34044)

  Insert Row before the given Index

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_section_element_insert_row`](../../docs/core_catalog/bindings/document.lm2#L34044):**

  ```lm2
  document\dom\libdom\dom_html_table_section_element_insert_row(input_element input_index input_new_row)
  ```

  **C implementation:** [html_tablesection_element.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-230)

  Source: [html_tablesection_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-223) · [html_tablesection_element.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=en#line-50) · [LMX adapter: document.lm2:34033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34033)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e43615b82e8308ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_section_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L34056)

  **Call shape [`dom_html_table_section_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L34056):**

  ```lm2
  document\dom\libdom\dom_html_table_section_element_set_align(input_table_section input_align)
  ```

  **Macro-generated implementation:** [html_tablesection_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-190) · [macro body: html_tablesection_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-171)

  Source: [html_tablesection_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=en#line-26) · [LMX adapter: document.lm2:34049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34049)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_bfed6a2cdfc1bd76).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_section_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L34078)

  **Call shape [`dom_html_table_section_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L34078):**

  ```lm2
  document\dom\libdom\dom_html_table_section_element_set_ch(input_table_section input_ch)
  ```

  **Macro-generated implementation:** [html_tablesection_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-191) · [macro body: html_tablesection_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-171)

  Source: [html_tablesection_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=en#line-32) · [LMX adapter: document.lm2:34071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34071)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_73da1feecc841468).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_section_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L34067)

  **Call shape [`dom_html_table_section_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L34067):**

  ```lm2
  document\dom\libdom\dom_html_table_section_element_set_ch_off(input_table_section input_ch_off)
  ```

  **Macro-generated implementation:** [html_tablesection_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-192) · [macro body: html_tablesection_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-171)

  Source: [html_tablesection_element.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=en#line-38) · [LMX adapter: document.lm2:34060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34060)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_97d0256dbb2d8e24).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_section_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L34089)

  **Call shape [`dom_html_table_section_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L34089):**

  ```lm2
  document\dom\libdom\dom_html_table_section_element_set_v_align(input_table_section input_v_align)
  ```

  **Macro-generated implementation:** [html_tablesection_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-193) · [macro body: html_tablesection_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-171)

  Source: [html_tablesection_element.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=en#line-44) · [LMX adapter: document.lm2:34082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34082)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a8f6ec26b6fe286b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

### Rows

| Arguments | Meaning and use |
| --- | --- |
| `table`, `element` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `index`, `cells`, `cell` | The position of an inserted/deleted row or cell and the resulting node/collection. Caption, t_head and t_foot identify their table sections. |
| `align`, `v_align`, `ch`, `ch_off`, `bg_color` | Alignment, dimensions, spans and cell/column presentation. Get/set pairs return or assign the corresponding DOM property. |

- [`document\dom\dom_html_table_row_element_delete_cell`](../../docs/core_catalog/bindings/document.lm2#L33845)

  Delete Cell at given Index

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_row_element_delete_cell`](../../docs/core_catalog/bindings/document.lm2#L33845):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_delete_cell(input_element input_index)
  ```

  **C implementation:** [html_tablerow_element.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-433)

  Source: [html_tablerow_element.c:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-426) · [html_tablerow_element.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=en#line-60) · [LMX adapter: document.lm2:33836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33836)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_efa90f303973d442).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L33970)

  **Call shape [`dom_html_table_row_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L33970):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_get_align(input_table input_align)
  ```

  **Macro-generated implementation:** [html_tablerow_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-190) · [macro body: html_tablerow_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-153)

  Source: [html_tablerow_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=en#line-20) · [LMX adapter: document.lm2:33963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33963)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2703fab552c3eea1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L33981)

  **Call shape [`dom_html_table_row_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L33981):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_get_bg_color(input_table input_bg_color)
  ```

  **Macro-generated implementation:** [html_tablerow_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-191) · [macro body: html_tablerow_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-153)

  Source: [html_tablerow_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=en#line-26) · [LMX adapter: document.lm2:33974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33974)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7c424fe25c67c51b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_get_cells`](../../docs/core_catalog/bindings/document.lm2#L33958)

  Get the Cells collection

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_row_element_get_cells`](../../docs/core_catalog/bindings/document.lm2#L33958):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_get_cells(input_element input_cells)
  ```

  <a id="worked-capi_163e0611e5cfed46"></a>
  **LMX example · `dom_html_table_row_element_get_cells`**

  Call `dom_html_table_row_element_get_cells` once and compare the status with the one expected for this case.

  ```lm2
  document\dom\libdom\dom_exception: observed := document\dom\libdom\dom_html_table_row_element_get_cells(element cells)
  int: matched := observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [html_tablerow_element.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-350)

  Source: [html_tablerow_element.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-343) · [html_tablerow_element.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=en#line-56) · [LMX adapter: document.lm2:33949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33949)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_163e0611e5cfed46).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L34003)

  **Call shape [`dom_html_table_row_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L34003):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_get_ch(input_table input_ch)
  ```

  **Macro-generated implementation:** [html_tablerow_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-192) · [macro body: html_tablerow_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-153)

  Source: [html_tablerow_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=en#line-32) · [LMX adapter: document.lm2:33996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33996)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_973a6ba63d42786e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L33992)

  **Call shape [`dom_html_table_row_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L33992):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_get_ch_off(input_table input_ch_off)
  ```

  **Macro-generated implementation:** [html_tablerow_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-193) · [macro body: html_tablerow_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-153)

  Source: [html_tablerow_element.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=en#line-38) · [LMX adapter: document.lm2:33985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33985)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6d69ec8086a80cf5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_get_row_index`](../../docs/core_catalog/bindings/document.lm2#L33931)

  Get the index of the Row in logical order

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_row_element_get_row_index`](../../docs/core_catalog/bindings/document.lm2#L33931):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_get_row_index(input_table input_index)
  ```

  **C implementation:** [html_tablerow_element.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-203)

  Source: [html_tablerow_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-196) · [html_tablerow_element.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=en#line-50) · [LMX adapter: document.lm2:33922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33922)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_50a83641e22ef8f6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_get_section_row_index`](../../docs/core_catalog/bindings/document.lm2#L33944)

  Get the index of a row within its Section

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_row_element_get_section_row_index`](../../docs/core_catalog/bindings/document.lm2#L33944):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_get_section_row_index(input_table_row input_section_row_index)
  ```

  **C implementation:** [html_tablerow_element.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-300)

  Source: [html_tablerow_element.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-293) · [html_tablerow_element.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=en#line-53) · [LMX adapter: document.lm2:33935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33935)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_30c67cd5cb2e7ed8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L34014)

  **Call shape [`dom_html_table_row_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L34014):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_get_v_align(input_table input_v_align)
  ```

  **Macro-generated implementation:** [html_tablerow_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-194) · [macro body: html_tablerow_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-153)

  Source: [html_tablerow_element.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=en#line-44) · [LMX adapter: document.lm2:34007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-34007)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5c15b3d51787e78c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_insert_cell`](../../docs/core_catalog/bindings/document.lm2#L33861)

  Insert Cell before the given Index

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_row_element_insert_cell`](../../docs/core_catalog/bindings/document.lm2#L33861):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_insert_cell(input_element input_index input_cell)
  ```

  **C implementation:** [html_tablerow_element.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-366)

  Source: [html_tablerow_element.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-359) · [html_tablerow_element.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=en#line-64) · [LMX adapter: document.lm2:33850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33850)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cddb5d3527342110).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L33873)

  **Call shape [`dom_html_table_row_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L33873):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_set_align(input_table input_align)
  ```

  **Macro-generated implementation:** [html_tablerow_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-190) · [macro body: html_tablerow_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-170)

  Source: [html_tablerow_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=en#line-23) · [LMX adapter: document.lm2:33866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33866)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_39e3b69f1ab564c9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L33884)

  **Call shape [`dom_html_table_row_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L33884):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_set_bg_color(input_table input_bg_color)
  ```

  **Macro-generated implementation:** [html_tablerow_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-191) · [macro body: html_tablerow_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-170)

  Source: [html_tablerow_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=en#line-29) · [LMX adapter: document.lm2:33877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33877)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_23a87d7bcefc3f20).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L33906)

  **Call shape [`dom_html_table_row_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L33906):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_set_ch(input_table input_ch)
  ```

  **Macro-generated implementation:** [html_tablerow_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-192) · [macro body: html_tablerow_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-170)

  Source: [html_tablerow_element.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=en#line-35) · [LMX adapter: document.lm2:33899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33899)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6089a2411282165e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L33895)

  **Call shape [`dom_html_table_row_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L33895):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_set_ch_off(input_table input_ch_off)
  ```

  **Macro-generated implementation:** [html_tablerow_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-193) · [macro body: html_tablerow_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-170)

  Source: [html_tablerow_element.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=en#line-41) · [LMX adapter: document.lm2:33888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33888)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cde6fcf4f5237469).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L33917)

  **Call shape [`dom_html_table_row_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L33917):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_set_v_align(input_table input_v_align)
  ```

  **Macro-generated implementation:** [html_tablerow_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-194) · [macro body: html_tablerow_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-170)

  Source: [html_tablerow_element.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=en#line-47) · [LMX adapter: document.lm2:33910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33910)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a3a978eaa11178fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

### Cells

| Arguments | Meaning and use |
| --- | --- |
| `table_cell`, `ele` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `align`, `v_align`, `ch`, `ch_off`, `width`, `height`, `col_span`, `row_span` | Alignment, dimensions, spans and cell/column presentation. Get/set pairs return or assign the corresponding DOM property. |

- [`document\dom\dom_html_table_cell_element_get_abbr`](../../docs/core_catalog/bindings/document.lm2#L33210)

  **Call shape [`dom_html_table_cell_element_get_abbr`](../../docs/core_catalog/bindings/document.lm2#L33210):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_abbr(input_table_cell input_abbr)
  ```

  **Macro-generated implementation:** [html_tablecell_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-188) · [macro body: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-151)

  Source: [html_tablecell_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-23) · [LMX adapter: document.lm2:33203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33203)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a7d350bfe7d4102a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L33221)

  **Call shape [`dom_html_table_cell_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L33221):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_align(input_table_cell input_align)
  ```

  **Macro-generated implementation:** [html_tablecell_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-189) · [macro body: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-151)

  Source: [html_tablecell_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-29) · [LMX adapter: document.lm2:33214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33214)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f4cdfb9873347d45).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_axis`](../../docs/core_catalog/bindings/document.lm2#L33232)

  **Call shape [`dom_html_table_cell_element_get_axis`](../../docs/core_catalog/bindings/document.lm2#L33232):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_axis(input_table_cell input_axis)
  ```

  **Macro-generated implementation:** [html_tablecell_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-190) · [macro body: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-151)

  Source: [html_tablecell_element.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-35) · [LMX adapter: document.lm2:33225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33225)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_bfe2b16d7c54f89e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L33243)

  **Call shape [`dom_html_table_cell_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L33243):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_bg_color(input_table_cell input_bg_color)
  ```

  **Macro-generated implementation:** [html_tablecell_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-191) · [macro body: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-151)

  Source: [html_tablecell_element.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-41) · [LMX adapter: document.lm2:33236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33236)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_17590f593e60a8ce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_cell_index`](../../docs/core_catalog/bindings/document.lm2#L33035)

  Get the cell_index property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_cell_element_get_cell_index`](../../docs/core_catalog/bindings/document.lm2#L33035):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_cell_index(input_table_cell input_cell_index)
  ```

  **C implementation:** [html_tablecell_element.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-207)

  Source: [html_tablecell_element.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-200) · [html_tablecell_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-20) · [LMX adapter: document.lm2:33026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33026)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_36bb363bc8925b74).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L33265)

  **Call shape [`dom_html_table_cell_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L33265):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_ch(input_table_cell input_ch)
  ```

  **Macro-generated implementation:** [html_tablecell_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-192) · [macro body: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-151)

  Source: [html_tablecell_element.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-47) · [LMX adapter: document.lm2:33258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33258)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7f868f00aa2d40fb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L33254)

  **Call shape [`dom_html_table_cell_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L33254):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_ch_off(input_table_cell input_ch_off)
  ```

  **Macro-generated implementation:** [html_tablecell_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-193) · [macro body: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-151)

  Source: [html_tablecell_element.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-53) · [LMX adapter: document.lm2:33247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33247)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_bfce7067d6a52461).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_col_span`](../../docs/core_catalog/bindings/document.lm2#L33171)

  Get the col_span property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_cell_element_get_col_span`](../../docs/core_catalog/bindings/document.lm2#L33171):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_col_span(input_table_cell input_col_span)
  ```

  **C implementation:** [html_tablecell_element.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-266)

  Source: [html_tablecell_element.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-259) · [html_tablecell_element.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-89) · [LMX adapter: document.lm2:33162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33162)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_123dd34c02f75b50).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_headers`](../../docs/core_catalog/bindings/document.lm2#L33276)

  **Call shape [`dom_html_table_cell_element_get_headers`](../../docs/core_catalog/bindings/document.lm2#L33276):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_headers(input_table_cell input_headers)
  ```

  **Macro-generated implementation:** [html_tablecell_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-194) · [macro body: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-151)

  Source: [html_tablecell_element.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-59) · [LMX adapter: document.lm2:33269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33269)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cde79d56d0761f98).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L33287)

  **Call shape [`dom_html_table_cell_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L33287):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_height(input_table_cell input_height)
  ```

  **Macro-generated implementation:** [html_tablecell_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-195) · [macro body: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-151)

  Source: [html_tablecell_element.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-65) · [LMX adapter: document.lm2:33280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33280)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_54a6e7774694bb5b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_no_wrap`](../../docs/core_catalog/bindings/document.lm2#L33198)

  Get the no_wrap property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_cell_element_get_no_wrap`](../../docs/core_catalog/bindings/document.lm2#L33198):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_no_wrap(input_ele input_no_wrap)
  ```

  **C implementation:** [html_tablecell_element.c:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-322)

  Source: [html_tablecell_element.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-315) · [html_tablecell_element.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-101) · [LMX adapter: document.lm2:33189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33189)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8f0d2eda9a8362ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_row_span`](../../docs/core_catalog/bindings/document.lm2#L33184)

  Get the row_span property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_cell_element_get_row_span`](../../docs/core_catalog/bindings/document.lm2#L33184):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_row_span(input_table_cell input_row_span)
  ```

  **C implementation:** [html_tablecell_element.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-294)

  Source: [html_tablecell_element.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-287) · [html_tablecell_element.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-95) · [LMX adapter: document.lm2:33175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33175)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2b2ddcda1f3bd3ea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_scope`](../../docs/core_catalog/bindings/document.lm2#L33298)

  **Call shape [`dom_html_table_cell_element_get_scope`](../../docs/core_catalog/bindings/document.lm2#L33298):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_scope(input_table_cell input_scope)
  ```

  **Macro-generated implementation:** [html_tablecell_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-196) · [macro body: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-151)

  Source: [html_tablecell_element.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-71) · [LMX adapter: document.lm2:33291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33291)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_81c0fa5bb5b7616e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L33309)

  **Call shape [`dom_html_table_cell_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L33309):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_v_align(input_table_cell input_v_align)
  ```

  **Macro-generated implementation:** [html_tablecell_element.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-197) · [macro body: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-151)

  Source: [html_tablecell_element.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-77) · [LMX adapter: document.lm2:33302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33302)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_951da6b1e9efd2ef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L33320)

  **Call shape [`dom_html_table_cell_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L33320):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_width(input_table_cell input_width)
  ```

  <a id="worked-capi_86a09224c66186af"></a>
  **LMX example · `dom_html_table_cell_element_get_width`**

  Call `dom_html_table_cell_element_get_width` once and compare the status with the one expected for this case.

  ```lm2
  document\dom\libdom\dom_exception: observed := document\dom\libdom\dom_html_table_cell_element_get_width(table_cell width)
  int: matched := observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **Macro-generated implementation:** [html_tablecell_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-198) · [macro body: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-151)

  Source: [html_tablecell_element.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-83) · [LMX adapter: document.lm2:33313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33313)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_86a09224c66186af).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_abbr`](../../docs/core_catalog/bindings/document.lm2#L33047)

  **Call shape [`dom_html_table_cell_element_set_abbr`](../../docs/core_catalog/bindings/document.lm2#L33047):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_abbr(input_table_cell input_abbr)
  ```

  **Macro-generated implementation:** [html_tablecell_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-188) · [macro body: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-168)

  Source: [html_tablecell_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-26) · [LMX adapter: document.lm2:33040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33040)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_16251a62351470e8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L33058)

  **Call shape [`dom_html_table_cell_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L33058):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_align(input_table_cell input_align)
  ```

  **Macro-generated implementation:** [html_tablecell_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-189) · [macro body: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-168)

  Source: [html_tablecell_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-32) · [LMX adapter: document.lm2:33051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33051)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_761932a50f00ae73).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_axis`](../../docs/core_catalog/bindings/document.lm2#L33069)

  **Call shape [`dom_html_table_cell_element_set_axis`](../../docs/core_catalog/bindings/document.lm2#L33069):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_axis(input_table_cell input_axis)
  ```

  **Macro-generated implementation:** [html_tablecell_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-190) · [macro body: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-168)

  Source: [html_tablecell_element.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-38) · [LMX adapter: document.lm2:33062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33062)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4b363352cd55f243).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L33080)

  **Call shape [`dom_html_table_cell_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L33080):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_bg_color(input_table_cell input_bg_color)
  ```

  **Macro-generated implementation:** [html_tablecell_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-191) · [macro body: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-168)

  Source: [html_tablecell_element.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-44) · [LMX adapter: document.lm2:33073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33073)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cd55cbd896cf7ec8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L33102)

  **Call shape [`dom_html_table_cell_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L33102):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_ch(input_table_cell input_ch)
  ```

  **Macro-generated implementation:** [html_tablecell_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-192) · [macro body: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-168)

  Source: [html_tablecell_element.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-50) · [LMX adapter: document.lm2:33095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33095)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c10295c2f1675b29).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L33091)

  **Call shape [`dom_html_table_cell_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L33091):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_ch_off(input_table_cell input_ch_off)
  ```

  **Macro-generated implementation:** [html_tablecell_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-193) · [macro body: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-168)

  Source: [html_tablecell_element.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-56) · [LMX adapter: document.lm2:33084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33084)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_13906546941367b8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_col_span`](../../docs/core_catalog/bindings/document.lm2#L32994)

  Set the col_span property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_cell_element_set_col_span`](../../docs/core_catalog/bindings/document.lm2#L32994):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_col_span(input_table_cell input_col_span)
  ```

  **C implementation:** [html_tablecell_element.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-280)

  Source: [html_tablecell_element.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-273) · [html_tablecell_element.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-92) · [LMX adapter: document.lm2:32985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32985)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_159b4f81ac0ba10a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_headers`](../../docs/core_catalog/bindings/document.lm2#L33113)

  **Call shape [`dom_html_table_cell_element_set_headers`](../../docs/core_catalog/bindings/document.lm2#L33113):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_headers(input_table_cell input_headers)
  ```

  **Macro-generated implementation:** [html_tablecell_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-194) · [macro body: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-168)

  Source: [html_tablecell_element.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-62) · [LMX adapter: document.lm2:33106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33106)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_370080f7cec285e7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L33124)

  **Call shape [`dom_html_table_cell_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L33124):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_height(input_table_cell input_height)
  ```

  **Macro-generated implementation:** [html_tablecell_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-195) · [macro body: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-168)

  Source: [html_tablecell_element.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-68) · [LMX adapter: document.lm2:33117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33117)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e85be3f2f20ce6e9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_no_wrap`](../../docs/core_catalog/bindings/document.lm2#L33021)

  Set the no_wrap property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_cell_element_set_no_wrap`](../../docs/core_catalog/bindings/document.lm2#L33021):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_no_wrap(input_ele input_no_wrap)
  ```

  **C implementation:** [html_tablecell_element.c:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-336)

  Source: [html_tablecell_element.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-329) · [html_tablecell_element.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-104) · [LMX adapter: document.lm2:33012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33012)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cf6e827514eb137c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_row_span`](../../docs/core_catalog/bindings/document.lm2#L33007)

  Set the row_span property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_cell_element_set_row_span`](../../docs/core_catalog/bindings/document.lm2#L33007):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_row_span(input_table_cell input_row_span)
  ```

  **C implementation:** [html_tablecell_element.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-308)

  Source: [html_tablecell_element.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-301) · [html_tablecell_element.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-98) · [LMX adapter: document.lm2:32998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32998)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_be8b498e7419e589).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_scope`](../../docs/core_catalog/bindings/document.lm2#L33135)

  **Call shape [`dom_html_table_cell_element_set_scope`](../../docs/core_catalog/bindings/document.lm2#L33135):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_scope(input_table_cell input_scope)
  ```

  **Macro-generated implementation:** [html_tablecell_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-196) · [macro body: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-168)

  Source: [html_tablecell_element.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-74) · [LMX adapter: document.lm2:33128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33128)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_df498e9ac430510c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L33146)

  **Call shape [`dom_html_table_cell_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L33146):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_v_align(input_table_cell input_v_align)
  ```

  **Macro-generated implementation:** [html_tablecell_element.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-197) · [macro body: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-168)

  Source: [html_tablecell_element.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-80) · [LMX adapter: document.lm2:33139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33139)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8297dd3719a733f4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L33157)

  **Call shape [`dom_html_table_cell_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L33157):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_width(input_table_cell input_width)
  ```

  **Macro-generated implementation:** [html_tablecell_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-198) · [macro body: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-168)

  Source: [html_tablecell_element.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-86) · [LMX adapter: document.lm2:33150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33150)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0c29e0f4cf591fcf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

### Columns and column groups

| Arguments | Meaning and use |
| --- | --- |
| `table_col` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `align`, `v_align`, `ch`, `ch_off`, `width`, `span` | Alignment, dimensions, spans and cell/column presentation. Get/set pairs return or assign the corresponding DOM property. |

- [`document\dom\dom_html_table_col_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L33401)

  **Call shape [`dom_html_table_col_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L33401):**

  ```lm2
  document\dom\libdom\dom_html_table_col_element_get_align(input_table_col input_align)
  ```

  **Macro-generated implementation:** [html_tablecol_element.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-210) · [macro body: html_tablecol_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-174)

  Source: [html_tablecol_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=en#line-18) · [LMX adapter: document.lm2:33394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33394)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cf086ae0d6395a37).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_col_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L33423)

  **Call shape [`dom_html_table_col_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L33423):**

  ```lm2
  document\dom\libdom\dom_html_table_col_element_get_ch(input_table_col input_ch)
  ```

  **Macro-generated implementation:** [html_tablecol_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-211) · [macro body: html_tablecol_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-174)

  Source: [html_tablecol_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=en#line-24) · [LMX adapter: document.lm2:33416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33416)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c188e2f953473ffa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_col_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L33412)

  **Call shape [`dom_html_table_col_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L33412):**

  ```lm2
  document\dom\libdom\dom_html_table_col_element_get_ch_off(input_table_col input_ch_off)
  ```

  **Macro-generated implementation:** [html_tablecol_element.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-212) · [macro body: html_tablecol_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-174)

  Source: [html_tablecol_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=en#line-30) · [LMX adapter: document.lm2:33405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33405)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d1a97c9144dca986).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_col_element_get_span`](../../docs/core_catalog/bindings/document.lm2#L33389)

  Get the width Property

  **Call shape [`dom_html_table_col_element_get_span`](../../docs/core_catalog/bindings/document.lm2#L33389):**

  ```lm2
  document\dom\libdom\dom_html_table_col_element_get_span(input_table_col input_span)
  ```

  **C implementation:** [html_tablecol_element.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-92)

  Source: [html_tablecol_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-87) · [html_tablecol_element.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=en#line-48) · [LMX adapter: document.lm2:33381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33381)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4be38122f1e9ea17).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_col_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L33434)

  **Call shape [`dom_html_table_col_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L33434):**

  ```lm2
  document\dom\libdom\dom_html_table_col_element_get_v_align(input_table_col input_v_align)
  ```

  **Macro-generated implementation:** [html_tablecol_element.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-213) · [macro body: html_tablecol_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-174)

  Source: [html_tablecol_element.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=en#line-36) · [LMX adapter: document.lm2:33427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33427)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_34a9e439966816da).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_col_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L33445)

  **Call shape [`dom_html_table_col_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L33445):**

  ```lm2
  document\dom\libdom\dom_html_table_col_element_get_width(input_table_col input_width)
  ```

  <a id="worked-capi_08845ddee151fd97"></a>
  **LMX example · `dom_html_table_col_element_get_width`**

  Call `dom_html_table_col_element_get_width` once and compare the status with the one expected for this case.

  ```lm2
  document\dom\libdom\dom_exception: observed := document\dom\libdom\dom_html_table_col_element_get_width(table_col width)
  int: matched := observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **Macro-generated implementation:** [html_tablecol_element.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-214) · [macro body: html_tablecol_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-174)

  Source: [html_tablecol_element.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=en#line-42) · [LMX adapter: document.lm2:33438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33438)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_08845ddee151fd97).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_col_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L33332)

  **Call shape [`dom_html_table_col_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L33332):**

  ```lm2
  document\dom\libdom\dom_html_table_col_element_set_align(input_table_col input_align)
  ```

  **Macro-generated implementation:** [html_tablecol_element.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-210) · [macro body: html_tablecol_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-191)

  Source: [html_tablecol_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=en#line-21) · [LMX adapter: document.lm2:33325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33325)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_24f7aa8afa3d9984).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_col_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L33354)

  **Call shape [`dom_html_table_col_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L33354):**

  ```lm2
  document\dom\libdom\dom_html_table_col_element_set_ch(input_table_col input_ch)
  ```

  **Macro-generated implementation:** [html_tablecol_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-211) · [macro body: html_tablecol_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-191)

  Source: [html_tablecol_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=en#line-27) · [LMX adapter: document.lm2:33347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33347)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7138dffad50a6383).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_col_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L33343)

  **Call shape [`dom_html_table_col_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L33343):**

  ```lm2
  document\dom\libdom\dom_html_table_col_element_set_ch_off(input_table_col input_ch_off)
  ```

  **Macro-generated implementation:** [html_tablecol_element.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-212) · [macro body: html_tablecol_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-191)

  Source: [html_tablecol_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=en#line-33) · [LMX adapter: document.lm2:33336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33336)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2b1e2d6f4ee2d606).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_col_element_set_span`](../../docs/core_catalog/bindings/document.lm2#L33458)

  Set the width Property

  **Call shape [`dom_html_table_col_element_set_span`](../../docs/core_catalog/bindings/document.lm2#L33458):**

  ```lm2
  document\dom\libdom\dom_html_table_col_element_set_span(input_table_col input_span)
  ```

  **C implementation:** [html_tablecol_element.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-104)

  Source: [html_tablecol_element.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-99) · [html_tablecol_element.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=en#line-51) · [LMX adapter: document.lm2:33450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33450)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_35be6466d55cf723).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_col_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L33365)

  **Call shape [`dom_html_table_col_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L33365):**

  ```lm2
  document\dom\libdom\dom_html_table_col_element_set_v_align(input_table_col input_v_align)
  ```

  **Macro-generated implementation:** [html_tablecol_element.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-213) · [macro body: html_tablecol_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-191)

  Source: [html_tablecol_element.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=en#line-39) · [LMX adapter: document.lm2:33358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33358)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7ae555027d82ab74).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_col_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L33376)

  **Call shape [`dom_html_table_col_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L33376):**

  ```lm2
  document\dom\libdom\dom_html_table_col_element_set_width(input_table_col input_width)
  ```

  **Macro-generated implementation:** [html_tablecol_element.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-214) · [macro body: html_tablecol_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-191)

  Source: [html_tablecol_element.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=en#line-45) · [LMX adapter: document.lm2:33369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33369)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ee5c98835baa2ed1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

[All operator groups](../operators.en.md) · [DOM document trees](document-dom.en.md)
