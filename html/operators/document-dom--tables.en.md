# Tables

Tables — the LibDOM library.

[All operator groups](../operators.en.md) · [DOM document trees](document-dom.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document.dom`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LibDOM | [Help](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lm2) · [Example](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L26491) | Build and inspect DOM objects with reference-counted strings and nodes. |

<a id="purpose-tables"></a>
## Tables

A DOM table contains sections, rows and cells. Insertion changes its structure; cell and column properties describe spanning, alignment and presentation.

### Tables and sections

| Arguments | Meaning and use |
| --- | --- |
| `element`, `table`, `table_section` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `index`, `caption`, `t_head`, `t_foot`, `rows`, `row_out`, `new_row`, `t_bodies` | The position of an inserted/deleted row or cell and the resulting node/collection. Caption, t_head and t_foot identify their table sections. |
| `align`, `v_align`, `ch`, `ch_off`, `width`, `bg_color`, `border`, `cell_padding` | Alignment, dimensions, spans and cell/column presentation. Get/set pairs return or assign the corresponding DOM property. |

- [`document.dom\dom_html_table_caption_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L32018)

  **Call shape [`dom_html_table_caption_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L32018):**

  ```lm2
  document.dom\libdom\dom_html_table_caption_element_get_align(input_element input_align)
  ```

  **Macro-generated implementation:** [html_tablecaption_element.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecaption_element.c&lang=en#line-186) · [macro body: html_tablecaption_element.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecaption_element.c&lang=en#line-150)

  Source: [html_tablecaption_element.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecaption_element.h&lang=en#line-17) · [LMX adapter: document.lm2:32011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32011)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_92c26a22fb15da4d).

  <a id="reading-method-capi_92c26a22fb15da4d"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_caption_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L32006)

  **Call shape [`dom_html_table_caption_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L32006):**

  ```lm2
  document.dom\libdom\dom_html_table_caption_element_set_align(input_element input_align)
  ```

  **Macro-generated implementation:** [html_tablecaption_element.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecaption_element.c&lang=en#line-186) · [macro body: html_tablecaption_element.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecaption_element.c&lang=en#line-167)

  Source: [html_tablecaption_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecaption_element.h&lang=en#line-20) · [LMX adapter: document.lm2:31999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-31999)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_37ceaa49e088f954).

  <a id="reading-method-capi_37ceaa49e088f954"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_element_create_caption`](../../docs/core_catalog/bindings/document.lm2#L32705)

  Get or Create the table caption

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_element_create_caption`](../../docs/core_catalog/bindings/document.lm2#L32705):**

  ```lm2
  document.dom\libdom\dom_html_table_element_create_caption(input_element input_caption)
  ```

  **C implementation:** [html_table_element.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-452)

  Source: [html_table_element.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-445) · [html_table_element.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-100) · [LMX adapter: document.lm2:32696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32696)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_187f090cba1fc744).

  <a id="reading-method-capi_187f090cba1fc744"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_element_create_t_foot`](../../docs/core_catalog/bindings/document.lm2#L32718)

  Get or Create the table Foot

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_element_create_t_foot`](../../docs/core_catalog/bindings/document.lm2#L32718):**

  ```lm2
  document.dom\libdom\dom_html_table_element_create_t_foot(input_element input_t_foot)
  ```

  **C implementation:** [html_table_element.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-525)

  Source: [html_table_element.c:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-518) · [html_table_element.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-114) · [LMX adapter: document.lm2:32709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32709)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cb193551fd4a003f).

  <a id="reading-method-capi_cb193551fd4a003f"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_element_create_t_head`](../../docs/core_catalog/bindings/document.lm2#L32731)

  Get or Create the table Head

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_element_create_t_head`](../../docs/core_catalog/bindings/document.lm2#L32731):**

  ```lm2
  document.dom\libdom\dom_html_table_element_create_t_head(input_element input_t_head)
  ```

  **C implementation:** [html_table_element.c:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-601)

  Source: [html_table_element.c:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-594) · [html_table_element.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-107) · [LMX adapter: document.lm2:32722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32722)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0f8b6e8b5e9792ac).

  <a id="reading-method-capi_0f8b6e8b5e9792ac"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_element_delete_caption`](../../docs/core_catalog/bindings/document.lm2#L35792)

  Delete the table caption, if one exists

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_element_delete_caption`](../../docs/core_catalog/bindings/document.lm2#L35792):**

  ```lm2
  document.dom\libdom\dom_html_table_element_delete_caption(input_element)
  ```

  **C implementation:** [html_table_element.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-497)

  Source: [html_table_element.c:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-491) · [html_table_element.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-104) · [LMX adapter: document.lm2:35785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35785)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_bc91010144783839).

  <a id="reading-method-capi_bc91010144783839"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_element_delete_row`](../../docs/core_catalog/bindings/document.lm2#L32510)

  Delete the table Head, if one exists

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_element_delete_row`](../../docs/core_catalog/bindings/document.lm2#L32510):**

  ```lm2
  document.dom\libdom\dom_html_table_element_delete_row(input_element input_index)
  ```

  **C implementation:** [html_table_element.c:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-909)

  Source: [html_table_element.c:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-903) · [html_table_element.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-125) · [LMX adapter: document.lm2:32501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32501)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_087ff465031dc21e).

  <a id="reading-method-capi_087ff465031dc21e"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_element_delete_t_foot`](../../docs/core_catalog/bindings/document.lm2#L35799)

  Delete the table Foot, if one exists

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_element_delete_t_foot`](../../docs/core_catalog/bindings/document.lm2#L35799):**

  ```lm2
  document.dom\libdom\dom_html_table_element_delete_t_foot(input_element)
  ```

  **C implementation:** [html_table_element.c:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-573)

  Source: [html_table_element.c:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-567) · [html_table_element.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-118) · [LMX adapter: document.lm2:35785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35785)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_980c7403605c795e).

  <a id="reading-method-capi_980c7403605c795e"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_element_delete_t_head`](../../docs/core_catalog/bindings/document.lm2#L35806)

  Delete the table Head, if one exists

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_element_delete_t_head`](../../docs/core_catalog/bindings/document.lm2#L35806):**

  ```lm2
  document.dom\libdom\dom_html_table_element_delete_t_head(input_element)
  ```

  **C implementation:** [html_table_element.c:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-650)

  Source: [html_table_element.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-644) · [html_table_element.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-111) · [LMX adapter: document.lm2:35785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-35785)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4e0dc51d82d56e0c).

  <a id="reading-method-capi_4e0dc51d82d56e0c"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L32781)

  **Call shape [`dom_html_table_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L32781):**

  ```lm2
  document.dom\libdom\dom_html_table_element_get_align(input_table input_align)
  ```

  **Macro-generated implementation:** [html_table_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-190) · [macro body: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-154)

  Source: [html_table_element.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-46) · [LMX adapter: document.lm2:32774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32774)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b473a89a2c0656dc).

  <a id="reading-method-capi_b473a89a2c0656dc"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L32792)

  **Call shape [`dom_html_table_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L32792):**

  ```lm2
  document.dom\libdom\dom_html_table_element_get_bg_color(input_table input_bg_color)
  ```

  **Macro-generated implementation:** [html_table_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-191) · [macro body: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-154)

  Source: [html_table_element.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-52) · [LMX adapter: document.lm2:32785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32785)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_fa1a17cafd19030d).

  <a id="reading-method-capi_fa1a17cafd19030d"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_element_get_border`](../../docs/core_catalog/bindings/document.lm2#L32803)

  **Call shape [`dom_html_table_element_get_border`](../../docs/core_catalog/bindings/document.lm2#L32803):**

  ```lm2
  document.dom\libdom\dom_html_table_element_get_border(input_table input_border)
  ```

  **Macro-generated implementation:** [html_table_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-192) · [macro body: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-154)

  Source: [html_table_element.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-58) · [LMX adapter: document.lm2:32796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32796)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_90388615679fec09).

  <a id="reading-method-capi_90388615679fec09"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_element_get_caption`](../../docs/core_catalog/bindings/document.lm2#L32744)

  Get the caption Attribute

  **Call shape [`dom_html_table_element_get_caption`](../../docs/core_catalog/bindings/document.lm2#L32744):**

  ```lm2
  document.dom\libdom\dom_html_table_element_get_caption(input_element input_caption)
  ```

  **C implementation:** [html_table_element.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-205)

  Source: [html_table_element.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-200) · [html_table_element.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-22) · [LMX adapter: document.lm2:32736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32736)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8d1da6617797d345).

  <a id="reading-method-capi_8d1da6617797d345"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_element_get_cell_padding`](../../docs/core_catalog/bindings/document.lm2#L32814)

  **Call shape [`dom_html_table_element_get_cell_padding`](../../docs/core_catalog/bindings/document.lm2#L32814):**

  ```lm2
  document.dom\libdom\dom_html_table_element_get_cell_padding(input_table input_cell_padding)
  ```

  **Macro-generated implementation:** [html_table_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-193) · [macro body: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-154)

  Source: [html_table_element.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-64) · [LMX adapter: document.lm2:32807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32807)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9fd8d3487d0075ad).

  <a id="reading-method-capi_9fd8d3487d0075ad"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_element_get_cell_spacing`](../../docs/core_catalog/bindings/document.lm2#L32825)

  **Call shape [`dom_html_table_element_get_cell_spacing`](../../docs/core_catalog/bindings/document.lm2#L32825):**

  ```lm2
  document.dom\libdom\dom_html_table_element_get_cell_spacing(input_table input_cell_spacing)
  ```

  **Macro-generated implementation:** [html_table_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-194) · [macro body: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-154)

  Source: [html_table_element.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-70) · [LMX adapter: document.lm2:32818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32818)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e271bbf4f3079bac).

  <a id="reading-method-capi_e271bbf4f3079bac"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_element_get_frame`](../../docs/core_catalog/bindings/document.lm2#L32836)

  **Call shape [`dom_html_table_element_get_frame`](../../docs/core_catalog/bindings/document.lm2#L32836):**

  ```lm2
  document.dom\libdom\dom_html_table_element_get_frame(input_table input_frame)
  ```

  **Macro-generated implementation:** [html_table_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-195) · [macro body: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-154)

  Source: [html_table_element.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-76) · [LMX adapter: document.lm2:32829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32829)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0bd4003bc448b5b9).

  <a id="reading-method-capi_0bd4003bc448b5b9"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L32678)

  Get the rows collection

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L32678):**

  ```lm2
  document.dom\libdom\dom_html_table_element_get_rows(input_element input_rows)
  ```

  <a id="worked-capi_35a323ac58e0482d"></a>
  **LMX example · `dom_html_table_element_get_rows`**

  Call `dom_html_table_element_get_rows` once and compare the status with the one expected for this case.

  ```lm2
  observed :document.dom\libdom\dom_exception document.dom\libdom\dom_html_table_element_get_rows(element rows)
  matched :int (observed = expectedStatus)
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [html_table_element.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-401)

  Source: [html_table_element.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-394) · [html_table_element.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-40) · [LMX adapter: document.lm2:32669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32669)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_35a323ac58e0482d).

  <a id="reading-method-capi_35a323ac58e0482d"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_element_get_rules`](../../docs/core_catalog/bindings/document.lm2#L32847)

  **Call shape [`dom_html_table_element_get_rules`](../../docs/core_catalog/bindings/document.lm2#L32847):**

  ```lm2
  document.dom\libdom\dom_html_table_element_get_rules(input_table input_rules)
  ```

  **Macro-generated implementation:** [html_table_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-196) · [macro body: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-154)

  Source: [html_table_element.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-82) · [LMX adapter: document.lm2:32840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32840)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_db010afe0722d046).

  <a id="reading-method-capi_db010afe0722d046"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_element_get_summary`](../../docs/core_catalog/bindings/document.lm2#L32858)

  **Call shape [`dom_html_table_element_get_summary`](../../docs/core_catalog/bindings/document.lm2#L32858):**

  ```lm2
  document.dom\libdom\dom_html_table_element_get_summary(input_table input_summary)
  ```

  **Macro-generated implementation:** [html_table_element.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-197) · [macro body: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-154)

  Source: [html_table_element.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-88) · [LMX adapter: document.lm2:32851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32851)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8a2c8a5712c40c54).

  <a id="reading-method-capi_8a2c8a5712c40c54"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_element_get_t_bodies`](../../docs/core_catalog/bindings/document.lm2#L32691)

  Get the tBodies collection

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_element_get_t_bodies`](../../docs/core_catalog/bindings/document.lm2#L32691):**

  ```lm2
  document.dom\libdom\dom_html_table_element_get_t_bodies(input_element input_t_bodies)
  ```

  **C implementation:** [html_table_element.c:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-436)

  Source: [html_table_element.c:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-428) · [html_table_element.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-43) · [LMX adapter: document.lm2:32682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32682)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7a372078298c5183).

  <a id="reading-method-capi_7a372078298c5183"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_element_get_t_foot`](../../docs/core_catalog/bindings/document.lm2#L32757)

  Get the t_foot Attribute

  **Call shape [`dom_html_table_element_get_t_foot`](../../docs/core_catalog/bindings/document.lm2#L32757):**

  ```lm2
  document.dom\libdom\dom_html_table_element_get_t_foot(input_element input_t_foot)
  ```

  **C implementation:** [html_table_element.c:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-322)

  Source: [html_table_element.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-317) · [html_table_element.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-34) · [LMX adapter: document.lm2:32749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32749)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3c9bc747b814e911).

  <a id="reading-method-capi_3c9bc747b814e911"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_element_get_t_head`](../../docs/core_catalog/bindings/document.lm2#L32769)

  Get the t_head Attribute

  **Call shape [`dom_html_table_element_get_t_head`](../../docs/core_catalog/bindings/document.lm2#L32769):**

  ```lm2
  document.dom\libdom\dom_html_table_element_get_t_head(input_element input_t_head)
  ```

  **C implementation:** [html_table_element.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-264)

  Source: [html_table_element.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-259) · [html_table_element.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-28) · [LMX adapter: document.lm2:32761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32761)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ffcb674566d17226).

  <a id="reading-method-capi_ffcb674566d17226"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L32869)

  **Call shape [`dom_html_table_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L32869):**

  ```lm2
  document.dom\libdom\dom_html_table_element_get_width(input_table input_width)
  ```

  **Macro-generated implementation:** [html_table_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-198) · [macro body: html_table_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-154)

  Source: [html_table_element.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-94) · [LMX adapter: document.lm2:32862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32862)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_1f627f46348f578d).

  <a id="reading-method-capi_1f627f46348f578d"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_element_insert_row`](../../docs/core_catalog/bindings/document.lm2#L32526)

  Insert a new Row into the table

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_element_insert_row`](../../docs/core_catalog/bindings/document.lm2#L32526):**

  ```lm2
  document.dom\libdom\dom_html_table_element_insert_row(input_element input_index input_row_out)
  ```

  **C implementation:** [html_table_element.c:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-737)

  Source: [html_table_element.c:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-730) · [html_table_element.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-121) · [LMX adapter: document.lm2:32515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32515)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ff26a79e893e6a8b).

  <a id="reading-method-capi_ff26a79e893e6a8b"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L32576)

  **Call shape [`dom_html_table_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L32576):**

  ```lm2
  document.dom\libdom\dom_html_table_element_set_align(input_table input_align)
  ```

  **Macro-generated implementation:** [html_table_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-190) · [macro body: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-171)

  Source: [html_table_element.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-49) · [LMX adapter: document.lm2:32569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32569)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_9a401d3645173c02).

  <a id="reading-method-capi_9a401d3645173c02"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L32587)

  **Call shape [`dom_html_table_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L32587):**

  ```lm2
  document.dom\libdom\dom_html_table_element_set_bg_color(input_table input_bg_color)
  ```

  **Macro-generated implementation:** [html_table_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-191) · [macro body: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-171)

  Source: [html_table_element.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-55) · [LMX adapter: document.lm2:32580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32580)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f174fe0a00aa70e8).

  <a id="reading-method-capi_f174fe0a00aa70e8"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_element_set_border`](../../docs/core_catalog/bindings/document.lm2#L32598)

  **Call shape [`dom_html_table_element_set_border`](../../docs/core_catalog/bindings/document.lm2#L32598):**

  ```lm2
  document.dom\libdom\dom_html_table_element_set_border(input_table input_border)
  ```

  **Macro-generated implementation:** [html_table_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-192) · [macro body: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-171)

  Source: [html_table_element.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-61) · [LMX adapter: document.lm2:32591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32591)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_aa170241b3748787).

  <a id="reading-method-capi_aa170241b3748787"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_element_set_caption`](../../docs/core_catalog/bindings/document.lm2#L32539)

  Set the caption Attribute

  **Call shape [`dom_html_table_element_set_caption`](../../docs/core_catalog/bindings/document.lm2#L32539):**

  ```lm2
  document.dom\libdom\dom_html_table_element_set_caption(input_element input_caption)
  ```

  **C implementation:** [html_table_element.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-233)

  Source: [html_table_element.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-227) · [html_table_element.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-25) · [LMX adapter: document.lm2:32531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32531)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_3e7f265a2a9f1dc4).

  <a id="reading-method-capi_3e7f265a2a9f1dc4"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_element_set_cell_padding`](../../docs/core_catalog/bindings/document.lm2#L32609)

  **Call shape [`dom_html_table_element_set_cell_padding`](../../docs/core_catalog/bindings/document.lm2#L32609):**

  ```lm2
  document.dom\libdom\dom_html_table_element_set_cell_padding(input_table input_cell_padding)
  ```

  **Macro-generated implementation:** [html_table_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-193) · [macro body: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-171)

  Source: [html_table_element.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-67) · [LMX adapter: document.lm2:32602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32602)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e081becaa0e2ce3b).

  <a id="reading-method-capi_e081becaa0e2ce3b"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_element_set_cell_spacing`](../../docs/core_catalog/bindings/document.lm2#L32620)

  **Call shape [`dom_html_table_element_set_cell_spacing`](../../docs/core_catalog/bindings/document.lm2#L32620):**

  ```lm2
  document.dom\libdom\dom_html_table_element_set_cell_spacing(input_table input_cell_spacing)
  ```

  **Macro-generated implementation:** [html_table_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-194) · [macro body: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-171)

  Source: [html_table_element.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-73) · [LMX adapter: document.lm2:32613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32613)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e7c9642e4723831b).

  <a id="reading-method-capi_e7c9642e4723831b"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_element_set_frame`](../../docs/core_catalog/bindings/document.lm2#L32631)

  **Call shape [`dom_html_table_element_set_frame`](../../docs/core_catalog/bindings/document.lm2#L32631):**

  ```lm2
  document.dom\libdom\dom_html_table_element_set_frame(input_table input_frame)
  ```

  **Macro-generated implementation:** [html_table_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-195) · [macro body: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-171)

  Source: [html_table_element.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-79) · [LMX adapter: document.lm2:32624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32624)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_34592fcfe5e17ddf).

  <a id="reading-method-capi_34592fcfe5e17ddf"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_element_set_rules`](../../docs/core_catalog/bindings/document.lm2#L32642)

  **Call shape [`dom_html_table_element_set_rules`](../../docs/core_catalog/bindings/document.lm2#L32642):**

  ```lm2
  document.dom\libdom\dom_html_table_element_set_rules(input_table input_rules)
  ```

  **Macro-generated implementation:** [html_table_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-196) · [macro body: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-171)

  Source: [html_table_element.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-85) · [LMX adapter: document.lm2:32635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32635)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cb8e3b130c8d8b36).

  <a id="reading-method-capi_cb8e3b130c8d8b36"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_element_set_summary`](../../docs/core_catalog/bindings/document.lm2#L32653)

  **Call shape [`dom_html_table_element_set_summary`](../../docs/core_catalog/bindings/document.lm2#L32653):**

  ```lm2
  document.dom\libdom\dom_html_table_element_set_summary(input_table input_summary)
  ```

  **Macro-generated implementation:** [html_table_element.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-197) · [macro body: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-171)

  Source: [html_table_element.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-91) · [LMX adapter: document.lm2:32646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32646)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8eda634145b9bc91).

  <a id="reading-method-capi_8eda634145b9bc91"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_element_set_t_foot`](../../docs/core_catalog/bindings/document.lm2#L32552)

  Set the t_foot Attribute

  **Call shape [`dom_html_table_element_set_t_foot`](../../docs/core_catalog/bindings/document.lm2#L32552):**

  ```lm2
  document.dom\libdom\dom_html_table_element_set_t_foot(input_element input_t_foot)
  ```

  **C implementation:** [html_table_element.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-349)

  Source: [html_table_element.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-344) · [html_table_element.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-37) · [LMX adapter: document.lm2:32544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32544)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5d850e5c0c7eb62e).

  <a id="reading-method-capi_5d850e5c0c7eb62e"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_element_set_t_head`](../../docs/core_catalog/bindings/document.lm2#L32564)

  Set the t_head Attribute

  **Call shape [`dom_html_table_element_set_t_head`](../../docs/core_catalog/bindings/document.lm2#L32564):**

  ```lm2
  document.dom\libdom\dom_html_table_element_set_t_head(input_element input_t_head)
  ```

  **C implementation:** [html_table_element.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-291)

  Source: [html_table_element.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-285) · [html_table_element.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-31) · [LMX adapter: document.lm2:32556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32556)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0e37df86724cf993).

  <a id="reading-method-capi_0e37df86724cf993"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L32664)

  **Call shape [`dom_html_table_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L32664):**

  ```lm2
  document.dom\libdom\dom_html_table_element_set_width(input_table input_width)
  ```

  **Macro-generated implementation:** [html_table_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-198) · [macro body: html_table_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_table_element.c&lang=en#line-171)

  Source: [html_table_element.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_table_element.h&lang=en#line-97) · [LMX adapter: document.lm2:32657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32657)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_b730a65f92bf55cb).

  <a id="reading-method-capi_b730a65f92bf55cb"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_section_element_delete_row`](../../docs/core_catalog/bindings/document.lm2#L33066)

  Delete Row at given Index

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_section_element_delete_row`](../../docs/core_catalog/bindings/document.lm2#L33066):**

  ```lm2
  document.dom\libdom\dom_html_table_section_element_delete_row(input_element input_index)
  ```

  **C implementation:** [html_tablesection_element.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-297)

  Source: [html_tablesection_element.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-290) · [html_tablesection_element.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=en#line-54) · [LMX adapter: document.lm2:33057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33057)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4e3d4fee4b93ab51).

  <a id="reading-method-capi_4e3d4fee4b93ab51"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_section_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L33153)

  **Call shape [`dom_html_table_section_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L33153):**

  ```lm2
  document.dom\libdom\dom_html_table_section_element_get_align(input_table_section input_align)
  ```

  **Macro-generated implementation:** [html_tablesection_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-190) · [macro body: html_tablesection_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-154)

  Source: [html_tablesection_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=en#line-23) · [LMX adapter: document.lm2:33146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33146)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_20d7c17124f43f22).

  <a id="reading-method-capi_20d7c17124f43f22"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_section_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L33175)

  **Call shape [`dom_html_table_section_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L33175):**

  ```lm2
  document.dom\libdom\dom_html_table_section_element_get_ch(input_table_section input_ch)
  ```

  **Macro-generated implementation:** [html_tablesection_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-191) · [macro body: html_tablesection_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-154)

  Source: [html_tablesection_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=en#line-29) · [LMX adapter: document.lm2:33168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33168)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_986b151785d76786).

  <a id="reading-method-capi_986b151785d76786"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_section_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L33164)

  **Call shape [`dom_html_table_section_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L33164):**

  ```lm2
  document.dom\libdom\dom_html_table_section_element_get_ch_off(input_table_section input_ch_off)
  ```

  **Macro-generated implementation:** [html_tablesection_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-192) · [macro body: html_tablesection_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-154)

  Source: [html_tablesection_element.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=en#line-35) · [LMX adapter: document.lm2:33157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33157)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_43d5d72ddba8fd81).

  <a id="reading-method-capi_43d5d72ddba8fd81"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_section_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L33141)

  Get the rows collection

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_section_element_get_rows`](../../docs/core_catalog/bindings/document.lm2#L33141):**

  ```lm2
  document.dom\libdom\dom_html_table_section_element_get_rows(input_table_section input_rows)
  ```

  **C implementation:** [html_tablesection_element.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-214)

  Source: [html_tablesection_element.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-207) · [html_tablesection_element.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=en#line-47) · [LMX adapter: document.lm2:33132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33132)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_93dd0a21d9ba0bc3).

  <a id="reading-method-capi_93dd0a21d9ba0bc3"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_section_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L33186)

  **Call shape [`dom_html_table_section_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L33186):**

  ```lm2
  document.dom\libdom\dom_html_table_section_element_get_v_align(input_table_section input_v_align)
  ```

  **Macro-generated implementation:** [html_tablesection_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-193) · [macro body: html_tablesection_element.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-154)

  Source: [html_tablesection_element.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=en#line-41) · [LMX adapter: document.lm2:33179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33179)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8062387995cf464d).

  <a id="reading-method-capi_8062387995cf464d"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_section_element_insert_row`](../../docs/core_catalog/bindings/document.lm2#L33082)

  Insert Row before the given Index

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_section_element_insert_row`](../../docs/core_catalog/bindings/document.lm2#L33082):**

  ```lm2
  document.dom\libdom\dom_html_table_section_element_insert_row(input_element input_index input_new_row)
  ```

  **C implementation:** [html_tablesection_element.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-230)

  Source: [html_tablesection_element.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-223) · [html_tablesection_element.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=en#line-50) · [LMX adapter: document.lm2:33071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33071)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e43615b82e8308ca).

  <a id="reading-method-capi_e43615b82e8308ca"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_section_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L33094)

  **Call shape [`dom_html_table_section_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L33094):**

  ```lm2
  document.dom\libdom\dom_html_table_section_element_set_align(input_table_section input_align)
  ```

  **Macro-generated implementation:** [html_tablesection_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-190) · [macro body: html_tablesection_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-171)

  Source: [html_tablesection_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=en#line-26) · [LMX adapter: document.lm2:33087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33087)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_bfed6a2cdfc1bd76).

  <a id="reading-method-capi_bfed6a2cdfc1bd76"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_section_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L33116)

  **Call shape [`dom_html_table_section_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L33116):**

  ```lm2
  document.dom\libdom\dom_html_table_section_element_set_ch(input_table_section input_ch)
  ```

  **Macro-generated implementation:** [html_tablesection_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-191) · [macro body: html_tablesection_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-171)

  Source: [html_tablesection_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=en#line-32) · [LMX adapter: document.lm2:33109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33109)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_73da1feecc841468).

  <a id="reading-method-capi_73da1feecc841468"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_section_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L33105)

  **Call shape [`dom_html_table_section_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L33105):**

  ```lm2
  document.dom\libdom\dom_html_table_section_element_set_ch_off(input_table_section input_ch_off)
  ```

  **Macro-generated implementation:** [html_tablesection_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-192) · [macro body: html_tablesection_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-171)

  Source: [html_tablesection_element.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=en#line-38) · [LMX adapter: document.lm2:33098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33098)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_97d0256dbb2d8e24).

  <a id="reading-method-capi_97d0256dbb2d8e24"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_section_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L33127)

  **Call shape [`dom_html_table_section_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L33127):**

  ```lm2
  document.dom\libdom\dom_html_table_section_element_set_v_align(input_table_section input_v_align)
  ```

  **Macro-generated implementation:** [html_tablesection_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-193) · [macro body: html_tablesection_element.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablesection_element.c&lang=en#line-171)

  Source: [html_tablesection_element.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablesection_element.h&lang=en#line-44) · [LMX adapter: document.lm2:33120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33120)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a8f6ec26b6fe286b).

  <a id="reading-method-capi_a8f6ec26b6fe286b"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

### Rows

| Arguments | Meaning and use |
| --- | --- |
| `table`, `element` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `index`, `cells`, `cell` | The position of an inserted/deleted row or cell and the resulting node/collection. Caption, t_head and t_foot identify their table sections. |
| `align`, `v_align`, `ch`, `ch_off`, `bg_color` | Alignment, dimensions, spans and cell/column presentation. Get/set pairs return or assign the corresponding DOM property. |

- [`document.dom\dom_html_table_row_element_delete_cell`](../../docs/core_catalog/bindings/document.lm2#L32883)

  Delete Cell at given Index

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_row_element_delete_cell`](../../docs/core_catalog/bindings/document.lm2#L32883):**

  ```lm2
  document.dom\libdom\dom_html_table_row_element_delete_cell(input_element input_index)
  ```

  **C implementation:** [html_tablerow_element.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-433)

  Source: [html_tablerow_element.c:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-426) · [html_tablerow_element.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=en#line-60) · [LMX adapter: document.lm2:32874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32874)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_efa90f303973d442).

  <a id="reading-method-capi_efa90f303973d442"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_row_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L33008)

  **Call shape [`dom_html_table_row_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L33008):**

  ```lm2
  document.dom\libdom\dom_html_table_row_element_get_align(input_table input_align)
  ```

  **Macro-generated implementation:** [html_tablerow_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-190) · [macro body: html_tablerow_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-153)

  Source: [html_tablerow_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=en#line-20) · [LMX adapter: document.lm2:33001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33001)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2703fab552c3eea1).

  <a id="reading-method-capi_2703fab552c3eea1"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_row_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L33019)

  **Call shape [`dom_html_table_row_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L33019):**

  ```lm2
  document.dom\libdom\dom_html_table_row_element_get_bg_color(input_table input_bg_color)
  ```

  **Macro-generated implementation:** [html_tablerow_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-191) · [macro body: html_tablerow_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-153)

  Source: [html_tablerow_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=en#line-26) · [LMX adapter: document.lm2:33012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33012)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7c424fe25c67c51b).

  <a id="reading-method-capi_7c424fe25c67c51b"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_row_element_get_cells`](../../docs/core_catalog/bindings/document.lm2#L32996)

  Get the Cells collection

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_row_element_get_cells`](../../docs/core_catalog/bindings/document.lm2#L32996):**

  ```lm2
  document.dom\libdom\dom_html_table_row_element_get_cells(input_element input_cells)
  ```

  <a id="worked-capi_163e0611e5cfed46"></a>
  **LMX example · `dom_html_table_row_element_get_cells`**

  Call `dom_html_table_row_element_get_cells` once and compare the status with the one expected for this case.

  ```lm2
  observed :document.dom\libdom\dom_exception document.dom\libdom\dom_html_table_row_element_get_cells(element cells)
  matched :int (observed = expectedStatus)
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [html_tablerow_element.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-350)

  Source: [html_tablerow_element.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-343) · [html_tablerow_element.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=en#line-56) · [LMX adapter: document.lm2:32987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32987)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_163e0611e5cfed46).

  <a id="reading-method-capi_163e0611e5cfed46"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_row_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L33041)

  **Call shape [`dom_html_table_row_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L33041):**

  ```lm2
  document.dom\libdom\dom_html_table_row_element_get_ch(input_table input_ch)
  ```

  **Macro-generated implementation:** [html_tablerow_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-192) · [macro body: html_tablerow_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-153)

  Source: [html_tablerow_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=en#line-32) · [LMX adapter: document.lm2:33034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33034)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_973a6ba63d42786e).

  <a id="reading-method-capi_973a6ba63d42786e"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_row_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L33030)

  **Call shape [`dom_html_table_row_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L33030):**

  ```lm2
  document.dom\libdom\dom_html_table_row_element_get_ch_off(input_table input_ch_off)
  ```

  **Macro-generated implementation:** [html_tablerow_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-193) · [macro body: html_tablerow_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-153)

  Source: [html_tablerow_element.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=en#line-38) · [LMX adapter: document.lm2:33023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33023)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6d69ec8086a80cf5).

  <a id="reading-method-capi_6d69ec8086a80cf5"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_row_element_get_row_index`](../../docs/core_catalog/bindings/document.lm2#L32969)

  Get the index of the Row in logical order

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_row_element_get_row_index`](../../docs/core_catalog/bindings/document.lm2#L32969):**

  ```lm2
  document.dom\libdom\dom_html_table_row_element_get_row_index(input_table input_index)
  ```

  **C implementation:** [html_tablerow_element.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-203)

  Source: [html_tablerow_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-196) · [html_tablerow_element.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=en#line-50) · [LMX adapter: document.lm2:32960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32960)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_50a83641e22ef8f6).

  <a id="reading-method-capi_50a83641e22ef8f6"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_row_element_get_section_row_index`](../../docs/core_catalog/bindings/document.lm2#L32982)

  Get the index of a row within its Section

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_row_element_get_section_row_index`](../../docs/core_catalog/bindings/document.lm2#L32982):**

  ```lm2
  document.dom\libdom\dom_html_table_row_element_get_section_row_index(input_table_row input_section_row_index)
  ```

  **C implementation:** [html_tablerow_element.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-300)

  Source: [html_tablerow_element.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-293) · [html_tablerow_element.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=en#line-53) · [LMX adapter: document.lm2:32973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32973)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_30c67cd5cb2e7ed8).

  <a id="reading-method-capi_30c67cd5cb2e7ed8"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_row_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L33052)

  **Call shape [`dom_html_table_row_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L33052):**

  ```lm2
  document.dom\libdom\dom_html_table_row_element_get_v_align(input_table input_v_align)
  ```

  **Macro-generated implementation:** [html_tablerow_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-194) · [macro body: html_tablerow_element.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-153)

  Source: [html_tablerow_element.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=en#line-44) · [LMX adapter: document.lm2:33045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-33045)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_5c15b3d51787e78c).

  <a id="reading-method-capi_5c15b3d51787e78c"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_row_element_insert_cell`](../../docs/core_catalog/bindings/document.lm2#L32899)

  Insert Cell before the given Index

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_row_element_insert_cell`](../../docs/core_catalog/bindings/document.lm2#L32899):**

  ```lm2
  document.dom\libdom\dom_html_table_row_element_insert_cell(input_element input_index input_cell)
  ```

  **C implementation:** [html_tablerow_element.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-366)

  Source: [html_tablerow_element.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-359) · [html_tablerow_element.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=en#line-64) · [LMX adapter: document.lm2:32888](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32888)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cddb5d3527342110).

  <a id="reading-method-capi_cddb5d3527342110"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_row_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L32911)

  **Call shape [`dom_html_table_row_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L32911):**

  ```lm2
  document.dom\libdom\dom_html_table_row_element_set_align(input_table input_align)
  ```

  **Macro-generated implementation:** [html_tablerow_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-190) · [macro body: html_tablerow_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-170)

  Source: [html_tablerow_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=en#line-23) · [LMX adapter: document.lm2:32904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32904)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_39e3b69f1ab564c9).

  <a id="reading-method-capi_39e3b69f1ab564c9"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_row_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L32922)

  **Call shape [`dom_html_table_row_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L32922):**

  ```lm2
  document.dom\libdom\dom_html_table_row_element_set_bg_color(input_table input_bg_color)
  ```

  **Macro-generated implementation:** [html_tablerow_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-191) · [macro body: html_tablerow_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-170)

  Source: [html_tablerow_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=en#line-29) · [LMX adapter: document.lm2:32915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32915)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_23a87d7bcefc3f20).

  <a id="reading-method-capi_23a87d7bcefc3f20"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_row_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L32944)

  **Call shape [`dom_html_table_row_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L32944):**

  ```lm2
  document.dom\libdom\dom_html_table_row_element_set_ch(input_table input_ch)
  ```

  **Macro-generated implementation:** [html_tablerow_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-192) · [macro body: html_tablerow_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-170)

  Source: [html_tablerow_element.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=en#line-35) · [LMX adapter: document.lm2:32937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32937)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_6089a2411282165e).

  <a id="reading-method-capi_6089a2411282165e"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_row_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L32933)

  **Call shape [`dom_html_table_row_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L32933):**

  ```lm2
  document.dom\libdom\dom_html_table_row_element_set_ch_off(input_table input_ch_off)
  ```

  **Macro-generated implementation:** [html_tablerow_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-193) · [macro body: html_tablerow_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-170)

  Source: [html_tablerow_element.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=en#line-41) · [LMX adapter: document.lm2:32926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32926)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cde6fcf4f5237469).

  <a id="reading-method-capi_cde6fcf4f5237469"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_row_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L32955)

  **Call shape [`dom_html_table_row_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L32955):**

  ```lm2
  document.dom\libdom\dom_html_table_row_element_set_v_align(input_table input_v_align)
  ```

  **Macro-generated implementation:** [html_tablerow_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-194) · [macro body: html_tablerow_element.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablerow_element.c&lang=en#line-170)

  Source: [html_tablerow_element.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablerow_element.h&lang=en#line-47) · [LMX adapter: document.lm2:32948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32948)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a3a978eaa11178fc).

  <a id="reading-method-capi_a3a978eaa11178fc"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

### Cells

| Arguments | Meaning and use |
| --- | --- |
| `table_cell`, `ele` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `align`, `v_align`, `ch`, `ch_off`, `width`, `height`, `col_span`, `row_span` | Alignment, dimensions, spans and cell/column presentation. Get/set pairs return or assign the corresponding DOM property. |

- [`document.dom\dom_html_table_cell_element_get_abbr`](../../docs/core_catalog/bindings/document.lm2#L32248)

  **Call shape [`dom_html_table_cell_element_get_abbr`](../../docs/core_catalog/bindings/document.lm2#L32248):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_get_abbr(input_table_cell input_abbr)
  ```

  **Macro-generated implementation:** [html_tablecell_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-188) · [macro body: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-151)

  Source: [html_tablecell_element.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-23) · [LMX adapter: document.lm2:32241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32241)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_a7d350bfe7d4102a).

  <a id="reading-method-capi_a7d350bfe7d4102a"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_cell_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L32259)

  **Call shape [`dom_html_table_cell_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L32259):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_get_align(input_table_cell input_align)
  ```

  **Macro-generated implementation:** [html_tablecell_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-189) · [macro body: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-151)

  Source: [html_tablecell_element.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-29) · [LMX adapter: document.lm2:32252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32252)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_f4cdfb9873347d45).

  <a id="reading-method-capi_f4cdfb9873347d45"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_cell_element_get_axis`](../../docs/core_catalog/bindings/document.lm2#L32270)

  **Call shape [`dom_html_table_cell_element_get_axis`](../../docs/core_catalog/bindings/document.lm2#L32270):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_get_axis(input_table_cell input_axis)
  ```

  **Macro-generated implementation:** [html_tablecell_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-190) · [macro body: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-151)

  Source: [html_tablecell_element.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-35) · [LMX adapter: document.lm2:32263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32263)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_bfe2b16d7c54f89e).

  <a id="reading-method-capi_bfe2b16d7c54f89e"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_cell_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L32281)

  **Call shape [`dom_html_table_cell_element_get_bg_color`](../../docs/core_catalog/bindings/document.lm2#L32281):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_get_bg_color(input_table_cell input_bg_color)
  ```

  **Macro-generated implementation:** [html_tablecell_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-191) · [macro body: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-151)

  Source: [html_tablecell_element.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-41) · [LMX adapter: document.lm2:32274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32274)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_17590f593e60a8ce).

  <a id="reading-method-capi_17590f593e60a8ce"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_cell_element_get_cell_index`](../../docs/core_catalog/bindings/document.lm2#L32073)

  Get the cell_index property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_cell_element_get_cell_index`](../../docs/core_catalog/bindings/document.lm2#L32073):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_get_cell_index(input_table_cell input_cell_index)
  ```

  **C implementation:** [html_tablecell_element.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-207)

  Source: [html_tablecell_element.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-200) · [html_tablecell_element.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-20) · [LMX adapter: document.lm2:32064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32064)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_36bb363bc8925b74).

  <a id="reading-method-capi_36bb363bc8925b74"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_cell_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L32303)

  **Call shape [`dom_html_table_cell_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L32303):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_get_ch(input_table_cell input_ch)
  ```

  **Macro-generated implementation:** [html_tablecell_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-192) · [macro body: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-151)

  Source: [html_tablecell_element.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-47) · [LMX adapter: document.lm2:32296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32296)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7f868f00aa2d40fb).

  <a id="reading-method-capi_7f868f00aa2d40fb"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_cell_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L32292)

  **Call shape [`dom_html_table_cell_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L32292):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_get_ch_off(input_table_cell input_ch_off)
  ```

  **Macro-generated implementation:** [html_tablecell_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-193) · [macro body: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-151)

  Source: [html_tablecell_element.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-53) · [LMX adapter: document.lm2:32285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32285)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_bfce7067d6a52461).

  <a id="reading-method-capi_bfce7067d6a52461"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_cell_element_get_col_span`](../../docs/core_catalog/bindings/document.lm2#L32209)

  Get the col_span property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_cell_element_get_col_span`](../../docs/core_catalog/bindings/document.lm2#L32209):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_get_col_span(input_table_cell input_col_span)
  ```

  **C implementation:** [html_tablecell_element.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-266)

  Source: [html_tablecell_element.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-259) · [html_tablecell_element.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-89) · [LMX adapter: document.lm2:32200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32200)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_123dd34c02f75b50).

  <a id="reading-method-capi_123dd34c02f75b50"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_cell_element_get_headers`](../../docs/core_catalog/bindings/document.lm2#L32314)

  **Call shape [`dom_html_table_cell_element_get_headers`](../../docs/core_catalog/bindings/document.lm2#L32314):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_get_headers(input_table_cell input_headers)
  ```

  **Macro-generated implementation:** [html_tablecell_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-194) · [macro body: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-151)

  Source: [html_tablecell_element.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-59) · [LMX adapter: document.lm2:32307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32307)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cde79d56d0761f98).

  <a id="reading-method-capi_cde79d56d0761f98"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_cell_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L32325)

  **Call shape [`dom_html_table_cell_element_get_height`](../../docs/core_catalog/bindings/document.lm2#L32325):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_get_height(input_table_cell input_height)
  ```

  **Macro-generated implementation:** [html_tablecell_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-195) · [macro body: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-151)

  Source: [html_tablecell_element.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-65) · [LMX adapter: document.lm2:32318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32318)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_54a6e7774694bb5b).

  <a id="reading-method-capi_54a6e7774694bb5b"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_cell_element_get_no_wrap`](../../docs/core_catalog/bindings/document.lm2#L32236)

  Get the no_wrap property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_cell_element_get_no_wrap`](../../docs/core_catalog/bindings/document.lm2#L32236):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_get_no_wrap(input_ele input_no_wrap)
  ```

  **C implementation:** [html_tablecell_element.c:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-322)

  Source: [html_tablecell_element.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-315) · [html_tablecell_element.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-101) · [LMX adapter: document.lm2:32227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32227)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8f0d2eda9a8362ba).

  <a id="reading-method-capi_8f0d2eda9a8362ba"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_cell_element_get_row_span`](../../docs/core_catalog/bindings/document.lm2#L32222)

  Get the row_span property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_cell_element_get_row_span`](../../docs/core_catalog/bindings/document.lm2#L32222):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_get_row_span(input_table_cell input_row_span)
  ```

  **C implementation:** [html_tablecell_element.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-294)

  Source: [html_tablecell_element.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-287) · [html_tablecell_element.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-95) · [LMX adapter: document.lm2:32213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32213)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2b2ddcda1f3bd3ea).

  <a id="reading-method-capi_2b2ddcda1f3bd3ea"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_cell_element_get_scope`](../../docs/core_catalog/bindings/document.lm2#L32336)

  **Call shape [`dom_html_table_cell_element_get_scope`](../../docs/core_catalog/bindings/document.lm2#L32336):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_get_scope(input_table_cell input_scope)
  ```

  **Macro-generated implementation:** [html_tablecell_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-196) · [macro body: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-151)

  Source: [html_tablecell_element.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-71) · [LMX adapter: document.lm2:32329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32329)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_81c0fa5bb5b7616e).

  <a id="reading-method-capi_81c0fa5bb5b7616e"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_cell_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L32347)

  **Call shape [`dom_html_table_cell_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L32347):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_get_v_align(input_table_cell input_v_align)
  ```

  **Macro-generated implementation:** [html_tablecell_element.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-197) · [macro body: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-151)

  Source: [html_tablecell_element.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-77) · [LMX adapter: document.lm2:32340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32340)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_951da6b1e9efd2ef).

  <a id="reading-method-capi_951da6b1e9efd2ef"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_cell_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L32358)

  **Call shape [`dom_html_table_cell_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L32358):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_get_width(input_table_cell input_width)
  ```

  <a id="worked-capi_86a09224c66186af"></a>
  **LMX example · `dom_html_table_cell_element_get_width`**

  Call `dom_html_table_cell_element_get_width` once and compare the status with the one expected for this case.

  ```lm2
  observed :document.dom\libdom\dom_exception document.dom\libdom\dom_html_table_cell_element_get_width(table_cell width)
  matched :int (observed = expectedStatus)
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **Macro-generated implementation:** [html_tablecell_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-198) · [macro body: html_tablecell_element.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-151)

  Source: [html_tablecell_element.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-83) · [LMX adapter: document.lm2:32351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32351)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_86a09224c66186af).

  <a id="reading-method-capi_86a09224c66186af"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_cell_element_set_abbr`](../../docs/core_catalog/bindings/document.lm2#L32085)

  **Call shape [`dom_html_table_cell_element_set_abbr`](../../docs/core_catalog/bindings/document.lm2#L32085):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_set_abbr(input_table_cell input_abbr)
  ```

  **Macro-generated implementation:** [html_tablecell_element.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-188) · [macro body: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-168)

  Source: [html_tablecell_element.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-26) · [LMX adapter: document.lm2:32078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32078)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_16251a62351470e8).

  <a id="reading-method-capi_16251a62351470e8"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_cell_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L32096)

  **Call shape [`dom_html_table_cell_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L32096):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_set_align(input_table_cell input_align)
  ```

  **Macro-generated implementation:** [html_tablecell_element.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-189) · [macro body: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-168)

  Source: [html_tablecell_element.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-32) · [LMX adapter: document.lm2:32089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32089)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_761932a50f00ae73).

  <a id="reading-method-capi_761932a50f00ae73"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_cell_element_set_axis`](../../docs/core_catalog/bindings/document.lm2#L32107)

  **Call shape [`dom_html_table_cell_element_set_axis`](../../docs/core_catalog/bindings/document.lm2#L32107):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_set_axis(input_table_cell input_axis)
  ```

  **Macro-generated implementation:** [html_tablecell_element.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-190) · [macro body: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-168)

  Source: [html_tablecell_element.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-38) · [LMX adapter: document.lm2:32100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32100)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4b363352cd55f243).

  <a id="reading-method-capi_4b363352cd55f243"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_cell_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L32118)

  **Call shape [`dom_html_table_cell_element_set_bg_color`](../../docs/core_catalog/bindings/document.lm2#L32118):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_set_bg_color(input_table_cell input_bg_color)
  ```

  **Macro-generated implementation:** [html_tablecell_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-191) · [macro body: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-168)

  Source: [html_tablecell_element.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-44) · [LMX adapter: document.lm2:32111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32111)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cd55cbd896cf7ec8).

  <a id="reading-method-capi_cd55cbd896cf7ec8"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_cell_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L32140)

  **Call shape [`dom_html_table_cell_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L32140):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_set_ch(input_table_cell input_ch)
  ```

  **Macro-generated implementation:** [html_tablecell_element.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-192) · [macro body: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-168)

  Source: [html_tablecell_element.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-50) · [LMX adapter: document.lm2:32133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32133)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c10295c2f1675b29).

  <a id="reading-method-capi_c10295c2f1675b29"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_cell_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L32129)

  **Call shape [`dom_html_table_cell_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L32129):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_set_ch_off(input_table_cell input_ch_off)
  ```

  **Macro-generated implementation:** [html_tablecell_element.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-193) · [macro body: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-168)

  Source: [html_tablecell_element.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-56) · [LMX adapter: document.lm2:32122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32122)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_13906546941367b8).

  <a id="reading-method-capi_13906546941367b8"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_cell_element_set_col_span`](../../docs/core_catalog/bindings/document.lm2#L32032)

  Set the col_span property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_cell_element_set_col_span`](../../docs/core_catalog/bindings/document.lm2#L32032):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_set_col_span(input_table_cell input_col_span)
  ```

  **C implementation:** [html_tablecell_element.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-280)

  Source: [html_tablecell_element.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-273) · [html_tablecell_element.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-92) · [LMX adapter: document.lm2:32023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32023)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_159b4f81ac0ba10a).

  <a id="reading-method-capi_159b4f81ac0ba10a"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_cell_element_set_headers`](../../docs/core_catalog/bindings/document.lm2#L32151)

  **Call shape [`dom_html_table_cell_element_set_headers`](../../docs/core_catalog/bindings/document.lm2#L32151):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_set_headers(input_table_cell input_headers)
  ```

  **Macro-generated implementation:** [html_tablecell_element.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-194) · [macro body: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-168)

  Source: [html_tablecell_element.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-62) · [LMX adapter: document.lm2:32144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32144)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_370080f7cec285e7).

  <a id="reading-method-capi_370080f7cec285e7"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_cell_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L32162)

  **Call shape [`dom_html_table_cell_element_set_height`](../../docs/core_catalog/bindings/document.lm2#L32162):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_set_height(input_table_cell input_height)
  ```

  **Macro-generated implementation:** [html_tablecell_element.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-195) · [macro body: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-168)

  Source: [html_tablecell_element.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-68) · [LMX adapter: document.lm2:32155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32155)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_e85be3f2f20ce6e9).

  <a id="reading-method-capi_e85be3f2f20ce6e9"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_cell_element_set_no_wrap`](../../docs/core_catalog/bindings/document.lm2#L32059)

  Set the no_wrap property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_cell_element_set_no_wrap`](../../docs/core_catalog/bindings/document.lm2#L32059):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_set_no_wrap(input_ele input_no_wrap)
  ```

  **C implementation:** [html_tablecell_element.c:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-336)

  Source: [html_tablecell_element.c:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-329) · [html_tablecell_element.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-104) · [LMX adapter: document.lm2:32050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32050)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cf6e827514eb137c).

  <a id="reading-method-capi_cf6e827514eb137c"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_cell_element_set_row_span`](../../docs/core_catalog/bindings/document.lm2#L32045)

  Set the row_span property

  **Result:** DOM_NO_ERR on success, appropriate dom_exception on failure.

  **Call shape [`dom_html_table_cell_element_set_row_span`](../../docs/core_catalog/bindings/document.lm2#L32045):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_set_row_span(input_table_cell input_row_span)
  ```

  **C implementation:** [html_tablecell_element.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-308)

  Source: [html_tablecell_element.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-301) · [html_tablecell_element.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-98) · [LMX adapter: document.lm2:32036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32036)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_be8b498e7419e589).

  <a id="reading-method-capi_be8b498e7419e589"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_cell_element_set_scope`](../../docs/core_catalog/bindings/document.lm2#L32173)

  **Call shape [`dom_html_table_cell_element_set_scope`](../../docs/core_catalog/bindings/document.lm2#L32173):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_set_scope(input_table_cell input_scope)
  ```

  **Macro-generated implementation:** [html_tablecell_element.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-196) · [macro body: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-168)

  Source: [html_tablecell_element.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-74) · [LMX adapter: document.lm2:32166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32166)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_df498e9ac430510c).

  <a id="reading-method-capi_df498e9ac430510c"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_cell_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L32184)

  **Call shape [`dom_html_table_cell_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L32184):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_set_v_align(input_table_cell input_v_align)
  ```

  **Macro-generated implementation:** [html_tablecell_element.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-197) · [macro body: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-168)

  Source: [html_tablecell_element.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-80) · [LMX adapter: document.lm2:32177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32177)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_8297dd3719a733f4).

  <a id="reading-method-capi_8297dd3719a733f4"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_cell_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L32195)

  **Call shape [`dom_html_table_cell_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L32195):**

  ```lm2
  document.dom\libdom\dom_html_table_cell_element_set_width(input_table_cell input_width)
  ```

  **Macro-generated implementation:** [html_tablecell_element.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-198) · [macro body: html_tablecell_element.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecell_element.c&lang=en#line-168)

  Source: [html_tablecell_element.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecell_element.h&lang=en#line-86) · [LMX adapter: document.lm2:32188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32188)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_0c29e0f4cf591fcf).

  <a id="reading-method-capi_0c29e0f4cf591fcf"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

### Columns and column groups

| Arguments | Meaning and use |
| --- | --- |
| `table_col` | The DOM document, node or specialized element whose content/property is processed. Its type determines the available operations. |
| `align`, `v_align`, `ch`, `ch_off`, `width`, `span` | Alignment, dimensions, spans and cell/column presentation. Get/set pairs return or assign the corresponding DOM property. |

- [`document.dom\dom_html_table_col_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L32439)

  **Call shape [`dom_html_table_col_element_get_align`](../../docs/core_catalog/bindings/document.lm2#L32439):**

  ```lm2
  document.dom\libdom\dom_html_table_col_element_get_align(input_table_col input_align)
  ```

  **Macro-generated implementation:** [html_tablecol_element.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-210) · [macro body: html_tablecol_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-174)

  Source: [html_tablecol_element.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=en#line-18) · [LMX adapter: document.lm2:32432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32432)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_cf086ae0d6395a37).

  <a id="reading-method-capi_cf086ae0d6395a37"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_col_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L32461)

  **Call shape [`dom_html_table_col_element_get_ch`](../../docs/core_catalog/bindings/document.lm2#L32461):**

  ```lm2
  document.dom\libdom\dom_html_table_col_element_get_ch(input_table_col input_ch)
  ```

  **Macro-generated implementation:** [html_tablecol_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-211) · [macro body: html_tablecol_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-174)

  Source: [html_tablecol_element.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=en#line-24) · [LMX adapter: document.lm2:32454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32454)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_c188e2f953473ffa).

  <a id="reading-method-capi_c188e2f953473ffa"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_col_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L32450)

  **Call shape [`dom_html_table_col_element_get_ch_off`](../../docs/core_catalog/bindings/document.lm2#L32450):**

  ```lm2
  document.dom\libdom\dom_html_table_col_element_get_ch_off(input_table_col input_ch_off)
  ```

  **Macro-generated implementation:** [html_tablecol_element.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-212) · [macro body: html_tablecol_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-174)

  Source: [html_tablecol_element.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=en#line-30) · [LMX adapter: document.lm2:32443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32443)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_d1a97c9144dca986).

  <a id="reading-method-capi_d1a97c9144dca986"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_col_element_get_span`](../../docs/core_catalog/bindings/document.lm2#L32427)

  Get the width Property

  **Call shape [`dom_html_table_col_element_get_span`](../../docs/core_catalog/bindings/document.lm2#L32427):**

  ```lm2
  document.dom\libdom\dom_html_table_col_element_get_span(input_table_col input_span)
  ```

  **C implementation:** [html_tablecol_element.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-92)

  Source: [html_tablecol_element.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-87) · [html_tablecol_element.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=en#line-48) · [LMX adapter: document.lm2:32419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32419)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_4be38122f1e9ea17).

  <a id="reading-method-capi_4be38122f1e9ea17"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_col_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L32472)

  **Call shape [`dom_html_table_col_element_get_v_align`](../../docs/core_catalog/bindings/document.lm2#L32472):**

  ```lm2
  document.dom\libdom\dom_html_table_col_element_get_v_align(input_table_col input_v_align)
  ```

  **Macro-generated implementation:** [html_tablecol_element.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-213) · [macro body: html_tablecol_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-174)

  Source: [html_tablecol_element.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=en#line-36) · [LMX adapter: document.lm2:32465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32465)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_34a9e439966816da).

  <a id="reading-method-capi_34a9e439966816da"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_col_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L32483)

  **Call shape [`dom_html_table_col_element_get_width`](../../docs/core_catalog/bindings/document.lm2#L32483):**

  ```lm2
  document.dom\libdom\dom_html_table_col_element_get_width(input_table_col input_width)
  ```

  <a id="worked-capi_08845ddee151fd97"></a>
  **LMX example · `dom_html_table_col_element_get_width`**

  Call `dom_html_table_col_element_get_width` once and compare the status with the one expected for this case.

  ```lm2
  observed :document.dom\libdom\dom_exception document.dom\libdom\dom_html_table_col_element_get_width(table_col width)
  matched :int (observed = expectedStatus)
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **Macro-generated implementation:** [html_tablecol_element.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-214) · [macro body: html_tablecol_element.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-174)

  Source: [html_tablecol_element.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=en#line-42) · [LMX adapter: document.lm2:32476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32476)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_08845ddee151fd97).

  <a id="reading-method-capi_08845ddee151fd97"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_col_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L32370)

  **Call shape [`dom_html_table_col_element_set_align`](../../docs/core_catalog/bindings/document.lm2#L32370):**

  ```lm2
  document.dom\libdom\dom_html_table_col_element_set_align(input_table_col input_align)
  ```

  **Macro-generated implementation:** [html_tablecol_element.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-210) · [macro body: html_tablecol_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-191)

  Source: [html_tablecol_element.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=en#line-21) · [LMX adapter: document.lm2:32363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32363)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_24f7aa8afa3d9984).

  <a id="reading-method-capi_24f7aa8afa3d9984"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_col_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L32392)

  **Call shape [`dom_html_table_col_element_set_ch`](../../docs/core_catalog/bindings/document.lm2#L32392):**

  ```lm2
  document.dom\libdom\dom_html_table_col_element_set_ch(input_table_col input_ch)
  ```

  **Macro-generated implementation:** [html_tablecol_element.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-211) · [macro body: html_tablecol_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-191)

  Source: [html_tablecol_element.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=en#line-27) · [LMX adapter: document.lm2:32385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32385)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7138dffad50a6383).

  <a id="reading-method-capi_7138dffad50a6383"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_col_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L32381)

  **Call shape [`dom_html_table_col_element_set_ch_off`](../../docs/core_catalog/bindings/document.lm2#L32381):**

  ```lm2
  document.dom\libdom\dom_html_table_col_element_set_ch_off(input_table_col input_ch_off)
  ```

  **Macro-generated implementation:** [html_tablecol_element.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-212) · [macro body: html_tablecol_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-191)

  Source: [html_tablecol_element.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=en#line-33) · [LMX adapter: document.lm2:32374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32374)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_2b1e2d6f4ee2d606).

  <a id="reading-method-capi_2b1e2d6f4ee2d606"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_col_element_set_span`](../../docs/core_catalog/bindings/document.lm2#L32496)

  Set the width Property

  **Call shape [`dom_html_table_col_element_set_span`](../../docs/core_catalog/bindings/document.lm2#L32496):**

  ```lm2
  document.dom\libdom\dom_html_table_col_element_set_span(input_table_col input_span)
  ```

  **C implementation:** [html_tablecol_element.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-104)

  Source: [html_tablecol_element.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-99) · [html_tablecol_element.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=en#line-51) · [LMX adapter: document.lm2:32488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32488)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_35be6466d55cf723).

  <a id="reading-method-capi_35be6466d55cf723"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_col_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L32403)

  **Call shape [`dom_html_table_col_element_set_v_align`](../../docs/core_catalog/bindings/document.lm2#L32403):**

  ```lm2
  document.dom\libdom\dom_html_table_col_element_set_v_align(input_table_col input_v_align)
  ```

  **Macro-generated implementation:** [html_tablecol_element.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-213) · [macro body: html_tablecol_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-191)

  Source: [html_tablecol_element.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=en#line-39) · [LMX adapter: document.lm2:32396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32396)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_7ae555027d82ab74).

  <a id="reading-method-capi_7ae555027d82ab74"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

- [`document.dom\dom_html_table_col_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L32414)

  **Call shape [`dom_html_table_col_element_set_width`](../../docs/core_catalog/bindings/document.lm2#L32414):**

  ```lm2
  document.dom\libdom\dom_html_table_col_element_set_width(input_table_col input_width)
  ```

  **Macro-generated implementation:** [html_tablecol_element.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-214) · [macro body: html_tablecol_element.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Fsrc%2Fhtml%2Fhtml_tablecol_element.c&lang=en#line-191)

  Source: [html_tablecol_element.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibdom%2Finclude%2Fdom%2Fhtml%2Fhtml_tablecol_element.h&lang=en#line-45) · [LMX adapter: document.lm2:32407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-32407)

  [Full method reference](../../docs/core_catalog/bindings/help/netsurf_extra_libdom.md#method-capi_ee5c98835baa2ed1).

  <a id="reading-method-capi_ee5c98835baa2ed1"></a>

  [Explore: How markup, document trees and styles create a web page](../read.html?doc=html/reading/html-dom.en.md&lang=en)

[All operator groups](../operators.en.md) · [DOM document trees](document-dom.en.md)
