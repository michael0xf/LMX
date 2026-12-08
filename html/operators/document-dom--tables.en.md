# Tables

Tables — the LibDOM library.

[All operator groups](../operators.en.md) · [DOM document trees](document-dom.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\dom`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LibDOM | [Help](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L26473) | Build and inspect DOM objects with reference-counted strings and nodes. |

<a id="purpose-tables"></a>
## Tables

A DOM table contains sections, rows and cells. Insertion changes its structure; cell and column properties describe spanning, alignment and presentation.

### Tables and sections

| Arguments | Meaning and use |
| --- | --- |
| `element`, `table`, `table_section` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `index`, `caption`, `t_head`, `t_foot`, `rows`, `row_out`, `new_row`, `t_bodies` | The position of an inserted/deleted row or cell and the resulting node/collection. Caption, t_head and t_foot identify their table sections. |
| `align`, `v_align`, `ch`, `ch_off`, `width`, `bg_color`, `border`, `cell_padding` | Alignment, dimensions, spans and cell/column presentation. Get/set pairs return or assign the corresponding DOM property. |

- [`document\dom\dom_html_table_caption_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L32879)

  **Call shape [`dom_html_table_caption_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L32879):**

  ```lm2
  document\dom\libdom\dom_html_table_caption_element_get_align(input_element input_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablecaption_element.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecaption_element.c&lang=en#line-186) · [macro body: html_tablecaption_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecaption_element.c&lang=en#line-150)

  Source: [html_tablecaption_element.h:17](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecaption_element.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_92c26a22fb15da4d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_caption_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L32867)

  **Call shape [`dom_html_table_caption_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L32867):**

  ```lm2
  document\dom\libdom\dom_html_table_caption_element_set_align(input_element input_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablecaption_element.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecaption_element.c&lang=en#line-186) · [macro body: html_tablecaption_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecaption_element.c&lang=en#line-167)

  Source: [html_tablecaption_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecaption_element.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_37ceaa49e088f954).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_create_caption`](../../docs/core_catalog/bindings/document.lm2#L33566)

  Get or Create the table caption

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_element_create_caption`](../../docs/core_catalog/bindings/document.lm2#L33566):**

  ```lm2
  document\dom\libdom\dom_html_table_element_create_caption(input_element input_caption)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_table_element.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-452)

  Source: [html_table_element.c:445](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L445) · [html_table_element.h:100](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L100)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_187f090cba1fc744).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_create_t_foot`](../../docs/core_catalog/bindings/document.lm2#L33579)

  Get or Create the table Foot

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_element_create_t_foot`](../../docs/core_catalog/bindings/document.lm2#L33579):**

  ```lm2
  document\dom\libdom\dom_html_table_element_create_t_foot(input_element input_t_foot)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_table_element.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-525)

  Source: [html_table_element.c:518](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L518) · [html_table_element.h:114](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cb193551fd4a003f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_create_t_head`](../../docs/core_catalog/bindings/document.lm2#L33592)

  Get or Create the table Head

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_element_create_t_head`](../../docs/core_catalog/bindings/document.lm2#L33592):**

  ```lm2
  document\dom\libdom\dom_html_table_element_create_t_head(input_element input_t_head)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_table_element.c:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-601)

  Source: [html_table_element.c:594](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L594) · [html_table_element.h:107](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0f8b6e8b5e9792ac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_delete_caption`](../../docs/core_catalog/bindings/document.lm2#L36601)

  Delete the table caption, if one exists

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_element_delete_caption`](../../docs/core_catalog/bindings/document.lm2#L36601):**

  ```lm2
  document\dom\libdom\dom_html_table_element_delete_caption(input_element)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_table_element.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-497)

  Source: [html_table_element.c:491](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L491) · [html_table_element.h:104](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L104)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_bc91010144783839).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_delete_row`](../../docs/core_catalog/bindings/document.lm2#L33371)

  Delete the table Head, if one exists

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_element_delete_row`](../../docs/core_catalog/bindings/document.lm2#L33371):**

  ```lm2
  document\dom\libdom\dom_html_table_element_delete_row(input_element input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_table_element.c:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-909)

  Source: [html_table_element.c:903](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L903) · [html_table_element.h:125](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L125)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_087ff465031dc21e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_delete_t_foot`](../../docs/core_catalog/bindings/document.lm2#L36608)

  Delete the table Foot, if one exists

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_element_delete_t_foot`](../../docs/core_catalog/bindings/document.lm2#L36608):**

  ```lm2
  document\dom\libdom\dom_html_table_element_delete_t_foot(input_element)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_table_element.c:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-573)

  Source: [html_table_element.c:567](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L567) · [html_table_element.h:118](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_980c7403605c795e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_delete_t_head`](../../docs/core_catalog/bindings/document.lm2#L36615)

  Delete the table Head, if one exists

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_element_delete_t_head`](../../docs/core_catalog/bindings/document.lm2#L36615):**

  ```lm2
  document\dom\libdom\dom_html_table_element_delete_t_head(input_element)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_table_element.c:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-650)

  Source: [html_table_element.c:644](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L644) · [html_table_element.h:111](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L111)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4e0dc51d82d56e0c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L33642)

  **Call shape [`dom_html_table_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L33642):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_align(input_table input_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_table_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-190) · [macro body: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-154)

  Source: [html_table_element.h:46](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L46)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b473a89a2c0656dc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L33653)

  **Call shape [`dom_html_table_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L33653):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_bg_color(input_table input_bg_color)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_table_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-191) · [macro body: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-154)

  Source: [html_table_element.h:52](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_fa1a17cafd19030d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_border`](../../docs/core_catalog/bindings/document.lm2#L33664)

  **Call shape [`dom_html_table_element_get_border`](../../docs/core_catalog/bindings/document.lm2#L33664):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_border(input_table input_border)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_table_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-192) · [macro body: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-154)

  Source: [html_table_element.h:58](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_90388615679fec09).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_caption`](../../docs/core_catalog/bindings/document.lm2#L33605)

  Get the caption Attribute

  **Call shape [`dom_html_table_element_get_caption`](../../docs/core_catalog/bindings/document.lm2#L33605):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_caption(input_element input_caption)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_table_element.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-205)

  Source: [html_table_element.c:200](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L200) · [html_table_element.h:22](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L22)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8d1da6617797d345).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_cell_padding`](../../docs/core_catalog/bindings/document.lm2#L33675)

  **Call shape [`dom_html_table_element_get_cell_padding`](../../docs/core_catalog/bindings/document.lm2#L33675):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_cell_padding(input_table input_cell_padding)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_table_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-193) · [macro body: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-154)

  Source: [html_table_element.h:64](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L64)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9fd8d3487d0075ad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_cell_spacing`](../../docs/core_catalog/bindings/document.lm2#L33686)

  **Call shape [`dom_html_table_element_get_cell_spacing`](../../docs/core_catalog/bindings/document.lm2#L33686):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_cell_spacing(input_table input_cell_spacing)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_table_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-194) · [macro body: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-154)

  Source: [html_table_element.h:70](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e271bbf4f3079bac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_frame`](../../docs/core_catalog/bindings/document.lm2#L33697)

  **Call shape [`dom_html_table_element_get_frame`](../../docs/core_catalog/bindings/document.lm2#L33697):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_frame(input_table input_frame)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_table_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-195) · [macro body: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-154)

  Source: [html_table_element.h:76](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0bd4003bc448b5b9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L33539)

  Get the rows collection

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L33539):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_rows(input_element input_rows)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_table_element.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-401)

  Source: [html_table_element.c:394](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L394) · [html_table_element.h:40](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_35a323ac58e0482d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_rules`](../../docs/core_catalog/bindings/document.lm2#L33708)

  **Call shape [`dom_html_table_element_get_rules`](../../docs/core_catalog/bindings/document.lm2#L33708):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_rules(input_table input_rules)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_table_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-196) · [macro body: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-154)

  Source: [html_table_element.h:82](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_db010afe0722d046).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_summary`](../../docs/core_catalog/bindings/document.lm2#L33719)

  **Call shape [`dom_html_table_element_get_summary`](../../docs/core_catalog/bindings/document.lm2#L33719):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_summary(input_table input_summary)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_table_element.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-197) · [macro body: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-154)

  Source: [html_table_element.h:88](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L88)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8a2c8a5712c40c54).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_t_bodies`](../../docs/core_catalog/bindings/document.lm2#L33552)

  Get the tBodies collection

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_element_get_t_bodies`](../../docs/core_catalog/bindings/document.lm2#L33552):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_t_bodies(input_element input_t_bodies)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_table_element.c:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-436)

  Source: [html_table_element.c:428](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L428) · [html_table_element.h:43](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7a372078298c5183).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_t_foot`](../../docs/core_catalog/bindings/document.lm2#L33618)

  Get the t_foot Attribute

  **Call shape [`dom_html_table_element_get_t_foot`](../../docs/core_catalog/bindings/document.lm2#L33618):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_t_foot(input_element input_t_foot)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_table_element.c:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-322)

  Source: [html_table_element.c:317](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L317) · [html_table_element.h:34](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3c9bc747b814e911).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_t_head`](../../docs/core_catalog/bindings/document.lm2#L33630)

  Get the t_head Attribute

  **Call shape [`dom_html_table_element_get_t_head`](../../docs/core_catalog/bindings/document.lm2#L33630):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_t_head(input_element input_t_head)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_table_element.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-264)

  Source: [html_table_element.c:259](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L259) · [html_table_element.h:28](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L28)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ffcb674566d17226).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L33730)

  **Call shape [`dom_html_table_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L33730):**

  ```lm2
  document\dom\libdom\dom_html_table_element_get_width(input_table input_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_table_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-198) · [macro body: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-154)

  Source: [html_table_element.h:94](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L94)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1f627f46348f578d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_insert_row`](../../docs/core_catalog/bindings/document.lm2#L33387)

  Insert a new Row into the table

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_element_insert_row`](../../docs/core_catalog/bindings/document.lm2#L33387):**

  ```lm2
  document\dom\libdom\dom_html_table_element_insert_row(input_element input_index input_row_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_table_element.c:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-737)

  Source: [html_table_element.c:730](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L730) · [html_table_element.h:121](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ff26a79e893e6a8b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L33437)

  **Call shape [`dom_html_table_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L33437):**

  ```lm2
  document\dom\libdom\dom_html_table_element_set_align(input_table input_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_table_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-190) · [macro body: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-171)

  Source: [html_table_element.h:49](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9a401d3645173c02).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L33448)

  **Call shape [`dom_html_table_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L33448):**

  ```lm2
  document\dom\libdom\dom_html_table_element_set_bg_color(input_table input_bg_color)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_table_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-191) · [macro body: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-171)

  Source: [html_table_element.h:55](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f174fe0a00aa70e8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_set_border`](../../docs/core_catalog/bindings/document.lm2#L33459)

  **Call shape [`dom_html_table_element_set_border`](../../docs/core_catalog/bindings/document.lm2#L33459):**

  ```lm2
  document\dom\libdom\dom_html_table_element_set_border(input_table input_border)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_table_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-192) · [macro body: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-171)

  Source: [html_table_element.h:61](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_aa170241b3748787).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_set_caption`](../../docs/core_catalog/bindings/document.lm2#L33400)

  Set the caption Attribute

  **Call shape [`dom_html_table_element_set_caption`](../../docs/core_catalog/bindings/document.lm2#L33400):**

  ```lm2
  document\dom\libdom\dom_html_table_element_set_caption(input_element input_caption)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_table_element.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-233)

  Source: [html_table_element.c:227](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L227) · [html_table_element.h:25](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3e7f265a2a9f1dc4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_set_cell_padding`](../../docs/core_catalog/bindings/document.lm2#L33470)

  **Call shape [`dom_html_table_element_set_cell_padding`](../../docs/core_catalog/bindings/document.lm2#L33470):**

  ```lm2
  document\dom\libdom\dom_html_table_element_set_cell_padding(input_table input_cell_padding)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_table_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-193) · [macro body: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-171)

  Source: [html_table_element.h:67](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e081becaa0e2ce3b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_set_cell_spacing`](../../docs/core_catalog/bindings/document.lm2#L33481)

  **Call shape [`dom_html_table_element_set_cell_spacing`](../../docs/core_catalog/bindings/document.lm2#L33481):**

  ```lm2
  document\dom\libdom\dom_html_table_element_set_cell_spacing(input_table input_cell_spacing)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_table_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-194) · [macro body: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-171)

  Source: [html_table_element.h:73](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e7c9642e4723831b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_set_frame`](../../docs/core_catalog/bindings/document.lm2#L33492)

  **Call shape [`dom_html_table_element_set_frame`](../../docs/core_catalog/bindings/document.lm2#L33492):**

  ```lm2
  document\dom\libdom\dom_html_table_element_set_frame(input_table input_frame)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_table_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-195) · [macro body: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-171)

  Source: [html_table_element.h:79](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L79)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_34592fcfe5e17ddf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_set_rules`](../../docs/core_catalog/bindings/document.lm2#L33503)

  **Call shape [`dom_html_table_element_set_rules`](../../docs/core_catalog/bindings/document.lm2#L33503):**

  ```lm2
  document\dom\libdom\dom_html_table_element_set_rules(input_table input_rules)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_table_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-196) · [macro body: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-171)

  Source: [html_table_element.h:85](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cb8e3b130c8d8b36).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_set_summary`](../../docs/core_catalog/bindings/document.lm2#L33514)

  **Call shape [`dom_html_table_element_set_summary`](../../docs/core_catalog/bindings/document.lm2#L33514):**

  ```lm2
  document\dom\libdom\dom_html_table_element_set_summary(input_table input_summary)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_table_element.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-197) · [macro body: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-171)

  Source: [html_table_element.h:91](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8eda634145b9bc91).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_set_t_foot`](../../docs/core_catalog/bindings/document.lm2#L33413)

  Set the t_foot Attribute

  **Call shape [`dom_html_table_element_set_t_foot`](../../docs/core_catalog/bindings/document.lm2#L33413):**

  ```lm2
  document\dom\libdom\dom_html_table_element_set_t_foot(input_element input_t_foot)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_table_element.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-349)

  Source: [html_table_element.c:344](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L344) · [html_table_element.h:37](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5d850e5c0c7eb62e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_set_t_head`](../../docs/core_catalog/bindings/document.lm2#L33425)

  Set the t_head Attribute

  **Call shape [`dom_html_table_element_set_t_head`](../../docs/core_catalog/bindings/document.lm2#L33425):**

  ```lm2
  document\dom\libdom\dom_html_table_element_set_t_head(input_element input_t_head)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_table_element.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-291)

  Source: [html_table_element.c:285](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_table_element.c#L285) · [html_table_element.h:31](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0e37df86724cf993).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L33525)

  **Call shape [`dom_html_table_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L33525):**

  ```lm2
  document\dom\libdom\dom_html_table_element_set_width(input_table input_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_table_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-198) · [macro body: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-171)

  Source: [html_table_element.h:97](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_table_element.h#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b730a65f92bf55cb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_section_element_delete_row`](../../docs/core_catalog/bindings/document.lm2#L33927)

  Delete Row at given Index

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_section_element_delete_row`](../../docs/core_catalog/bindings/document.lm2#L33927):**

  ```lm2
  document\dom\libdom\dom_html_table_section_element_delete_row(input_element input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_tablesection_element.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-297)

  Source: [html_tablesection_element.c:290](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablesection_element.c#L290) · [html_tablesection_element.h:54](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablesection_element.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4e3d4fee4b93ab51).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_section_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L34014)

  **Call shape [`dom_html_table_section_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L34014):**

  ```lm2
  document\dom\libdom\dom_html_table_section_element_get_align(input_table_section input_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablesection_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-190) · [macro body: html_tablesection_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-154)

  Source: [html_tablesection_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablesection_element.h#L23)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_20d7c17124f43f22).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_section_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L34036)

  **Call shape [`dom_html_table_section_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L34036):**

  ```lm2
  document\dom\libdom\dom_html_table_section_element_get_ch(input_table_section input_ch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablesection_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-191) · [macro body: html_tablesection_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-154)

  Source: [html_tablesection_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablesection_element.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_986b151785d76786).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_section_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L34025)

  **Call shape [`dom_html_table_section_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L34025):**

  ```lm2
  document\dom\libdom\dom_html_table_section_element_get_ch_off(input_table_section input_ch_off)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablesection_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-192) · [macro body: html_tablesection_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-154)

  Source: [html_tablesection_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablesection_element.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_43d5d72ddba8fd81).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_section_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L34002)

  Get the rows collection

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_section_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L34002):**

  ```lm2
  document\dom\libdom\dom_html_table_section_element_get_rows(input_table_section input_rows)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_tablesection_element.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-214)

  Source: [html_tablesection_element.c:207](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablesection_element.c#L207) · [html_tablesection_element.h:47](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablesection_element.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_93dd0a21d9ba0bc3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_section_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L34047)

  **Call shape [`dom_html_table_section_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L34047):**

  ```lm2
  document\dom\libdom\dom_html_table_section_element_get_v_align(input_table_section input_v_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablesection_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-193) · [macro body: html_tablesection_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-154)

  Source: [html_tablesection_element.h:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablesection_element.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8062387995cf464d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_section_element_insert_row`](../../docs/core_catalog/bindings/document.lm2#L33943)

  Insert Row before the given Index

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_section_element_insert_row`](../../docs/core_catalog/bindings/document.lm2#L33943):**

  ```lm2
  document\dom\libdom\dom_html_table_section_element_insert_row(input_element input_index input_new_row)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_tablesection_element.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-230)

  Source: [html_tablesection_element.c:223](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablesection_element.c#L223) · [html_tablesection_element.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablesection_element.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e43615b82e8308ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_section_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L33955)

  **Call shape [`dom_html_table_section_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L33955):**

  ```lm2
  document\dom\libdom\dom_html_table_section_element_set_align(input_table_section input_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablesection_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-190) · [macro body: html_tablesection_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-171)

  Source: [html_tablesection_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablesection_element.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_bfed6a2cdfc1bd76).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_section_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L33977)

  **Call shape [`dom_html_table_section_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L33977):**

  ```lm2
  document\dom\libdom\dom_html_table_section_element_set_ch(input_table_section input_ch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablesection_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-191) · [macro body: html_tablesection_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-171)

  Source: [html_tablesection_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablesection_element.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_73da1feecc841468).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_section_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L33966)

  **Call shape [`dom_html_table_section_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L33966):**

  ```lm2
  document\dom\libdom\dom_html_table_section_element_set_ch_off(input_table_section input_ch_off)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablesection_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-192) · [macro body: html_tablesection_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-171)

  Source: [html_tablesection_element.h:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablesection_element.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_97d0256dbb2d8e24).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_section_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L33988)

  **Call shape [`dom_html_table_section_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L33988):**

  ```lm2
  document\dom\libdom\dom_html_table_section_element_set_v_align(input_table_section input_v_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablesection_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-193) · [macro body: html_tablesection_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-171)

  Source: [html_tablesection_element.h:44](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablesection_element.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a8f6ec26b6fe286b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

### Rows

| Arguments | Meaning and use |
| --- | --- |
| `table`, `element` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `index`, `cells`, `cell` | The position of an inserted/deleted row or cell and the resulting node/collection. Caption, t_head and t_foot identify their table sections. |
| `align`, `v_align`, `ch`, `ch_off`, `bg_color` | Alignment, dimensions, spans and cell/column presentation. Get/set pairs return or assign the corresponding DOM property. |

- [`document\dom\dom_html_table_row_element_delete_cell`](../../docs/core_catalog/bindings/document.lm2#L33744)

  Delete Cell at given Index

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_row_element_delete_cell`](../../docs/core_catalog/bindings/document.lm2#L33744):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_delete_cell(input_element input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_tablerow_element.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-433)

  Source: [html_tablerow_element.c:426](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablerow_element.c#L426) · [html_tablerow_element.h:60](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_efa90f303973d442).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L33869)

  **Call shape [`dom_html_table_row_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L33869):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_get_align(input_table input_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablerow_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-190) · [macro body: html_tablerow_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-153)

  Source: [html_tablerow_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2703fab552c3eea1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L33880)

  **Call shape [`dom_html_table_row_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L33880):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_get_bg_color(input_table input_bg_color)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablerow_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-191) · [macro body: html_tablerow_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-153)

  Source: [html_tablerow_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7c424fe25c67c51b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_get_cells`](../../docs/core_catalog/bindings/document.lm2#L33857)

  Get the Cells collection

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_row_element_get_cells`](../../docs/core_catalog/bindings/document.lm2#L33857):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_get_cells(input_element input_cells)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_tablerow_element.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-350)

  Source: [html_tablerow_element.c:343](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablerow_element.c#L343) · [html_tablerow_element.h:56](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_163e0611e5cfed46).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L33902)

  **Call shape [`dom_html_table_row_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L33902):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_get_ch(input_table input_ch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablerow_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-192) · [macro body: html_tablerow_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-153)

  Source: [html_tablerow_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_973a6ba63d42786e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L33891)

  **Call shape [`dom_html_table_row_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L33891):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_get_ch_off(input_table input_ch_off)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablerow_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-193) · [macro body: html_tablerow_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-153)

  Source: [html_tablerow_element.h:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6d69ec8086a80cf5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_get_row_index`](../../docs/core_catalog/bindings/document.lm2#L33830)

  Get the index of the Row in logical order

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_row_element_get_row_index`](../../docs/core_catalog/bindings/document.lm2#L33830):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_get_row_index(input_table input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_tablerow_element.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-203)

  Source: [html_tablerow_element.c:196](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablerow_element.c#L196) · [html_tablerow_element.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_50a83641e22ef8f6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_get_section_row_index`](../../docs/core_catalog/bindings/document.lm2#L33843)

  Get the index of a row within its Section

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_row_element_get_section_row_index`](../../docs/core_catalog/bindings/document.lm2#L33843):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_get_section_row_index(input_table_row input_section_row_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_tablerow_element.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-300)

  Source: [html_tablerow_element.c:293](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablerow_element.c#L293) · [html_tablerow_element.h:53](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_30c67cd5cb2e7ed8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L33913)

  **Call shape [`dom_html_table_row_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L33913):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_get_v_align(input_table input_v_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablerow_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-194) · [macro body: html_tablerow_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-153)

  Source: [html_tablerow_element.h:44](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5c15b3d51787e78c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_insert_cell`](../../docs/core_catalog/bindings/document.lm2#L33760)

  Insert Cell before the given Index

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_row_element_insert_cell`](../../docs/core_catalog/bindings/document.lm2#L33760):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_insert_cell(input_element input_index input_cell)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_tablerow_element.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-366)

  Source: [html_tablerow_element.c:359](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablerow_element.c#L359) · [html_tablerow_element.h:64](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L64)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cddb5d3527342110).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L33772)

  **Call shape [`dom_html_table_row_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L33772):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_set_align(input_table input_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablerow_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-190) · [macro body: html_tablerow_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-170)

  Source: [html_tablerow_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L23)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_39e3b69f1ab564c9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L33783)

  **Call shape [`dom_html_table_row_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L33783):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_set_bg_color(input_table input_bg_color)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablerow_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-191) · [macro body: html_tablerow_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-170)

  Source: [html_tablerow_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_23a87d7bcefc3f20).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L33805)

  **Call shape [`dom_html_table_row_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L33805):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_set_ch(input_table input_ch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablerow_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-192) · [macro body: html_tablerow_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-170)

  Source: [html_tablerow_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6089a2411282165e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L33794)

  **Call shape [`dom_html_table_row_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L33794):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_set_ch_off(input_table input_ch_off)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablerow_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-193) · [macro body: html_tablerow_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-170)

  Source: [html_tablerow_element.h:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cde6fcf4f5237469).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_row_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L33816)

  **Call shape [`dom_html_table_row_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L33816):**

  ```lm2
  document\dom\libdom\dom_html_table_row_element_set_v_align(input_table input_v_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablerow_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-194) · [macro body: html_tablerow_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-170)

  Source: [html_tablerow_element.h:47](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablerow_element.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a3a978eaa11178fc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

### Cells

| Arguments | Meaning and use |
| --- | --- |
| `table_cell`, `ele` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `align`, `v_align`, `ch`, `ch_off`, `width`, `height`, `col_span`, `row_span` | Alignment, dimensions, spans and cell/column presentation. Get/set pairs return or assign the corresponding DOM property. |

- [`document\dom\dom_html_table_cell_element_get_abbr`](../../docs/core_catalog/bindings/document.lm2#L33109)

  **Call shape [`dom_html_table_cell_element_get_abbr`](../../docs/core_catalog/bindings/document.lm2#L33109):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_abbr(input_table_cell input_abbr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablecell_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-188) · [macro body: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-151)

  Source: [html_tablecell_element.h:23](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L23)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a7d350bfe7d4102a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L33120)

  **Call shape [`dom_html_table_cell_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L33120):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_align(input_table_cell input_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablecell_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-189) · [macro body: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-151)

  Source: [html_tablecell_element.h:29](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f4cdfb9873347d45).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_axis`](../../docs/core_catalog/bindings/document.lm2#L33131)

  **Call shape [`dom_html_table_cell_element_get_axis`](../../docs/core_catalog/bindings/document.lm2#L33131):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_axis(input_table_cell input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablecell_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-190) · [macro body: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-151)

  Source: [html_tablecell_element.h:35](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_bfe2b16d7c54f89e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L33142)

  **Call shape [`dom_html_table_cell_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L33142):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_bg_color(input_table_cell input_bg_color)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablecell_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-191) · [macro body: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-151)

  Source: [html_tablecell_element.h:41](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_17590f593e60a8ce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_cell_index`](../../docs/core_catalog/bindings/document.lm2#L32934)

  Get the cell_index property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_cell_element_get_cell_index`](../../docs/core_catalog/bindings/document.lm2#L32934):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_cell_index(input_table_cell input_cell_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_tablecell_element.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-207)

  Source: [html_tablecell_element.c:200](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablecell_element.c#L200) · [html_tablecell_element.h:20](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_36bb363bc8925b74).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L33164)

  **Call shape [`dom_html_table_cell_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L33164):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_ch(input_table_cell input_ch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablecell_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-192) · [macro body: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-151)

  Source: [html_tablecell_element.h:47](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7f868f00aa2d40fb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L33153)

  **Call shape [`dom_html_table_cell_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L33153):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_ch_off(input_table_cell input_ch_off)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablecell_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-193) · [macro body: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-151)

  Source: [html_tablecell_element.h:53](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_bfce7067d6a52461).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_col_span`](../../docs/core_catalog/bindings/document.lm2#L33070)

  Get the col_span property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_cell_element_get_col_span`](../../docs/core_catalog/bindings/document.lm2#L33070):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_col_span(input_table_cell input_col_span)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_tablecell_element.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-266)

  Source: [html_tablecell_element.c:259](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablecell_element.c#L259) · [html_tablecell_element.h:89](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_123dd34c02f75b50).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_headers`](../../docs/core_catalog/bindings/document.lm2#L33175)

  **Call shape [`dom_html_table_cell_element_get_headers`](../../docs/core_catalog/bindings/document.lm2#L33175):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_headers(input_table_cell input_headers)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablecell_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-194) · [macro body: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-151)

  Source: [html_tablecell_element.h:59](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cde79d56d0761f98).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L33186)

  **Call shape [`dom_html_table_cell_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L33186):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_height(input_table_cell input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablecell_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-195) · [macro body: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-151)

  Source: [html_tablecell_element.h:65](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_54a6e7774694bb5b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_no_wrap`](../../docs/core_catalog/bindings/document.lm2#L33097)

  Get the no_wrap property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_cell_element_get_no_wrap`](../../docs/core_catalog/bindings/document.lm2#L33097):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_no_wrap(input_ele input_no_wrap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_tablecell_element.c:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-322)

  Source: [html_tablecell_element.c:315](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablecell_element.c#L315) · [html_tablecell_element.h:101](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L101)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8f0d2eda9a8362ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_row_span`](../../docs/core_catalog/bindings/document.lm2#L33083)

  Get the row_span property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_cell_element_get_row_span`](../../docs/core_catalog/bindings/document.lm2#L33083):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_row_span(input_table_cell input_row_span)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_tablecell_element.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-294)

  Source: [html_tablecell_element.c:287](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablecell_element.c#L287) · [html_tablecell_element.h:95](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2b2ddcda1f3bd3ea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_scope`](../../docs/core_catalog/bindings/document.lm2#L33197)

  **Call shape [`dom_html_table_cell_element_get_scope`](../../docs/core_catalog/bindings/document.lm2#L33197):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_scope(input_table_cell input_scope)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablecell_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-196) · [macro body: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-151)

  Source: [html_tablecell_element.h:71](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_81c0fa5bb5b7616e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L33208)

  **Call shape [`dom_html_table_cell_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L33208):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_v_align(input_table_cell input_v_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablecell_element.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-197) · [macro body: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-151)

  Source: [html_tablecell_element.h:77](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_951da6b1e9efd2ef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L33219)

  **Call shape [`dom_html_table_cell_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L33219):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_get_width(input_table_cell input_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablecell_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-198) · [macro body: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-151)

  Source: [html_tablecell_element.h:83](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_86a09224c66186af).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_abbr`](../../docs/core_catalog/bindings/document.lm2#L32946)

  **Call shape [`dom_html_table_cell_element_set_abbr`](../../docs/core_catalog/bindings/document.lm2#L32946):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_abbr(input_table_cell input_abbr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablecell_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-188) · [macro body: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-168)

  Source: [html_tablecell_element.h:26](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_16251a62351470e8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L32957)

  **Call shape [`dom_html_table_cell_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L32957):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_align(input_table_cell input_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablecell_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-189) · [macro body: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-168)

  Source: [html_tablecell_element.h:32](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_761932a50f00ae73).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_axis`](../../docs/core_catalog/bindings/document.lm2#L32968)

  **Call shape [`dom_html_table_cell_element_set_axis`](../../docs/core_catalog/bindings/document.lm2#L32968):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_axis(input_table_cell input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablecell_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-190) · [macro body: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-168)

  Source: [html_tablecell_element.h:38](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4b363352cd55f243).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L32979)

  **Call shape [`dom_html_table_cell_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L32979):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_bg_color(input_table_cell input_bg_color)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablecell_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-191) · [macro body: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-168)

  Source: [html_tablecell_element.h:44](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cd55cbd896cf7ec8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L33001)

  **Call shape [`dom_html_table_cell_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L33001):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_ch(input_table_cell input_ch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablecell_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-192) · [macro body: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-168)

  Source: [html_tablecell_element.h:50](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c10295c2f1675b29).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L32990)

  **Call shape [`dom_html_table_cell_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L32990):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_ch_off(input_table_cell input_ch_off)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablecell_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-193) · [macro body: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-168)

  Source: [html_tablecell_element.h:56](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_13906546941367b8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_col_span`](../../docs/core_catalog/bindings/document.lm2#L32893)

  Set the col_span property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_cell_element_set_col_span`](../../docs/core_catalog/bindings/document.lm2#L32893):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_col_span(input_table_cell input_col_span)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_tablecell_element.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-280)

  Source: [html_tablecell_element.c:273](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablecell_element.c#L273) · [html_tablecell_element.h:92](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L92)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_159b4f81ac0ba10a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_headers`](../../docs/core_catalog/bindings/document.lm2#L33012)

  **Call shape [`dom_html_table_cell_element_set_headers`](../../docs/core_catalog/bindings/document.lm2#L33012):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_headers(input_table_cell input_headers)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablecell_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-194) · [macro body: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-168)

  Source: [html_tablecell_element.h:62](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_370080f7cec285e7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L33023)

  **Call shape [`dom_html_table_cell_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L33023):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_height(input_table_cell input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablecell_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-195) · [macro body: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-168)

  Source: [html_tablecell_element.h:68](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L68)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e85be3f2f20ce6e9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_no_wrap`](../../docs/core_catalog/bindings/document.lm2#L32920)

  Set the no_wrap property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_cell_element_set_no_wrap`](../../docs/core_catalog/bindings/document.lm2#L32920):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_no_wrap(input_ele input_no_wrap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_tablecell_element.c:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-336)

  Source: [html_tablecell_element.c:329](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablecell_element.c#L329) · [html_tablecell_element.h:104](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L104)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cf6e827514eb137c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_row_span`](../../docs/core_catalog/bindings/document.lm2#L32906)

  Set the row_span property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_cell_element_set_row_span`](../../docs/core_catalog/bindings/document.lm2#L32906):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_row_span(input_table_cell input_row_span)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_tablecell_element.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-308)

  Source: [html_tablecell_element.c:301](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablecell_element.c#L301) · [html_tablecell_element.h:98](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L98)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_be8b498e7419e589).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_scope`](../../docs/core_catalog/bindings/document.lm2#L33034)

  **Call shape [`dom_html_table_cell_element_set_scope`](../../docs/core_catalog/bindings/document.lm2#L33034):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_scope(input_table_cell input_scope)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablecell_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-196) · [macro body: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-168)

  Source: [html_tablecell_element.h:74](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_df498e9ac430510c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L33045)

  **Call shape [`dom_html_table_cell_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L33045):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_v_align(input_table_cell input_v_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablecell_element.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-197) · [macro body: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-168)

  Source: [html_tablecell_element.h:80](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8297dd3719a733f4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_cell_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L33056)

  **Call shape [`dom_html_table_cell_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L33056):**

  ```lm2
  document\dom\libdom\dom_html_table_cell_element_set_width(input_table_cell input_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablecell_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-198) · [macro body: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-168)

  Source: [html_tablecell_element.h:86](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecell_element.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0c29e0f4cf591fcf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

### Columns and column groups

| Arguments | Meaning and use |
| --- | --- |
| `table_col` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `align`, `v_align`, `ch`, `ch_off`, `width`, `span` | Alignment, dimensions, spans and cell/column presentation. Get/set pairs return or assign the corresponding DOM property. |

- [`document\dom\dom_html_table_col_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L33300)

  **Call shape [`dom_html_table_col_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L33300):**

  ```lm2
  document\dom\libdom\dom_html_table_col_element_get_align(input_table_col input_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablecol_element.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-210) · [macro body: html_tablecol_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-174)

  Source: [html_tablecol_element.h:18](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecol_element.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cf086ae0d6395a37).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_col_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L33322)

  **Call shape [`dom_html_table_col_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L33322):**

  ```lm2
  document\dom\libdom\dom_html_table_col_element_get_ch(input_table_col input_ch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablecol_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-211) · [macro body: html_tablecol_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-174)

  Source: [html_tablecol_element.h:24](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecol_element.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c188e2f953473ffa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_col_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L33311)

  **Call shape [`dom_html_table_col_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L33311):**

  ```lm2
  document\dom\libdom\dom_html_table_col_element_get_ch_off(input_table_col input_ch_off)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablecol_element.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-212) · [macro body: html_tablecol_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-174)

  Source: [html_tablecol_element.h:30](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecol_element.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d1a97c9144dca986).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_col_element_get_span`](../../docs/core_catalog/bindings/document.lm2#L33288)

  Get the width Property

  **Call shape [`dom_html_table_col_element_get_span`](../../docs/core_catalog/bindings/document.lm2#L33288):**

  ```lm2
  document\dom\libdom\dom_html_table_col_element_get_span(input_table_col input_span)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_tablecol_element.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-92)

  Source: [html_tablecol_element.c:87](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablecol_element.c#L87) · [html_tablecol_element.h:48](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecol_element.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4be38122f1e9ea17).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_col_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L33333)

  **Call shape [`dom_html_table_col_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L33333):**

  ```lm2
  document\dom\libdom\dom_html_table_col_element_get_v_align(input_table_col input_v_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablecol_element.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-213) · [macro body: html_tablecol_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-174)

  Source: [html_tablecol_element.h:36](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecol_element.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_34a9e439966816da).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_col_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L33344)

  **Call shape [`dom_html_table_col_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L33344):**

  ```lm2
  document\dom\libdom\dom_html_table_col_element_get_width(input_table_col input_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablecol_element.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-214) · [macro body: html_tablecol_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-174)

  Source: [html_tablecol_element.h:42](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecol_element.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_08845ddee151fd97).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_col_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L33231)

  **Call shape [`dom_html_table_col_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L33231):**

  ```lm2
  document\dom\libdom\dom_html_table_col_element_set_align(input_table_col input_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablecol_element.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-210) · [macro body: html_tablecol_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-191)

  Source: [html_tablecol_element.h:21](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecol_element.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_24f7aa8afa3d9984).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_col_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L33253)

  **Call shape [`dom_html_table_col_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L33253):**

  ```lm2
  document\dom\libdom\dom_html_table_col_element_set_ch(input_table_col input_ch)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablecol_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-211) · [macro body: html_tablecol_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-191)

  Source: [html_tablecol_element.h:27](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecol_element.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7138dffad50a6383).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_col_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L33242)

  **Call shape [`dom_html_table_col_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L33242):**

  ```lm2
  document\dom\libdom\dom_html_table_col_element_set_ch_off(input_table_col input_ch_off)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablecol_element.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-212) · [macro body: html_tablecol_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-191)

  Source: [html_tablecol_element.h:33](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecol_element.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2b1e2d6f4ee2d606).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_col_element_set_span`](../../docs/core_catalog/bindings/document.lm2#L33357)

  Set the width Property

  **Call shape [`dom_html_table_col_element_set_span`](../../docs/core_catalog/bindings/document.lm2#L33357):**

  ```lm2
  document\dom\libdom\dom_html_table_col_element_set_span(input_table_col input_span)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [html_tablecol_element.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-104)

  Source: [html_tablecol_element.c:99](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/src/html/html_tablecol_element.c#L99) · [html_tablecol_element.h:51](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecol_element.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_35be6466d55cf723).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_col_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L33264)

  **Call shape [`dom_html_table_col_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L33264):**

  ```lm2
  document\dom\libdom\dom_html_table_col_element_set_v_align(input_table_col input_v_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablecol_element.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-213) · [macro body: html_tablecol_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-191)

  Source: [html_tablecol_element.h:39](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecol_element.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7ae555027d82ab74).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

- [`document\dom\dom_html_table_col_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L33275)

  **Call shape [`dom_html_table_col_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L33275):**

  ```lm2
  document\dom\libdom\dom_html_table_col_element_set_width(input_table_col input_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [html_tablecol_element.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-214) · [macro body: html_tablecol_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-191)

  Source: [html_tablecol_element.h:45](https://github.com/netsurf-browser/libdom/blob/e4150b65e4e77d6e028912c5cdae084b3a564c93/include/dom/html/html_tablecol_element.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ee5c98835baa2ed1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTML](https://en.wikipedia.org/wiki/HTML) · [Wikipedia: Document Object Model](https://en.wikipedia.org/wiki/Document_Object_Model) · [Repository: libdom](https://github.com/netsurf-browser/libdom)

[All operator groups](../operators.en.md) · [DOM document trees](document-dom.en.md)
