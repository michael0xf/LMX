# Layout and sizing

Layout and sizing — the microui and Nuklear libraries.

[All operator groups](../operators.en.md) · [User interfaces](ui.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `ui`.

Layout divides available space into rows, columns and nested containers. Set sizes and row rules before adding widgets; clipping limits the visible area, while scrolling offsets contents within it.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| microui | [Help](../../docs/core_catalog/bindings/graphics_microui.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_microui.md#example) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L9) | Build immediate-mode UI command lists with explicit context and rectangle state. |
| Nuklear | [Help](../../docs/core_catalog/bindings/graphics_nuklear.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_nuklear.md#example) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L925) | Build immediate-mode interfaces with explicit contexts, input state and drawing commands; text helpers are also available. |

<a id="purpose-layout"></a>
## Layout and sizing

### Rows, columns and containers

Layout rules distribute available space among subsequent widgets.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `arg1` (`ctx`) | The context whose item layout and current window are being managed. |
| `name`, `opt` | Name selects a window/panel; opt sets Microui panel properties. |
| `height`, `width`, `pixel_width`, `row_height`, `item_width`, `row_height` (`height`), `min_width` | Item and row dimensions. Static widths use pixels; min_width is a variable column’s minimum. Ratio_from_pixel converts pixel_width to a fraction of available width. |
| `items`, `widths`, `arg2` (`fmt`), `cols`, `ratio`, `fmt`, `value` (`ratio_or_width`) | Items/cols is the column count; widths/ratio supplies widths. NK_STATIC uses pixels, NK_DYNAMIC fractions of width; row_push takes the matching value. |
| `r`, `relative` | Mu_layout_set_next takes the next rectangle r; relative selects positioning relative to the current layout. |
| `widget_count`, `bounds` (`rect`), `bounds` | Layout_space_begin sets area height and item count; push takes an item rectangle. Window_set_bounds sets a window rectangle. |
| `vec`, `pos`, `size` | The input vector for local/screen-coordinate conversion, or a named window’s new position/size. |
| `arg1` (`b`), `arg2` (`r`) | Nk_push_scissor appends clipping rectangle r to command buffer b. |

- [`ui\mu_begin_panel_ex`](../../docs/core_catalog/bindings/ui.lm2#L130)

  **Call shape [`mu_begin_panel_ex`](../../docs/core_catalog/bindings/ui.lm2#L130):**

  ```lm2
  ui\microui\mu_begin_panel_ex(input_ctx input_name input_opt)
  ```

  **C implementation:** [microui.c:1191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-1191)

  Source: [microui.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-293) · [LMX adapter: ui.lm2:122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-122) · [microui.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-293) · [LMX adapter: ui.lm2:122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-122)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_ec41f61be4d8bbee).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:293 (microui: mu_begin_panel_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-293) · [LMX adapter: ui.lm2:122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-122)

- [`ui\mu_end_panel`](../../docs/core_catalog/bindings/ui.lm2#L770)

  **Call shape [`mu_end_panel`](../../docs/core_catalog/bindings/ui.lm2#L770):**

  ```lm2
  ui\microui\mu_end_panel(input_ctx)
  ```

  **C implementation:** [microui.c:1205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-1205)

  Source: [microui.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-294) · [LMX adapter: ui.lm2:756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-756)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_534a833699627fa8).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:294 (microui: mu_end_panel)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-294) · [LMX adapter: ui.lm2:756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-756)

- [`ui\mu_layout_begin_column`](../../docs/core_catalog/bindings/ui.lm2#L795)

  **Call shape [`mu_layout_begin_column`](../../docs/core_catalog/bindings/ui.lm2#L795):**

  ```lm2
  ui\microui\mu_layout_begin_column(input_ctx)
  ```

  **C implementation:** [microui.c:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-530)

  Source: [microui.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-258) · [LMX adapter: ui.lm2:756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-756)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_d64874a26056620f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:258 (microui: mu_layout_begin_column)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-258) · [LMX adapter: ui.lm2:756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-756)

- [`ui\mu_layout_end_column`](../../docs/core_catalog/bindings/ui.lm2#L800)

  **Call shape [`mu_layout_end_column`](../../docs/core_catalog/bindings/ui.lm2#L800):**

  ```lm2
  ui\microui\mu_layout_end_column(input_ctx)
  ```

  **C implementation:** [microui.c:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-535)

  Source: [microui.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-259) · [LMX adapter: ui.lm2:756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-756)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_69e944b2876d0f5c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:259 (microui: mu_layout_end_column)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-259) · [LMX adapter: ui.lm2:756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-756)

- [`ui\mu_layout_height`](../../docs/core_catalog/bindings/ui.lm2#L228)

  **Call shape [`mu_layout_height`](../../docs/core_catalog/bindings/ui.lm2#L228):**

  ```lm2
  ui\microui\mu_layout_height(input_ctx input_height)
  ```

  **C implementation:** [microui.c:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-566)

  Source: [microui.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-257) · [LMX adapter: ui.lm2:222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-222) · [microui.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-257) · [LMX adapter: ui.lm2:222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-222)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_fa663b6afbd37dc8).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:257 (microui: mu_layout_height)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-257) · [LMX adapter: ui.lm2:222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-222)

- [`ui\mu_layout_next`](../../docs/core_catalog/bindings/ui.lm2#L743)

  **Call shape [`mu_layout_next`](../../docs/core_catalog/bindings/ui.lm2#L743):**

  ```lm2
  ui\microui\mu_layout_next(input_ctx)
  ```

  **C implementation:** [microui.c:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-578)

  Source: [microui.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-261) · [LMX adapter: ui.lm2:733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-733)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_9de6aa3e7a91dd8d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:261 (microui: mu_layout_next)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-261) · [LMX adapter: ui.lm2:733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-733)

- [`ui\mu_layout_row`](../../docs/core_catalog/bindings/ui.lm2#L269)

  **Call shape [`mu_layout_row`](../../docs/core_catalog/bindings/ui.lm2#L269):**

  ```lm2
  ui\microui\mu_layout_row(input_ctx input_items input_widths input_height)
  ```

  **C implementation:** [microui.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-548)

  Source: [microui.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-255) · [LMX adapter: ui.lm2:259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-259) · [microui.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-255) · [LMX adapter: ui.lm2:259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-259)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_d0157644497f8dfb).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:255 (microui: mu_layout_row)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-255) · [LMX adapter: ui.lm2:259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-259)

- [`ui\mu_layout_set_next`](../../docs/core_catalog/bindings/ui.lm2#L453)

  **Call shape [`mu_layout_set_next`](../../docs/core_catalog/bindings/ui.lm2#L453):**

  ```lm2
  ui\microui\mu_layout_set_next(input_ctx input_r input_relative)
  ```

  **C implementation:** [microui.c:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-571)

  Source: [microui.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-260) · [LMX adapter: ui.lm2:445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-445) · [microui.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-260) · [LMX adapter: ui.lm2:445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-445)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_dcddca99f811ef86).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:260 (microui: mu_layout_set_next)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-260) · [LMX adapter: ui.lm2:445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-445)

- [`ui\mu_layout_width`](../../docs/core_catalog/bindings/ui.lm2#L254)

  **Call shape [`mu_layout_width`](../../docs/core_catalog/bindings/ui.lm2#L254):**

  ```lm2
  ui\microui\mu_layout_width(input_ctx input_width)
  ```

  **C implementation:** [microui.c:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-561)

  Source: [microui.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-256) · [LMX adapter: ui.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-248) · [microui.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-256) · [LMX adapter: ui.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-248)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_bbe8a353d1a86430).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:256 (microui: mu_layout_width)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-256) · [LMX adapter: ui.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-248)

- [`ui\nk_layout_ratio_from_pixel`](../../docs/core_catalog/bindings/ui.lm2#L1956)

  Utility functions to calculate window ratio from pixel size

  **Result:** `nk_rect` with both position and size of the next row

  **Call shape [`nk_layout_ratio_from_pixel`](../../docs/core_catalog/bindings/ui.lm2#L1956):**

  ```lm2
  ui\nuklear\nk_layout_ratio_from_pixel(input_ctx input_pixel_width)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ```c
  float nk_layout_ratio_from_pixel(struct nk_context*, float pixel_width);
  ```

  </details>

  **Implementation in header:** [nuklear.h:22385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22385) · [LMX adapter: ui.lm2:1946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1946)

  Source: [nuklear.h:2490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2490) · [LMX adapter: ui.lm2:1946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1946) · [nuklear.h:2503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2503) · [LMX adapter: ui.lm2:1946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1946)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_c93a3845fd63d1c1).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:2503 (nuklear: nk_layout_ratio_from_pixel)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2503) · [LMX adapter: ui.lm2:1946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1946)

- [`ui\nk_layout_reset_min_row_height`](../../docs/core_catalog/bindings/ui.lm2#L8495)

  Reset the currently used minimum row height back to `font_height + text_padding + padding` ```c void nk_layout_reset_min_row_height(struct nk_context*); ```

  **Call shape [`nk_layout_reset_min_row_height`](../../docs/core_catalog/bindings/ui.lm2#L8495):**

  ```lm2
  ui\nuklear\nk_layout_reset_min_row_height(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:22274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22274) · [LMX adapter: ui.lm2:8410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8410)

  Source: [nuklear.h:2466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2466) · [LMX adapter: ui.lm2:8410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8410) · [nuklear.h:2474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2474) · [LMX adapter: ui.lm2:8410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8410)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_0dc5b9531e1e6563).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:2474 (nuklear: nk_layout_reset_min_row_height)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2474) · [LMX adapter: ui.lm2:8410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8410)

- [`ui\nk_layout_row`](../../docs/core_catalog/bindings/ui.lm2#L4916)

  Specifies row columns in array as either window ratio or size

  **Upstream usage excerpt:**

  ```c
  nk_layout_row_static(ctx, 30, 80, 3);
  option_right = nk_option_label_align(ctx, "optionA", option_right == A, NK_WIDGET_RIGHT, NK_TEXT_RIGHT) ? A : option_right;
  option_right = nk_option_label_align(ctx, "optionB", option_right == B, NK_WIDGET_RIGHT, NK_TEXT_RIGHT) ? B : option_right;
  option_right = nk_option_label_align(ctx, "optionC", option_right == C, NK_WIDGET_RIGHT, NK_TEXT_RIGHT) ? C : option_right;

  nk_layout_row(ctx, NK_STATIC, 30, 2, ratio);
  nk_labelf(ctx, NK_TEXT_LEFT, "Slider int");
  nk_slider_int(ctx, 0, &int_slider, 10, 1);

  nk_label(ctx, "Slider float", NK_TEXT_LEFT);
  nk_slider_float(ctx, 0, &float_slider, 5.0, 0.5f);
  nk_labelf(ctx, NK_TEXT_LEFT, "Progressbar: %u" , (int)prog_value);
  nk_progress(ctx, &prog_value, 100, NK_MODIFIABLE);
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_layout_row`](../../docs/core_catalog/bindings/ui.lm2#L4916):**

  ```lm2
  ui\nuklear\nk_layout_row(input_arg1 input_arg2 input_height input_cols input_ratio)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ```c
  void nk_layout_row(struct nk_context*, enum nk_layout_format, float height, int cols, const float *ratio);
  ```

  </details>

  **Implementation in header:** [nuklear.h:22477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22477) · [LMX adapter: ui.lm2:4901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4901)

  Source: [nuklear.h:2578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2578) · [LMX adapter: ui.lm2:4901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4901) · [nuklear.h:2591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2591) · [LMX adapter: ui.lm2:4901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4901)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_8c322fbaed76900a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:2591 (nuklear: nk_layout_row)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2591) · [LMX adapter: ui.lm2:4901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4901)

- [`ui\nk_layout_row_begin`](../../docs/core_catalog/bindings/ui.lm2#L4896)

  Starts a new dynamic or fixed row with given height and columns.

  **Upstream usage excerpt:**

  ```c
  static int mslider = 10;
  static nk_bool mcheck = nk_true;
  nk_menubar_begin(ctx);

  /* menu #1 */
  nk_layout_row_begin(ctx, NK_STATIC, 25, 5);
  nk_layout_row_push(ctx, 45);
  if (nk_menu_begin_label(ctx, "MENU", NK_TEXT_LEFT, nk_vec2(120, 200)))
  {
      static size_t prog = 40;
      static int slider = 10;
      static nk_bool check = nk_true;
      nk_layout_row_dynamic(ctx, 25, 1);
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_layout_row_begin`](../../docs/core_catalog/bindings/ui.lm2#L4896):**

  ```lm2
  ui\nuklear\nk_layout_row_begin(input_ctx input_fmt input_row_height input_cols)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ```c
  void nk_layout_row_begin(struct nk_context *ctx, enum nk_layout_format fmt, float row_height, int cols);
  ```

  </details>

  **Implementation in header:** [nuklear.h:22405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22405) · [LMX adapter: ui.lm2:4884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4884)

  Source: [nuklear.h:2538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2538) · [LMX adapter: ui.lm2:4884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4884) · [nuklear.h:2551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2551) · [LMX adapter: ui.lm2:4884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4884)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_64c50adda544caa5).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:2551 (nuklear: nk_layout_row_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2551) · [LMX adapter: ui.lm2:4884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4884)

- [`ui\nk_layout_row_dynamic`](../../docs/core_catalog/bindings/ui.lm2#L5494)

  Sets current row layout to share horizontal space between @cols number of widgets evenly. Once called all subsequent widget calls greater than @cols will allocate a new row with same layout.

  **Upstream usage excerpt:**

  ```c
  static double *current = &a;

  size_t i = 0;
  int solve = 0;
  {int len; char buffer[256];
  nk_layout_row_dynamic(ctx, 35, 1);
  len = snprintf(buffer, 256, "%.2f", *current);
  nk_edit_string(ctx, NK_EDIT_SIMPLE, buffer, &len, 255, nk_filter_float);
  buffer[len] = 0;
  *current = atof(buffer);}

  nk_layout_row_dynamic(ctx, 35, 4);
  for (i = 0; i < 16; ++i) {
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_layout_row_dynamic`](../../docs/core_catalog/bindings/ui.lm2#L5494):**

  ```lm2
  ui\nuklear\nk_layout_row_dynamic(input_ctx input_height input_cols)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ```c
  void nk_layout_row_dynamic(struct nk_context *ctx, float height, int cols);
  ```

  </details>

  **Implementation in header:** [nuklear.h:22395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22395) · [LMX adapter: ui.lm2:5483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5483)

  Source: [nuklear.h:2505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2505) · [LMX adapter: ui.lm2:5483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5483) · [nuklear.h:2519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2519) · [LMX adapter: ui.lm2:5483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5483)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_9ab58dae79083606).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:2519 (nuklear: nk_layout_row_dynamic)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2519) · [LMX adapter: ui.lm2:5483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5483)

- [`ui\nk_layout_row_end`](../../docs/core_catalog/bindings/ui.lm2#L8502)

  Finished previously started row

  **Upstream usage excerpt:**

  ```c
      if (sel_date.tm_mon == 11) {
          sel_date.tm_mon = 0;
          sel_date.tm_year++;
      } else sel_date.tm_mon++;
  }
  nk_layout_row_end(ctx);

  /* good old week day formula (double because precision) */
  {int year_n = (sel_date.tm_mon < 2) ? year-1: year;
  int y = year_n % 100;
  int c = year_n / 100;
  int y4 = (int)((float)y / 4);
  int c4 = (int)((float)c / 4);
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_layout_row_end`](../../docs/core_catalog/bindings/ui.lm2#L8502):**

  ```lm2
  ui\nuklear\nk_layout_row_end(input_arg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ```c
  void nk_layout_row_end(struct nk_context*);
  ```

  </details>

  **Implementation in header:** [nuklear.h:22457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22457) · [LMX adapter: ui.lm2:8410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8410)

  Source: [nuklear.h:2566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2566) · [LMX adapter: ui.lm2:8410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8410) · [nuklear.h:2576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2576) · [LMX adapter: ui.lm2:8410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8410)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_483b2ca832fbd497).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:2576 (nuklear: nk_layout_row_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2576) · [LMX adapter: ui.lm2:8410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8410)

- [`ui\nk_layout_row_push`](../../docs/core_catalog/bindings/ui.lm2#L5406)

  Specifies either window ratio or width of a single column

  **Upstream usage excerpt:**

  ```c
  static nk_bool mcheck = nk_true;
  nk_menubar_begin(ctx);

  /* menu #1 */
  nk_layout_row_begin(ctx, NK_STATIC, 25, 5);
  nk_layout_row_push(ctx, 45);
  if (nk_menu_begin_label(ctx, "MENU", NK_TEXT_LEFT, nk_vec2(120, 200)))
  {
      static size_t prog = 40;
      static int slider = 10;
      static nk_bool check = nk_true;
      nk_layout_row_dynamic(ctx, 25, 1);
      if (nk_menu_item_label(ctx, "Hide", NK_TEXT_LEFT))
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_layout_row_push`](../../docs/core_catalog/bindings/ui.lm2#L5406):**

  ```lm2
  ui\nuklear\nk_layout_row_push(input_arg1 input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ```c
  void nk_layout_row_push(struct nk_context*, float value);
  ```

  </details>

  **Implementation in header:** [nuklear.h:22431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22431) · [LMX adapter: ui.lm2:5397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5397)

  Source: [nuklear.h:2553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2553) · [LMX adapter: ui.lm2:5397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5397) · [nuklear.h:2564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2564) · [LMX adapter: ui.lm2:5397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5397)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e924f453a39a8dcf).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:2564 (nuklear: nk_layout_row_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2564) · [LMX adapter: ui.lm2:5397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5397)

- [`ui\nk_layout_row_static`](../../docs/core_catalog/bindings/ui.lm2#L5511)

  Sets current row layout to fill @cols number of widgets in row with same @item_width horizontal size. Once called all subsequent widget calls greater than @cols will allocate a new row with same layout.

  **Upstream usage excerpt:**

  ```c
      nk_label(ctx, "Label aligned right", NK_TEXT_RIGHT);
      nk_label_colored(ctx, "Blue text", NK_TEXT_LEFT, nk_rgb(0,0,255));
      nk_label_colored(ctx, "Yellow text", NK_TEXT_LEFT, nk_rgb(255,255,0));
      nk_text(ctx, "Text without /0", 15, NK_TEXT_RIGHT);

      nk_layout_row_static(ctx, 100, 200, 1);
      nk_label_wrap(ctx, "This is a very long line to hopefully get this text to be wrapped into multiple lines to show line wrapping");
      nk_layout_row_dynamic(ctx, 100, 1);
      nk_label_wrap(ctx, "This is another long text to show dynamic window changes on multiline text");
      nk_tree_pop(ctx);
  }

  if (nk_tree_push(ctx, NK_TREE_NODE, "Link", NK_MINIMIZED))
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_layout_row_static`](../../docs/core_catalog/bindings/ui.lm2#L5511):**

  ```lm2
  ui\nuklear\nk_layout_row_static(input_ctx input_height input_item_width input_cols)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ```c
  void nk_layout_row_static(struct nk_context *ctx, float height, int item_width, int cols);
  ```

  </details>

  **Implementation in header:** [nuklear.h:22400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22400) · [LMX adapter: ui.lm2:5499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5499)

  Source: [nuklear.h:2521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2521) · [LMX adapter: ui.lm2:5499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5499) · [nuklear.h:2536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2536) · [LMX adapter: ui.lm2:5499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5499)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d61d31e1c212e3d2).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:2536 (nuklear: nk_layout_row_static)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2536) · [LMX adapter: ui.lm2:5499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5499)

- [`ui\nk_layout_row_template_begin`](../../docs/core_catalog/bindings/ui.lm2#L5393)

  # # nk_layout_row_template_begin Begins the row template declaration ```c void nk_layout_row_template_begin(struct nk_context*, float row_height); ```

  **Upstream usage excerpt:**

  ```c
  nk_button_label(ctx, "button");
  nk_layout_space_end(ctx);

  nk_layout_row_dynamic(ctx, 30, 1);
  nk_label(ctx, "Row template:", NK_TEXT_LEFT);
  nk_layout_row_template_begin(ctx, 30);
  nk_layout_row_template_push_dynamic(ctx);
  nk_layout_row_template_push_variable(ctx, 80);
  nk_layout_row_template_push_static(ctx, 80);
  nk_layout_row_template_end(ctx);
  nk_button_label(ctx, "button");
  nk_button_label(ctx, "button");
  nk_button_label(ctx, "button");
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_layout_row_template_begin`](../../docs/core_catalog/bindings/ui.lm2#L5393):**

  ```lm2
  ui\nuklear\nk_layout_row_template_begin(input_arg1 input_row_height)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:22516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22516) · [LMX adapter: ui.lm2:5384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5384)

  Source: [nuklear.h:2593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2593) · [LMX adapter: ui.lm2:5384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5384) · [nuklear.h:2605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2605) · [LMX adapter: ui.lm2:5384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5384)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_aedf8f97e4515b68).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:2605 (nuklear: nk_layout_row_template_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2605) · [LMX adapter: ui.lm2:5384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5384)

- [`ui\nk_layout_row_template_end`](../../docs/core_catalog/bindings/ui.lm2#L8510)

  # # nk_layout_row_template_end Marks the end of the row template ```c void nk_layout_row_template_end(struct nk_context*); ```

  **Upstream usage excerpt:**

  ```c
      nk_label(ctx, "Row template:", NK_TEXT_LEFT);
      nk_layout_row_template_begin(ctx, 30);
      nk_layout_row_template_push_dynamic(ctx);
      nk_layout_row_template_push_variable(ctx, 80);
      nk_layout_row_template_push_static(ctx, 80);
      nk_layout_row_template_end(ctx);
      nk_button_label(ctx, "button");
      nk_button_label(ctx, "button");
      nk_button_label(ctx, "button");

      nk_tree_pop(ctx);
  }

  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_layout_row_template_end`](../../docs/core_catalog/bindings/ui.lm2#L8510):**

  ```lm2
  ui\nuklear\nk_layout_row_template_end(input_arg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:22603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22603) · [LMX adapter: ui.lm2:8410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8410)

  Source: [nuklear.h:2649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2649) · [LMX adapter: ui.lm2:8410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8410) · [nuklear.h:2660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2660) · [LMX adapter: ui.lm2:8410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8410)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_f38025e5bebf887d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:2660 (nuklear: nk_layout_row_template_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2660) · [LMX adapter: ui.lm2:8410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8410)

- [`ui\nk_layout_row_template_push_dynamic`](../../docs/core_catalog/bindings/ui.lm2#L8518)

  # # nk_layout_row_template_push_dynamic Adds a dynamic column that dynamically grows and can go to zero if not enough space ```c void nk_layout_row_template_push_dynamic(struct nk_context*); ```

  **Upstream usage excerpt:**

  ```c
  nk_layout_space_end(ctx);

  nk_layout_row_dynamic(ctx, 30, 1);
  nk_label(ctx, "Row template:", NK_TEXT_LEFT);
  nk_layout_row_template_begin(ctx, 30);
  nk_layout_row_template_push_dynamic(ctx);
  nk_layout_row_template_push_variable(ctx, 80);
  nk_layout_row_template_push_static(ctx, 80);
  nk_layout_row_template_end(ctx);
  nk_button_label(ctx, "button");
  nk_button_label(ctx, "button");
  nk_button_label(ctx, "button");

  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_layout_row_template_push_dynamic`](../../docs/core_catalog/bindings/ui.lm2#L8518):**

  ```lm2
  ui\nuklear\nk_layout_row_template_push_dynamic(input_arg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:22543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22543) · [LMX adapter: ui.lm2:8410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8410)

  Source: [nuklear.h:2607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2607) · [LMX adapter: ui.lm2:8410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8410) · [nuklear.h:2619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2619) · [LMX adapter: ui.lm2:8410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8410)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_96d583d0b18f9b8a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:2619 (nuklear: nk_layout_row_template_push_dynamic)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2619) · [LMX adapter: ui.lm2:8410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8410)

- [`ui\nk_layout_row_template_push_static`](../../docs/core_catalog/bindings/ui.lm2#L5431)

  # # nk_layout_row_template_push_static Adds a static column that does not grow and will always have the same size ```c void nk_layout_row_template_push_static(struct nk_context*, float width); ```

  **Upstream usage excerpt:**

  ```c
      nk_layout_row_dynamic(ctx, 30, 1);
      nk_label(ctx, "Row template:", NK_TEXT_LEFT);
      nk_layout_row_template_begin(ctx, 30);
      nk_layout_row_template_push_dynamic(ctx);
      nk_layout_row_template_push_variable(ctx, 80);
      nk_layout_row_template_push_static(ctx, 80);
      nk_layout_row_template_end(ctx);
      nk_button_label(ctx, "button");
      nk_button_label(ctx, "button");
      nk_button_label(ctx, "button");

      nk_tree_pop(ctx);
  }
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_layout_row_template_push_static`](../../docs/core_catalog/bindings/ui.lm2#L5431):**

  ```lm2
  ui\nuklear\nk_layout_row_template_push_static(input_arg1 input_width)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:22583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22583) · [LMX adapter: ui.lm2:5422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5422)

  Source: [nuklear.h:2635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2635) · [LMX adapter: ui.lm2:5422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5422) · [nuklear.h:2647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2647) · [LMX adapter: ui.lm2:5422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5422)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_5e47731525dc6e69).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:2647 (nuklear: nk_layout_row_template_push_static)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2647) · [LMX adapter: ui.lm2:5422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5422)

- [`ui\nk_layout_row_template_push_variable`](../../docs/core_catalog/bindings/ui.lm2#L5380)

  # # nk_layout_row_template_push_variable Adds a variable column that dynamically grows but does not shrink below specified pixel width ```c void nk_layout_row_template_push_variable(struct nk_context*, float min_width); ```

  **Upstream usage excerpt:**

  ```c

  nk_layout_row_dynamic(ctx, 30, 1);
  nk_label(ctx, "Row template:", NK_TEXT_LEFT);
  nk_layout_row_template_begin(ctx, 30);
  nk_layout_row_template_push_dynamic(ctx);
  nk_layout_row_template_push_variable(ctx, 80);
  nk_layout_row_template_push_static(ctx, 80);
  nk_layout_row_template_end(ctx);
  nk_button_label(ctx, "button");
  nk_button_label(ctx, "button");
  nk_button_label(ctx, "button");

  nk_tree_pop(ctx);
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_layout_row_template_push_variable`](../../docs/core_catalog/bindings/ui.lm2#L5380):**

  ```lm2
  ui\nuklear\nk_layout_row_template_push_variable(input_arg1 input_min_width)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:22563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22563) · [LMX adapter: ui.lm2:5371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5371)

  Source: [nuklear.h:2621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2621) · [LMX adapter: ui.lm2:5371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5371) · [nuklear.h:2633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2633) · [LMX adapter: ui.lm2:5371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5371)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_4a052d8a50d0914a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:2633 (nuklear: nk_layout_row_template_push_variable)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2633) · [LMX adapter: ui.lm2:5371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5371)

- [`ui\nk_layout_set_min_row_height`](../../docs/core_catalog/bindings/ui.lm2#L5367)

  Sets the currently used minimum row height.

  **Call shape [`nk_layout_set_min_row_height`](../../docs/core_catalog/bindings/ui.lm2#L5367):**

  ```lm2
  ui\nuklear\nk_layout_set_min_row_height(input_arg1 input_height)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: The passed height needs to include both your preferred row height
  as well as padding. No internal padding is added.

  ```c
  void nk_layout_set_min_row_height(struct nk_context*, float height);
  ```

  </details>

  **Implementation in header:** [nuklear.h:22258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22258) · [LMX adapter: ui.lm2:5359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5359)

  Source: [nuklear.h:2452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2452) · [LMX adapter: ui.lm2:5359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5359) · [nuklear.h:2464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2464) · [LMX adapter: ui.lm2:5359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5359)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_2b39f40fca9905e4).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:2464 (nuklear: nk_layout_set_min_row_height)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2464) · [LMX adapter: ui.lm2:5359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5359)

- [`ui\nk_layout_space_begin`](../../docs/core_catalog/bindings/ui.lm2#L4880)

  # # nk_layout_space_begin Begins a new layouting space that allows to specify each widgets position and size. ```c void nk_layout_space_begin(struct nk_context*, enum nk_layout_format, float height, int widget_count); ```

  **Upstream usage excerpt:**

  ```c
      NK_WINDOW_BORDER|NK_WINDOW_NO_SCROLLBAR|NK_WINDOW_MOVABLE|NK_WINDOW_CLOSABLE))
  {
      /* allocate complete window space */
      canvas = nk_window_get_canvas(ctx);
      total_space = nk_window_get_content_region(ctx);
      nk_layout_space_begin(ctx, NK_STATIC, total_space.h, nodedit->node_count);
      {
          struct node *it = nodedit->begin;
          struct nk_rect size = nk_layout_space_bounds(ctx);
          struct nk_panel *node = 0;

          if (nodedit->show_grid) {
              /* display grid */
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_layout_space_begin`](../../docs/core_catalog/bindings/ui.lm2#L4880):**

  ```lm2
  ui\nuklear\nk_layout_space_begin(input_arg1 input_arg2 input_height input_widget_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:22654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22654) · [LMX adapter: ui.lm2:4866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4866)

  Source: [nuklear.h:2662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2662) · [LMX adapter: ui.lm2:4866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4866) · [nuklear.h:2676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2676) · [LMX adapter: ui.lm2:4866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4866)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_f3ec732a44bcf670).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:2676 (nuklear: nk_layout_space_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2676) · [LMX adapter: ui.lm2:4866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4866)

- [`ui\nk_layout_space_bounds`](../../docs/core_catalog/bindings/ui.lm2#L8185)

  # # nk_layout_space_bounds Utility function to calculate total space allocated for `nk_layout_space` ```c struct nk_rect nk_layout_space_bounds(struct nk_context*); ```

  **Result:** `nk_rect` holding the total space allocated

  **Upstream usage excerpt:**

  ```c
  canvas = nk_window_get_canvas(ctx);
  total_space = nk_window_get_content_region(ctx);
  nk_layout_space_begin(ctx, NK_STATIC, total_space.h, nodedit->node_count);
  {
      struct node *it = nodedit->begin;
      struct nk_rect size = nk_layout_space_bounds(ctx);
      struct nk_panel *node = 0;

      if (nodedit->show_grid) {
          /* display grid */
          float x, y;
          const float grid_size = 32.0f;
          const struct nk_color grid_color = nk_rgb(50, 50, 50);
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_layout_space_bounds`](../../docs/core_catalog/bindings/ui.lm2#L8185):**

  ```lm2
  ui\nuklear\nk_layout_space_bounds(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:22714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22714) · [LMX adapter: ui.lm2:8176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8176)

  Source: [nuklear.h:2705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2705) · [LMX adapter: ui.lm2:8176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8176) · [nuklear.h:2718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2718) · [LMX adapter: ui.lm2:8176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8176)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e36226d25a3be3ff).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:2718 (nuklear: nk_layout_space_bounds)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2718) · [LMX adapter: ui.lm2:8176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8176)

- [`ui\nk_layout_space_end`](../../docs/core_catalog/bindings/ui.lm2#L8525)

  # # nk_layout_space_end Marks the end of the layout space ```c void nk_layout_space_end(struct nk_context*); ```

  **Upstream usage excerpt:**

  ```c
          if (nk_contextual_item_label(ctx, grid_option[nodedit->show_grid],NK_TEXT_CENTERED))
              nodedit->show_grid = !nodedit->show_grid;
          nk_contextual_end(ctx);
      }
  }
  nk_layout_space_end(ctx);

  /* window content scrolling */
  if (nk_input_is_mouse_hovering_rect(in, nk_window_get_bounds(ctx)) &&
      nk_input_is_mouse_down(in, NK_BUTTON_MIDDLE)) {
      nodedit->scrolling.x += in->mouse.delta.x;
      nodedit->scrolling.y += in->mouse.delta.y;
  }
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_layout_space_end`](../../docs/core_catalog/bindings/ui.lm2#L8525):**

  ```lm2
  ui\nuklear\nk_layout_space_end(input_arg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:22679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22679) · [LMX adapter: ui.lm2:8410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8410)

  Source: [nuklear.h:2692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2692) · [LMX adapter: ui.lm2:8410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8410) · [nuklear.h:2703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2703) · [LMX adapter: ui.lm2:8410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8410)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_9371993d4c5c4296).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:2703 (nuklear: nk_layout_space_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2703) · [LMX adapter: ui.lm2:8410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8410)

- [`ui\nk_layout_space_push`](../../docs/core_catalog/bindings/ui.lm2#L6764)

  # # nk_layout_space_push Pushes position and size of the next widget in own coordinate space either as pixel or ratio ```c void nk_layout_space_push(struct nk_context *ctx, struct nk_rect bounds); ```

  **Upstream usage excerpt:**

  ```c
  }

  /* execute each node as a movable group */
  while (it) {
      /* calculate scrolled node window position and size */
      nk_layout_space_push(ctx, nk_rect(it->bounds.x - nodedit->scrolling.x,
          it->bounds.y - nodedit->scrolling.y, it->bounds.w, it->bounds.h));

      /* execute node window */
      if (nk_group_begin(ctx, it->name, NK_WINDOW_MOVABLE|NK_WINDOW_NO_SCROLLBAR|NK_WINDOW_BORDER|NK_WINDOW_TITLE))
      {
          /* always have last selected node on top */

  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_layout_space_push`](../../docs/core_catalog/bindings/ui.lm2#L6764):**

  ```lm2
  ui\nuklear\nk_layout_space_push(input_arg1 input_bounds)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:22698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22698) · [LMX adapter: ui.lm2:6755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6755)

  Source: [nuklear.h:2678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2678) · [LMX adapter: ui.lm2:6755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6755) · [nuklear.h:2690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2690) · [LMX adapter: ui.lm2:6755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6755)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a9695fa654c36aa6).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:2690 (nuklear: nk_layout_space_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2690) · [LMX adapter: ui.lm2:6755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6755)

- [`ui\nk_layout_space_to_local`](../../docs/core_catalog/bindings/ui.lm2#L2095)

  # # nk_layout_space_to_local Converts vector from layout space into screen space ```c struct nk_vec2 nk_layout_space_to_local(struct nk_context*, struct nk_vec2); ```

  **Result:** transformed `nk_vec2` in layout space coordinates

  **Call shape [`nk_layout_space_to_local`](../../docs/core_catalog/bindings/ui.lm2#L2095):**

  ```lm2
  ui\nuklear\nk_layout_space_to_local(input_ctx input_vec)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:22768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22768) · [LMX adapter: ui.lm2:2084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2084)

  Source: [nuklear.h:2736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2736) · [LMX adapter: ui.lm2:2084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2084) · [nuklear.h:2750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2750) · [LMX adapter: ui.lm2:2084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2084)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_337d25efc26bb5b1).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:2750 (nuklear: nk_layout_space_to_local)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2750) · [LMX adapter: ui.lm2:2084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2084)

- [`ui\nk_layout_space_to_screen`](../../docs/core_catalog/bindings/ui.lm2#L2105)

  # # nk_layout_space_to_screen Converts vector from nk_layout_space coordinate space into screen space ```c struct nk_vec2 nk_layout_space_to_screen(struct nk_context*, struct nk_vec2); ```

  **Result:** transformed `nk_vec2` in screen space coordinates

  **Upstream usage excerpt:**

  ```c
  struct node_link *link = &nodedit->links[n];
  struct node *ni = node_editor_find(nodedit, link->input_id);
  struct node *no = node_editor_find(nodedit, link->output_id);
  float spacei = node->bounds.h / (float)((ni->output_count) + 1);
  float spaceo = node->bounds.h / (float)((no->input_count) + 1);
  struct nk_vec2 l0 = nk_layout_space_to_screen(ctx,
      nk_vec2(ni->bounds.x + ni->bounds.w, 3.0f + ni->bounds.y + spacei * (float)(link->input_slot+1)));
  struct nk_vec2 l1 = nk_layout_space_to_screen(ctx,
      nk_vec2(no->bounds.x, 3.0f + no->bounds.y + spaceo * (float)(link->output_slot+1)));

  l0.x -= nodedit->scrolling.x;
  l0.y -= nodedit->scrolling.y;
  l1.x -= nodedit->scrolling.x;
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_layout_space_to_screen`](../../docs/core_catalog/bindings/ui.lm2#L2105):**

  ```lm2
  ui\nuklear\nk_layout_space_to_screen(input_ctx input_vec)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:22752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22752) · [LMX adapter: ui.lm2:2084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2084)

  Source: [nuklear.h:2720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2720) · [LMX adapter: ui.lm2:2084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2084) · [nuklear.h:2734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2734) · [LMX adapter: ui.lm2:2084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2084)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_c5538d4193524ca5).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:2734 (nuklear: nk_layout_space_to_screen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2734) · [LMX adapter: ui.lm2:2084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2084)

- [`ui\nk_layout_widget_bounds`](../../docs/core_catalog/bindings/ui.lm2#L8193)

  Returns the width of the next row allocate by one of the layouting functions

  **Result:** `nk_rect` with both position and size of the next row

  **Call shape [`nk_layout_widget_bounds`](../../docs/core_catalog/bindings/ui.lm2#L8193):**

  ```lm2
  ui\nuklear\nk_layout_widget_bounds(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ```c
  struct nk_rect nk_layout_widget_bounds(struct nk_context*);
  ```

  </details>

  **Implementation in header:** [nuklear.h:22733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22733) · [LMX adapter: ui.lm2:8176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8176)

  Source: [nuklear.h:2476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2476) · [LMX adapter: ui.lm2:8176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8176) · [nuklear.h:2488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2488) · [LMX adapter: ui.lm2:8176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8176)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b92f234577a874cc).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:2488 (nuklear: nk_layout_widget_bounds)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2488) · [LMX adapter: ui.lm2:8176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8176)

- [`ui\nk_push_scissor`](../../docs/core_catalog/bindings/ui.lm2#L2904)

  **Call shape [`nk_push_scissor`](../../docs/core_catalog/bindings/ui.lm2#L2904):**

  ```lm2
  ui\nuklear\nk_push_scissor(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:9362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9362) · [LMX adapter: ui.lm2:2897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2897)

  Source: [nuklear.h:4918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4918) · [LMX adapter: ui.lm2:2897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2897) · [nuklear.h:4888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4888) · [LMX adapter: ui.lm2:2897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2897)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_f052dc2bc48cc29e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4918 (nuklear: nk_push_scissor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4918) · [LMX adapter: ui.lm2:2897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2897)

- [`ui\nk_spacer`](../../docs/core_catalog/bindings/ui.lm2#L8623)

  # # nk_spacer Spacer is a dummy widget that consumes space as usual but doesn't draw anything ```c void nk_spacer(struct nk_context* ); ```

  **Call shape [`nk_spacer`](../../docs/core_catalog/bindings/ui.lm2#L8623):**

  ```lm2
  ui\nuklear\nk_spacer(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:23012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23012) · [LMX adapter: ui.lm2:8609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8609)

  Source: [nuklear.h:2784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2784) · [LMX adapter: ui.lm2:8609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8609) · [nuklear.h:2796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2796) · [LMX adapter: ui.lm2:8609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8609)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ef408c5dbef63637).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:2796 (nuklear: nk_spacer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2796) · [LMX adapter: ui.lm2:8609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8609)

- [`ui\nk_spacing`](../../docs/core_catalog/bindings/ui.lm2#L5563)

  **Upstream usage excerpt:**

  ```c
  nk_layout_row_dynamic(ctx, 35, 7);
  for (i = 0; i < (int)NK_LEN(week_days); ++i)
      nk_label(ctx, week_days[i], NK_TEXT_CENTERED);

  /* days  */
  if (week_day > 0) nk_spacing(ctx, week_day);
  for (i = 1; i <= days; ++i) {
      sprintf(buffer, "%d", i);
      if (nk_button_label(ctx, buffer)) {
          sel_date.tm_mday = i;
          nk_combo_close(ctx);
      }
  }}
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_spacing`](../../docs/core_catalog/bindings/ui.lm2#L5563):**

  ```lm2
  ui\nuklear\nk_spacing(input_arg1 input_cols)
  ```

  **Implementation in header:** [nuklear.h:23896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23896) · [LMX adapter: ui.lm2:5556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5556)

  Source: [nuklear.h:3335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3335) · [LMX adapter: ui.lm2:5556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5556) · [overview.c:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-607)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_fe7314f11e816f4e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3335 (nuklear: nk_spacing)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3335) · [LMX adapter: ui.lm2:5556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5556)

- [`ui\nk_widget_bounds`](../../docs/core_catalog/bindings/ui.lm2#L8075)

  **Upstream usage excerpt:**

  ```c
  static float delay_timer = 0.0;
  static nk_bool clicked = nk_false;

  /* menu contextual */
  nk_layout_row_static(ctx, 30, 160, 1);
  bounds = nk_widget_bounds(ctx);
  nk_label(ctx, "Right click me for menu", NK_TEXT_LEFT);

  if (nk_contextual_begin(ctx, 0, nk_vec2(100, 300), bounds)) {
      static size_t prog = 40;
      static int slider = 10;

      nk_layout_row_dynamic(ctx, 25, 1);
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_widget_bounds`](../../docs/core_catalog/bindings/ui.lm2#L8075):**

  ```lm2
  ui\nuklear\nk_widget_bounds(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:23718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23718) · [LMX adapter: ui.lm2:8069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8069)

  Source: [nuklear.h:3327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3327) · [LMX adapter: ui.lm2:8069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8069) · [overview.c:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-810)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_f82a5e7873553b85).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3327 (nuklear: nk_widget_bounds)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3327) · [LMX adapter: ui.lm2:8069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8069)

- [`ui\nk_widget_position`](../../docs/core_catalog/bindings/ui.lm2#L8085)

  **Call shape [`nk_widget_position`](../../docs/core_catalog/bindings/ui.lm2#L8085):**

  ```lm2
  ui\nuklear\nk_widget_position(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:23729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23729) · [LMX adapter: ui.lm2:8079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8079)

  Source: [nuklear.h:3328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3328) · [LMX adapter: ui.lm2:8079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8079) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:8079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8079)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_38b1d80646c68ca9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3328 (nuklear: nk_widget_position)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3328) · [LMX adapter: ui.lm2:8079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8079)

- [`ui\nk_widget_size`](../../docs/core_catalog/bindings/ui.lm2#L8091)

  **Call shape [`nk_widget_size`](../../docs/core_catalog/bindings/ui.lm2#L8091):**

  ```lm2
  ui\nuklear\nk_widget_size(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:23741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23741) · [LMX adapter: ui.lm2:8079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8079)

  Source: [nuklear.h:3329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3329) · [LMX adapter: ui.lm2:8079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8079) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:8079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8079)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_5c324c5388a17c3c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3329 (nuklear: nk_widget_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3329) · [LMX adapter: ui.lm2:8079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8079)

- [`ui\nk_window_get_bounds`](../../docs/core_catalog/bindings/ui.lm2#L8201)

  # # nk_window_get_bounds

  **Result:** a rectangle with screen position and size of the currently processed window

  a `nk_rect` struct with window upper left window position and size

  **Upstream usage excerpt:**

  ```c
          it = it->next;
      }
  }

  /* contextual menu */
  if (nk_contextual_begin(ctx, 0, nk_vec2(100, 220), nk_window_get_bounds(ctx))) {
      const char *grid_option[] = {"Show Grid", "Hide Grid"};
      nk_layout_row_dynamic(ctx, 25, 1);
      if (nk_contextual_item_label(ctx, "New", NK_TEXT_CENTERED))
          node_editor_add(nodedit, "New", nk_rect(400, 260, 180, 220),
                  nk_rgb(255, 255, 255), 1, 2);
      if (nk_contextual_item_label(ctx, grid_option[nodedit->show_grid],NK_TEXT_CENTERED))
          nodedit->show_grid = !nodedit->show_grid;
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_window_get_bounds`](../../docs/core_catalog/bindings/ui.lm2#L8201):**

  ```lm2
  ui\nuklear\nk_window_get_bounds(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: Only call this function between calls `nk_begin_xxx` and `nk_end`.

  ```c
  struct nk_rect nk_window_get_bounds(const struct nk_context *ctx);
  ```

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:21092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21092) · [LMX adapter: ui.lm2:8176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8176)

  Source: [nuklear.h:1618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1618) · [LMX adapter: ui.lm2:8176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8176) · [nuklear.h:1635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1635) · [LMX adapter: ui.lm2:8176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8176)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e626cb3cee8535f9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:1635 (nuklear: nk_window_get_bounds)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1635) · [LMX adapter: ui.lm2:8176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8176)

- [`ui\nk_window_get_content_region_size`](../../docs/core_catalog/bindings/ui.lm2#L8241)

  # # nk_window_get_content_region_size

  **Result:** the size of the currently visible and non-clipped space inside the
  currently processed window

  `nk_vec2` struct with size the visible space inside the current window

  **Call shape [`nk_window_get_content_region_size`](../../docs/core_catalog/bindings/ui.lm2#L8241):**

  ```lm2
  ui\nuklear\nk_window_get_content_region_size(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: Only call this function between calls `nk_begin_xxx` and `nk_end`

  ```c
  struct nk_vec2 nk_window_get_content_region_size(struct nk_context *ctx);
  ```

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:21159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21159) · [LMX adapter: ui.lm2:8214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8214)

  Source: [nuklear.h:1796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1796) · [LMX adapter: ui.lm2:8214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8214) · [nuklear.h:1814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1814) · [LMX adapter: ui.lm2:8214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8214)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_cf18c435182968e4).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:1814 (nuklear: nk_window_get_content_region_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1814) · [LMX adapter: ui.lm2:8214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8214)

- [`ui\nk_window_get_panel`](../../docs/core_catalog/bindings/ui.lm2#L8172)

  # # nk_window_get_panel

  **Result:** the underlying panel which contains all processing state of the current window.

  a pointer to window internal `nk_panel` state.

  **Upstream usage excerpt:**

  ```c
  /* execute node window */
  if (nk_group_begin(ctx, it->name, NK_WINDOW_MOVABLE|NK_WINDOW_NO_SCROLLBAR|NK_WINDOW_BORDER|NK_WINDOW_TITLE))
  {
      /* always have last selected node on top */

      node = nk_window_get_panel(ctx);
      if (nk_input_mouse_clicked(in, NK_BUTTON_LEFT, node->bounds) &&
          (!(it->prev && nk_input_mouse_clicked(in, NK_BUTTON_LEFT,
          nk_layout_space_rect_to_screen(ctx, node->bounds)))) &&
          nodedit->end != it)
      {
          updated = it;
      }
  ```

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_window_get_panel`](../../docs/core_catalog/bindings/ui.lm2#L8172):**

  ```lm2
  ui\nuklear\nk_window_get_panel(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: Only call this function between calls `nk_begin_xxx` and `nk_end`

  warning: Do not keep the returned panel pointer around, it is only valid until `nk_end`.

  ```c
  struct nk_panel* nk_window_get_panel(struct nk_context *ctx);
  ```

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:21177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21177) · [LMX adapter: ui.lm2:8164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8164)

  Source: [nuklear.h:1712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1712) · [LMX adapter: ui.lm2:8164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8164) · [nuklear.h:1731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1731) · [LMX adapter: ui.lm2:8164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8164)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_c526e77ab4497639).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:1731 (nuklear: nk_window_get_panel)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1731) · [LMX adapter: ui.lm2:8164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8164)

- [`ui\nk_window_get_position`](../../docs/core_catalog/bindings/ui.lm2#L8248)

  # # nk_window_get_position

  **Result:** the position of the currently processed window.

  a `nk_vec2` struct with window upper left position

  **Call shape [`nk_window_get_position`](../../docs/core_catalog/bindings/ui.lm2#L8248):**

  ```lm2
  ui\nuklear\nk_window_get_position(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: Only call this function between calls `nk_begin_xxx` and `nk_end`.

  ```c
  struct nk_vec2 nk_window_get_position(const struct nk_context *ctx);
  ```

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:21100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21100) · [LMX adapter: ui.lm2:8214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8214)

  Source: [nuklear.h:1637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1637) · [LMX adapter: ui.lm2:8214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8214) · [nuklear.h:1654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1654) · [LMX adapter: ui.lm2:8214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8214)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_7b960735a66dcc12).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:1654 (nuklear: nk_window_get_position)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1654) · [LMX adapter: ui.lm2:8214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8214)

- [`ui\nk_window_get_size`](../../docs/core_catalog/bindings/ui.lm2#L8256)

  # # nk_window_get_size

  **Result:** the size with width and height of the currently processed window.

  a `nk_vec2` struct with window width and height

  **Call shape [`nk_window_get_size`](../../docs/core_catalog/bindings/ui.lm2#L8256):**

  ```lm2
  ui\nuklear\nk_window_get_size(input_ctx)
  ```

  <a id="worked-capi_101be88a5c4fdcf0"></a>
  **LMX example · `nk_window_get_size`**

  Collect the inputs of `nk_window_get_size` in one method description.

  ```lm2
  ReadNkWindowGetSize:
      const: @ui\nuklear\struct_nk_context: ctx
      return: ui\nuklear\struct_nk_vec2
      run:
          return: ui\nuklear\nk_window_get_size(ctx)
  ```

  Calling `run` yields a `struct_nk_vec2` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  warning: Only call this function between calls `nk_begin_xxx` and `nk_end`.

  ```c
  struct nk_vec2 nk_window_get_size(const struct nk_context *ctx);
  ```

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:21108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21108) · [LMX adapter: ui.lm2:8214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8214)

  Source: [nuklear.h:1656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1656) · [LMX adapter: ui.lm2:8214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8214) · [nuklear.h:1673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1673) · [LMX adapter: ui.lm2:8214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8214)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_101be88a5c4fdcf0).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:1673 (nuklear: nk_window_get_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1673) · [LMX adapter: ui.lm2:8214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8214)

- [`ui\nk_window_set_bounds`](../../docs/core_catalog/bindings/ui.lm2#L4552)

  # # nk_window_set_bounds Updates position and size of window with passed in name ```c void nk_window_set_bounds(struct nk_context*, const char *name, struct nk_rect bounds); ```

  **Call shape [`nk_window_set_bounds`](../../docs/core_catalog/bindings/ui.lm2#L4552):**

  ```lm2
  ui\nuklear\nk_window_set_bounds(input_ctx input_name input_bounds)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:21339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21339) · [LMX adapter: ui.lm2:4542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4542)

  Source: [nuklear.h:1990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1990) · [LMX adapter: ui.lm2:4542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4542) · [nuklear.h:2004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2004) · [LMX adapter: ui.lm2:4542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4542)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a3e72a3af5d11adc).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:2004 (nuklear: nk_window_set_bounds)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2004) · [LMX adapter: ui.lm2:4542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4542)

- [`ui\nk_window_set_position`](../../docs/core_catalog/bindings/ui.lm2#L4638)

  # # nk_window_set_position Updates position of window with passed name ```c void nk_window_set_position(struct nk_context*, const char *name, struct nk_vec2 pos); ```

  **Call shape [`nk_window_set_position`](../../docs/core_catalog/bindings/ui.lm2#L4638):**

  ```lm2
  ui\nuklear\nk_window_set_position(input_ctx input_name input_pos)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:21350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21350) · [LMX adapter: ui.lm2:4628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4628)

  Source: [nuklear.h:2006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2006) · [LMX adapter: ui.lm2:4628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4628) · [nuklear.h:2020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2020) · [LMX adapter: ui.lm2:4628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4628)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ea9cbae9607ba08c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:2020 (nuklear: nk_window_set_position)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2020) · [LMX adapter: ui.lm2:4628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4628)

- [`ui\nk_window_set_size`](../../docs/core_catalog/bindings/ui.lm2#L4652)

  # # nk_window_set_size Updates size of window with passed in name ```c void nk_window_set_size(struct nk_context*, const char *name, struct nk_vec2); ```

  **Call shape [`nk_window_set_size`](../../docs/core_catalog/bindings/ui.lm2#L4652):**

  ```lm2
  ui\nuklear\nk_window_set_size(input_ctx input_name input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:21359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21359) · [LMX adapter: ui.lm2:4642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4642)

  Source: [nuklear.h:2022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2022) · [LMX adapter: ui.lm2:4642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4642) · [nuklear.h:2036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2036) · [LMX adapter: ui.lm2:4642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4642)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_01ccb98dda8c1abc).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:2036 (nuklear: nk_window_set_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2036) · [LMX adapter: ui.lm2:4642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4642)

### Clipping and scrolling

Clipping bounds and scroll offsets determine the visible part of the content.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `arg1` (`ctx`) | The context containing the window, group or popup. |
| `r`, `rect` | The rectangle to test against the clipping region or set as the new clip. |
| `x`, `y`, `val` | Input scroll motion: separate x/y components in Microui, or vector val in Nuklear. |
| `id`, `title`, `arg4` (`flags`), `flags` | Id/title identifies a group; flags sets its properties on begin. |
| `x_offset`, `y_offset`, `off` (`scroll`), `offset_x`, `offset_y` | Get_* writes the current scroll through output pointers; set_* takes new values. Group_scrolled_begin/offset_begin reads and updates the supplied scroll state. |

- [`ui\mu_check_clip`](../../docs/core_catalog/bindings/ui.lm2#L413)

  **Call shape [`mu_check_clip`](../../docs/core_catalog/bindings/ui.lm2#L413):**

  ```lm2
  ui\microui\mu_check_clip(input_ctx input_r)
  ```

  **C implementation:** [microui.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-266)

  Source: [microui.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-230) · [LMX adapter: ui.lm2:406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-406) · [microui.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-230) · [LMX adapter: ui.lm2:406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-406)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_05763b940ffc14fe).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:230 (microui: mu_check_clip)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-230) · [LMX adapter: ui.lm2:406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-406)

- [`ui\mu_input_scroll`](../../docs/core_catalog/bindings/ui.lm2#L304)

  **Call shape [`mu_input_scroll`](../../docs/core_catalog/bindings/ui.lm2#L304):**

  ```lm2
  ui\microui\mu_input_scroll(input_ctx input_x input_y)
  ```

  **C implementation:** [microui.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-398)

  Source: [microui.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-242) · [LMX adapter: ui.lm2:288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-288) · [microui.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-242) · [LMX adapter: ui.lm2:288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-288)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_02fc9a66167c1c0b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:242 (microui: mu_input_scroll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-242) · [LMX adapter: ui.lm2:288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-288)

- [`ui\mu_set_clip`](../../docs/core_catalog/bindings/ui.lm2#L440)

  **Call shape [`mu_set_clip`](../../docs/core_catalog/bindings/ui.lm2#L440):**

  ```lm2
  ui\microui\mu_set_clip(input_ctx input_rect)
  ```

  **C implementation:** [microui.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-459)

  Source: [microui.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-249) · [LMX adapter: ui.lm2:428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-428) · [microui.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-249) · [LMX adapter: ui.lm2:428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-428)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_237fcdcb8275707e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:249 (microui: mu_set_clip)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-249) · [LMX adapter: ui.lm2:428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-428)

- [`ui\nk_group_get_scroll`](../../docs/core_catalog/bindings/ui.lm2#L4429)

  # # nk_group_get_scroll Gets the scroll position of the given group. ```c void nk_group_get_scroll(struct nk_context*, const char *id, nk_uint *x_offset, nk_uint *y_offset); ```

  **Call shape [`nk_group_get_scroll`](../../docs/core_catalog/bindings/ui.lm2#L4429):**

  ```lm2
  ui\nuklear\nk_group_get_scroll(input_arg1 input_id input_x_offset input_y_offset)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter    | Description
  -------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:23545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23545) · [LMX adapter: ui.lm2:4417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4417)

  Source: [nuklear.h:2985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2985) · [LMX adapter: ui.lm2:4417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4417) · [nuklear.h:2999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2999) · [LMX adapter: ui.lm2:4417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4417)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_eefeb4575f6b0fd7).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:2999 (nuklear: nk_group_get_scroll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2999) · [LMX adapter: ui.lm2:4417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4417)

- [`ui\nk_group_scrolled_begin`](../../docs/core_catalog/bindings/ui.lm2#L6381)

  # # nk_group_scrolled_begin Starts a new widget group. requires a previous layouting function to specify a size. Does not keep track of scrollbar. ```c nk_bool nk_group_scrolled_begin(struct nk_context*, struct nk_scroll *off, const char *title, nk_flags); ```

  **Result:** `true(1)` if visible and fillable with widgets or `false(0)` otherwise

  **Call shape [`nk_group_scrolled_begin`](../../docs/core_catalog/bindings/ui.lm2#L6381):**

  ```lm2
  ui\nuklear\nk_group_scrolled_begin(input_arg1 input_off input_title input_arg4)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:23490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23490) · [LMX adapter: ui.lm2:6365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6365)

  Source: [nuklear.h:2953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2953) · [LMX adapter: ui.lm2:6365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6365) · [nuklear.h:2970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2970) · [LMX adapter: ui.lm2:6365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6365)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_81bce14f63f5e337).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:2970 (nuklear: nk_group_scrolled_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2970) · [LMX adapter: ui.lm2:6365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6365)

- [`ui\nk_group_scrolled_end`](../../docs/core_catalog/bindings/ui.lm2#L8472)

  # # nk_group_scrolled_end Ends a widget group after calling nk_group_scrolled_offset_begin or nk_group_scrolled_begin. ```c void nk_group_scrolled_end(struct nk_context*); ```

  **Call shape [`nk_group_scrolled_end`](../../docs/core_catalog/bindings/ui.lm2#L8472):**

  ```lm2
  ui\nuklear\nk_group_scrolled_end(input_arg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:23428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23428) · [LMX adapter: ui.lm2:8410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8410)

  Source: [nuklear.h:2972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2972) · [LMX adapter: ui.lm2:8410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8410) · [nuklear.h:2983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2983) · [LMX adapter: ui.lm2:8410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8410)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_45c6dd959d26dcf9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:2983 (nuklear: nk_group_scrolled_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2983) · [LMX adapter: ui.lm2:8410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8410)

- [`ui\nk_group_scrolled_offset_begin`](../../docs/core_catalog/bindings/ui.lm2#L6260)

  # # nk_group_scrolled_offset_begin starts a new widget group. requires a previous layouting function to specify a size. Does not keep track of scrollbar. ```c nk_bool nk_group_scrolled_offset_begin(struct nk_context*, nk_uint *x_offset, nk_uint *y_offset, const char *title, nk_flags flags); ```

  **Result:** `true(1)` if visible and fillable with widgets or `false(0)` otherwise

  **Call shape [`nk_group_scrolled_offset_begin`](../../docs/core_catalog/bindings/ui.lm2#L6260):**

  ```lm2
  ui\nuklear\nk_group_scrolled_offset_begin(input_arg1 input_x_offset input_y_offset input_title input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:23379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23379) · [LMX adapter: ui.lm2:6243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6243)

  Source: [nuklear.h:2933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2933) · [LMX adapter: ui.lm2:6243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6243) · [nuklear.h:2951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2951) · [LMX adapter: ui.lm2:6243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6243)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_f4373d9ab0a3625d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:2951 (nuklear: nk_group_scrolled_offset_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2951) · [LMX adapter: ui.lm2:6243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6243)

- [`ui\nk_group_set_scroll`](../../docs/core_catalog/bindings/ui.lm2#L4343)

  # # nk_group_set_scroll Sets the scroll position of the given group. ```c void nk_group_set_scroll(struct nk_context*, const char *id, nk_uint x_offset, nk_uint y_offset); ```

  **Call shape [`nk_group_set_scroll`](../../docs/core_catalog/bindings/ui.lm2#L4343):**

  ```lm2
  ui\nuklear\nk_group_set_scroll(input_arg1 input_id input_x_offset input_y_offset)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter    | Description
  -------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:23585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23585) · [LMX adapter: ui.lm2:4331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4331)

  Source: [nuklear.h:3001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3001) · [LMX adapter: ui.lm2:4331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4331) · [nuklear.h:3015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3015) · [LMX adapter: ui.lm2:4331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4331)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_441e904cfc04e35a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3015 (nuklear: nk_group_set_scroll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3015) · [LMX adapter: ui.lm2:4331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4331)

- [`ui\nk_input_scroll`](../../docs/core_catalog/bindings/ui.lm2#L6776)

  Copies the last mouse scroll value to nuklear.

  **Call shape [`nk_input_scroll`](../../docs/core_catalog/bindings/ui.lm2#L6776):**

  ```lm2
  ui\nuklear\nk_input_scroll(input_arg1 input_val)
  ```

  <a id="worked-capi_a5ea3929d14bdd72"></a>
  **LMX example · `nk_input_scroll`**

  Count calls to `nk_input_scroll` while processing the next item.

  ```lm2
  if: hasItem
      ui\nuklear\nk_input_scroll(inputStructNkContext1 val)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  <details>
  <summary>Details from the library documentation</summary>

  Is generally a scroll value. So does not have to come from mouse and could
  also originate from balls, tracks, linear guide rails, or other programs.

  ```c
  void nk_input_scroll(struct nk_context *ctx, struct nk_vec2 val);
  ```

  </details>

  **Implementation in header:** [nuklear.h:18379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18379) · [LMX adapter: ui.lm2:6769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6769)

  Source: [nuklear.h:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-892) · [LMX adapter: ui.lm2:6769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6769) · [nuklear.h:906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-906) · [LMX adapter: ui.lm2:6769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6769)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a5ea3929d14bdd72).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:906 (nuklear: nk_input_scroll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-906) · [LMX adapter: ui.lm2:6769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6769)

- [`ui\nk_popup_get_scroll`](../../docs/core_catalog/bindings/ui.lm2#L1998)

  **Call shape [`nk_popup_get_scroll`](../../docs/core_catalog/bindings/ui.lm2#L1998):**

  ```lm2
  ui\nuklear\nk_popup_get_scroll(input_arg1 input_offset_x input_offset_y)
  ```

  **Implementation in header:** [nuklear.h:21692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21692) · [LMX adapter: ui.lm2:1990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1990)

  Source: [nuklear.h:3783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3783) · [LMX adapter: ui.lm2:1990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1990) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:1990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1990)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b7b46ecc70909937).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3783 (nuklear: nk_popup_get_scroll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3783) · [LMX adapter: ui.lm2:1990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1990)

- [`ui\nk_popup_set_scroll`](../../docs/core_catalog/bindings/ui.lm2#L5851)

  **Call shape [`nk_popup_set_scroll`](../../docs/core_catalog/bindings/ui.lm2#L5851):**

  ```lm2
  ui\nuklear\nk_popup_set_scroll(input_arg1 input_offset_x input_offset_y)
  ```

  **Implementation in header:** [nuklear.h:21709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21709) · [LMX adapter: ui.lm2:5843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5843)

  Source: [nuklear.h:3784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3784) · [LMX adapter: ui.lm2:5843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5843) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:5843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5843)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_3a89a06565b455d3).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3784 (nuklear: nk_popup_set_scroll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3784) · [LMX adapter: ui.lm2:5843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5843)

- [`ui\nk_window_get_scroll`](../../docs/core_catalog/bindings/ui.lm2#L2010)

  # # nk_window_get_scroll Gets the scroll offset for the current window

  **Call shape [`nk_window_get_scroll`](../../docs/core_catalog/bindings/ui.lm2#L2010):**

  ```lm2
  ui\nuklear\nk_window_get_scroll(input_ctx input_offset_x input_offset_y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: Only call this function between calls `nk_begin_xxx` and `nk_end`

  ```c
  void nk_window_get_scroll(struct nk_context *ctx, nk_uint *offset_x, nk_uint *offset_y);
  ```

  Parameter    | Description
  -------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:21185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21185) · [LMX adapter: ui.lm2:2002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2002)

  Source: [nuklear.h:1835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1835) · [LMX adapter: ui.lm2:2002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2002) · [nuklear.h:1851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1851) · [LMX adapter: ui.lm2:2002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2002)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_bca3f8c9d8469224).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:1851 (nuklear: nk_window_get_scroll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-1851) · [LMX adapter: ui.lm2:2002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2002)

- [`ui\nk_window_set_scroll`](../../docs/core_catalog/bindings/ui.lm2#L5863)

  # # nk_window_set_scroll Sets the scroll offset for the current window

  **Call shape [`nk_window_set_scroll`](../../docs/core_catalog/bindings/ui.lm2#L5863):**

  ```lm2
  ui\nuklear\nk_window_set_scroll(input_ctx input_offset_x input_offset_y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: Only call this function between calls `nk_begin_xxx` and `nk_end`

  ```c
  void nk_window_set_scroll(struct nk_context *ctx, nk_uint offset_x, nk_uint offset_y);
  ```

  Parameter    | Description
  -------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:21368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21368) · [LMX adapter: ui.lm2:5855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5855)

  Source: [nuklear.h:2053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2053) · [LMX adapter: ui.lm2:5855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5855) · [nuklear.h:2069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2069) · [LMX adapter: ui.lm2:5855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5855)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_493d51c4b21bc0a8).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:2069 (nuklear: nk_window_set_scroll)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-2069) · [LMX adapter: ui.lm2:5855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5855)

<a id="example-capi_05763b940ffc14fe"></a>
#### LMX example · `mu_check_clip`

The clip region starts at (0, 0) and measures 10 × 10. A 2 × 2 rectangle starts at (20, 20). Should it be drawn?

```lm2
SkipRectangle:
    @ui\microui\mu_Context: context
    ui\microui\mu_Rect: rectangle
    return: int
    run:
        int: clipping := ui\microui\mu_check_clip(context rectangle)
        return: clipping = 2
```

Code 2 means the rectangle is fully clipped, so drawing can be skipped.

[`mu_check_clip`](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_05763b940ffc14fe) · [Reference inputs](../../docs/core_catalog/bindings/graphics_microui.help.lm2#L57) · [Call check](../../docs/core_catalog/bindings/graphics_microui.help.lm2#L72)

**Practical examples**

- [Collect text and key state for an interface](../../docs/core_catalog/bindings/help/graphics_microui.md#scenario-more_systems_microui_input)
