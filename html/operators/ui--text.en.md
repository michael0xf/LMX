# Text, fonts and editing

Text, fonts and editing — the microui and Nuklear libraries.

[All operator groups](../operators.en.md) · [User interfaces](ui.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `ui`.

Text display uses a selected font and its metrics; editing also maintains a cursor, selection and change history. UTF-8 helpers convert between bytes and characters; text measurement determines the space needed for display.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| microui | [Help](../../docs/core_catalog/bindings/graphics_microui.help.lm2) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L9) | Build immediate-mode UI command lists with explicit context and rectangle state. |
| Nuklear | [Help](../../docs/core_catalog/bindings/graphics_nuklear.help.lm2) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L916) | Build immediate-mode interfaces with explicit contexts, input state and drawing commands; text helpers are also available. |

<a id="purpose-text"></a>
## Text, fonts and editing

### Editing and selection

Editor state retains text, cursor position, selection and editing actions.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `arg1` (`ctx`) | The context receiving text input or containing the editor. |
| `text`, `regexp` | Mu_input_text takes input text; nk_strfilter matches text against regexp. |
| `buf`, `bufsz`, `opt`, `id`, `r` | Microui reads and updates buf with a capacity of bufsz bytes; id/r selects the editor and rectangle, while opt supplies options. |
| `arg2` (`flags`), `arg3` (`edit`), `arg4` (`filter`), `flags`, `arg6` (`filter`), `arg5` (`filter`) | Flags selects editor mode; filter admits or rejects input code points. Edit is the persistent editor state. |
| `buffer` (`memory`), `len`, `max`, `buffer` | Edit_string reads and updates the text buffer: len is the current byte length through a pointer, and max is capacity. Zero_terminated uses a trailing NUL instead of a separate len. |
| `arg1` (`box`), `unicode` | Filter functions read editor state box and the candidate Unicode code point. |
| `arg1` (`state`), `arg2` (`alloc`), `size`, `memory` | State holds text, selection and undo history. Init takes an allocator and initial byte capacity size; init_fixed uses external memory of that capacity. |
| `where`, `len` | Textedit_delete removes len code points starting at where. |
| `arg2` (`ctext`), `len` | Paste replaces the selection with ctext. The bundled implementation uses len both as a byte count in nk_utf_len and as a code-point count during insertion; these counts agree for ASCII. This function therefore has no consistent length contract for arbitrary UTF-8. |
| `arg2` (`text`), `total_len` | Textedit_text takes total_len UTF-8 bytes and applies the installed input filter. |

- [`ui\mu_input_text`](../../docs/core_catalog/bindings/ui.lm2#L92)

  **Call shape [`mu_input_text`](../../docs/core_catalog/bindings/ui.lm2#L92):**

  ```lm2
  ui\microui\mu_input_text(input_ctx input_text)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [microui.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-415)

  Source: [microui.h:245](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L245)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_9337684adb90e6e7).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_input_text](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L245)

- [`ui\mu_textbox_ex`](../../docs/core_catalog/bindings/ui.lm2#L503)

  **Call shape [`mu_textbox_ex`](../../docs/core_catalog/bindings/ui.lm2#L503):**

  ```lm2
  ui\microui\mu_textbox_ex(input_ctx input_buf input_bufsz input_opt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [microui.c:845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-845)

  Source: [microui.h:282](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L282) · [microui.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L282)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_e01993f4208da50f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_textbox_ex](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L282)

- [`ui\mu_textbox_raw`](../../docs/core_catalog/bindings/ui.lm2#L523)

  **Call shape [`mu_textbox_raw`](../../docs/core_catalog/bindings/ui.lm2#L523):**

  ```lm2
  ui\microui\mu_textbox_raw(input_ctx input_buf input_bufsz input_id input_r input_opt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [microui.c:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-772)

  Source: [microui.h:281](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L281) · [microui.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L281)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_0a03f7d932efd4b6).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_textbox_raw](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L281)

- [`ui\nk_edit_buffer`](../../docs/core_catalog/bindings/ui.lm2#L6144)

  **Call shape [`nk_edit_buffer`](../../docs/core_catalog/bindings/ui.lm2#L6144):**

  ```lm2
  ui\nuklear\nk_edit_buffer(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:29167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-29167)

  Source: [nuklear.h:3758](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3758) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d2ba97851c86a56d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_edit_buffer](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3758)

- [`ui\nk_edit_focus`](../../docs/core_catalog/bindings/ui.lm2#L6070)

  **Call shape [`nk_edit_focus`](../../docs/core_catalog/bindings/ui.lm2#L6070):**

  ```lm2
  ui\nuklear\nk_edit_focus(input_arg1 input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:29082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-29082)

  Source: [nuklear.h:3759](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3759) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a9757643aafe22a2).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_edit_focus](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3759)

- [`ui\nk_edit_string`](../../docs/core_catalog/bindings/ui.lm2#L6126)

  **Upstream usage excerpt:**

  ```c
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
      if (i >= 12 && i < 15) {
          if (i > 12) continue;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_edit_string`](../../docs/core_catalog/bindings/ui.lm2#L6126):**

  ```lm2
  ui\nuklear\nk_edit_string(input_arg1 input_arg2 input_buffer input_len input_max input_arg6)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:29111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-29111)

  Source: [nuklear.h:3756](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3756) · [calculator.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/calculator.c#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_26512761ebaef3bb).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_edit_string](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3756)

- [`ui\nk_edit_string_zero_terminated`](../../docs/core_catalog/bindings/ui.lm2#L6105)

  **Upstream usage excerpt:**

  ```c
  }
  nk_layout_row_dynamic(ctx, 1, 1);
  nk_rule_horizontal(ctx, nk_white, nk_true);
  nk_layout_row_dynamic(ctx, 30, 2);
  nk_label(ctx, "custom tooltip text:", NK_TEXT_LEFT);
  nk_edit_string_zero_terminated(ctx, NK_EDIT_SIMPLE, text_buf, sizeof(text_buf), nk_filter_default);
  nk_layout_row_dynamic(ctx, 30, 1);
  cur_pos = nk_combo(ctx, tooltip_positions, NK_LEN(tooltip_positions), cur_pos, 25, nk_vec2(200, 200));


  nk_layout_row_dynamic(ctx, 30, 2);
  nk_label(ctx, "custom tooltip offset", NK_TEXT_LEFT);
  nk_property_float(ctx, "#x", -100.0f, &offset.x, 100.0f, 5.0f, 0.5f);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_edit_string_zero_terminated`](../../docs/core_catalog/bindings/ui.lm2#L6105):**

  ```lm2
  ui\nuklear\nk_edit_string_zero_terminated(input_arg1 input_arg2 input_buffer input_max input_arg5)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:29230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-29230)

  Source: [nuklear.h:3757](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3757) · [overview.c:962](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L962)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_5a2d24e97efbe45b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_edit_string_zero_terminated](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3757)

- [`ui\nk_edit_unfocus`](../../docs/core_catalog/bindings/ui.lm2#L8825)

  **Call shape [`nk_edit_unfocus`](../../docs/core_catalog/bindings/ui.lm2#L8825):**

  ```lm2
  ui\nuklear\nk_edit_unfocus(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:29099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-29099)

  Source: [nuklear.h:3760](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3760) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_6ec0df1ca23506cd).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_edit_unfocus](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3760)

- [`ui\nk_filter_ascii`](../../docs/core_catalog/bindings/ui.lm2#L2659)

  **Call shape [`nk_filter_ascii`](../../docs/core_catalog/bindings/ui.lm2#L2659):**

  ```lm2
  ui\nuklear\nk_filter_ascii(input_arg1 input_unicode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:28420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-28420)

  Source: [nuklear.h:4623](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4623) · [nuklear.h:4601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4601)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_35acb85a2aa07290).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_filter_ascii](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4623)

- [`ui\nk_filter_binary`](../../docs/core_catalog/bindings/ui.lm2#L2666)

  **Call shape [`nk_filter_binary`](../../docs/core_catalog/bindings/ui.lm2#L2666):**

  ```lm2
  ui\nuklear\nk_filter_binary(input_arg1 input_unicode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:28461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-28461)

  Source: [nuklear.h:4628](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4628) · [nuklear.h:4601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4601)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ffcd70ada3b45eba).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_filter_binary](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4628)

- [`ui\nk_filter_decimal`](../../docs/core_catalog/bindings/ui.lm2#L2673)

  **Call shape [`nk_filter_decimal`](../../docs/core_catalog/bindings/ui.lm2#L2673):**

  ```lm2
  ui\nuklear\nk_filter_decimal(input_arg1 input_unicode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:28435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-28435)

  Source: [nuklear.h:4625](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4625) · [nuklear.h:4601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4601)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_8820e8d8ced66def).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_filter_decimal](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4625)

- [`ui\nk_filter_default`](../../docs/core_catalog/bindings/ui.lm2#L2681)

  filter function

  **Call shape [`nk_filter_default`](../../docs/core_catalog/bindings/ui.lm2#L2681):**

  ```lm2
  ui\nuklear\nk_filter_default(input_arg1 input_unicode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:28413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-28413)

  Source: [nuklear.h:4621](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4621) · [nuklear.h:4622](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4622)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1da694699efe3bde).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_filter_default](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4622)

- [`ui\nk_filter_float`](../../docs/core_catalog/bindings/ui.lm2#L2688)

  **Call shape [`nk_filter_float`](../../docs/core_catalog/bindings/ui.lm2#L2688):**

  ```lm2
  ui\nuklear\nk_filter_float(input_arg1 input_unicode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:28427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-28427)

  Source: [nuklear.h:4624](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4624) · [nuklear.h:4601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4601)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b5f6b15bd2ddf281).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_filter_float](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4624)

- [`ui\nk_filter_hex`](../../docs/core_catalog/bindings/ui.lm2#L2695)

  **Call shape [`nk_filter_hex`](../../docs/core_catalog/bindings/ui.lm2#L2695):**

  ```lm2
  ui\nuklear\nk_filter_hex(input_arg1 input_unicode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:28443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-28443)

  Source: [nuklear.h:4626](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4626) · [nuklear.h:4601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4601)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_97472ab0156ec510).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_filter_hex](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4626)

- [`ui\nk_filter_oct`](../../docs/core_catalog/bindings/ui.lm2#L2702)

  **Call shape [`nk_filter_oct`](../../docs/core_catalog/bindings/ui.lm2#L2702):**

  ```lm2
  ui\nuklear\nk_filter_oct(input_arg1 input_unicode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:28453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-28453)

  Source: [nuklear.h:4627](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4627) · [nuklear.h:4601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4601)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d96ecb81144363cc).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_filter_oct](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4627)

- [`ui\nk_strfilter`](../../docs/core_catalog/bindings/ui.lm2#L970)

  **Call shape [`nk_strfilter`](../../docs/core_catalog/bindings/ui.lm2#L970):**

  ```lm2
  ui\nuklear\nk_strfilter(input_text input_regexp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:7170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-7170)

  Source: [nuklear.h:4078](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4078) · [nuklear.h:4078](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4078)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_8f8423aaa10bef36).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_strfilter](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4078)

- [`ui\nk_textedit_cut`](../../docs/core_catalog/bindings/ui.lm2#L9108)

  **Call shape [`nk_textedit_cut`](../../docs/core_catalog/bindings/ui.lm2#L9108):**

  ```lm2
  ui\nuklear\nk_textedit_cut(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:27697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-27697)

  Source: [nuklear.h:4641](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4641) · [nuklear.h:4601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4601)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_7459266e6222238e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_textedit_cut](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4641)

- [`ui\nk_textedit_delete`](../../docs/core_catalog/bindings/ui.lm2#L8076)

  **Call shape [`nk_textedit_delete`](../../docs/core_catalog/bindings/ui.lm2#L8076):**

  ```lm2
  ui\nuklear\nk_textedit_delete(input_arg1 input_where input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:27584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-27584)

  Source: [nuklear.h:4638](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4638) · [nuklear.h:4601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4601)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_27c184e6037e4752).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_textedit_delete](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4638)

- [`ui\nk_textedit_delete_selection`](../../docs/core_catalog/bindings/ui.lm2#L9117)

  **Call shape [`nk_textedit_delete_selection`](../../docs/core_catalog/bindings/ui.lm2#L9117):**

  ```lm2
  ui\nuklear\nk_textedit_delete_selection(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:27592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-27592)

  Source: [nuklear.h:4639](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4639) · [nuklear.h:4601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4601)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_6a3c12cecb190f31).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_textedit_delete_selection](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4639)

- [`ui\nk_textedit_free`](../../docs/core_catalog/bindings/ui.lm2#L9123)

  **Call shape [`nk_textedit_free`](../../docs/core_catalog/bindings/ui.lm2#L9123):**

  ```lm2
  ui\nuklear\nk_textedit_free(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:28396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-28396)

  Source: [nuklear.h:4636](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4636) · [nuklear.h:4601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4601)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_291d19503322b363).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_textedit_free](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4636)

- [`ui\nk_textedit_init`](../../docs/core_catalog/bindings/ui.lm2#L8105)

  **Call shape [`nk_textedit_init`](../../docs/core_catalog/bindings/ui.lm2#L8105):**

  ```lm2
  ui\nuklear\nk_textedit_init(input_arg1 input_arg2 input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:28368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-28368)

  Source: [nuklear.h:4634](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4634) · [nuklear.h:4601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4601)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ce9959ff7819d8ef).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_textedit_init](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4634)

- [`ui\nk_textedit_init_default`](../../docs/core_catalog/bindings/ui.lm2#L9130)

  text editor

  **Call shape [`nk_textedit_init_default`](../../docs/core_catalog/bindings/ui.lm2#L9130):**

  ```lm2
  ui\nuklear\nk_textedit_init_default(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:28379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-28379)

  Source: [nuklear.h:4630](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4630) · [nuklear.h:4632](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4632)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_7cf94e8ea44d964d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_textedit_init_default](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4632)

- [`ui\nk_textedit_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L8090)

  **Call shape [`nk_textedit_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L8090):**

  ```lm2
  ui\nuklear\nk_textedit_init_fixed(input_arg1 input_memory input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:28358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-28358)

  Source: [nuklear.h:4635](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4635) · [nuklear.h:4601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4601)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_f7938f3c7cf151cb).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_textedit_init_fixed](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4635)

- [`ui\nk_textedit_paste`](../../docs/core_catalog/bindings/ui.lm2#L8049)

  **Call shape [`nk_textedit_paste`](../../docs/core_catalog/bindings/ui.lm2#L8049):**

  ```lm2
  ui\nuklear\nk_textedit_paste(input_arg1 input_arg2 input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:27710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-27710)

  Source: [nuklear.h:4642](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4642) · [nuklear.h:4601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4601)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a87f1069cd500e57).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_textedit_paste](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4642)

- [`ui\nk_textedit_redo`](../../docs/core_catalog/bindings/ui.lm2#L9136)

  **Call shape [`nk_textedit_redo`](../../docs/core_catalog/bindings/ui.lm2#L9136):**

  ```lm2
  ui\nuklear\nk_textedit_redo(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:28263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-28263)

  Source: [nuklear.h:4644](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4644) · [nuklear.h:4601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4601)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_96817f3ca103294e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_textedit_redo](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4644)

- [`ui\nk_textedit_select_all`](../../docs/core_catalog/bindings/ui.lm2#L9142)

  **Call shape [`nk_textedit_select_all`](../../docs/core_catalog/bindings/ui.lm2#L9142):**

  ```lm2
  ui\nuklear\nk_textedit_select_all(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:28389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-28389)

  Source: [nuklear.h:4640](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4640) · [nuklear.h:4601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4601)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_701196cbfd3ace0e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_textedit_select_all](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4640)

- [`ui\nk_textedit_text`](../../docs/core_catalog/bindings/ui.lm2#L8062)

  **Call shape [`nk_textedit_text`](../../docs/core_catalog/bindings/ui.lm2#L8062):**

  ```lm2
  ui\nuklear\nk_textedit_text(input_arg1 input_arg2 input_total_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:27735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-27735)

  Source: [nuklear.h:4637](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4637) · [nuklear.h:4601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4601)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_0c53efc7a041b69c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_textedit_text](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4637)

- [`ui\nk_textedit_undo`](../../docs/core_catalog/bindings/ui.lm2#L9148)

  **Call shape [`nk_textedit_undo`](../../docs/core_catalog/bindings/ui.lm2#L9148):**

  ```lm2
  ui\nuklear\nk_textedit_undo(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:28196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-28196)

  Source: [nuklear.h:4643](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4643) · [nuklear.h:4601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4601)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_c56a09053f5761ed).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_textedit_undo](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4643)

### Labels and text output

Text is supplied with its output region and selected appearance.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `arg1` (`ctx`) | The context displaying the label, text or link. |
| `text`, `arg2` (`str`), `title`, `len`, `arg3` (`len`) | Input text. Label forms read a NUL-terminated string; text forms take an explicit byte length len. |
| `align` (`alignment`), `align`, `arg4` (`color`), `arg3` (`color`), `arg2` (`flags`), `arg2` (`color`), `arg2` (`style`), `arg5` (`color`), `arg4` (`alignment`) | Alignment, color or a link-style description controls appearance. Wrap fits text to available width. |
| `arg3` (`fmt`), `arg4` (`args`), `arg4` (`fmt`), `arg5` (`args`), `arg2` (`fmt`), `arg3` (`args`) | V formatting forms take a format string fmt and a prepared argument list args. |
| `arg1`, `arg2`, `arg3`, `varargs` | Nk_labelf: arg1 is the context, arg2 alignment, arg3 the format; varargs supplies its values. |
| `arg1`, `arg2`, `arg3`, `arg4`, `varargs` | Nk_labelf_colored: arg1 is the context, arg2 alignment, arg3 color, arg4 the format, and varargs its values. |
| `arg1`, `arg2`, `arg3`, `varargs` | Nk_labelf_colored_wrap: arg1 is the context, arg2 color, arg3 the format, and varargs its values. |
| `arg1`, `arg2`, `varargs` | Nk_labelf_wrap: arg1 is the context, arg2 the format, and varargs its values. |

- [`ui\mu_label`](../../docs/core_catalog/bindings/ui.lm2#L98)

  **Call shape [`mu_label`](../../docs/core_catalog/bindings/ui.lm2#L98):**

  ```lm2
  ui\microui\mu_label(input_ctx input_text)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [microui.c:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-727)

  Source: [microui.h:278](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L278)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_7d8e27ce63444cab).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_label](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L278)

- [`ui\mu_text`](../../docs/core_catalog/bindings/ui.lm2#L104)

  **Call shape [`mu_text`](../../docs/core_catalog/bindings/ui.lm2#L104):**

  ```lm2
  ui\microui\mu_text(input_ctx input_text)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [microui.c:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-701)

  Source: [microui.h:277](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L277)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_e5782e156d4eac67).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_text](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L277)

- [`ui\nk_label`](../../docs/core_catalog/bindings/ui.lm2#L4467)

  **Upstream usage excerpt:**

  ```c
              /* about popup */
              static struct nk_rect s = {20, 100, 300, 190};
              if (nk_popup_begin(ctx, NK_POPUP_STATIC, "About", NK_WINDOW_CLOSABLE, s))
              {
                  nk_layout_row_dynamic(ctx, 20, 1);
                  nk_label(ctx, "Nuklear", NK_TEXT_LEFT);
                  nk_label(ctx, "By Micha Mettke", NK_TEXT_LEFT);
                  nk_label(ctx, "nuklear is licensed under the public domain License.",  NK_TEXT_LEFT);
                  nk_popup_end(ctx);
              } else show_app_about = nk_false;
          }

  #ifdef INCLUDE_STYLE
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_label`](../../docs/core_catalog/bindings/ui.lm2#L4467):**

  ```lm2
  ui\nuklear\nk_label(input_arg1 input_arg2 input_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:24333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24333)

  Source: [nuklear.h:3360](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3360) · [overview.c:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L128)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_cf9b8cffa70c7e72).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_label](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3360)

- [`ui\nk_label_colored`](../../docs/core_catalog/bindings/ui.lm2#L4623)

  **Upstream usage excerpt:**

  ```c
  /* Text Widgets */
  nk_layout_row_dynamic(ctx, 20, 1);
  nk_label(ctx, "Label aligned left", NK_TEXT_LEFT);
  nk_label(ctx, "Label aligned centered", NK_TEXT_CENTERED);
  nk_label(ctx, "Label aligned right", NK_TEXT_RIGHT);
  nk_label_colored(ctx, "Blue text", NK_TEXT_LEFT, nk_rgb(0,0,255));
  nk_label_colored(ctx, "Yellow text", NK_TEXT_LEFT, nk_rgb(255,255,0));
  nk_text(ctx, "Text without /0", 15, NK_TEXT_RIGHT);

  nk_layout_row_static(ctx, 100, 200, 1);
  nk_label_wrap(ctx, "This is a very long line to hopefully get this text to be wrapped into multiple lines to show line wrapping");
  nk_layout_row_dynamic(ctx, 100, 1);
  nk_label_wrap(ctx, "This is another long text to show dynamic window changes on multiline text");
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_label_colored`](../../docs/core_catalog/bindings/ui.lm2#L4623):**

  ```lm2
  ui\nuklear\nk_label_colored(input_arg1 input_arg2 input_align input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:24338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24338)

  Source: [nuklear.h:3361](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3361) · [overview.c:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L183)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_3a2555cb527745af).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_label_colored](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3361)

- [`ui\nk_label_colored_wrap`](../../docs/core_catalog/bindings/ui.lm2#L4814)

  **Call shape [`nk_label_colored_wrap`](../../docs/core_catalog/bindings/ui.lm2#L4814):**

  ```lm2
  ui\nuklear\nk_label_colored_wrap(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:24349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24349)

  Source: [nuklear.h:3363](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3363) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a896947815831ed7).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_label_colored_wrap](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3363)

- [`ui\nk_label_wrap`](../../docs/core_catalog/bindings/ui.lm2#L3401)

  **Upstream usage excerpt:**

  ```c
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
  {
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_label_wrap`](../../docs/core_catalog/bindings/ui.lm2#L3401):**

  ```lm2
  ui\nuklear\nk_label_wrap(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:24344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24344)

  Source: [nuklear.h:3362](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3362) · [overview.c:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L188)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_07e12c9c4381649b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_label_wrap](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3362)

- [`ui\nk_labelf`](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_45c7b63a64550282)

  **Call form `nk_labelf`:** variadic arguments require a finite typed specialization

  **Upstream usage excerpt:**

  ```c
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

  **Implementation in header:** [nuklear.h:24228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24228)

  Source: [nuklear.h:3367](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3367) · [overview.c:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L296)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_45c7b63a64550282).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_labelf](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3367)

- [`ui\nk_labelf_colored`](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_57ace5f7d5ee8060)

  **Call form `nk_labelf_colored`:** variadic arguments require a finite typed specialization

  **Implementation in header:** [nuklear.h:24210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24210)

  Source: [nuklear.h:3368](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3368) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_57ace5f7d5ee8060).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_labelf_colored](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3368)

- [`ui\nk_labelf_colored_wrap`](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_76391607b4a98198)

  **Call form `nk_labelf_colored_wrap`:** variadic arguments require a finite typed specialization

  **Implementation in header:** [nuklear.h:24219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24219)

  Source: [nuklear.h:3370](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3370) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_76391607b4a98198).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_labelf_colored_wrap](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3370)

- [`ui\nk_labelf_wrap`](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_63eaa9e53fa9bfee)

  **Call form `nk_labelf_wrap`:** variadic arguments require a finite typed specialization

  **Implementation in header:** [nuklear.h:24236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24236)

  Source: [nuklear.h:3369](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3369) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_63eaa9e53fa9bfee).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_labelf_wrap](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3369)

- [`ui\nk_labelfv`](../../docs/core_catalog/bindings/ui.lm2#L6086)

  **Call shape [`nk_labelfv`](../../docs/core_catalog/bindings/ui.lm2#L6086):**

  ```lm2
  ui\nuklear\nk_labelfv(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:24262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24262)

  Source: [nuklear.h:3371](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3371) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1ca64723801b2bc0).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_labelfv](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3371)

- [`ui\nk_labelfv_colored`](../../docs/core_catalog/bindings/ui.lm2#L6162)

  **Call shape [`nk_labelfv_colored`](../../docs/core_catalog/bindings/ui.lm2#L6162):**

  ```lm2
  ui\nuklear\nk_labelfv_colored(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:24244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24244)

  Source: [nuklear.h:3372](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3372) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_9543c4f00706c5f4).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_labelfv_colored](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3372)

- [`ui\nk_labelfv_colored_wrap`](../../docs/core_catalog/bindings/ui.lm2#L6846)

  **Call shape [`nk_labelfv_colored_wrap`](../../docs/core_catalog/bindings/ui.lm2#L6846):**

  ```lm2
  ui\nuklear\nk_labelfv_colored_wrap(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:24253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24253)

  Source: [nuklear.h:3374](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3374) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_3d2d53c19fab1b17).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_labelfv_colored_wrap](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3374)

- [`ui\nk_labelfv_wrap`](../../docs/core_catalog/bindings/ui.lm2#L6263)

  **Call shape [`nk_labelfv_wrap`](../../docs/core_catalog/bindings/ui.lm2#L6263):**

  ```lm2
  ui\nuklear\nk_labelfv_wrap(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:24270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24270)

  Source: [nuklear.h:3373](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3373) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_8afa410dc11140a2).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_labelfv_wrap](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3373)

- [`ui\nk_link_label`](../../docs/core_catalog/bindings/ui.lm2#L4503)

  **Upstream usage excerpt:**

  ```c
  }

  if (nk_tree_push(ctx, NK_TREE_NODE, "Link", NK_MINIMIZED))
  {
      nk_layout_row_dynamic(ctx, 20, 1);
      if (nk_link_label(ctx, "Default underlined link", NK_TEXT_LEFT))
          fprintf(stdout, "Link pressed!\n");
      if (nk_link_label_hover_underline(ctx, "Underline on hover", NK_TEXT_LEFT))
          fprintf(stdout, "Hover-underline link pressed!\n");
      if (nk_link_label_no_underline(ctx, "No underline", NK_TEXT_LEFT))
          fprintf(stdout, "No-underline link pressed!\n");
      if (nk_link_label_colored(ctx, "Colored link", NK_TEXT_LEFT, nk_rgb(100,160,255)))
          fprintf(stdout, "Colored link pressed!\n");
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_link_label`](../../docs/core_catalog/bindings/ui.lm2#L4503):**

  ```lm2
  ui\nuklear\nk_link_label(input_arg1 input_title input_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:24544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24544)

  Source: [nuklear.h:3389](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3389) · [overview.c:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L197)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_568dfb5b2c633ded).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_link_label](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3389)

- [`ui\nk_link_label_colored`](../../docs/core_catalog/bindings/ui.lm2#L4639)

  **Upstream usage excerpt:**

  ```c
      fprintf(stdout, "Link pressed!\n");
  if (nk_link_label_hover_underline(ctx, "Underline on hover", NK_TEXT_LEFT))
      fprintf(stdout, "Hover-underline link pressed!\n");
  if (nk_link_label_no_underline(ctx, "No underline", NK_TEXT_LEFT))
      fprintf(stdout, "No-underline link pressed!\n");
  if (nk_link_label_colored(ctx, "Colored link", NK_TEXT_LEFT, nk_rgb(100,160,255)))
      fprintf(stdout, "Colored link pressed!\n");

  nk_link_label(ctx, "Left aligned link", NK_TEXT_LEFT);
  nk_link_label(ctx, "Centered link", NK_TEXT_CENTERED);
  nk_link_label(ctx, "Right aligned link", NK_TEXT_RIGHT);

  nk_widget_disable_begin(ctx);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_link_label_colored`](../../docs/core_catalog/bindings/ui.lm2#L4639):**

  ```lm2
  ui\nuklear\nk_link_label_colored(input_arg1 input_title input_align input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:24603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24603)

  Source: [nuklear.h:3399](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3399) · [overview.c:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L203)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_7ec7098709a3eb58).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_link_label_colored](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3399)

- [`ui\nk_link_label_styled`](../../docs/core_catalog/bindings/ui.lm2#L6541)

  **Call shape [`nk_link_label_styled`](../../docs/core_catalog/bindings/ui.lm2#L6541):**

  ```lm2
  ui\nuklear\nk_link_label_styled(input_arg1 input_arg2 input_title input_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:24538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24538)

  Source: [nuklear.h:3391](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3391) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_fe74c865ea6def95).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_link_label_styled](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3391)

- [`ui\nk_link_text`](../../docs/core_catalog/bindings/ui.lm2#L4029)

  **Call shape [`nk_link_text`](../../docs/core_catalog/bindings/ui.lm2#L4029):**

  ```lm2
  ui\nuklear\nk_link_text(input_arg1 input_title input_len input_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:24531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24531)

  Source: [nuklear.h:3388](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3388) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_94c50a73d82209bf).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_link_text](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3388)

- [`ui\nk_link_text_colored`](../../docs/core_catalog/bindings/ui.lm2#L4161)

  **Call shape [`nk_link_text_colored`](../../docs/core_catalog/bindings/ui.lm2#L4161):**

  ```lm2
  ui\nuklear\nk_link_text_colored(input_arg1 input_title input_len input_align input_arg5)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:24590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24590)

  Source: [nuklear.h:3398](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3398) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_5344749a54a2ff5e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_link_text_colored](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3398)

- [`ui\nk_link_text_styled`](../../docs/core_catalog/bindings/ui.lm2#L6524)

  **Call shape [`nk_link_text_styled`](../../docs/core_catalog/bindings/ui.lm2#L6524):**

  ```lm2
  ui\nuklear\nk_link_text_styled(input_arg1 input_arg2 input_title input_len input_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:24505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24505)

  Source: [nuklear.h:3390](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3390) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1be9400aaee9ee4c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_link_text_styled](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3390)

- [`ui\nk_text`](../../docs/core_catalog/bindings/ui.lm2#L4013)

  **Upstream usage excerpt:**

  ```c
      nk_label(ctx, "Label aligned left", NK_TEXT_LEFT);
      nk_label(ctx, "Label aligned centered", NK_TEXT_CENTERED);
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
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_text`](../../docs/core_catalog/bindings/ui.lm2#L4013):**

  ```lm2
  ui\nuklear\nk_text(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:24319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24319)

  Source: [nuklear.h:3356](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3356) · [overview.c:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L185)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e17645f86d713037).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_text](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3356)

- [`ui\nk_text_colored`](../../docs/core_catalog/bindings/ui.lm2#L4143)

  **Call shape [`nk_text_colored`](../../docs/core_catalog/bindings/ui.lm2#L4143):**

  ```lm2
  ui\nuklear\nk_text_colored(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:24155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24155)

  Source: [nuklear.h:3357](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3357) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_fd7a20de933e7e34).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_text_colored](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3357)

- [`ui\nk_text_wrap`](../../docs/core_catalog/bindings/ui.lm2#L3767)

  **Call shape [`nk_text_wrap`](../../docs/core_catalog/bindings/ui.lm2#L3767):**

  ```lm2
  ui\nuklear\nk_text_wrap(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:24326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24326)

  Source: [nuklear.h:3358](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3358) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_14949e21f7607f62).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_text_wrap](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3358)

- [`ui\nk_text_wrap_colored`](../../docs/core_catalog/bindings/ui.lm2#L4342)

  **Call shape [`nk_text_wrap_colored`](../../docs/core_catalog/bindings/ui.lm2#L4342):**

  ```lm2
  ui\nuklear\nk_text_wrap_colored(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:24182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24182)

  Source: [nuklear.h:3359](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3359) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d696245e1dd2d5bd).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_text_wrap_colored](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3359)

### Buttons and toggles

A button reports activation, while a toggle edits selection state.

| Arguments | Purpose and use |
| --- | --- |
| `arg1` (`ctx`), `ctx` | The current UI context. |
| `title`, `len`, `arg2` (`label`), `arg2` (`text`), `arg3` (`len`), `label`, `text`, `arg2` (`str`) | Button/toggle text; text forms take len bytes, while label forms take a NUL-terminated string. |
| `arg2` (`style`), `widget_alignment`, `text_alignment`, `align` | The style description and separate alignment of the widget and its text. |
| `flags`, `value`, `active`, `active` (`is_active`), `is_active` | Check/option/select takes the current state by value and returns the result. Checkbox/radio/selectable takes a pointer and updates state in place. For *_flags, flags is the flag set and value is the affected bitmask. |

- [`ui\nk_button_label`](../../docs/core_catalog/bindings/ui.lm2#L3420)

  **Upstream usage excerpt:**

  ```c

  nk_layout_row_dynamic(ctx, 35, 4);
  for (i = 0; i < 16; ++i) {
      if (i >= 12 && i < 15) {
          if (i > 12) continue;
          if (nk_button_label(ctx, "C")) {
              a = b = op = 0; current = &a; set = 0;
          } if (nk_button_label(ctx, "0")) {
              *current = *current*10.0f; set = 0;
          } if (nk_button_label(ctx, "=")) {
              solve = 1; prev = op; op = 0;
          }
      } else if (((i+1) % 4)) {
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_button_label`](../../docs/core_catalog/bindings/ui.lm2#L3420):**

  ```lm2
  ui\nuklear\nk_button_label(input_arg1 input_title)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:25415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25415)

  Source: [nuklear.h:3406](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3406) · [calculator.c:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/calculator.c#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_5540182530b783ad).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_button_label](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3406)

- [`ui\nk_button_label_styled`](../../docs/core_catalog/bindings/ui.lm2#L6369)

  **Call shape [`nk_button_label_styled`](../../docs/core_catalog/bindings/ui.lm2#L6369):**

  ```lm2
  ui\nuklear\nk_button_label_styled(input_arg1 input_arg2 input_title)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:25410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25410)

  Source: [nuklear.h:3415](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3415) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_8a49bda552f27b8d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_button_label_styled](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3415)

- [`ui\nk_button_text`](../../docs/core_catalog/bindings/ui.lm2#L3802)

  **Upstream usage excerpt:**

  ```c
          *current = *current*10.0f; set = 0;
      } if (nk_button_label(ctx, "=")) {
          solve = 1; prev = op; op = 0;
      }
  } else if (((i+1) % 4)) {
      if (nk_button_text(ctx, &numbers[(i/4)*3+i%4], 1)) {
          *current = *current * 10.0f + numbers[(i/4)*3+i%4] - '0';
          set = 0;
      }
  } else if (nk_button_text(ctx, &ops[i/4], 1)) {
      if (!set) {
          if (current != &b) {
              current = &b;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_button_text`](../../docs/core_catalog/bindings/ui.lm2#L3802):**

  ```lm2
  ui\nuklear\nk_button_text(input_arg1 input_title input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:25404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25404)

  Source: [nuklear.h:3405](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3405) · [calculator.c:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/calculator.c#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_2d0fbf4f5f440f9f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_button_text](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3405)

- [`ui\nk_button_text_styled`](../../docs/core_catalog/bindings/ui.lm2#L6387)

  **Call shape [`nk_button_text_styled`](../../docs/core_catalog/bindings/ui.lm2#L6387):**

  ```lm2
  ui\nuklear\nk_button_text_styled(input_arg1 input_arg2 input_title input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:25377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25377)

  Source: [nuklear.h:3414](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3414) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d097665d9fa6207d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_button_text_styled](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3414)

- [`ui\nk_check_flags_label`](../../docs/core_catalog/bindings/ui.lm2#L5037)

  **Call shape [`nk_check_flags_label`](../../docs/core_catalog/bindings/ui.lm2#L5037):**

  ```lm2
  ui\nuklear\nk_check_flags_label(input_arg1 input_arg2 input_flags input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:25928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25928)

  Source: [nuklear.h:3433](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3433) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_2e0764138e52335d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_check_flags_label](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3433)

- [`ui\nk_check_flags_text`](../../docs/core_catalog/bindings/ui.lm2#L4398)

  **Call shape [`nk_check_flags_text`](../../docs/core_catalog/bindings/ui.lm2#L4398):**

  ```lm2
  ui\nuklear\nk_check_flags_text(input_arg1 input_arg2 input_arg3 input_flags input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:25869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25869)

  Source: [nuklear.h:3434](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3434) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_5033fc37e8d775d8).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_check_flags_text](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3434)

- [`ui\nk_check_label`](../../docs/core_catalog/bindings/ui.lm2#L4413)

  **Call shape [`nk_check_label`](../../docs/core_catalog/bindings/ui.lm2#L4413):**

  ```lm2
  ui\nuklear\nk_check_label(input_arg1 input_arg2 input_active)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:25924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25924)

  Source: [nuklear.h:3430](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3430) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b6445d88bd15ac1c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_check_label](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3430)

- [`ui\nk_check_text`](../../docs/core_catalog/bindings/ui.lm2#L3907)

  **Call shape [`nk_check_text`](../../docs/core_catalog/bindings/ui.lm2#L3907):**

  ```lm2
  ui\nuklear\nk_check_text(input_arg1 input_arg2 input_arg3 input_active)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:25813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25813)

  Source: [nuklear.h:3431](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3431) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_93f7f980e8f45c5d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_check_text](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3431)

- [`ui\nk_check_text_align`](../../docs/core_catalog/bindings/ui.lm2#L3937)

  **Call shape [`nk_check_text_align`](../../docs/core_catalog/bindings/ui.lm2#L3937):**

  ```lm2
  ui\nuklear\nk_check_text_align(input_arg1 input_arg2 input_arg3 input_active input_widget_alignment input_text_alignment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:25841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25841)

  Source: [nuklear.h:3432](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3432) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_0805e5b5f48be561).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_check_text_align](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3432)

- [`ui\nk_checkbox_flags_label`](../../docs/core_catalog/bindings/ui.lm2#L4800)

  **Upstream usage excerpt:**

  ```c

  /* window flags */
  if (nk_tree_push(ctx, NK_TREE_TAB, "Window", NK_MINIMIZED)) {
      nk_layout_row_dynamic(ctx, 30, 2);
      nk_checkbox_label(ctx, "Menu", &show_menu);
      nk_checkbox_flags_label(ctx, "Titlebar", &window_flags, NK_WINDOW_TITLE);
      nk_checkbox_flags_label(ctx, "Border", &window_flags, NK_WINDOW_BORDER);
      nk_checkbox_flags_label(ctx, "Resizable", &window_flags, NK_WINDOW_SCALABLE);
      nk_checkbox_flags_label(ctx, "Movable", &window_flags, NK_WINDOW_MOVABLE);
      nk_checkbox_flags_label(ctx, "No Scrollbar", &window_flags, NK_WINDOW_NO_SCROLLBAR);
      nk_checkbox_flags_label(ctx, "Minimizable", &window_flags, NK_WINDOW_MINIMIZABLE);
      nk_checkbox_flags_label(ctx, "Scale Left", &window_flags, NK_WINDOW_SCALE_LEFT);
      nk_checkbox_label(ctx, "Disable widgets", &disable_widgets);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_checkbox_flags_label`](../../docs/core_catalog/bindings/ui.lm2#L4800):**

  ```lm2
  ui\nuklear\nk_checkbox_flags_label(input_arg1 input_arg2 input_flags input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:25941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25941)

  Source: [nuklear.h:3439](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3439) · [overview.c:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L153)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_18f1794e22b038e3).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_checkbox_flags_label](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3439)

- [`ui\nk_checkbox_flags_text`](../../docs/core_catalog/bindings/ui.lm2#L4326)

  **Call shape [`nk_checkbox_flags_text`](../../docs/core_catalog/bindings/ui.lm2#L4326):**

  ```lm2
  ui\nuklear\nk_checkbox_flags_text(input_arg1 input_arg2 input_arg3 input_flags input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:25907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25907)

  Source: [nuklear.h:3440](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3440) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ee71eed95c34f7af).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_checkbox_flags_text](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3440)

- [`ui\nk_checkbox_label`](../../docs/core_catalog/bindings/ui.lm2#L4730)

  **Upstream usage excerpt:**

  ```c
          show_menu = nk_false;
      if (nk_menu_item_label(ctx, "About", NK_TEXT_LEFT))
          show_app_about = nk_true;
      nk_progress(ctx, &prog, 100, NK_MODIFIABLE);
      nk_slider_int(ctx, 0, &slider, 16, 1);
      nk_checkbox_label(ctx, "check", &check);
      nk_menu_end(ctx);
  }
  /* menu #2 */
  nk_layout_row_push(ctx, 60);
  if (nk_menu_begin_label(ctx, "ADVANCED", NK_TEXT_LEFT, nk_vec2(200, 600)))
  {
      enum menu_state {MENU_NONE,MENU_FILE, MENU_EDIT,MENU_VIEW,MENU_CHART};
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_checkbox_label`](../../docs/core_catalog/bindings/ui.lm2#L4730):**

  ```lm2
  ui\nuklear\nk_checkbox_label(input_arg1 input_arg2 input_active)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:25933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25933)

  Source: [nuklear.h:3435](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3435) · [overview.c:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e2b46fb10d451634).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_checkbox_label](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3435)

- [`ui\nk_checkbox_label_align`](../../docs/core_catalog/bindings/ui.lm2#L4756)

  **Upstream usage excerpt:**

  ```c
  static const float ratio[] = {120, 150};
  static int range_int_value_hidden = 2048;

  nk_layout_row_dynamic(ctx, 0, 1);
  nk_checkbox_label(ctx, "CheckLeft TextLeft", &checkbox_left_text_left);
  nk_checkbox_label_align(ctx, "CheckCenter TextRight", &checkbox_centered_text_right, NK_WIDGET_ALIGN_CENTERED | NK_WIDGET_ALIGN_MIDDLE, NK_TEXT_RIGHT);
  nk_checkbox_label_align(ctx, "CheckRight TextRight", &checkbox_right_text_right, NK_WIDGET_LEFT, NK_TEXT_RIGHT);
  nk_checkbox_label_align(ctx, "CheckRight TextLeft", &checkbox_right_text_left, NK_WIDGET_RIGHT, NK_TEXT_LEFT);

  nk_layout_row_static(ctx, 30, 80, 3);
  option_left = nk_option_label(ctx, "optionA", option_left == A) ? A : option_left;
  option_left = nk_option_label(ctx, "optionB", option_left == B) ? B : option_left;
  option_left = nk_option_label(ctx, "optionC", option_left == C) ? C : option_left;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_checkbox_label_align`](../../docs/core_catalog/bindings/ui.lm2#L4756):**

  ```lm2
  ui\nuklear\nk_checkbox_label_align(input_ctx input_label input_active input_widget_alignment input_text_alignment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:25937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25937)

  Source: [nuklear.h:3436](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3436) · [overview.c:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L281)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b5907a8a2eddd3d4).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_checkbox_label_align](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3436)

- [`ui\nk_checkbox_text`](../../docs/core_catalog/bindings/ui.lm2#L4268)

  **Call shape [`nk_checkbox_text`](../../docs/core_catalog/bindings/ui.lm2#L4268):**

  ```lm2
  ui\nuklear\nk_checkbox_text(input_arg1 input_arg2 input_arg3 input_active)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:25883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25883)

  Source: [nuklear.h:3437](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3437) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_294c93c0a03b23e7).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_checkbox_text](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3437)

- [`ui\nk_checkbox_text_align`](../../docs/core_catalog/bindings/ui.lm2#L4297)

  **Call shape [`nk_checkbox_text_align`](../../docs/core_catalog/bindings/ui.lm2#L4297):**

  ```lm2
  ui\nuklear\nk_checkbox_text_align(input_ctx input_text input_len input_active input_widget_alignment input_text_alignment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:25895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25895)

  Source: [nuklear.h:3438](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3438) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_49ece4d902450412).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_checkbox_text_align](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3438)

- [`ui\nk_option_label`](../../docs/core_catalog/bindings/ui.lm2#L4421)

  **Upstream usage excerpt:**

  ```c
  nk_checkbox_label_align(ctx, "CheckCenter TextRight", &checkbox_centered_text_right, NK_WIDGET_ALIGN_CENTERED | NK_WIDGET_ALIGN_MIDDLE, NK_TEXT_RIGHT);
  nk_checkbox_label_align(ctx, "CheckRight TextRight", &checkbox_right_text_right, NK_WIDGET_LEFT, NK_TEXT_RIGHT);
  nk_checkbox_label_align(ctx, "CheckRight TextLeft", &checkbox_right_text_left, NK_WIDGET_RIGHT, NK_TEXT_LEFT);

  nk_layout_row_static(ctx, 30, 80, 3);
  option_left = nk_option_label(ctx, "optionA", option_left == A) ? A : option_left;
  option_left = nk_option_label(ctx, "optionB", option_left == B) ? B : option_left;
  option_left = nk_option_label(ctx, "optionC", option_left == C) ? C : option_left;

  nk_layout_row_static(ctx, 30, 80, 3);
  option_right = nk_option_label_align(ctx, "optionA", option_right == A, NK_WIDGET_RIGHT, NK_TEXT_RIGHT) ? A : option_right;
  option_right = nk_option_label_align(ctx, "optionB", option_right == B, NK_WIDGET_RIGHT, NK_TEXT_RIGHT) ? B : option_right;
  option_right = nk_option_label_align(ctx, "optionC", option_right == C, NK_WIDGET_RIGHT, NK_TEXT_RIGHT) ? C : option_right;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_option_label`](../../docs/core_catalog/bindings/ui.lm2#L4421):**

  ```lm2
  ui\nuklear\nk_option_label(input_arg1 input_arg2 input_active)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:26032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-26032)

  Source: [nuklear.h:3450](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3450) · [overview.c:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L286)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_dd3a8455263e0a03).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_option_label](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3450)

- [`ui\nk_option_label_align`](../../docs/core_catalog/bindings/ui.lm2#L4439)

  **Upstream usage excerpt:**

  ```c
  option_left = nk_option_label(ctx, "optionA", option_left == A) ? A : option_left;
  option_left = nk_option_label(ctx, "optionB", option_left == B) ? B : option_left;
  option_left = nk_option_label(ctx, "optionC", option_left == C) ? C : option_left;

  nk_layout_row_static(ctx, 30, 80, 3);
  option_right = nk_option_label_align(ctx, "optionA", option_right == A, NK_WIDGET_RIGHT, NK_TEXT_RIGHT) ? A : option_right;
  option_right = nk_option_label_align(ctx, "optionB", option_right == B, NK_WIDGET_RIGHT, NK_TEXT_RIGHT) ? B : option_right;
  option_right = nk_option_label_align(ctx, "optionC", option_right == C, NK_WIDGET_RIGHT, NK_TEXT_RIGHT) ? C : option_right;

  nk_layout_row(ctx, NK_STATIC, 30, 2, ratio);
  nk_labelf(ctx, NK_TEXT_LEFT, "Slider int");
  nk_slider_int(ctx, 0, &int_slider, 10, 1);

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_option_label_align`](../../docs/core_catalog/bindings/ui.lm2#L4439):**

  ```lm2
  ui\nuklear\nk_option_label_align(input_ctx input_label input_active input_widget_alignment input_text_alignment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:26037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-26037)

  Source: [nuklear.h:3451](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3451) · [overview.c:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L291)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_131e5afb640fe035).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_option_label_align](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3451)

- [`ui\nk_option_text`](../../docs/core_catalog/bindings/ui.lm2#L3916)

  **Call shape [`nk_option_text`](../../docs/core_catalog/bindings/ui.lm2#L3916):**

  ```lm2
  ui\nuklear\nk_option_text(input_arg1 input_arg2 input_arg3 input_active)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:25952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25952)

  Source: [nuklear.h:3452](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3452) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_6664d30f4a28e96e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_option_text](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3452)

- [`ui\nk_option_text_align`](../../docs/core_catalog/bindings/ui.lm2#L3956)

  **Call shape [`nk_option_text_align`](../../docs/core_catalog/bindings/ui.lm2#L3956):**

  ```lm2
  ui\nuklear\nk_option_text_align(input_ctx input_text input_len input_is_active input_widget_alignment input_text_alignment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:25980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25980)

  Source: [nuklear.h:3453](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3453) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_7ddaa50ab77d856a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_option_text_align](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3453)

- [`ui\nk_radio_label`](../../docs/core_catalog/bindings/ui.lm2#L4738)

  **Call shape [`nk_radio_label`](../../docs/core_catalog/bindings/ui.lm2#L4738):**

  ```lm2
  ui\nuklear\nk_radio_label(input_arg1 input_arg2 input_active)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:26042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-26042)

  Source: [nuklear.h:3446](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3446) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_24dc51396ac1ec6f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_radio_label](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3446)

- [`ui\nk_radio_label_align`](../../docs/core_catalog/bindings/ui.lm2#L4765)

  **Call shape [`nk_radio_label_align`](../../docs/core_catalog/bindings/ui.lm2#L4765):**

  ```lm2
  ui\nuklear\nk_radio_label_align(input_ctx input_label input_active input_widget_alignment input_text_alignment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:26047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-26047)

  Source: [nuklear.h:3447](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3447) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e56820687cfa7b30).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_radio_label_align](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3447)

- [`ui\nk_radio_text`](../../docs/core_catalog/bindings/ui.lm2#L4277)

  **Call shape [`nk_radio_text`](../../docs/core_catalog/bindings/ui.lm2#L4277):**

  ```lm2
  ui\nuklear\nk_radio_text(input_arg1 input_arg2 input_arg3 input_active)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:26008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-26008)

  Source: [nuklear.h:3448](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3448) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1fbbdaafed5aafc4).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_radio_text](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3448)

- [`ui\nk_radio_text_align`](../../docs/core_catalog/bindings/ui.lm2#L4307)

  **Call shape [`nk_radio_text_align`](../../docs/core_catalog/bindings/ui.lm2#L4307):**

  ```lm2
  ui\nuklear\nk_radio_text_align(input_ctx input_text input_len input_active input_widget_alignment input_text_alignment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:26020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-26020)

  Source: [nuklear.h:3449](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3449) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1e80fe78526c0410).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_radio_text_align](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3449)

- [`ui\nk_select_label`](../../docs/core_catalog/bindings/ui.lm2#L4590)

  **Call shape [`nk_select_label`](../../docs/core_catalog/bindings/ui.lm2#L4590):**

  ```lm2
  ui\nuklear\nk_select_label(input_arg1 input_arg2 input_align input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:26358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-26358)

  Source: [nuklear.h:3466](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3466) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_26eaeb97705499dc).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_select_label](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3466)

- [`ui\nk_select_text`](../../docs/core_catalog/bindings/ui.lm2#L4106)

  **Call shape [`nk_select_text`](../../docs/core_catalog/bindings/ui.lm2#L4106):**

  ```lm2
  ui\nuklear\nk_select_text(input_arg1 input_arg2 input_arg3 input_align input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:26344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-26344)

  Source: [nuklear.h:3467](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3467) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_2af1cb34b1eae6de).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_select_text](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3467)

- [`ui\nk_selectable_label`](../../docs/core_catalog/bindings/ui.lm2#L4607)

  **Upstream usage excerpt:**

  ```c
  {
      if (nk_tree_push(ctx, NK_TREE_NODE, "List", NK_MINIMIZED))
      {
          static nk_bool selected[4] = {nk_false, nk_false, nk_true, nk_false};
          nk_layout_row_static(ctx, 18, 100, 1);
          nk_selectable_label(ctx, "Selectable", NK_TEXT_LEFT, &selected[0]);
          nk_selectable_label(ctx, "Selectable", NK_TEXT_LEFT, &selected[1]);
          nk_label(ctx, "Not Selectable", NK_TEXT_LEFT);
          nk_selectable_label(ctx, "Selectable", NK_TEXT_LEFT, &selected[2]);
          nk_selectable_label(ctx, "Selectable", NK_TEXT_LEFT, &selected[3]);
          nk_tree_pop(ctx);
      }
      if (nk_tree_push(ctx, NK_TREE_NODE, "Grid", NK_MINIMIZED))
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_selectable_label`](../../docs/core_catalog/bindings/ui.lm2#L4607):**

  ```lm2
  ui\nuklear\nk_selectable_label(input_arg1 input_arg2 input_align input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:26349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-26349)

  Source: [nuklear.h:3459](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3459) · [overview.c:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L361)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_21a72346b4434d3f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_selectable_label](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3459)

- [`ui\nk_selectable_text`](../../docs/core_catalog/bindings/ui.lm2#L4125)

  **Call shape [`nk_selectable_text`](../../docs/core_catalog/bindings/ui.lm2#L4125):**

  ```lm2
  ui\nuklear\nk_selectable_text(input_arg1 input_arg2 input_arg3 input_align input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:26252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-26252)

  Source: [nuklear.h:3460](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3460) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d06786296caa69b4).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_selectable_text](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3460)

### Menus, popups and lists

A container opens a selection region and associates it with the current interface item.

| Arguments | Purpose and use |
| --- | --- |
| `arg1` (`ctx`) | The context for the menu, list or popup. |
| `selected`, `arg3` (`len`), `arg2` (`label`), `arg2` (`text`), `title`, `title_len` (`len`), `arg2` (`title`) | The selected-value or item label. Text forms take its byte length. |
| `items_separated_by_zeros`, `selected`, `count` | Input strings are NUL-separated; count specifies the item count. Combo_string takes the selected index by value and returns its replacement; combobox_string updates selected through a pointer. |
| `size`, `item_height`, `arg3` (`size`) | The row height and expanded list/menu size. |
| `alignment` (`align`), `arg2` (`flags`), `trigger_bounds`, `align`, `align` (`alignment`) | Align controls text alignment. Contextual_begin takes flags and trigger_bounds, the rectangle that activates its context menu. |

- [`ui\nk_combo_begin_label`](../../docs/core_catalog/bindings/ui.lm2#L4978)

  **Upstream usage excerpt:**

  ```c
      nk_combo_end(ctx);
  }
  /* progressbar combobox */
  sum = prog_a + prog_b + prog_c + prog_d;
  sprintf(buffer, "%lu", sum);
  if (nk_combo_begin_label(ctx, buffer, nk_vec2(200,200))) {
      nk_layout_row_dynamic(ctx, 30, 1);
      nk_progress(ctx, &prog_a, 100, NK_MODIFIABLE);
      nk_progress(ctx, &prog_b, 100, NK_MODIFIABLE);
      nk_progress(ctx, &prog_c, 100, NK_MODIFIABLE);
      nk_progress(ctx, &prog_d, 100, NK_MODIFIABLE);
      nk_combo_end(ctx);
  }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_combo_begin_label`](../../docs/core_catalog/bindings/ui.lm2#L4978):**

  ```lm2
  ui\nuklear\nk_combo_begin_label(input_arg1 input_selected input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:30487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-30487)

  Source: [nuklear.h:3804](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3804) · [overview.c:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L479)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_53c0c62f9f7503bf).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_combo_begin_label](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3804)

- [`ui\nk_combo_begin_text`](../../docs/core_catalog/bindings/ui.lm2#L4379)

  **Call shape [`nk_combo_begin_text`](../../docs/core_catalog/bindings/ui.lm2#L4379):**

  ```lm2
  ui\nuklear\nk_combo_begin_text(input_arg1 input_selected input_arg3 input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:30379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-30379)

  Source: [nuklear.h:3803](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3803) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_40fdf2d488d4cbbe).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_combo_begin_text](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3803)

- [`ui\nk_combo_item_label`](../../docs/core_catalog/bindings/ui.lm2#L4481)

  **Call shape [`nk_combo_item_label`](../../docs/core_catalog/bindings/ui.lm2#L4481):**

  ```lm2
  ui\nuklear\nk_combo_item_label(input_arg1 input_arg2 input_alignment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:31003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31003)

  Source: [nuklear.h:3812](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3812) · [nuklear.h:3812](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3812)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_76cf8b2d1f4ce806).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_combo_item_label](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3812)

- [`ui\nk_combo_item_text`](../../docs/core_catalog/bindings/ui.lm2#L3998)

  **Call shape [`nk_combo_item_text`](../../docs/core_catalog/bindings/ui.lm2#L3998):**

  ```lm2
  ui\nuklear\nk_combo_item_text(input_arg1 input_arg2 input_arg3 input_alignment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:30998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-30998)

  Source: [nuklear.h:3813](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3813) · [nuklear.h:3813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L3813)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d645d04a0d9b83d3).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_combo_item_text](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3813)

- [`ui\nk_combo_string`](../../docs/core_catalog/bindings/ui.lm2#L3890)

  **Call shape [`nk_combo_string`](../../docs/core_catalog/bindings/ui.lm2#L3890):**

  ```lm2
  ui\nuklear\nk_combo_string(input_arg1 input_items_separated_by_zeros input_selected input_count input_item_height input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:31108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31108)

  Source: [nuklear.h:3792](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3792) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ae9e7c1c7cc22229).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_combo_string](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3792)

- [`ui\nk_combobox_string`](../../docs/core_catalog/bindings/ui.lm2#L4715)

  **Call shape [`nk_combobox_string`](../../docs/core_catalog/bindings/ui.lm2#L4715):**

  ```lm2
  ui\nuklear\nk_combobox_string(input_arg1 input_items_separated_by_zeros input_selected input_count input_item_height input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:31149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31149)

  Source: [nuklear.h:3795](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3795) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1652549cdc73b70c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_combobox_string](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3795)

- [`ui\nk_contextual_begin`](../../docs/core_catalog/bindings/ui.lm2#L6180)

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

  **Call shape [`nk_contextual_begin`](../../docs/core_catalog/bindings/ui.lm2#L6180):**

  ```lm2
  ui\nuklear\nk_contextual_begin(input_arg1 input_arg2 input_arg3 input_trigger_bounds)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:21733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21733)

  Source: [nuklear.h:3825](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3825) · [node_editor.c:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L320)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_4cb6b045dfb82907).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_contextual_begin](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3825)

- [`ui\nk_contextual_close`](../../docs/core_catalog/bindings/ui.lm2#L8813)

  **Call shape [`nk_contextual_close`](../../docs/core_catalog/bindings/ui.lm2#L8813):**

  ```lm2
  ui\nuklear\nk_contextual_close(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:21904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21904)

  Source: [nuklear.h:3832](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3832) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_8b1de52ddfbd8943).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_contextual_close](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3832)

- [`ui\nk_contextual_end`](../../docs/core_catalog/bindings/ui.lm2#L8819)

  **Upstream usage excerpt:**

  ```c
          if (nk_contextual_item_label(ctx, "New", NK_TEXT_CENTERED))
              node_editor_add(nodedit, "New", nk_rect(400, 260, 180, 220),
                      nk_rgb(255, 255, 255), 1, 2);
          if (nk_contextual_item_label(ctx, grid_option[nodedit->show_grid],NK_TEXT_CENTERED))
              nodedit->show_grid = !nodedit->show_grid;
          nk_contextual_end(ctx);
      }
  }
  nk_layout_space_end(ctx);

  /* window content scrolling */
  if (nk_input_is_mouse_hovering_rect(in, nk_window_get_bounds(ctx)) &&
      nk_input_is_mouse_down(in, NK_BUTTON_MIDDLE)) {
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_contextual_end`](../../docs/core_catalog/bindings/ui.lm2#L8819):**

  ```lm2
  ui\nuklear\nk_contextual_end(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:21913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21913)

  Source: [nuklear.h:3833](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3833) · [node_editor.c:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L328)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_de30ae870a43683a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_contextual_end](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3833)

- [`ui\nk_contextual_item_label`](../../docs/core_catalog/bindings/ui.lm2#L4454)

  **Upstream usage excerpt:**

  ```c

      /* contextual menu */
      if (nk_contextual_begin(ctx, 0, nk_vec2(100, 220), nk_window_get_bounds(ctx))) {
          const char *grid_option[] = {"Show Grid", "Hide Grid"};
          nk_layout_row_dynamic(ctx, 25, 1);
          if (nk_contextual_item_label(ctx, "New", NK_TEXT_CENTERED))
              node_editor_add(nodedit, "New", nk_rect(400, 260, 180, 220),
                      nk_rgb(255, 255, 255), 1, 2);
          if (nk_contextual_item_label(ctx, grid_option[nodedit->show_grid],NK_TEXT_CENTERED))
              nodedit->show_grid = !nodedit->show_grid;
          nk_contextual_end(ctx);
      }
  }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_contextual_item_label`](../../docs/core_catalog/bindings/ui.lm2#L4454):**

  ```lm2
  ui\nuklear\nk_contextual_item_label(input_arg1 input_arg2 input_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:21827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21827)

  Source: [nuklear.h:3827](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3827) · [node_editor.c:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L323)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_6c98fba67cb75096).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_contextual_item_label](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3827)

- [`ui\nk_contextual_item_text`](../../docs/core_catalog/bindings/ui.lm2#L3973)

  **Call shape [`nk_contextual_item_text`](../../docs/core_catalog/bindings/ui.lm2#L3973):**

  ```lm2
  ui\nuklear\nk_contextual_item_text(input_arg1 input_arg2 input_arg3 input_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:21797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21797)

  Source: [nuklear.h:3826](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3826) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_106788335b145aba).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_contextual_item_text](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3826)

- [`ui\nk_menu_begin_label`](../../docs/core_catalog/bindings/ui.lm2#L4676)

  **Upstream usage excerpt:**

  ```c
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
          show_menu = nk_false;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_menu_begin_label`](../../docs/core_catalog/bindings/ui.lm2#L4676):**

  ```lm2
  ui\nuklear\nk_menu_begin_label(input_arg1 input_arg2 input_align input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:22087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22087)

  Source: [nuklear.h:3861](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3861) · [overview.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L46)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_f5bf541e7b95f252).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_menu_begin_label](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3861)

- [`ui\nk_menu_begin_text`](../../docs/core_catalog/bindings/ui.lm2#L4202)

  **Call shape [`nk_menu_begin_text`](../../docs/core_catalog/bindings/ui.lm2#L4202):**

  ```lm2
  ui\nuklear\nk_menu_begin_text(input_arg1 input_title input_title_len input_align input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:22063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22063)

  Source: [nuklear.h:3860](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3860) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_c15071c9433d579c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_menu_begin_text](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3860)

- [`ui\nk_menu_item_label`](../../docs/core_catalog/bindings/ui.lm2#L4489)

  **Upstream usage excerpt:**

  ```c
  {
      static size_t prog = 40;
      static int slider = 10;
      static nk_bool check = nk_true;
      nk_layout_row_dynamic(ctx, 25, 1);
      if (nk_menu_item_label(ctx, "Hide", NK_TEXT_LEFT))
          show_menu = nk_false;
      if (nk_menu_item_label(ctx, "About", NK_TEXT_LEFT))
          show_app_about = nk_true;
      nk_progress(ctx, &prog, 100, NK_MODIFIABLE);
      nk_slider_int(ctx, 0, &slider, 16, 1);
      nk_checkbox_label(ctx, "check", &check);
      nk_menu_end(ctx);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_menu_item_label`](../../docs/core_catalog/bindings/ui.lm2#L4489):**

  ```lm2
  ui\nuklear\nk_menu_item_label(input_arg1 input_arg2 input_alignment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:22212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22212)

  Source: [nuklear.h:3869](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3869) · [overview.c:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_47d4f413bbbf5faa).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_menu_item_label](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3869)

- [`ui\nk_menu_item_text`](../../docs/core_catalog/bindings/ui.lm2#L3982)

  **Call shape [`nk_menu_item_text`](../../docs/core_catalog/bindings/ui.lm2#L3982):**

  ```lm2
  ui\nuklear\nk_menu_item_text(input_arg1 input_arg2 input_arg3 input_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:22207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22207)

  Source: [nuklear.h:3868](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3868) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_57450877b75547a0).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_menu_item_text](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3868)

### Fonts and metrics

A font supplies glyph images and dimensions used to lay out text.

| Arguments | Purpose and use |
| --- | --- |
| `arg1` (`atlas`), `atlas` | The persistent atlas: init → begin → add → bake → end; cleanup frees temporary data, and clear releases atlas resources. |
| `arg2` (`alloc`), `persistent` (`permanent`), `transient` (`temporary`) | A general allocator, or separate allocators for permanent and temporary atlas data. |
| `arg2` (`config`), `height`, `arg5` (`config`), `config`, `height` (`pixel_height`), `arg3` (`config`), `arg4` (`config`), `pixel_height` | The font configuration and glyph pixel height when adding a font. |
| `memory` (`compressed_data`), `size` (`compressed_size`), `data` (`data_base85`), `file_path`, `memory`, `size` | Input font data and its byte size, a Base85 string, or a file path. |
| `width`, `height`, `arg4` (`fmt`) | Bake returns atlas pixels and writes width/height through output pointers; fmt selects the pixel format. |
| `tex` (`texture`), `arg3` (`tex_null`) | End takes the uploaded texture handle; tex_null receives the white-pixel description used to draw primitives. |
| `arg1` (`font`), `unicode`, `arg2` (`font`) | Find_glyph looks up Unicode in font. Style_set/push_font takes the UI font description. |
| `arg1` (`ctx`), `arg2` (`glyph`) | The context for font selection or input of one UTF-8 glyph. |

- [`ui\nk_font_atlas_add`](../../docs/core_catalog/bindings/ui.lm2#L7719)

  **Call shape [`nk_font_atlas_add`](../../docs/core_catalog/bindings/ui.lm2#L7719):**

  ```lm2
  ui\nuklear\nk_font_atlas_add(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:17830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-17830)

  Source: [nuklear.h:4365](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4365) · [nuklear.h:4333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4333)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ae0ce3f9f8bff94a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_font_atlas_add](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4365)

- [`ui\nk_font_atlas_add_compressed`](../../docs/core_catalog/bindings/ui.lm2#L7657)

  **Call shape [`nk_font_atlas_add_compressed`](../../docs/core_catalog/bindings/ui.lm2#L7657):**

  ```lm2
  ui\nuklear\nk_font_atlas_add_compressed(input_arg1 input_memory input_size input_height input_arg5)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:17968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-17968)

  Source: [nuklear.h:4373](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4373) · [nuklear.h:4333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4333)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_588b4bd87727164c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_font_atlas_add_compressed](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4373)

- [`ui\nk_font_atlas_add_compressed_base85`](../../docs/core_catalog/bindings/ui.lm2#L7590)

  **Call shape [`nk_font_atlas_add_compressed_base85`](../../docs/core_catalog/bindings/ui.lm2#L7590):**

  ```lm2
  ui\nuklear\nk_font_atlas_add_compressed_base85(input_arg1 input_data input_height input_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:18003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18003)

  Source: [nuklear.h:4374](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4374) · [nuklear.h:4333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4333)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_5e3941c507a1c551).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_font_atlas_add_compressed_base85](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4374)

- [`ui\nk_font_atlas_add_default`](../../docs/core_catalog/bindings/ui.lm2#L7623)

  **Call shape [`nk_font_atlas_add_default`](../../docs/core_catalog/bindings/ui.lm2#L7623):**

  ```lm2
  ui\nuklear\nk_font_atlas_add_default(input_arg1 input_height input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:18034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18034)

  Source: [nuklear.h:4367](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4367) · [nuklear.h:4333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4333)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_2ee2e31dace481c9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_font_atlas_add_default](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4367)

- [`ui\nk_font_atlas_add_from_file`](../../docs/core_catalog/bindings/ui.lm2#L7607)

  **Call shape [`nk_font_atlas_add_from_file`](../../docs/core_catalog/bindings/ui.lm2#L7607):**

  ```lm2
  ui\nuklear\nk_font_atlas_add_from_file(input_atlas input_file_path input_height input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:17942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-17942)

  Source: [nuklear.h:4371](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4371) · [nuklear.h:4288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4288)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b5b652c2b1f975c7).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_font_atlas_add_from_file](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4371)

- [`ui\nk_font_atlas_add_from_memory`](../../docs/core_catalog/bindings/ui.lm2#L7676)

  **Call shape [`nk_font_atlas_add_from_memory`](../../docs/core_catalog/bindings/ui.lm2#L7676):**

  ```lm2
  ui\nuklear\nk_font_atlas_add_from_memory(input_atlas input_memory input_size input_height input_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:17917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-17917)

  Source: [nuklear.h:4369](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4369) · [nuklear.h:4333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4333)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_bff94ae6b120038b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_font_atlas_add_from_memory](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4369)

- [`ui\nk_font_atlas_bake`](../../docs/core_catalog/bindings/ui.lm2#L7736)

  **Call shape [`nk_font_atlas_bake`](../../docs/core_catalog/bindings/ui.lm2#L7736):**

  ```lm2
  ui\nuklear\nk_font_atlas_bake(input_arg1 input_width input_height input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:18047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18047)

  Source: [nuklear.h:4375](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4375) · [nuklear.h:4333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4333)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_528070c148d3b8d9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_font_atlas_bake](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4375)

- [`ui\nk_font_atlas_begin`](../../docs/core_catalog/bindings/ui.lm2#L9035)

  **Call shape [`nk_font_atlas_begin`](../../docs/core_catalog/bindings/ui.lm2#L9035):**

  ```lm2
  ui\nuklear\nk_font_atlas_begin(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:17813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-17813)

  Source: [nuklear.h:4363](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4363) · [nuklear.h:4333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4333)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_3ff98ecb6b62586e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_font_atlas_begin](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4363)

- [`ui\nk_font_atlas_cleanup`](../../docs/core_catalog/bindings/ui.lm2#L9056)

  **Call shape [`nk_font_atlas_cleanup`](../../docs/core_catalog/bindings/ui.lm2#L9056):**

  ```lm2
  ui\nuklear\nk_font_atlas_cleanup(input_atlas)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:18219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18219)

  Source: [nuklear.h:4378](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4378) · [nuklear.h:4333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4333)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_225195f93b9f65a6).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_font_atlas_cleanup](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4378)

- [`ui\nk_font_atlas_clear`](../../docs/core_catalog/bindings/ui.lm2#L9041)

  **Call shape [`nk_font_atlas_clear`](../../docs/core_catalog/bindings/ui.lm2#L9041):**

  ```lm2
  ui\nuklear\nk_font_atlas_clear(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:18241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18241)

  Source: [nuklear.h:4379](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4379) · [nuklear.h:4333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4333)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a5d1eb8b17162fdf).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_font_atlas_clear](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4379)

- [`ui\nk_font_atlas_end`](../../docs/core_catalog/bindings/ui.lm2#L7637)

  **Call shape [`nk_font_atlas_end`](../../docs/core_catalog/bindings/ui.lm2#L7637):**

  ```lm2
  ui\nuklear\nk_font_atlas_end(input_arg1 input_tex input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:18184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18184)

  Source: [nuklear.h:4376](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4376) · [nuklear.h:4333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4333)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_961bd8f842e69dda).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_font_atlas_end](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4376)

- [`ui\nk_font_atlas_init`](../../docs/core_catalog/bindings/ui.lm2#L7689)

  **Call shape [`nk_font_atlas_init`](../../docs/core_catalog/bindings/ui.lm2#L7689):**

  ```lm2
  ui\nuklear\nk_font_atlas_init(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:17791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-17791)

  Source: [nuklear.h:4361](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4361) · [nuklear.h:4333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4333)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_465a9237e88e7986).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_font_atlas_init](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4361)

- [`ui\nk_font_atlas_init_custom`](../../docs/core_catalog/bindings/ui.lm2#L7705)

  **Call shape [`nk_font_atlas_init_custom`](../../docs/core_catalog/bindings/ui.lm2#L7705):**

  ```lm2
  ui\nuklear\nk_font_atlas_init_custom(input_arg1 input_persistent input_transient)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:17801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-17801)

  Source: [nuklear.h:4362](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4362) · [nuklear.h:4333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4333)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d3986a1d2121be9b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_font_atlas_init_custom](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4362)

- [`ui\nk_font_atlas_init_default`](../../docs/core_catalog/bindings/ui.lm2#L9047)

  **Call shape [`nk_font_atlas_init_default`](../../docs/core_catalog/bindings/ui.lm2#L9047):**

  ```lm2
  ui\nuklear\nk_font_atlas_init_default(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:17777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-17777)

  Source: [nuklear.h:4359](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4359) · [nuklear.h:4333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4333)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_3133e2c8868ab7fd).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_font_atlas_init_default](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4359)

- [`ui\nk_font_chinese_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L8303)

  **Call shape [`nk_font_chinese_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L8303):**

  ```lm2
  ui\nuklear\nk_font_chinese_glyph_ranges()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [nuklear.h:16974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-16974)

  Source: [nuklear.h:4354](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4354)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a0d61ec036cfb78d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_font_chinese_glyph_ranges](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4354)

- [`ui\nk_font_config`](../../docs/core_catalog/bindings/ui.lm2#L1612)

  **Call shape [`nk_font_config`](../../docs/core_catalog/bindings/ui.lm2#L1612):**

  ```lm2
  ui\nuklear\nk_font_config(input_pixel_height)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:17755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-17755)

  Source: [nuklear.h:4364](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4364) · [nuklear.h:4364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4364)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_c55e0a5ecff3945d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_font_config](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4364)

- [`ui\nk_font_cyrillic_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L8308)

  **Call shape [`nk_font_cyrillic_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L8308):**

  ```lm2
  ui\nuklear\nk_font_cyrillic_glyph_ranges()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [nuklear.h:16987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-16987)

  Source: [nuklear.h:4355](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4355)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_42965cd47e7fdef5).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_font_cyrillic_glyph_ranges](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4355)

- [`ui\nk_font_default_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L8314)

  some language glyph codepoint ranges

  **Call shape [`nk_font_default_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L8314):**

  ```lm2
  ui\nuklear\nk_font_default_glyph_ranges()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [nuklear.h:16968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-16968)

  Source: [nuklear.h:4352](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4352) · [nuklear.h:4353](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4353)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_14eb968b7c6df019).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_font_default_glyph_ranges](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4353)

- [`ui\nk_font_find_glyph`](../../docs/core_catalog/bindings/ui.lm2#L2437)

  **Call shape [`nk_font_find_glyph`](../../docs/core_catalog/bindings/ui.lm2#L2437):**

  ```lm2
  ui\nuklear\nk_font_find_glyph(input_arg1 input_unicode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:17400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-17400)

  Source: [nuklear.h:4377](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4377) · [nuklear.h:4316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4316)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_5500517c5e5ea639).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_font_find_glyph](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4377)

- [`ui\nk_font_korean_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L8319)

  **Call shape [`nk_font_korean_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L8319):**

  ```lm2
  ui\nuklear\nk_font_korean_glyph_ranges()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [nuklear.h:16999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-16999)

  Source: [nuklear.h:4356](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4356)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_5bb1001f66b73c18).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_font_korean_glyph_ranges](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4356)

- [`ui\nk_input_glyph`](../../docs/core_catalog/bindings/ui.lm2#L5087)

  Converts an encoded unicode rune into UTF-8 and copies the result into an internal text buffer.

  **Call shape [`nk_input_glyph`](../../docs/core_catalog/bindings/ui.lm2#L5087):**

  ```lm2
  ui\nuklear\nk_input_glyph(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:18387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18387)

  Source: [nuklear.h:926](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L926) · [nuklear.h:939](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L939)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_7a7545ccb702493b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_input_glyph](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L939)

- [`ui\nk_style_pop_font`](../../docs/core_catalog/bindings/ui.lm2#L8756)

  **Call shape [`nk_style_pop_font`](../../docs/core_catalog/bindings/ui.lm2#L8756):**

  ```lm2
  ui\nuklear\nk_style_pop_font(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:19486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-19486)

  Source: [nuklear.h:3946](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3946) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_6b6b41f47e14c91a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_style_pop_font](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3946)

- [`ui\nk_style_push_font`](../../docs/core_catalog/bindings/ui.lm2#L6565)

  **Call shape [`nk_style_push_font`](../../docs/core_catalog/bindings/ui.lm2#L6565):**

  ```lm2
  ui\nuklear\nk_style_push_font(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:19466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-19466)

  Source: [nuklear.h:3939](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3939) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_4a0a2f6e00d6f60c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_style_push_font](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3939)

- [`ui\nk_style_set_font`](../../docs/core_catalog/bindings/ui.lm2#L6577)

  **Call shape [`nk_style_set_font`](../../docs/core_catalog/bindings/ui.lm2#L6577):**

  ```lm2
  ui\nuklear\nk_style_set_font(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:19453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-19453)

  Source: [nuklear.h:3934](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3934) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_9690dc8b64844b99).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_style_set_font](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3934)

### Text buffers and conversions

A buffer retains mutable text; operations insert, remove and read its contents.

| Arguments | Purpose and use |
| --- | --- |
| `arg1` (`s`), `arg1` (`str`) | The persistent nk_str object to modify, read or release. |
| `arg2` (`alloc`), `size`, `memory` | Init takes an allocator and initial byte capacity; init_fixed uses the supplied size-byte memory. |
| `arg2` (`str`), `arg3` (`len`), `arg3` (`str`), `arg4` (`len`), `arg3` (`text`) | Append_text_char and insert_at_char read len input bytes; str forms read a NUL-terminated string. Insert_text_char uses len as a UTF-8 code-point count. |
| `pos`, `len` | At_char/insert_at_char/delete_chars address bytes; remove_chars removes len trailing bytes. Insert_text_char/insert_str_char selects pos by code points. |
| `pos`, `unicode`, `len` | At_const selects a code point by pos, writes it to unicode, and writes its UTF-8 byte length to len. |
| `s1`, `s2`, `n` | Input strings for case-insensitive comparison; n bounds the compared byte count. |
| `str`, `pattern`, `out_score`, `txt`, `txt_len` | Input text and a fuzzy-search pattern; txt_len is the text byte count, and out_score receives the match score. |
| `str`, `endptr` | The input numeric string; endptr receives the first unparsed character address. Strlen returns the input string’s byte length. |

Nk_str_len returns the code-point count; nk_str_len_char returns the byte count.

- [`ui\nk_str_append_str_char`](../../docs/core_catalog/bindings/ui.lm2#L7774)

  **Call shape [`nk_str_append_str_char`](../../docs/core_catalog/bindings/ui.lm2#L7774):**

  ```lm2
  ui\nuklear\nk_str_append_str_char(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8892)

  Source: [nuklear.h:4496](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4496) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_c5ca31253640f840).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_str_append_str_char](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4496)

- [`ui\nk_str_append_text_char`](../../docs/core_catalog/bindings/ui.lm2#L7796)

  **Call shape [`nk_str_append_text_char`](../../docs/core_catalog/bindings/ui.lm2#L7796):**

  ```lm2
  ui\nuklear\nk_str_append_text_char(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8879)

  Source: [nuklear.h:4495](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4495) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b08bcf42e0780803).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_str_append_text_char](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4495)

- [`ui\nk_str_at_char`](../../docs/core_catalog/bindings/ui.lm2#L7828)

  **Call shape [`nk_str_at_char`](../../docs/core_catalog/bindings/ui.lm2#L7828):**

  ```lm2
  ui\nuklear\nk_str_at_char(input_arg1 input_pos)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:9158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9158)

  Source: [nuklear.h:4517](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4517) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_0aa659f5434cfad8).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_str_at_char](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4517)

- [`ui\nk_str_at_char_const`](../../docs/core_catalog/bindings/ui.lm2#L2617)

  **Call shape [`nk_str_at_char_const`](../../docs/core_catalog/bindings/ui.lm2#L2617):**

  ```lm2
  ui\nuklear\nk_str_at_char_const(input_arg1 input_pos)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:9201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9201)

  Source: [nuklear.h:4520](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4520) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_009d8c5143397d56).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_str_at_char_const](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4520)

- [`ui\nk_str_at_const`](../../docs/core_catalog/bindings/ui.lm2#L2646)

  **Call shape [`nk_str_at_const`](../../docs/core_catalog/bindings/ui.lm2#L2646):**

  ```lm2
  ui\nuklear\nk_str_at_const(input_arg1 input_pos input_unicode input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:9208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9208)

  Source: [nuklear.h:4521](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4521) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_8ef7f14653648a81).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_str_at_const](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4521)

- [`ui\nk_str_clear`](../../docs/core_catalog/bindings/ui.lm2#L9085)

  **Call shape [`nk_str_clear`](../../docs/core_catalog/bindings/ui.lm2#L9085):**

  ```lm2
  ui\nuklear\nk_str_clear(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:9280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9280)

  Source: [nuklear.h:4492](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4492) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_fe0c7ac3c626f6ef).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_str_clear](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4492)

- [`ui\nk_str_delete_chars`](../../docs/core_catalog/bindings/ui.lm2#L7920)

  **Call shape [`nk_str_delete_chars`](../../docs/core_catalog/bindings/ui.lm2#L7920):**

  ```lm2
  ui\nuklear\nk_str_delete_chars(input_arg1 input_pos input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:9117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9117)

  Source: [nuklear.h:4514](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4514) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_71d9501b68fa36b2).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_str_delete_chars](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4514)

- [`ui\nk_str_free`](../../docs/core_catalog/bindings/ui.lm2#L9091)

  **Call shape [`nk_str_free`](../../docs/core_catalog/bindings/ui.lm2#L9091):**

  ```lm2
  ui\nuklear\nk_str_free(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:9287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9287)

  Source: [nuklear.h:4493](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4493) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b9bac94579067d58).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_str_free](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4493)

- [`ui\nk_str_get`](../../docs/core_catalog/bindings/ui.lm2#L9076)

  **Call shape [`nk_str_get`](../../docs/core_catalog/bindings/ui.lm2#L9076):**

  ```lm2
  ui\nuklear\nk_str_get(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:9252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9252)

  Source: [nuklear.h:4523](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4523) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_221c7ae77b2a0d45).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_str_get](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4523)

- [`ui\nk_str_get_const`](../../docs/core_catalog/bindings/ui.lm2#L8673)

  **Call shape [`nk_str_get_const`](../../docs/core_catalog/bindings/ui.lm2#L8673):**

  ```lm2
  ui\nuklear\nk_str_get_const(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:9259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9259)

  Source: [nuklear.h:4524](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4524) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_8c5438742e7f03ec).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_str_get_const](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4524)

- [`ui\nk_str_init`](../../docs/core_catalog/bindings/ui.lm2#L8034)

  **Call shape [`nk_str_init`](../../docs/core_catalog/bindings/ui.lm2#L8034):**

  ```lm2
  ui\nuklear\nk_str_init(input_arg1 input_arg2 input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8867)

  Source: [nuklear.h:4490](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4490) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_5648aa1b78e6d76e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_str_init](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4490)

- [`ui\nk_str_init_default`](../../docs/core_catalog/bindings/ui.lm2#L9097)

  **Call shape [`nk_str_init_default`](../../docs/core_catalog/bindings/ui.lm2#L9097):**

  ```lm2
  ui\nuklear\nk_str_init_default(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8855)

  Source: [nuklear.h:4488](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4488) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_8c7d9a8b063cae77).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_str_init_default](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4488)

- [`ui\nk_str_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L7991)

  **Call shape [`nk_str_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L7991):**

  ```lm2
  ui\nuklear\nk_str_init_fixed(input_arg1 input_memory input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8873)

  Source: [nuklear.h:4491](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4491) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b447b950c2ca3d52).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_str_init_fixed](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4491)

- [`ui\nk_str_insert_at_char`](../../docs/core_catalog/bindings/ui.lm2#L7879)

  **Call shape [`nk_str_insert_at_char`](../../docs/core_catalog/bindings/ui.lm2#L7879):**

  ```lm2
  ui\nuklear\nk_str_insert_at_char(input_arg1 input_pos input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8958)

  Source: [nuklear.h:4502](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4502) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d5dd134eaff9f054).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_str_insert_at_char](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4502)

- [`ui\nk_str_insert_str_char`](../../docs/core_catalog/bindings/ui.lm2#L7854)

  **Call shape [`nk_str_insert_str_char`](../../docs/core_catalog/bindings/ui.lm2#L7854):**

  ```lm2
  ui\nuklear\nk_str_insert_str_char(input_arg1 input_pos input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:9017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9017)

  Source: [nuklear.h:4506](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4506) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_6300bdbab0fb0972).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_str_insert_str_char](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4506)

- [`ui\nk_str_insert_text_char`](../../docs/core_catalog/bindings/ui.lm2#L7897)

  **Call shape [`nk_str_insert_text_char`](../../docs/core_catalog/bindings/ui.lm2#L7897):**

  ```lm2
  ui\nuklear\nk_str_insert_text_char(input_arg1 input_pos input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:9012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9012)

  Source: [nuklear.h:4505](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4505) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_7019699817a0121f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_str_insert_text_char](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4505)

- [`ui\nk_str_len`](../../docs/core_catalog/bindings/ui.lm2#L8683)

  **Call shape [`nk_str_len`](../../docs/core_catalog/bindings/ui.lm2#L8683):**

  ```lm2
  ui\nuklear\nk_str_len(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:9266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9266)

  Source: [nuklear.h:4525](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4525) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_0d50edddd812c115).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_str_len](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4525)

- [`ui\nk_str_len_char`](../../docs/core_catalog/bindings/ui.lm2#L8689)

  **Call shape [`nk_str_len_char`](../../docs/core_catalog/bindings/ui.lm2#L8689):**

  ```lm2
  ui\nuklear\nk_str_len_char(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:9273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9273)

  Source: [nuklear.h:4526](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4526) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_6d099b19ea273bb1).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_str_len_char](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4526)

- [`ui\nk_str_remove_chars`](../../docs/core_catalog/bindings/ui.lm2#L7816)

  **Call shape [`nk_str_remove_chars`](../../docs/core_catalog/bindings/ui.lm2#L7816):**

  ```lm2
  ui\nuklear\nk_str_remove_chars(input_arg1 input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:9086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9086)

  Source: [nuklear.h:4512](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4512) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_41ded7d6bd659bac).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_str_remove_chars](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4512)

- [`ui\nk_stricmp`](../../docs/core_catalog/bindings/ui.lm2#L950)

  **Call shape [`nk_stricmp`](../../docs/core_catalog/bindings/ui.lm2#L950):**

  ```lm2
  ui\nuklear\nk_stricmp(input_s1 input_s2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:7101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-7101)

  Source: [nuklear.h:4069](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4069) · [nuklear.h:4069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4069)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_528ac2690a93368c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_stricmp](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4069)

- [`ui\nk_stricmpn`](../../docs/core_catalog/bindings/ui.lm2#L1781)

  **Call shape [`nk_stricmpn`](../../docs/core_catalog/bindings/ui.lm2#L1781):**

  ```lm2
  ui\nuklear\nk_stricmpn(input_s1 input_s2 input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:7123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-7123)

  Source: [nuklear.h:4070](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4070) · [nuklear.h:4070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4070)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_41dd82314cc43c2f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_stricmpn](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4070)

- [`ui\nk_strlen`](../../docs/core_catalog/bindings/ui.lm2#L959)

  **Upstream usage excerpt:**

  ```c
  nk_style_push_float(ctx, &ctx->style.button.rounding, 0);
  nk_layout_row_begin(ctx, NK_STATIC, 20, 3);
  for (i = 0; i < 3; ++i) {
      /* make sure button perfectly fits text */
      const struct nk_user_font *f = ctx->style.font;
      float text_width = f->width(f->userdata, f->height, names[i], nk_strlen(names[i]));
      float widget_width = text_width + 3 * ctx->style.button.padding.x;
      nk_layout_row_push(ctx, widget_width);
      if (current_tab == i) {
          /* active tab gets highlighted */
          struct nk_style_item button_color = ctx->style.button.normal;
          ctx->style.button.normal = ctx->style.button.active;
          current_tab = nk_button_label(ctx, names[i]) ? i: current_tab;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_strlen`](../../docs/core_catalog/bindings/ui.lm2#L959):**

  ```lm2
  ui\nuklear\nk_strlen(input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:7001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-7001)

  Source: [nuklear.h:4068](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4068) · [overview.c:1148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L1148)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_de420af4d5515780).

  **Further reading:** [DevDocs: strlen (related C operation)](https://devdocs.io/c/string/byte/strlen) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_strlen](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4068)

- [`ui\nk_strmatch_fuzzy_string`](../../docs/core_catalog/bindings/ui.lm2#L1795)

  **Call shape [`nk_strmatch_fuzzy_string`](../../docs/core_catalog/bindings/ui.lm2#L1795):**

  ```lm2
  ui\nuklear\nk_strmatch_fuzzy_string(input_str input_pattern input_out_score)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:7308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-7308)

  Source: [nuklear.h:4079](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4079) · [nuklear.h:4079](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4079)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_4d1435ccfb2d161b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_strmatch_fuzzy_string](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4079)

- [`ui\nk_strmatch_fuzzy_text`](../../docs/core_catalog/bindings/ui.lm2#L1823)

  **Call shape [`nk_strmatch_fuzzy_text`](../../docs/core_catalog/bindings/ui.lm2#L1823):**

  ```lm2
  ui\nuklear\nk_strmatch_fuzzy_text(input_txt input_txt_len input_pattern input_out_score)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:7187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-7187)

  Source: [nuklear.h:4080](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4080) · [nuklear.h:4080](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4080)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_303abd7fd70b68e9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_strmatch_fuzzy_text](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4080)

- [`ui\nk_strtod`](../../docs/core_catalog/bindings/ui.lm2#L1867)

  **Call shape [`nk_strtod`](../../docs/core_catalog/bindings/ui.lm2#L1867):**

  ```lm2
  ui\nuklear\nk_strtod(input_str input_endptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:7034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-7034)

  Source: [nuklear.h:4076](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4076) · [nuklear.h:4076](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4076)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_15c7c28291af5bbc).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_strtod](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4076)

- [`ui\nk_strtof`](../../docs/core_catalog/bindings/ui.lm2#L1878)

  **Call shape [`nk_strtof`](../../docs/core_catalog/bindings/ui.lm2#L1878):**

  ```lm2
  ui\nuklear\nk_strtof(input_str input_endptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:7092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-7092)

  Source: [nuklear.h:4072](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4072) · [nuklear.h:4072](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4072)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a99b60b3fa344e95).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_strtof](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4072)

- [`ui\nk_strtoi`](../../docs/core_catalog/bindings/ui.lm2#L1889)

  **Call shape [`nk_strtoi`](../../docs/core_catalog/bindings/ui.lm2#L1889):**

  ```lm2
  ui\nuklear\nk_strtoi(input_str input_endptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:7009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-7009)

  Source: [nuklear.h:4071](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4071) · [nuklear.h:4071](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4071)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_3beaea7a9d583664).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_strtoi](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4071)

<a id="example-capi_de420af4d5515780"></a>
#### Call template: `ui\nk_strlen`

Measure the ASCII string LMX as 3 bytes.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        const_char_ptr: str
        return: int
        run:
            return: ui\nk_strlen(str)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `str` | NUL-terminated ASCII string "LMX". |

The check expects the native result: `3`.

[LMX example](../../docs/core_catalog/bindings/graphics_nuklear.help.lm2#L46) · [LMX test](../../docs/core_catalog/bindings/graphics_nuklear.help.lm2#L59)

Test execution status: `NOT_RUN`.

### UTF-8 and characters

Encoding and decoding connect a byte sequence with a character code point.

| Arguments | Purpose and use |
| --- | --- |
| `arg1` (`str`), `arg1` (`s`), `str` | The persistent nk_str object containing UTF-8 text. |
| `arg2` (`runes`), `arg2` (`text`), `arg3` (`cstr`), `arg3` (`runes`), `arg3` (`text`) | Input UTF-8 text or an nk_rune code-point array. Str forms are zero-terminated. |
| `arg3` (`len`), `pos`, `len`, `arg4` (`len`) | Positions and lengths in *_runes and *_text_utf8 count code points. For insert_at_rune, pos counts code points, but inserted cstr length len counts bytes. |
| `pos`, `unicode`, `len` | At_rune selects a code point by pos, writes unicode and its byte length through len. |
| `buffer`, `length`, `index`, `unicode`, `len` | Utf_at reads a length-byte buffer; index selects a code point, while output unicode/len receives its value and byte width. |
| `arg1` (`c`), `arg2` (`u`), `arg3` (`clen`), `arg1` (`u`), `arg2` (`c`) | Utf_decode reads up to clen c bytes and writes code point u; utf_encode takes u by value and writes UTF-8 to c of clen-byte capacity. |
| `arg1` (`str`), `byte_len` (`len`) | Utf_len reads byte_len input UTF-8 bytes and returns the code-point count. |

- [`ui\nk_str_append_str_runes`](../../docs/core_catalog/bindings/ui.lm2#L8004)

  **Call shape [`nk_str_append_str_runes`](../../docs/core_catalog/bindings/ui.lm2#L8004):**

  ```lm2
  ui\nuklear\nk_str_append_str_runes(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8943)

  Source: [nuklear.h:4500](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4500) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_67f3750148e9ab0d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_str_append_str_runes](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4500)

- [`ui\nk_str_append_str_utf8`](../../docs/core_catalog/bindings/ui.lm2#L7781)

  **Call shape [`nk_str_append_str_utf8`](../../docs/core_catalog/bindings/ui.lm2#L7781):**

  ```lm2
  ui\nuklear\nk_str_append_str_utf8(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8909)

  Source: [nuklear.h:4498](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4498) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ab44dee372834552).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_str_append_str_utf8](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4498)

- [`ui\nk_str_append_text_runes`](../../docs/core_catalog/bindings/ui.lm2#L8019)

  **Call shape [`nk_str_append_text_runes`](../../docs/core_catalog/bindings/ui.lm2#L8019):**

  ```lm2
  ui\nuklear\nk_str_append_text_runes(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8927)

  Source: [nuklear.h:4499](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4499) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d18ecd9a1ba2b650).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_str_append_text_runes](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4499)

- [`ui\nk_str_append_text_utf8`](../../docs/core_catalog/bindings/ui.lm2#L7804)

  **Call shape [`nk_str_append_text_utf8`](../../docs/core_catalog/bindings/ui.lm2#L7804):**

  ```lm2
  ui\nuklear\nk_str_append_text_utf8(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8897)

  Source: [nuklear.h:4497](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4497) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b944ea843a35d78a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_str_append_text_utf8](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4497)

- [`ui\nk_str_at_rune`](../../docs/core_catalog/bindings/ui.lm2#L7977)

  **Call shape [`nk_str_at_rune`](../../docs/core_catalog/bindings/ui.lm2#L7977):**

  ```lm2
  ui\nuklear\nk_str_at_rune(input_arg1 input_pos input_unicode input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:9165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9165)

  Source: [nuklear.h:4518](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4518) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b0efcf5327eee886).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_str_at_rune](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4518)

- [`ui\nk_str_delete_runes`](../../docs/core_catalog/bindings/ui.lm2#L7928)

  **Call shape [`nk_str_delete_runes`](../../docs/core_catalog/bindings/ui.lm2#L7928):**

  ```lm2
  ui\nuklear\nk_str_delete_runes(input_arg1 input_pos input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:9134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9134)

  Source: [nuklear.h:4515](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4515) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d03bf49accdd465c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_str_delete_runes](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4515)

- [`ui\nk_str_insert_at_rune`](../../docs/core_catalog/bindings/ui.lm2#L7888)

  **Call shape [`nk_str_insert_at_rune`](../../docs/core_catalog/bindings/ui.lm2#L7888):**

  ```lm2
  ui\nuklear\nk_str_insert_at_rune(input_arg1 input_pos input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8993)

  Source: [nuklear.h:4503](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4503) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b50effded4a6df5f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_str_insert_at_rune](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4503)

- [`ui\nk_str_insert_str_runes`](../../docs/core_catalog/bindings/ui.lm2#L7943)

  **Call shape [`nk_str_insert_str_runes`](../../docs/core_catalog/bindings/ui.lm2#L7943):**

  ```lm2
  ui\nuklear\nk_str_insert_str_runes(input_arg1 input_pos input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:9071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9071)

  Source: [nuklear.h:4510](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4510) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_bf437a01d4c32765).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_str_insert_str_runes](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4510)

- [`ui\nk_str_insert_str_utf8`](../../docs/core_catalog/bindings/ui.lm2#L7862)

  **Call shape [`nk_str_insert_str_utf8`](../../docs/core_catalog/bindings/ui.lm2#L7862):**

  ```lm2
  ui\nuklear\nk_str_insert_str_utf8(input_arg1 input_pos input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:9037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9037)

  Source: [nuklear.h:4508](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4508) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_cfba6f4d0a574645).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_str_insert_str_utf8](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4508)

- [`ui\nk_str_insert_text_runes`](../../docs/core_catalog/bindings/ui.lm2#L7960)

  **Call shape [`nk_str_insert_text_runes`](../../docs/core_catalog/bindings/ui.lm2#L7960):**

  ```lm2
  ui\nuklear\nk_str_insert_text_runes(input_arg1 input_pos input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:9055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9055)

  Source: [nuklear.h:4509](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4509) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_55515f68e834d37b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_str_insert_text_runes](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4509)

- [`ui\nk_str_insert_text_utf8`](../../docs/core_catalog/bindings/ui.lm2#L7906)

  **Call shape [`nk_str_insert_text_utf8`](../../docs/core_catalog/bindings/ui.lm2#L7906):**

  ```lm2
  ui\nuklear\nk_str_insert_text_utf8(input_arg1 input_pos input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:9022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9022)

  Source: [nuklear.h:4507](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4507) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d4ae6936700f7362).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_str_insert_text_utf8](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4507)

- [`ui\nk_str_remove_runes`](../../docs/core_catalog/bindings/ui.lm2#L7839)

  **Call shape [`nk_str_remove_runes`](../../docs/core_catalog/bindings/ui.lm2#L7839):**

  ```lm2
  ui\nuklear\nk_str_remove_runes(input_str input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:9096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9096)

  Source: [nuklear.h:4513](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4513) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_84984517c89e8617).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_str_remove_runes](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4513)

- [`ui\nk_str_rune_at`](../../docs/core_catalog/bindings/ui.lm2#L2629)

  **Call shape [`nk_str_rune_at`](../../docs/core_catalog/bindings/ui.lm2#L2629):**

  ```lm2
  ui\nuklear\nk_str_rune_at(input_arg1 input_pos)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:9244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9244)

  Source: [nuklear.h:4519](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4519) · [nuklear.h:4482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4482)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_c799a8f91cfdb4be).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_str_rune_at](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4519)

- [`ui\nk_utf_at`](../../docs/core_catalog/bindings/ui.lm2#L1841)

  **Call shape [`nk_utf_at`](../../docs/core_catalog/bindings/ui.lm2#L1841):**

  ```lm2
  ui\nuklear\nk_utf_at(input_buffer input_length input_index input_unicode input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8530)

  Source: [nuklear.h:4089](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4089) · [nuklear.h:4089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4089)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ccef0908ebf2c811).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_utf_at](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4089)

- [`ui\nk_utf_decode`](../../docs/core_catalog/bindings/ui.lm2#L1855)

  **Call shape [`nk_utf_decode`](../../docs/core_catalog/bindings/ui.lm2#L1855):**

  ```lm2
  ui\nuklear\nk_utf_decode(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8459)

  Source: [nuklear.h:4086](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4086) · [nuklear.h:4086](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4086)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_27724940f9cd028a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_utf_decode](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4086)

- [`ui\nk_utf_encode`](../../docs/core_catalog/bindings/ui.lm2#L2033)

  **Call shape [`nk_utf_encode`](../../docs/core_catalog/bindings/ui.lm2#L2033):**

  ```lm2
  ui\nuklear\nk_utf_encode(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8492)

  Source: [nuklear.h:4087](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4087) · [nuklear.h:4087](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L4087)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_40dc31df401139f1).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_utf_encode](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4087)

- [`ui\nk_utf_len`](../../docs/core_catalog/bindings/ui.lm2#L1807)

  **Call shape [`nk_utf_len`](../../docs/core_catalog/bindings/ui.lm2#L1807):**

  ```lm2
  ui\nuklear\nk_utf_len(input_arg1 input_byte_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:8507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8507)

  Source: [nuklear.h:4088](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4088) · [nuklear.h:8507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L8507)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a9639d1458ff17a8).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_utf_len](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L4088)

[All operator groups](../operators.en.md) · [User interfaces](ui.en.md)
