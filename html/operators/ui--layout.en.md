# Layout and sizing

Layout and sizing — the microui and Nuklear libraries.

[All operator groups](../operators.en.md) · [User interfaces](ui.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `ui`.

Layout divides available space into rows, columns and nested containers. Set sizes and row rules before adding widgets; clipping limits the visible area, while scrolling offsets contents within it.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| microui | [Help](../../docs/core_catalog/bindings/graphics_microui.help.lm2) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L9) | Build immediate-mode UI command lists with explicit context and rectangle state. |
| Nuklear | [Help](../../docs/core_catalog/bindings/graphics_nuklear.help.lm2) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L916) | Build immediate-mode interfaces with explicit contexts, input state and drawing commands; text helpers are also available. |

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

- [`ui\mu_begin_panel_ex`](../../docs/core_catalog/bindings/ui.lm2#L137)

  **Call shape [`mu_begin_panel_ex`](../../docs/core_catalog/bindings/ui.lm2#L137):**

  ```lm2
  ui\microui\mu_begin_panel_ex(input_ctx input_name input_opt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [microui.c:1191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-1191)

  Source: [microui.h:293](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L293) · [microui.h:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L293)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_ec41f61be4d8bbee).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_begin_panel_ex](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L293)

- [`ui\mu_end_panel`](../../docs/core_catalog/bindings/ui.lm2#L767)

  **Call shape [`mu_end_panel`](../../docs/core_catalog/bindings/ui.lm2#L767):**

  ```lm2
  ui\microui\mu_end_panel(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [microui.c:1205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-1205)

  Source: [microui.h:294](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L294)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_534a833699627fa8).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_end_panel](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L294)

- [`ui\mu_layout_begin_column`](../../docs/core_catalog/bindings/ui.lm2#L792)

  **Call shape [`mu_layout_begin_column`](../../docs/core_catalog/bindings/ui.lm2#L792):**

  ```lm2
  ui\microui\mu_layout_begin_column(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [microui.c:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-530)

  Source: [microui.h:258](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L258)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_d64874a26056620f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_layout_begin_column](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L258)

- [`ui\mu_layout_end_column`](../../docs/core_catalog/bindings/ui.lm2#L797)

  **Call shape [`mu_layout_end_column`](../../docs/core_catalog/bindings/ui.lm2#L797):**

  ```lm2
  ui\microui\mu_layout_end_column(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [microui.c:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-535)

  Source: [microui.h:259](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L259)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_69e944b2876d0f5c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_layout_end_column](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L259)

- [`ui\mu_layout_height`](../../docs/core_catalog/bindings/ui.lm2#L237)

  **Call shape [`mu_layout_height`](../../docs/core_catalog/bindings/ui.lm2#L237):**

  ```lm2
  ui\microui\mu_layout_height(input_ctx input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [microui.c:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-566)

  Source: [microui.h:257](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L257) · [microui.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L257)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_fa663b6afbd37dc8).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_layout_height](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L257)

- [`ui\mu_layout_next`](../../docs/core_catalog/bindings/ui.lm2#L740)

  **Call shape [`mu_layout_next`](../../docs/core_catalog/bindings/ui.lm2#L740):**

  ```lm2
  ui\microui\mu_layout_next(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [microui.c:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-578)

  Source: [microui.h:261](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L261)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_9de6aa3e7a91dd8d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_layout_next](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L261)

- [`ui\mu_layout_row`](../../docs/core_catalog/bindings/ui.lm2#L278)

  **Call shape [`mu_layout_row`](../../docs/core_catalog/bindings/ui.lm2#L278):**

  ```lm2
  ui\microui\mu_layout_row(input_ctx input_items input_widths input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [microui.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-548)

  Source: [microui.h:255](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L255) · [microui.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L255)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_d0157644497f8dfb).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_layout_row](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L255)

- [`ui\mu_layout_set_next`](../../docs/core_catalog/bindings/ui.lm2#L467)

  **Call shape [`mu_layout_set_next`](../../docs/core_catalog/bindings/ui.lm2#L467):**

  ```lm2
  ui\microui\mu_layout_set_next(input_ctx input_r input_relative)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [microui.c:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-571)

  Source: [microui.h:260](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L260) · [microui.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L260)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_dcddca99f811ef86).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_layout_set_next](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L260)

- [`ui\mu_layout_width`](../../docs/core_catalog/bindings/ui.lm2#L263)

  **Call shape [`mu_layout_width`](../../docs/core_catalog/bindings/ui.lm2#L263):**

  ```lm2
  ui\microui\mu_layout_width(input_ctx input_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [microui.c:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-561)

  Source: [microui.h:256](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L256) · [microui.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L256)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_bbe8a353d1a86430).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_layout_width](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L256)

- [`ui\nk_layout_ratio_from_pixel`](../../docs/core_catalog/bindings/ui.lm2#L2213)

  Utility functions to calculate window ratio from pixel size

  **Result:** `nk_rect` with both position and size of the next row

  **Call shape [`nk_layout_ratio_from_pixel`](../../docs/core_catalog/bindings/ui.lm2#L2213):**

  ```lm2
  ui\nuklear\nk_layout_ratio_from_pixel(input_ctx input_pixel_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:22385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22385)

  Source: [nuklear.h:2490](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2490) · [nuklear.h:2503](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2503)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_c93a3845fd63d1c1).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_layout_ratio_from_pixel](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2503)

- [`ui\nk_layout_reset_min_row_height`](../../docs/core_catalog/bindings/ui.lm2#L8869)

  Reset the currently used minimum row height back to `font_height + text_padding + padding` ```c void nk_layout_reset_min_row_height(struct nk_context*); ```

  **Call shape [`nk_layout_reset_min_row_height`](../../docs/core_catalog/bindings/ui.lm2#L8869):**

  ```lm2
  ui\nuklear\nk_layout_reset_min_row_height(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:22274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22274)

  Source: [nuklear.h:2466](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2466) · [nuklear.h:2474](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2474)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_0dc5b9531e1e6563).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_layout_reset_min_row_height](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2474)

- [`ui\nk_layout_row`](../../docs/core_catalog/bindings/ui.lm2#L5280)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_layout_row`](../../docs/core_catalog/bindings/ui.lm2#L5280):**

  ```lm2
  ui\nuklear\nk_layout_row(input_arg1 input_arg2 input_height input_cols input_ratio)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:22477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22477)

  Source: [nuklear.h:2578](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2578) · [nuklear.h:2591](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2591)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_8c322fbaed76900a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_layout_row](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2591)

- [`ui\nk_layout_row_begin`](../../docs/core_catalog/bindings/ui.lm2#L5260)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_layout_row_begin`](../../docs/core_catalog/bindings/ui.lm2#L5260):**

  ```lm2
  ui\nuklear\nk_layout_row_begin(input_ctx input_fmt input_row_height input_cols)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:22405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22405)

  Source: [nuklear.h:2538](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2538) · [nuklear.h:2551](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2551)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_64c50adda544caa5).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_layout_row_begin](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2551)

- [`ui\nk_layout_row_dynamic`](../../docs/core_catalog/bindings/ui.lm2#L5865)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_layout_row_dynamic`](../../docs/core_catalog/bindings/ui.lm2#L5865):**

  ```lm2
  ui\nuklear\nk_layout_row_dynamic(input_ctx input_height input_cols)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:22395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22395)

  Source: [nuklear.h:2505](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2505) · [nuklear.h:2519](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2519)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_9ab58dae79083606).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_layout_row_dynamic](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2519)

- [`ui\nk_layout_row_end`](../../docs/core_catalog/bindings/ui.lm2#L8876)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_layout_row_end`](../../docs/core_catalog/bindings/ui.lm2#L8876):**

  ```lm2
  ui\nuklear\nk_layout_row_end(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:22457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22457)

  Source: [nuklear.h:2566](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2566) · [nuklear.h:2576](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2576)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_483b2ca832fbd497).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_layout_row_end](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2576)

- [`ui\nk_layout_row_push`](../../docs/core_catalog/bindings/ui.lm2#L5774)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_layout_row_push`](../../docs/core_catalog/bindings/ui.lm2#L5774):**

  ```lm2
  ui\nuklear\nk_layout_row_push(input_arg1 input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:22431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22431)

  Source: [nuklear.h:2553](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2553) · [nuklear.h:2564](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2564)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e924f453a39a8dcf).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_layout_row_push](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2564)

- [`ui\nk_layout_row_static`](../../docs/core_catalog/bindings/ui.lm2#L5883)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_layout_row_static`](../../docs/core_catalog/bindings/ui.lm2#L5883):**

  ```lm2
  ui\nuklear\nk_layout_row_static(input_ctx input_height input_item_width input_cols)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:22400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22400)

  Source: [nuklear.h:2521](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2521) · [nuklear.h:2536](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2536)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d61d31e1c212e3d2).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_layout_row_static](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2536)

- [`ui\nk_layout_row_template_begin`](../../docs/core_catalog/bindings/ui.lm2#L5761)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_layout_row_template_begin`](../../docs/core_catalog/bindings/ui.lm2#L5761):**

  ```lm2
  ui\nuklear\nk_layout_row_template_begin(input_arg1 input_row_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:22516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22516)

  Source: [nuklear.h:2593](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2593) · [nuklear.h:2605](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2605)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_aedf8f97e4515b68).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_layout_row_template_begin](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2605)

- [`ui\nk_layout_row_template_end`](../../docs/core_catalog/bindings/ui.lm2#L8884)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_layout_row_template_end`](../../docs/core_catalog/bindings/ui.lm2#L8884):**

  ```lm2
  ui\nuklear\nk_layout_row_template_end(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:22603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22603)

  Source: [nuklear.h:2649](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2649) · [nuklear.h:2660](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2660)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_f38025e5bebf887d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_layout_row_template_end](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2660)

- [`ui\nk_layout_row_template_push_dynamic`](../../docs/core_catalog/bindings/ui.lm2#L8892)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_layout_row_template_push_dynamic`](../../docs/core_catalog/bindings/ui.lm2#L8892):**

  ```lm2
  ui\nuklear\nk_layout_row_template_push_dynamic(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:22543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22543)

  Source: [nuklear.h:2607](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2607) · [nuklear.h:2619](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2619)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_96d583d0b18f9b8a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_layout_row_template_push_dynamic](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2619)

- [`ui\nk_layout_row_template_push_static`](../../docs/core_catalog/bindings/ui.lm2#L5799)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_layout_row_template_push_static`](../../docs/core_catalog/bindings/ui.lm2#L5799):**

  ```lm2
  ui\nuklear\nk_layout_row_template_push_static(input_arg1 input_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:22583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22583)

  Source: [nuklear.h:2635](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2635) · [nuklear.h:2647](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2647)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_5e47731525dc6e69).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_layout_row_template_push_static](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2647)

- [`ui\nk_layout_row_template_push_variable`](../../docs/core_catalog/bindings/ui.lm2#L5748)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_layout_row_template_push_variable`](../../docs/core_catalog/bindings/ui.lm2#L5748):**

  ```lm2
  ui\nuklear\nk_layout_row_template_push_variable(input_arg1 input_min_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:22563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22563)

  Source: [nuklear.h:2621](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2621) · [nuklear.h:2633](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2633)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_4a052d8a50d0914a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_layout_row_template_push_variable](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2633)

- [`ui\nk_layout_set_min_row_height`](../../docs/core_catalog/bindings/ui.lm2#L5735)

  Sets the currently used minimum row height.

  **Call shape [`nk_layout_set_min_row_height`](../../docs/core_catalog/bindings/ui.lm2#L5735):**

  ```lm2
  ui\nuklear\nk_layout_set_min_row_height(input_arg1 input_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:22258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22258)

  Source: [nuklear.h:2452](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2452) · [nuklear.h:2464](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2464)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_2b39f40fca9905e4).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_layout_set_min_row_height](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2464)

- [`ui\nk_layout_space_begin`](../../docs/core_catalog/bindings/ui.lm2#L5244)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_layout_space_begin`](../../docs/core_catalog/bindings/ui.lm2#L5244):**

  ```lm2
  ui\nuklear\nk_layout_space_begin(input_arg1 input_arg2 input_height input_widget_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:22654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22654)

  Source: [nuklear.h:2662](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2662) · [nuklear.h:2676](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2676)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_f3ec732a44bcf670).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_layout_space_begin](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2676)

- [`ui\nk_layout_space_bounds`](../../docs/core_catalog/bindings/ui.lm2#L8559)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_layout_space_bounds`](../../docs/core_catalog/bindings/ui.lm2#L8559):**

  ```lm2
  ui\nuklear\nk_layout_space_bounds(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:22714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22714)

  Source: [nuklear.h:2705](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2705) · [nuklear.h:2718](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2718)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e36226d25a3be3ff).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_layout_space_bounds](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2718)

- [`ui\nk_layout_space_end`](../../docs/core_catalog/bindings/ui.lm2#L8899)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_layout_space_end`](../../docs/core_catalog/bindings/ui.lm2#L8899):**

  ```lm2
  ui\nuklear\nk_layout_space_end(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:22679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22679)

  Source: [nuklear.h:2692](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2692) · [nuklear.h:2703](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2703)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_9371993d4c5c4296).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_layout_space_end](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2703)

- [`ui\nk_layout_space_push`](../../docs/core_catalog/bindings/ui.lm2#L7155)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_layout_space_push`](../../docs/core_catalog/bindings/ui.lm2#L7155):**

  ```lm2
  ui\nuklear\nk_layout_space_push(input_arg1 input_bounds)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:22698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22698)

  Source: [nuklear.h:2678](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2678) · [nuklear.h:2690](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2690)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a9695fa654c36aa6).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_layout_space_push](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2690)

- [`ui\nk_layout_space_to_local`](../../docs/core_catalog/bindings/ui.lm2#L2354)

  # # nk_layout_space_to_local Converts vector from layout space into screen space ```c struct nk_vec2 nk_layout_space_to_local(struct nk_context*, struct nk_vec2); ```

  **Result:** transformed `nk_vec2` in layout space coordinates

  **Call shape [`nk_layout_space_to_local`](../../docs/core_catalog/bindings/ui.lm2#L2354):**

  ```lm2
  ui\nuklear\nk_layout_space_to_local(input_ctx input_vec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:22768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22768)

  Source: [nuklear.h:2736](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2736) · [nuklear.h:2750](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2750)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_337d25efc26bb5b1).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_layout_space_to_local](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2750)

- [`ui\nk_layout_space_to_screen`](../../docs/core_catalog/bindings/ui.lm2#L2364)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_layout_space_to_screen`](../../docs/core_catalog/bindings/ui.lm2#L2364):**

  ```lm2
  ui\nuklear\nk_layout_space_to_screen(input_ctx input_vec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:22752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22752)

  Source: [nuklear.h:2720](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2720) · [nuklear.h:2734](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2734)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_c5538d4193524ca5).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_layout_space_to_screen](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2734)

- [`ui\nk_layout_widget_bounds`](../../docs/core_catalog/bindings/ui.lm2#L8567)

  Returns the width of the next row allocate by one of the layouting functions

  **Result:** `nk_rect` with both position and size of the next row

  **Call shape [`nk_layout_widget_bounds`](../../docs/core_catalog/bindings/ui.lm2#L8567):**

  ```lm2
  ui\nuklear\nk_layout_widget_bounds(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:22733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22733)

  Source: [nuklear.h:2476](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2476) · [nuklear.h:2488](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2488)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b92f234577a874cc).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_layout_widget_bounds](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2488)

- [`ui\nk_push_scissor`](../../docs/core_catalog/bindings/ui.lm2#L3220)

  **Call shape [`nk_push_scissor`](../../docs/core_catalog/bindings/ui.lm2#L3220):**

  ```lm2
  ui\nuklear\nk_push_scissor(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:9362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9362)

  Source: [nuklear.h:4918](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4918) · [nuklear.h:4888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4888)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_f052dc2bc48cc29e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_push_scissor](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4918)

- [`ui\nk_spacer`](../../docs/core_catalog/bindings/ui.lm2#L8997)

  # # nk_spacer Spacer is a dummy widget that consumes space as usual but doesn't draw anything ```c void nk_spacer(struct nk_context* ); ```

  **Call shape [`nk_spacer`](../../docs/core_catalog/bindings/ui.lm2#L8997):**

  ```lm2
  ui\nuklear\nk_spacer(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:23012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23012)

  Source: [nuklear.h:2784](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2784) · [nuklear.h:2796](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2796)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ef408c5dbef63637).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_spacer](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2796)

- [`ui\nk_spacing`](../../docs/core_catalog/bindings/ui.lm2#L5937)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_spacing`](../../docs/core_catalog/bindings/ui.lm2#L5937):**

  ```lm2
  ui\nuklear\nk_spacing(input_arg1 input_cols)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:23896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23896)

  Source: [nuklear.h:3335](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3335) · [overview.c:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L607)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_fe7314f11e816f4e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_spacing](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3335)

- [`ui\nk_widget_bounds`](../../docs/core_catalog/bindings/ui.lm2#L8449)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_widget_bounds`](../../docs/core_catalog/bindings/ui.lm2#L8449):**

  ```lm2
  ui\nuklear\nk_widget_bounds(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:23718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23718)

  Source: [nuklear.h:3327](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3327) · [overview.c:810](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L810)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_f82a5e7873553b85).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_widget_bounds](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3327)

- [`ui\nk_widget_position`](../../docs/core_catalog/bindings/ui.lm2#L8459)

  **Call shape [`nk_widget_position`](../../docs/core_catalog/bindings/ui.lm2#L8459):**

  ```lm2
  ui\nuklear\nk_widget_position(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:23729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23729)

  Source: [nuklear.h:3328](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3328) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_38b1d80646c68ca9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_widget_position](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3328)

- [`ui\nk_widget_size`](../../docs/core_catalog/bindings/ui.lm2#L8465)

  **Call shape [`nk_widget_size`](../../docs/core_catalog/bindings/ui.lm2#L8465):**

  ```lm2
  ui\nuklear\nk_widget_size(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:23741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23741)

  Source: [nuklear.h:3329](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3329) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_5c324c5388a17c3c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_widget_size](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3329)

- [`ui\nk_window_get_bounds`](../../docs/core_catalog/bindings/ui.lm2#L8575)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_window_get_bounds`](../../docs/core_catalog/bindings/ui.lm2#L8575):**

  ```lm2
  ui\nuklear\nk_window_get_bounds(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:21092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21092)

  Source: [nuklear.h:1618](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1618) · [nuklear.h:1635](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1635)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e626cb3cee8535f9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_window_get_bounds](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1635)

- [`ui\nk_window_get_content_region_size`](../../docs/core_catalog/bindings/ui.lm2#L8615)

  # # nk_window_get_content_region_size

  **Result:** the size of the currently visible and non-clipped space inside the
  currently processed window

  `nk_vec2` struct with size the visible space inside the current window

  **Call shape [`nk_window_get_content_region_size`](../../docs/core_catalog/bindings/ui.lm2#L8615):**

  ```lm2
  ui\nuklear\nk_window_get_content_region_size(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:21159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21159)

  Source: [nuklear.h:1796](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1796) · [nuklear.h:1814](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1814)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_cf18c435182968e4).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_window_get_content_region_size](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1814)

- [`ui\nk_window_get_panel`](../../docs/core_catalog/bindings/ui.lm2#L8546)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_window_get_panel`](../../docs/core_catalog/bindings/ui.lm2#L8546):**

  ```lm2
  ui\nuklear\nk_window_get_panel(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:21177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21177)

  Source: [nuklear.h:1712](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1712) · [nuklear.h:1731](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1731)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_c526e77ab4497639).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_window_get_panel](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1731)

- [`ui\nk_window_get_position`](../../docs/core_catalog/bindings/ui.lm2#L8622)

  # # nk_window_get_position

  **Result:** the position of the currently processed window.

  a `nk_vec2` struct with window upper left position

  **Call shape [`nk_window_get_position`](../../docs/core_catalog/bindings/ui.lm2#L8622):**

  ```lm2
  ui\nuklear\nk_window_get_position(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:21100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21100)

  Source: [nuklear.h:1637](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1637) · [nuklear.h:1654](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1654)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_7b960735a66dcc12).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_window_get_position](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1654)

- [`ui\nk_window_get_size`](../../docs/core_catalog/bindings/ui.lm2#L8630)

  # # nk_window_get_size

  **Result:** the size with width and height of the currently processed window.

  a `nk_vec2` struct with window width and height

  **Call shape [`nk_window_get_size`](../../docs/core_catalog/bindings/ui.lm2#L8630):**

  ```lm2
  ui\nuklear\nk_window_get_size(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:21108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21108)

  Source: [nuklear.h:1656](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1656) · [nuklear.h:1673](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1673)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_101be88a5c4fdcf0).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_window_get_size](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1673)

- [`ui\nk_window_set_bounds`](../../docs/core_catalog/bindings/ui.lm2#L4906)

  # # nk_window_set_bounds Updates position and size of window with passed in name ```c void nk_window_set_bounds(struct nk_context*, const char *name, struct nk_rect bounds); ```

  **Call shape [`nk_window_set_bounds`](../../docs/core_catalog/bindings/ui.lm2#L4906):**

  ```lm2
  ui\nuklear\nk_window_set_bounds(input_ctx input_name input_bounds)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:21339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21339)

  Source: [nuklear.h:1990](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1990) · [nuklear.h:2004](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2004)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a3e72a3af5d11adc).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_window_set_bounds](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2004)

- [`ui\nk_window_set_position`](../../docs/core_catalog/bindings/ui.lm2#L4992)

  # # nk_window_set_position Updates position of window with passed name ```c void nk_window_set_position(struct nk_context*, const char *name, struct nk_vec2 pos); ```

  **Call shape [`nk_window_set_position`](../../docs/core_catalog/bindings/ui.lm2#L4992):**

  ```lm2
  ui\nuklear\nk_window_set_position(input_ctx input_name input_pos)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:21350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21350)

  Source: [nuklear.h:2006](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2006) · [nuklear.h:2020](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2020)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ea9cbae9607ba08c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_window_set_position](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2020)

- [`ui\nk_window_set_size`](../../docs/core_catalog/bindings/ui.lm2#L5006)

  # # nk_window_set_size Updates size of window with passed in name ```c void nk_window_set_size(struct nk_context*, const char *name, struct nk_vec2); ```

  **Call shape [`nk_window_set_size`](../../docs/core_catalog/bindings/ui.lm2#L5006):**

  ```lm2
  ui\nuklear\nk_window_set_size(input_ctx input_name input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:21359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21359)

  Source: [nuklear.h:2022](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2022) · [nuklear.h:2036](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2036)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_01ccb98dda8c1abc).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_window_set_size](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2036)

### Clipping and scrolling

Clipping bounds and scroll offsets determine the visible part of the content.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `arg1` (`ctx`) | The context containing the window, group or popup. |
| `r`, `rect` | The rectangle to test against the clipping region or set as the new clip. |
| `x`, `y`, `val` | Input scroll motion: separate x/y components in Microui, or vector val in Nuklear. |
| `id`, `title`, `arg4` (`flags`), `flags` | Id/title identifies a group; flags sets its properties on begin. |
| `x_offset`, `y_offset`, `off` (`scroll`), `offset_x`, `offset_y` | Get_* writes the current scroll through output pointers; set_* takes new values. Group_scrolled_begin/offset_begin reads and updates the supplied scroll state. |

- [`ui\mu_check_clip`](../../docs/core_catalog/bindings/ui.lm2#L427)

  **Call shape [`mu_check_clip`](../../docs/core_catalog/bindings/ui.lm2#L427):**

  ```lm2
  ui\microui\mu_check_clip(input_ctx input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [microui.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-266)

  Source: [microui.h:230](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L230) · [microui.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L230)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_05763b940ffc14fe).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_check_clip](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L230)

- [`ui\mu_input_scroll`](../../docs/core_catalog/bindings/ui.lm2#L315)

  **Call shape [`mu_input_scroll`](../../docs/core_catalog/bindings/ui.lm2#L315):**

  ```lm2
  ui\microui\mu_input_scroll(input_ctx input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [microui.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-398)

  Source: [microui.h:242](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L242) · [microui.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L242)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_02fc9a66167c1c0b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_input_scroll](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L242)

- [`ui\mu_set_clip`](../../docs/core_catalog/bindings/ui.lm2#L454)

  **Call shape [`mu_set_clip`](../../docs/core_catalog/bindings/ui.lm2#L454):**

  ```lm2
  ui\microui\mu_set_clip(input_ctx input_rect)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [microui.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-459)

  Source: [microui.h:249](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L249) · [microui.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L249)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_237fcdcb8275707e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_set_clip](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L249)

- [`ui\nk_group_get_scroll`](../../docs/core_catalog/bindings/ui.lm2#L4783)

  # # nk_group_get_scroll Gets the scroll position of the given group. ```c void nk_group_get_scroll(struct nk_context*, const char *id, nk_uint *x_offset, nk_uint *y_offset); ```

  **Call shape [`nk_group_get_scroll`](../../docs/core_catalog/bindings/ui.lm2#L4783):**

  ```lm2
  ui\nuklear\nk_group_get_scroll(input_arg1 input_id input_x_offset input_y_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:23545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23545)

  Source: [nuklear.h:2985](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2985) · [nuklear.h:2999](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2999)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_eefeb4575f6b0fd7).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_group_get_scroll](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2999)

- [`ui\nk_group_scrolled_begin`](../../docs/core_catalog/bindings/ui.lm2#L6772)

  # # nk_group_scrolled_begin Starts a new widget group. requires a previous layouting function to specify a size. Does not keep track of scrollbar. ```c nk_bool nk_group_scrolled_begin(struct nk_context*, struct nk_scroll *off, const char *title, nk_flags); ```

  **Result:** `true(1)` if visible and fillable with widgets or `false(0)` otherwise

  **Call shape [`nk_group_scrolled_begin`](../../docs/core_catalog/bindings/ui.lm2#L6772):**

  ```lm2
  ui\nuklear\nk_group_scrolled_begin(input_arg1 input_off input_title input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:23490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23490)

  Source: [nuklear.h:2953](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2953) · [nuklear.h:2970](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2970)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_81bce14f63f5e337).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_group_scrolled_begin](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2970)

- [`ui\nk_group_scrolled_end`](../../docs/core_catalog/bindings/ui.lm2#L8846)

  # # nk_group_scrolled_end Ends a widget group after calling nk_group_scrolled_offset_begin or nk_group_scrolled_begin. ```c void nk_group_scrolled_end(struct nk_context*); ```

  **Call shape [`nk_group_scrolled_end`](../../docs/core_catalog/bindings/ui.lm2#L8846):**

  ```lm2
  ui\nuklear\nk_group_scrolled_end(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:23428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23428)

  Source: [nuklear.h:2972](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2972) · [nuklear.h:2983](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2983)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_45c6dd959d26dcf9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_group_scrolled_end](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2983)

- [`ui\nk_group_scrolled_offset_begin`](../../docs/core_catalog/bindings/ui.lm2#L6647)

  # # nk_group_scrolled_offset_begin starts a new widget group. requires a previous layouting function to specify a size. Does not keep track of scrollbar. ```c nk_bool nk_group_scrolled_offset_begin(struct nk_context*, nk_uint *x_offset, nk_uint *y_offset, const char *title, nk_flags flags); ```

  **Result:** `true(1)` if visible and fillable with widgets or `false(0)` otherwise

  **Call shape [`nk_group_scrolled_offset_begin`](../../docs/core_catalog/bindings/ui.lm2#L6647):**

  ```lm2
  ui\nuklear\nk_group_scrolled_offset_begin(input_arg1 input_x_offset input_y_offset input_title input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:23379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23379)

  Source: [nuklear.h:2933](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2933) · [nuklear.h:2951](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2951)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_f4373d9ab0a3625d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_group_scrolled_offset_begin](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2951)

- [`ui\nk_group_set_scroll`](../../docs/core_catalog/bindings/ui.lm2#L4694)

  # # nk_group_set_scroll Sets the scroll position of the given group. ```c void nk_group_set_scroll(struct nk_context*, const char *id, nk_uint x_offset, nk_uint y_offset); ```

  **Call shape [`nk_group_set_scroll`](../../docs/core_catalog/bindings/ui.lm2#L4694):**

  ```lm2
  ui\nuklear\nk_group_set_scroll(input_arg1 input_id input_x_offset input_y_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:23585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23585)

  Source: [nuklear.h:3001](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3001) · [nuklear.h:3015](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3015)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_441e904cfc04e35a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_group_set_scroll](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3015)

- [`ui\nk_input_scroll`](../../docs/core_catalog/bindings/ui.lm2#L7167)

  Copies the last mouse scroll value to nuklear.

  **Call shape [`nk_input_scroll`](../../docs/core_catalog/bindings/ui.lm2#L7167):**

  ```lm2
  ui\nuklear\nk_input_scroll(input_arg1 input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:18379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18379)

  Source: [nuklear.h:892](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L892) · [nuklear.h:906](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L906)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a5ea3929d14bdd72).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_input_scroll](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L906)

- [`ui\nk_popup_get_scroll`](../../docs/core_catalog/bindings/ui.lm2#L2256)

  **Call shape [`nk_popup_get_scroll`](../../docs/core_catalog/bindings/ui.lm2#L2256):**

  ```lm2
  ui\nuklear\nk_popup_get_scroll(input_arg1 input_offset_x input_offset_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:21692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21692)

  Source: [nuklear.h:3783](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3783) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b7b46ecc70909937).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_popup_get_scroll](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3783)

- [`ui\nk_popup_set_scroll`](../../docs/core_catalog/bindings/ui.lm2#L6236)

  **Call shape [`nk_popup_set_scroll`](../../docs/core_catalog/bindings/ui.lm2#L6236):**

  ```lm2
  ui\nuklear\nk_popup_set_scroll(input_arg1 input_offset_x input_offset_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:21709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21709)

  Source: [nuklear.h:3784](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3784) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_3a89a06565b455d3).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_popup_set_scroll](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3784)

- [`ui\nk_window_get_scroll`](../../docs/core_catalog/bindings/ui.lm2#L2269)

  # # nk_window_get_scroll Gets the scroll offset for the current window

  **Call shape [`nk_window_get_scroll`](../../docs/core_catalog/bindings/ui.lm2#L2269):**

  ```lm2
  ui\nuklear\nk_window_get_scroll(input_ctx input_offset_x input_offset_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:21185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21185)

  Source: [nuklear.h:1835](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1835) · [nuklear.h:1851](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1851)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_bca3f8c9d8469224).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_window_get_scroll](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L1851)

- [`ui\nk_window_set_scroll`](../../docs/core_catalog/bindings/ui.lm2#L6249)

  # # nk_window_set_scroll Sets the scroll offset for the current window

  **Call shape [`nk_window_set_scroll`](../../docs/core_catalog/bindings/ui.lm2#L6249):**

  ```lm2
  ui\nuklear\nk_window_set_scroll(input_ctx input_offset_x input_offset_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:21368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21368)

  Source: [nuklear.h:2053](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2053) · [nuklear.h:2069](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2069)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_493d51c4b21bc0a8).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_window_set_scroll](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L2069)

<a id="example-capi_05763b940ffc14fe"></a>
#### Call template: `ui\mu_check_clip`

Classify rectangle [20,20,2,2] against the current clip [0,0,10,10] as fully clipped.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @ui\microui\mu_Context: ctx
        ui\microui\mu_Rect: r
        return: int
        run:
            return: ui\mu_check_clip(ctx r)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `ctx` | Live mu_Context with a nonempty clip stack whose top is x=0,y=0,w=10,h=10. |
| `r` | By-value mu_Rect with x=20,y=20,w=2,h=2, admitted using the selected ABI layout. |

The check expects the native result: `2`.

[LMX example](../../docs/core_catalog/bindings/graphics_microui.help.lm2#L50) · [LMX test](../../docs/core_catalog/bindings/graphics_microui.help.lm2#L64)

Test execution status: `NOT_RUN`.
