# Text, fonts and editing

Text, fonts and editing — the microui and Nuklear libraries.

[All operator groups](../operators.en.md) · [User interfaces](ui.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `ui`.

Text display uses a selected font and its metrics; editing also maintains a cursor, selection and change history. UTF-8 helpers convert between bytes and characters; text measurement determines the space needed for display.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| microui | [Help](../../docs/core_catalog/bindings/graphics_microui.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_microui.md#example) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L9) | Build immediate-mode UI command lists with explicit context and rectangle state. |
| Nuklear | [Help](../../docs/core_catalog/bindings/graphics_nuklear.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_nuklear.md#example) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L900) | Build immediate-mode interfaces with explicit contexts, input state and drawing commands; text helpers are also available. |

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

- [`ui\mu_input_text`](../../docs/core_catalog/bindings/ui.lm2#L86)

  **Call shape [`mu_input_text`](../../docs/core_catalog/bindings/ui.lm2#L86):**

  ```lm2
  ui\microui\mu_input_text(input_ctx input_text)
  ```

  **C implementation:** [microui.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-415)

  Source: [microui.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-245) · [LMX adapter: ui.lm2:80](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-80)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_9337684adb90e6e7).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:245 (microui: mu_input_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-245) · [LMX adapter: ui.lm2:80](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-80)

- [`ui\mu_textbox_ex`](../../docs/core_catalog/bindings/ui.lm2#L489)

  **Call shape [`mu_textbox_ex`](../../docs/core_catalog/bindings/ui.lm2#L489):**

  ```lm2
  ui\microui\mu_textbox_ex(input_ctx input_buf input_bufsz input_opt)
  ```

  **C implementation:** [microui.c:845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-845)

  Source: [microui.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-282) · [LMX adapter: ui.lm2:479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-479) · [microui.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-282) · [LMX adapter: ui.lm2:479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-479)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_e01993f4208da50f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:282 (microui: mu_textbox_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-282) · [LMX adapter: ui.lm2:479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-479)

- [`ui\mu_textbox_raw`](../../docs/core_catalog/bindings/ui.lm2#L509)

  **Call shape [`mu_textbox_raw`](../../docs/core_catalog/bindings/ui.lm2#L509):**

  ```lm2
  ui\microui\mu_textbox_raw(input_ctx input_buf input_bufsz input_id input_r input_opt)
  ```

  **C implementation:** [microui.c:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-772)

  Source: [microui.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-281) · [LMX adapter: ui.lm2:494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-494) · [microui.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-281) · [LMX adapter: ui.lm2:494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-494)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_0a03f7d932efd4b6).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:281 (microui: mu_textbox_raw)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-281) · [LMX adapter: ui.lm2:494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-494)

- [`ui\nk_edit_buffer`](../../docs/core_catalog/bindings/ui.lm2#L5483)

  **Call shape [`nk_edit_buffer`](../../docs/core_catalog/bindings/ui.lm2#L5483):**

  ```lm2
  ui\nuklear\nk_edit_buffer(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Implementation in header:** [nuklear.h:29167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-29167) · [LMX adapter: ui.lm2:5470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5470)

  Source: [nuklear.h:3758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3758) · [LMX adapter: ui.lm2:5470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5470) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:5470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5470)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d2ba97851c86a56d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3758 (nuklear: nk_edit_buffer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3758) · [LMX adapter: ui.lm2:5470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5470)

- [`ui\nk_edit_focus`](../../docs/core_catalog/bindings/ui.lm2#L5409)

  **Call shape [`nk_edit_focus`](../../docs/core_catalog/bindings/ui.lm2#L5409):**

  ```lm2
  ui\nuklear\nk_edit_focus(input_arg1 input_flags)
  ```

  **Implementation in header:** [nuklear.h:29082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-29082) · [LMX adapter: ui.lm2:5402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5402)

  Source: [nuklear.h:3759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3759) · [LMX adapter: ui.lm2:5402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5402) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:5402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5402)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a9757643aafe22a2).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3759 (nuklear: nk_edit_focus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3759) · [LMX adapter: ui.lm2:5402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5402)

- [`ui\nk_edit_string`](../../docs/core_catalog/bindings/ui.lm2#L5465)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_edit_string`](../../docs/core_catalog/bindings/ui.lm2#L5465):**

  ```lm2
  ui\nuklear\nk_edit_string(input_arg1 input_arg2 input_buffer input_len input_max input_arg6)
  ```

  **Implementation in header:** [nuklear.h:29111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-29111) · [LMX adapter: ui.lm2:5449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5449)

  Source: [nuklear.h:3756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3756) · [LMX adapter: ui.lm2:5449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5449) · [calculator.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcalculator.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_26512761ebaef3bb).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3756 (nuklear: nk_edit_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3756) · [LMX adapter: ui.lm2:5449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5449)

- [`ui\nk_edit_string_zero_terminated`](../../docs/core_catalog/bindings/ui.lm2#L5444)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_edit_string_zero_terminated`](../../docs/core_catalog/bindings/ui.lm2#L5444):**

  ```lm2
  ui\nuklear\nk_edit_string_zero_terminated(input_arg1 input_arg2 input_buffer input_max input_arg5)
  ```

  **Implementation in header:** [nuklear.h:29230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-29230) · [LMX adapter: ui.lm2:5430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5430)

  Source: [nuklear.h:3757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3757) · [LMX adapter: ui.lm2:5430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5430) · [overview.c:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-962)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_5a2d24e97efbe45b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3757 (nuklear: nk_edit_string_zero_terminated)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3757) · [LMX adapter: ui.lm2:5430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5430)

- [`ui\nk_edit_unfocus`](../../docs/core_catalog/bindings/ui.lm2#L7993)

  **Call shape [`nk_edit_unfocus`](../../docs/core_catalog/bindings/ui.lm2#L7993):**

  ```lm2
  ui\nuklear\nk_edit_unfocus(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:29099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-29099) · [LMX adapter: ui.lm2:7952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7952)

  Source: [nuklear.h:3760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3760) · [LMX adapter: ui.lm2:7952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7952) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:7952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7952)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_6ec0df1ca23506cd).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3760 (nuklear: nk_edit_unfocus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3760) · [LMX adapter: ui.lm2:7952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7952)

- [`ui\nk_filter_ascii`](../../docs/core_catalog/bindings/ui.lm2#L2122)

  **Call shape [`nk_filter_ascii`](../../docs/core_catalog/bindings/ui.lm2#L2122):**

  ```lm2
  ui\nuklear\nk_filter_ascii(input_arg1 input_unicode)
  ```

  **Implementation in header:** [nuklear.h:28420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-28420) · [LMX adapter: ui.lm2:2114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2114)

  Source: [nuklear.h:4623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4623) · [LMX adapter: ui.lm2:2114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2114) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4601) · [LMX adapter: ui.lm2:2114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2114)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_35acb85a2aa07290).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4623 (nuklear: nk_filter_ascii)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4623) · [LMX adapter: ui.lm2:2114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2114)

- [`ui\nk_filter_binary`](../../docs/core_catalog/bindings/ui.lm2#L2129)

  **Call shape [`nk_filter_binary`](../../docs/core_catalog/bindings/ui.lm2#L2129):**

  ```lm2
  ui\nuklear\nk_filter_binary(input_arg1 input_unicode)
  ```

  **Implementation in header:** [nuklear.h:28461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-28461) · [LMX adapter: ui.lm2:2114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2114)

  Source: [nuklear.h:4628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4628) · [LMX adapter: ui.lm2:2114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2114) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4601) · [LMX adapter: ui.lm2:2114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2114)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ffcd70ada3b45eba).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4628 (nuklear: nk_filter_binary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4628) · [LMX adapter: ui.lm2:2114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2114)

- [`ui\nk_filter_decimal`](../../docs/core_catalog/bindings/ui.lm2#L2136)

  **Call shape [`nk_filter_decimal`](../../docs/core_catalog/bindings/ui.lm2#L2136):**

  ```lm2
  ui\nuklear\nk_filter_decimal(input_arg1 input_unicode)
  ```

  **Implementation in header:** [nuklear.h:28435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-28435) · [LMX adapter: ui.lm2:2114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2114)

  Source: [nuklear.h:4625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4625) · [LMX adapter: ui.lm2:2114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2114) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4601) · [LMX adapter: ui.lm2:2114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2114)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_8820e8d8ced66def).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4625 (nuklear: nk_filter_decimal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4625) · [LMX adapter: ui.lm2:2114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2114)

- [`ui\nk_filter_default`](../../docs/core_catalog/bindings/ui.lm2#L2144)

  filter function

  **Call shape [`nk_filter_default`](../../docs/core_catalog/bindings/ui.lm2#L2144):**

  ```lm2
  ui\nuklear\nk_filter_default(input_arg1 input_unicode)
  ```

  **Implementation in header:** [nuklear.h:28413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-28413) · [LMX adapter: ui.lm2:2114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2114)

  Source: [nuklear.h:4621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4621) · [LMX adapter: ui.lm2:2114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2114) · [nuklear.h:4622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4622) · [LMX adapter: ui.lm2:2114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2114)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1da694699efe3bde).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4622 (nuklear: nk_filter_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4622) · [LMX adapter: ui.lm2:2114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2114)

- [`ui\nk_filter_float`](../../docs/core_catalog/bindings/ui.lm2#L2151)

  **Call shape [`nk_filter_float`](../../docs/core_catalog/bindings/ui.lm2#L2151):**

  ```lm2
  ui\nuklear\nk_filter_float(input_arg1 input_unicode)
  ```

  **Implementation in header:** [nuklear.h:28427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-28427) · [LMX adapter: ui.lm2:2114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2114)

  Source: [nuklear.h:4624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4624) · [LMX adapter: ui.lm2:2114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2114) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4601) · [LMX adapter: ui.lm2:2114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2114)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b5f6b15bd2ddf281).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4624 (nuklear: nk_filter_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4624) · [LMX adapter: ui.lm2:2114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2114)

- [`ui\nk_filter_hex`](../../docs/core_catalog/bindings/ui.lm2#L2158)

  **Call shape [`nk_filter_hex`](../../docs/core_catalog/bindings/ui.lm2#L2158):**

  ```lm2
  ui\nuklear\nk_filter_hex(input_arg1 input_unicode)
  ```

  **Implementation in header:** [nuklear.h:28443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-28443) · [LMX adapter: ui.lm2:2114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2114)

  Source: [nuklear.h:4626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4626) · [LMX adapter: ui.lm2:2114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2114) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4601) · [LMX adapter: ui.lm2:2114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2114)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_97472ab0156ec510).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4626 (nuklear: nk_filter_hex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4626) · [LMX adapter: ui.lm2:2114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2114)

- [`ui\nk_filter_oct`](../../docs/core_catalog/bindings/ui.lm2#L2165)

  **Call shape [`nk_filter_oct`](../../docs/core_catalog/bindings/ui.lm2#L2165):**

  ```lm2
  ui\nuklear\nk_filter_oct(input_arg1 input_unicode)
  ```

  **Implementation in header:** [nuklear.h:28453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-28453) · [LMX adapter: ui.lm2:2114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2114)

  Source: [nuklear.h:4627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4627) · [LMX adapter: ui.lm2:2114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2114) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4601) · [LMX adapter: ui.lm2:2114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2114)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d96ecb81144363cc).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4627 (nuklear: nk_filter_oct)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4627) · [LMX adapter: ui.lm2:2114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2114)

- [`ui\nk_strfilter`](../../docs/core_catalog/bindings/ui.lm2#L953)

  **Call shape [`nk_strfilter`](../../docs/core_catalog/bindings/ui.lm2#L953):**

  ```lm2
  ui\nuklear\nk_strfilter(input_text input_regexp)
  ```

  **Implementation in header:** [nuklear.h:7170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-7170) · [LMX adapter: ui.lm2:947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-947)

  Source: [nuklear.h:4078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4078) · [LMX adapter: ui.lm2:947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-947) · [nuklear.h:4078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4078) · [LMX adapter: ui.lm2:947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-947)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_8f8423aaa10bef36).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4078 (nuklear: nk_strfilter)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4078) · [LMX adapter: ui.lm2:947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-947)

- [`ui\nk_textedit_cut`](../../docs/core_catalog/bindings/ui.lm2#L8276)

  **Call shape [`nk_textedit_cut`](../../docs/core_catalog/bindings/ui.lm2#L8276):**

  ```lm2
  ui\nuklear\nk_textedit_cut(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:27697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-27697) · [LMX adapter: ui.lm2:8270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8270)

  Source: [nuklear.h:4641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4641) · [LMX adapter: ui.lm2:8270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8270) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4601) · [LMX adapter: ui.lm2:8270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8270)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_7459266e6222238e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4641 (nuklear: nk_textedit_cut)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4641) · [LMX adapter: ui.lm2:8270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8270)

- [`ui\nk_textedit_delete`](../../docs/core_catalog/bindings/ui.lm2#L7385)

  **Call shape [`nk_textedit_delete`](../../docs/core_catalog/bindings/ui.lm2#L7385):**

  ```lm2
  ui\nuklear\nk_textedit_delete(input_arg1 input_where input_len)
  ```

  **Implementation in header:** [nuklear.h:27584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-27584) · [LMX adapter: ui.lm2:7377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7377)

  Source: [nuklear.h:4638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4638) · [LMX adapter: ui.lm2:7377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7377) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4601) · [LMX adapter: ui.lm2:7377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7377)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_27c184e6037e4752).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4638 (nuklear: nk_textedit_delete)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4638) · [LMX adapter: ui.lm2:7377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7377)

- [`ui\nk_textedit_delete_selection`](../../docs/core_catalog/bindings/ui.lm2#L8285)

  **Call shape [`nk_textedit_delete_selection`](../../docs/core_catalog/bindings/ui.lm2#L8285):**

  ```lm2
  ui\nuklear\nk_textedit_delete_selection(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:27592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-27592) · [LMX adapter: ui.lm2:8280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8280)

  Source: [nuklear.h:4639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4639) · [LMX adapter: ui.lm2:8280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8280) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4601) · [LMX adapter: ui.lm2:8280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8280)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_6a3c12cecb190f31).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4639 (nuklear: nk_textedit_delete_selection)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4639) · [LMX adapter: ui.lm2:8280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8280)

- [`ui\nk_textedit_free`](../../docs/core_catalog/bindings/ui.lm2#L8291)

  **Call shape [`nk_textedit_free`](../../docs/core_catalog/bindings/ui.lm2#L8291):**

  ```lm2
  ui\nuklear\nk_textedit_free(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:28396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-28396) · [LMX adapter: ui.lm2:8280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8280)

  Source: [nuklear.h:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4636) · [LMX adapter: ui.lm2:8280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8280) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4601) · [LMX adapter: ui.lm2:8280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8280)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_291d19503322b363).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4636 (nuklear: nk_textedit_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4636) · [LMX adapter: ui.lm2:8280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8280)

- [`ui\nk_textedit_init`](../../docs/core_catalog/bindings/ui.lm2#L7414)

  **Call shape [`nk_textedit_init`](../../docs/core_catalog/bindings/ui.lm2#L7414):**

  ```lm2
  ui\nuklear\nk_textedit_init(input_arg1 input_arg2 input_size)
  ```

  **Implementation in header:** [nuklear.h:28368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-28368) · [LMX adapter: ui.lm2:7404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7404)

  Source: [nuklear.h:4634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4634) · [LMX adapter: ui.lm2:7404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7404) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4601) · [LMX adapter: ui.lm2:7404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7404)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ce9959ff7819d8ef).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4634 (nuklear: nk_textedit_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4634) · [LMX adapter: ui.lm2:7404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7404)

- [`ui\nk_textedit_init_default`](../../docs/core_catalog/bindings/ui.lm2#L8298)

  text editor

  **Call shape [`nk_textedit_init_default`](../../docs/core_catalog/bindings/ui.lm2#L8298):**

  ```lm2
  ui\nuklear\nk_textedit_init_default(input_arg1)
  ```

  <a id="worked-capi_7cf94e8ea44d964d"></a>
  **LMX example · `nk_textedit_init_default`**

  Call `nk_textedit_init_default` only after a settings change.

  ```lm2
  if: settingsChanged
      ui\nuklear\nk_textedit_init_default(inputStructNkTextEdit1)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  **Implementation in header:** [nuklear.h:28379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-28379) · [LMX adapter: ui.lm2:8280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8280)

  Source: [nuklear.h:4630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4630) · [LMX adapter: ui.lm2:8280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8280) · [nuklear.h:4632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4632) · [LMX adapter: ui.lm2:8280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8280)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_7cf94e8ea44d964d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4632 (nuklear: nk_textedit_init_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4632) · [LMX adapter: ui.lm2:8280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8280)

- [`ui\nk_textedit_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L7399)

  **Call shape [`nk_textedit_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L7399):**

  ```lm2
  ui\nuklear\nk_textedit_init_fixed(input_arg1 input_memory input_size)
  ```

  **Implementation in header:** [nuklear.h:28358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-28358) · [LMX adapter: ui.lm2:7390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7390)

  Source: [nuklear.h:4635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4635) · [LMX adapter: ui.lm2:7390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7390) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4601) · [LMX adapter: ui.lm2:7390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7390)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_f7938f3c7cf151cb).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4635 (nuklear: nk_textedit_init_fixed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4635) · [LMX adapter: ui.lm2:7390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7390)

- [`ui\nk_textedit_paste`](../../docs/core_catalog/bindings/ui.lm2#L7359)

  **Call shape [`nk_textedit_paste`](../../docs/core_catalog/bindings/ui.lm2#L7359):**

  ```lm2
  ui\nuklear\nk_textedit_paste(input_arg1 input_arg2 input_len)
  ```

  **Implementation in header:** [nuklear.h:27710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-27710) · [LMX adapter: ui.lm2:7349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7349)

  Source: [nuklear.h:4642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4642) · [LMX adapter: ui.lm2:7349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7349) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4601) · [LMX adapter: ui.lm2:7349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7349)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a87f1069cd500e57).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4642 (nuklear: nk_textedit_paste)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4642) · [LMX adapter: ui.lm2:7349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7349)

- [`ui\nk_textedit_redo`](../../docs/core_catalog/bindings/ui.lm2#L8304)

  **Call shape [`nk_textedit_redo`](../../docs/core_catalog/bindings/ui.lm2#L8304):**

  ```lm2
  ui\nuklear\nk_textedit_redo(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:28263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-28263) · [LMX adapter: ui.lm2:8280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8280)

  Source: [nuklear.h:4644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4644) · [LMX adapter: ui.lm2:8280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8280) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4601) · [LMX adapter: ui.lm2:8280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8280)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_96817f3ca103294e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4644 (nuklear: nk_textedit_redo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4644) · [LMX adapter: ui.lm2:8280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8280)

- [`ui\nk_textedit_select_all`](../../docs/core_catalog/bindings/ui.lm2#L8310)

  **Call shape [`nk_textedit_select_all`](../../docs/core_catalog/bindings/ui.lm2#L8310):**

  ```lm2
  ui\nuklear\nk_textedit_select_all(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:28389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-28389) · [LMX adapter: ui.lm2:8280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8280)

  Source: [nuklear.h:4640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4640) · [LMX adapter: ui.lm2:8280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8280) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4601) · [LMX adapter: ui.lm2:8280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8280)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_701196cbfd3ace0e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4640 (nuklear: nk_textedit_select_all)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4640) · [LMX adapter: ui.lm2:8280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8280)

- [`ui\nk_textedit_text`](../../docs/core_catalog/bindings/ui.lm2#L7372)

  **Call shape [`nk_textedit_text`](../../docs/core_catalog/bindings/ui.lm2#L7372):**

  ```lm2
  ui\nuklear\nk_textedit_text(input_arg1 input_arg2 input_total_len)
  ```

  **Implementation in header:** [nuklear.h:27735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-27735) · [LMX adapter: ui.lm2:7363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7363)

  Source: [nuklear.h:4637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4637) · [LMX adapter: ui.lm2:7363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7363) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4601) · [LMX adapter: ui.lm2:7363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7363)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_0c53efc7a041b69c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4637 (nuklear: nk_textedit_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4637) · [LMX adapter: ui.lm2:7363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7363)

- [`ui\nk_textedit_undo`](../../docs/core_catalog/bindings/ui.lm2#L8316)

  **Call shape [`nk_textedit_undo`](../../docs/core_catalog/bindings/ui.lm2#L8316):**

  ```lm2
  ui\nuklear\nk_textedit_undo(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:28196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-28196) · [LMX adapter: ui.lm2:8280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8280)

  Source: [nuklear.h:4643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4643) · [LMX adapter: ui.lm2:8280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8280) · [nuklear.h:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4601) · [LMX adapter: ui.lm2:8280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8280)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_c56a09053f5761ed).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4643 (nuklear: nk_textedit_undo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4643) · [LMX adapter: ui.lm2:8280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8280)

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

- [`ui\mu_label`](../../docs/core_catalog/bindings/ui.lm2#L92)

  **Call shape [`mu_label`](../../docs/core_catalog/bindings/ui.lm2#L92):**

  ```lm2
  ui\microui\mu_label(input_ctx input_text)
  ```

  **C implementation:** [microui.c:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-727)

  Source: [microui.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-278) · [LMX adapter: ui.lm2:80](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-80)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_7d8e27ce63444cab).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:278 (microui: mu_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-278) · [LMX adapter: ui.lm2:80](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-80)

- [`ui\mu_text`](../../docs/core_catalog/bindings/ui.lm2#L98)

  **Call shape [`mu_text`](../../docs/core_catalog/bindings/ui.lm2#L98):**

  ```lm2
  ui\microui\mu_text(input_ctx input_text)
  ```

  <a id="worked-capi_e5782e156d4eac67"></a>
  **LMX example · `mu_text`**

  Count calls to `mu_text` while processing the next item.

  ```lm2
  if: hasItem
      ui\microui\mu_text(ctx text)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **C implementation:** [microui.c:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-701)

  Source: [microui.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-277) · [LMX adapter: ui.lm2:80](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-80)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_e5782e156d4eac67).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:277 (microui: mu_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-277) · [LMX adapter: ui.lm2:80](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-80)

- [`ui\nk_label`](../../docs/core_catalog/bindings/ui.lm2#L3839)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_label`](../../docs/core_catalog/bindings/ui.lm2#L3839):**

  ```lm2
  ui\nuklear\nk_label(input_arg1 input_arg2 input_align)
  ```

  **Implementation in header:** [nuklear.h:24333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24333) · [LMX adapter: ui.lm2:3830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3830)

  Source: [nuklear.h:3360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3360) · [LMX adapter: ui.lm2:3830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3830) · [overview.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-128)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_cf9b8cffa70c7e72).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3360 (nuklear: nk_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3360) · [LMX adapter: ui.lm2:3830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3830)

- [`ui\nk_label_colored`](../../docs/core_catalog/bindings/ui.lm2#L3995)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_label_colored`](../../docs/core_catalog/bindings/ui.lm2#L3995):**

  ```lm2
  ui\nuklear\nk_label_colored(input_arg1 input_arg2 input_align input_arg4)
  ```

  **Implementation in header:** [nuklear.h:24338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24338) · [LMX adapter: ui.lm2:3984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3984)

  Source: [nuklear.h:3361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3361) · [LMX adapter: ui.lm2:3984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3984) · [overview.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-183)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_3a2555cb527745af).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3361 (nuklear: nk_label_colored)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3361) · [LMX adapter: ui.lm2:3984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3984)

- [`ui\nk_label_colored_wrap`](../../docs/core_catalog/bindings/ui.lm2#L4182)

  **Call shape [`nk_label_colored_wrap`](../../docs/core_catalog/bindings/ui.lm2#L4182):**

  ```lm2
  ui\nuklear\nk_label_colored_wrap(input_arg1 input_arg2 input_arg3)
  ```

  **Implementation in header:** [nuklear.h:24349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24349) · [LMX adapter: ui.lm2:4173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4173)

  Source: [nuklear.h:3363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3363) · [LMX adapter: ui.lm2:4173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4173) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:4173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4173)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a896947815831ed7).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3363 (nuklear: nk_label_colored_wrap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3363) · [LMX adapter: ui.lm2:4173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4173)

- [`ui\nk_label_wrap`](../../docs/core_catalog/bindings/ui.lm2#L2802)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_label_wrap`](../../docs/core_catalog/bindings/ui.lm2#L2802):**

  ```lm2
  ui\nuklear\nk_label_wrap(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:24344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24344) · [LMX adapter: ui.lm2:2795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2795)

  Source: [nuklear.h:3362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3362) · [LMX adapter: ui.lm2:2795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2795) · [overview.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-188)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_07e12c9c4381649b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3362 (nuklear: nk_label_wrap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3362) · [LMX adapter: ui.lm2:2795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2795)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Implementation in header:** [nuklear.h:24228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24228) · [LMX description: graphics_nuklear.lmx:630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=en#line-630)

  Source: [nuklear.h:3367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3367) · [LMX description: graphics_nuklear.lmx:630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=en#line-630) · [overview.c:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-296)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_45c7b63a64550282).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3367 (nuklear: nk_labelf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3367) · [LMX description: graphics_nuklear.lmx:630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=en#line-630)

- [`ui\nk_labelf_colored`](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_57ace5f7d5ee8060)

  **Call form `nk_labelf_colored`:** variadic arguments require a finite typed specialization

  **Implementation in header:** [nuklear.h:24210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24210) · [LMX description: graphics_nuklear.lmx:631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=en#line-631)

  Source: [nuklear.h:3368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3368) · [LMX description: graphics_nuklear.lmx:631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=en#line-631) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX description: graphics_nuklear.lmx:631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=en#line-631)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_57ace5f7d5ee8060).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3368 (nuklear: nk_labelf_colored)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3368) · [LMX description: graphics_nuklear.lmx:631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=en#line-631)

- [`ui\nk_labelf_colored_wrap`](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_76391607b4a98198)

  **Call form `nk_labelf_colored_wrap`:** variadic arguments require a finite typed specialization

  **Implementation in header:** [nuklear.h:24219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24219) · [LMX description: graphics_nuklear.lmx:632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=en#line-632)

  Source: [nuklear.h:3370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3370) · [LMX description: graphics_nuklear.lmx:632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=en#line-632) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX description: graphics_nuklear.lmx:632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=en#line-632)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_76391607b4a98198).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3370 (nuklear: nk_labelf_colored_wrap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3370) · [LMX description: graphics_nuklear.lmx:632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=en#line-632)

- [`ui\nk_labelf_wrap`](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_63eaa9e53fa9bfee)

  **Call form `nk_labelf_wrap`:** variadic arguments require a finite typed specialization

  **Implementation in header:** [nuklear.h:24236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24236) · [LMX description: graphics_nuklear.lmx:633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=en#line-633)

  Source: [nuklear.h:3369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3369) · [LMX description: graphics_nuklear.lmx:633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=en#line-633) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX description: graphics_nuklear.lmx:633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=en#line-633)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_63eaa9e53fa9bfee).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3369 (nuklear: nk_labelf_wrap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3369) · [LMX description: graphics_nuklear.lmx:633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=en#line-633)

- [`ui\nk_labelfv`](../../docs/core_catalog/bindings/ui.lm2#L5425)

  **Call shape [`nk_labelfv`](../../docs/core_catalog/bindings/ui.lm2#L5425):**

  ```lm2
  ui\nuklear\nk_labelfv(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Implementation in header:** [nuklear.h:24262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24262) · [LMX adapter: ui.lm2:5414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5414)

  Source: [nuklear.h:3371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3371) · [LMX adapter: ui.lm2:5414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5414) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:5414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5414)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1ca64723801b2bc0).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3371 (nuklear: nk_labelfv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3371) · [LMX adapter: ui.lm2:5414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5414)

- [`ui\nk_labelfv_colored`](../../docs/core_catalog/bindings/ui.lm2#L5501)

  **Call shape [`nk_labelfv_colored`](../../docs/core_catalog/bindings/ui.lm2#L5501):**

  ```lm2
  ui\nuklear\nk_labelfv_colored(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **Implementation in header:** [nuklear.h:24244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24244) · [LMX adapter: ui.lm2:5488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5488)

  Source: [nuklear.h:3372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3372) · [LMX adapter: ui.lm2:5488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5488) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:5488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5488)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_9543c4f00706c5f4).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3372 (nuklear: nk_labelfv_colored)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3372) · [LMX adapter: ui.lm2:5488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5488)

- [`ui\nk_labelfv_colored_wrap`](../../docs/core_catalog/bindings/ui.lm2#L6177)

  **Call shape [`nk_labelfv_colored_wrap`](../../docs/core_catalog/bindings/ui.lm2#L6177):**

  ```lm2
  ui\nuklear\nk_labelfv_colored_wrap(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Implementation in header:** [nuklear.h:24253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24253) · [LMX adapter: ui.lm2:6166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6166)

  Source: [nuklear.h:3374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3374) · [LMX adapter: ui.lm2:6166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6166) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:6166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6166)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_3d2d53c19fab1b17).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3374 (nuklear: nk_labelfv_colored_wrap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3374) · [LMX adapter: ui.lm2:6166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6166)

- [`ui\nk_labelfv_wrap`](../../docs/core_catalog/bindings/ui.lm2#L5599)

  **Call shape [`nk_labelfv_wrap`](../../docs/core_catalog/bindings/ui.lm2#L5599):**

  ```lm2
  ui\nuklear\nk_labelfv_wrap(input_arg1 input_arg2 input_arg3)
  ```

  **Implementation in header:** [nuklear.h:24270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24270) · [LMX adapter: ui.lm2:5590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5590)

  Source: [nuklear.h:3373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3373) · [LMX adapter: ui.lm2:5590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5590) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:5590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5590)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_8afa410dc11140a2).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3373 (nuklear: nk_labelfv_wrap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3373) · [LMX adapter: ui.lm2:5590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5590)

- [`ui\nk_link_label`](../../docs/core_catalog/bindings/ui.lm2#L3875)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_link_label`](../../docs/core_catalog/bindings/ui.lm2#L3875):**

  ```lm2
  ui\nuklear\nk_link_label(input_arg1 input_title input_align)
  ```

  **Implementation in header:** [nuklear.h:24544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24544) · [LMX adapter: ui.lm2:3865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3865)

  Source: [nuklear.h:3389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3389) · [LMX adapter: ui.lm2:3865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3865) · [overview.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-197)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_568dfb5b2c633ded).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3389 (nuklear: nk_link_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3389) · [LMX adapter: ui.lm2:3865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3865)

- [`ui\nk_link_label_colored`](../../docs/core_catalog/bindings/ui.lm2#L4011)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_link_label_colored`](../../docs/core_catalog/bindings/ui.lm2#L4011):**

  ```lm2
  ui\nuklear\nk_link_label_colored(input_arg1 input_title input_align input_arg4)
  ```

  **Implementation in header:** [nuklear.h:24603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24603) · [LMX adapter: ui.lm2:3999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3999)

  Source: [nuklear.h:3399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3399) · [LMX adapter: ui.lm2:3999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3999) · [overview.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-203)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_7ec7098709a3eb58).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3399 (nuklear: nk_link_label_colored)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3399) · [LMX adapter: ui.lm2:3999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3999)

- [`ui\nk_link_label_styled`](../../docs/core_catalog/bindings/ui.lm2#L5877)

  **Call shape [`nk_link_label_styled`](../../docs/core_catalog/bindings/ui.lm2#L5877):**

  ```lm2
  ui\nuklear\nk_link_label_styled(input_arg1 input_arg2 input_title input_align)
  ```

  **Implementation in header:** [nuklear.h:24538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24538) · [LMX adapter: ui.lm2:5865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5865)

  Source: [nuklear.h:3391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3391) · [LMX adapter: ui.lm2:5865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5865) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:5865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5865)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_fe74c865ea6def95).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3391 (nuklear: nk_link_label_styled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3391) · [LMX adapter: ui.lm2:5865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5865)

- [`ui\nk_link_text`](../../docs/core_catalog/bindings/ui.lm2#L3406)

  **Call shape [`nk_link_text`](../../docs/core_catalog/bindings/ui.lm2#L3406):**

  ```lm2
  ui\nuklear\nk_link_text(input_arg1 input_title input_len input_align)
  ```

  **Implementation in header:** [nuklear.h:24531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24531) · [LMX adapter: ui.lm2:3394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3394)

  Source: [nuklear.h:3388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3388) · [LMX adapter: ui.lm2:3394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3394) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3394)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_94c50a73d82209bf).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3388 (nuklear: nk_link_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3388) · [LMX adapter: ui.lm2:3394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3394)

- [`ui\nk_link_text_colored`](../../docs/core_catalog/bindings/ui.lm2#L3538)

  **Call shape [`nk_link_text_colored`](../../docs/core_catalog/bindings/ui.lm2#L3538):**

  ```lm2
  ui\nuklear\nk_link_text_colored(input_arg1 input_title input_len input_align input_arg5)
  ```

  **Implementation in header:** [nuklear.h:24590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24590) · [LMX adapter: ui.lm2:3524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3524)

  Source: [nuklear.h:3398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3398) · [LMX adapter: ui.lm2:3524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3524) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3524)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_5344749a54a2ff5e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3398 (nuklear: nk_link_text_colored)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3398) · [LMX adapter: ui.lm2:3524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3524)

- [`ui\nk_link_text_styled`](../../docs/core_catalog/bindings/ui.lm2#L5860)

  **Call shape [`nk_link_text_styled`](../../docs/core_catalog/bindings/ui.lm2#L5860):**

  ```lm2
  ui\nuklear\nk_link_text_styled(input_arg1 input_arg2 input_title input_len input_align)
  ```

  **Implementation in header:** [nuklear.h:24505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24505) · [LMX adapter: ui.lm2:5846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5846)

  Source: [nuklear.h:3390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3390) · [LMX adapter: ui.lm2:5846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5846) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:5846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5846)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1be9400aaee9ee4c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3390 (nuklear: nk_link_text_styled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3390) · [LMX adapter: ui.lm2:5846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5846)

- [`ui\nk_text`](../../docs/core_catalog/bindings/ui.lm2#L3390)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_text`](../../docs/core_catalog/bindings/ui.lm2#L3390):**

  ```lm2
  ui\nuklear\nk_text(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Implementation in header:** [nuklear.h:24319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24319) · [LMX adapter: ui.lm2:3379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3379)

  Source: [nuklear.h:3356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3356) · [LMX adapter: ui.lm2:3379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3379) · [overview.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-185)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e17645f86d713037).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3356 (nuklear: nk_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3356) · [LMX adapter: ui.lm2:3379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3379)

- [`ui\nk_text_colored`](../../docs/core_catalog/bindings/ui.lm2#L3520)

  **Call shape [`nk_text_colored`](../../docs/core_catalog/bindings/ui.lm2#L3520):**

  ```lm2
  ui\nuklear\nk_text_colored(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **Implementation in header:** [nuklear.h:24155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24155) · [LMX adapter: ui.lm2:3507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3507)

  Source: [nuklear.h:3357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3357) · [LMX adapter: ui.lm2:3507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3507) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3507)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_fd7a20de933e7e34).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3357 (nuklear: nk_text_colored)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3357) · [LMX adapter: ui.lm2:3507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3507)

- [`ui\nk_text_wrap`](../../docs/core_catalog/bindings/ui.lm2#L3154)

  **Call shape [`nk_text_wrap`](../../docs/core_catalog/bindings/ui.lm2#L3154):**

  ```lm2
  ui\nuklear\nk_text_wrap(input_arg1 input_arg2 input_arg3)
  ```

  **Implementation in header:** [nuklear.h:24326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24326) · [LMX adapter: ui.lm2:3145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3145)

  Source: [nuklear.h:3358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3358) · [LMX adapter: ui.lm2:3145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3145) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3145)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_14949e21f7607f62).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3358 (nuklear: nk_text_wrap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3358) · [LMX adapter: ui.lm2:3145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3145)

- [`ui\nk_text_wrap_colored`](../../docs/core_catalog/bindings/ui.lm2#L3716)

  **Call shape [`nk_text_wrap_colored`](../../docs/core_catalog/bindings/ui.lm2#L3716):**

  ```lm2
  ui\nuklear\nk_text_wrap_colored(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Implementation in header:** [nuklear.h:24182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24182) · [LMX adapter: ui.lm2:3705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3705)

  Source: [nuklear.h:3359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3359) · [LMX adapter: ui.lm2:3705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3705) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3705)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d696245e1dd2d5bd).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3359 (nuklear: nk_text_wrap_colored)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3359) · [LMX adapter: ui.lm2:3705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3705)

### Buttons and toggles

A button reports activation, while a toggle edits selection state.

| Arguments | Purpose and use |
| --- | --- |
| `arg1` (`ctx`), `ctx` | The current UI context. |
| `title`, `len`, `arg2` (`label`), `arg2` (`text`), `arg3` (`len`), `label`, `text`, `arg2` (`str`) | Button/toggle text; text forms take len bytes, while label forms take a NUL-terminated string. |
| `arg2` (`style`), `widget_alignment`, `text_alignment`, `align` | The style description and separate alignment of the widget and its text. |
| `flags`, `value`, `active`, `active` (`is_active`), `is_active` | Check/option/select takes the current state by value and returns the result. Checkbox/radio/selectable takes a pointer and updates state in place. For *_flags, flags is the flag set and value is the affected bitmask. |

- [`ui\nk_button_label`](../../docs/core_catalog/bindings/ui.lm2#L2821)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_button_label`](../../docs/core_catalog/bindings/ui.lm2#L2821):**

  ```lm2
  ui\nuklear\nk_button_label(input_arg1 input_title)
  ```

  **Implementation in header:** [nuklear.h:25415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25415) · [LMX adapter: ui.lm2:2813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2813)

  Source: [nuklear.h:3406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3406) · [LMX adapter: ui.lm2:2813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2813) · [calculator.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcalculator.c&lang=en#line-27)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_5540182530b783ad).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3406 (nuklear: nk_button_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3406) · [LMX adapter: ui.lm2:2813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2813)

- [`ui\nk_button_label_styled`](../../docs/core_catalog/bindings/ui.lm2#L5705)

  **Call shape [`nk_button_label_styled`](../../docs/core_catalog/bindings/ui.lm2#L5705):**

  ```lm2
  ui\nuklear\nk_button_label_styled(input_arg1 input_arg2 input_title)
  ```

  **Implementation in header:** [nuklear.h:25410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25410) · [LMX adapter: ui.lm2:5694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5694)

  Source: [nuklear.h:3415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3415) · [LMX adapter: ui.lm2:5694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5694) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:5694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5694)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_8a49bda552f27b8d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3415 (nuklear: nk_button_label_styled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3415) · [LMX adapter: ui.lm2:5694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5694)

- [`ui\nk_button_text`](../../docs/core_catalog/bindings/ui.lm2#L3189)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_button_text`](../../docs/core_catalog/bindings/ui.lm2#L3189):**

  ```lm2
  ui\nuklear\nk_button_text(input_arg1 input_title input_len)
  ```

  **Implementation in header:** [nuklear.h:25404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25404) · [LMX adapter: ui.lm2:3179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3179)

  Source: [nuklear.h:3405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3405) · [LMX adapter: ui.lm2:3179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3179) · [calculator.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcalculator.c&lang=en#line-35)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_2d0fbf4f5f440f9f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3405 (nuklear: nk_button_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3405) · [LMX adapter: ui.lm2:3179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3179)

- [`ui\nk_button_text_styled`](../../docs/core_catalog/bindings/ui.lm2#L5723)

  **Call shape [`nk_button_text_styled`](../../docs/core_catalog/bindings/ui.lm2#L5723):**

  ```lm2
  ui\nuklear\nk_button_text_styled(input_arg1 input_arg2 input_title input_len)
  ```

  **Implementation in header:** [nuklear.h:25377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25377) · [LMX adapter: ui.lm2:5710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5710)

  Source: [nuklear.h:3414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3414) · [LMX adapter: ui.lm2:5710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5710) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:5710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5710)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d097665d9fa6207d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3414 (nuklear: nk_button_text_styled)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3414) · [LMX adapter: ui.lm2:5710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5710)

- [`ui\nk_check_flags_label`](../../docs/core_catalog/bindings/ui.lm2#L4404)

  **Call shape [`nk_check_flags_label`](../../docs/core_catalog/bindings/ui.lm2#L4404):**

  ```lm2
  ui\nuklear\nk_check_flags_label(input_arg1 input_arg2 input_flags input_value)
  ```

  **Implementation in header:** [nuklear.h:25928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25928) · [LMX adapter: ui.lm2:4393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4393)

  Source: [nuklear.h:3433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3433) · [LMX adapter: ui.lm2:4393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4393) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:4393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4393)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_2e0764138e52335d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3433 (nuklear: nk_check_flags_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3433) · [LMX adapter: ui.lm2:4393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4393)

- [`ui\nk_check_flags_text`](../../docs/core_catalog/bindings/ui.lm2#L3771)

  **Call shape [`nk_check_flags_text`](../../docs/core_catalog/bindings/ui.lm2#L3771):**

  ```lm2
  ui\nuklear\nk_check_flags_text(input_arg1 input_arg2 input_arg3 input_flags input_value)
  ```

  **Implementation in header:** [nuklear.h:25869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25869) · [LMX adapter: ui.lm2:3758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3758)

  Source: [nuklear.h:3434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3434) · [LMX adapter: ui.lm2:3758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3758) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3758)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_5033fc37e8d775d8).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3434 (nuklear: nk_check_flags_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3434) · [LMX adapter: ui.lm2:3758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3758)

- [`ui\nk_check_label`](../../docs/core_catalog/bindings/ui.lm2#L3786)

  **Call shape [`nk_check_label`](../../docs/core_catalog/bindings/ui.lm2#L3786):**

  ```lm2
  ui\nuklear\nk_check_label(input_arg1 input_arg2 input_active)
  ```

  <a id="worked-capi_b6445d88bd15ac1c"></a>
  **LMX example · `nk_check_label`**

  Record the answer from `nk_check_label` and count true results.

  ```lm2
  matches :int 0
  flag :ui\nuklear\nk_bool ui\nuklear\nk_check_label(inputStructNkContext1 inputCharPtr2 active)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **Implementation in header:** [nuklear.h:25924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25924) · [LMX adapter: ui.lm2:3776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3776)

  Source: [nuklear.h:3430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3430) · [LMX adapter: ui.lm2:3776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3776) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3776)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b6445d88bd15ac1c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3430 (nuklear: nk_check_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3430) · [LMX adapter: ui.lm2:3776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3776)

- [`ui\nk_check_text`](../../docs/core_catalog/bindings/ui.lm2#L3286)

  **Call shape [`nk_check_text`](../../docs/core_catalog/bindings/ui.lm2#L3286):**

  ```lm2
  ui\nuklear\nk_check_text(input_arg1 input_arg2 input_arg3 input_active)
  ```

  **Implementation in header:** [nuklear.h:25813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25813) · [LMX adapter: ui.lm2:3274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3274)

  Source: [nuklear.h:3431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3431) · [LMX adapter: ui.lm2:3274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3274) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3274)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_93f7f980e8f45c5d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3431 (nuklear: nk_check_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3431) · [LMX adapter: ui.lm2:3274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3274)

- [`ui\nk_check_text_align`](../../docs/core_catalog/bindings/ui.lm2#L3315)

  **Call shape [`nk_check_text_align`](../../docs/core_catalog/bindings/ui.lm2#L3315):**

  ```lm2
  ui\nuklear\nk_check_text_align(input_arg1 input_arg2 input_arg3 input_active input_widget_alignment input_text_alignment)
  ```

  **Implementation in header:** [nuklear.h:25841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25841) · [LMX adapter: ui.lm2:3300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3300)

  Source: [nuklear.h:3432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3432) · [LMX adapter: ui.lm2:3300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3300) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3300)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_0805e5b5f48be561).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3432 (nuklear: nk_check_text_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3432) · [LMX adapter: ui.lm2:3300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3300)

- [`ui\nk_checkbox_flags_label`](../../docs/core_catalog/bindings/ui.lm2#L4168)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_checkbox_flags_label`](../../docs/core_catalog/bindings/ui.lm2#L4168):**

  ```lm2
  ui\nuklear\nk_checkbox_flags_label(input_arg1 input_arg2 input_flags input_value)
  ```

  **Implementation in header:** [nuklear.h:25941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25941) · [LMX adapter: ui.lm2:4156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4156)

  Source: [nuklear.h:3439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3439) · [LMX adapter: ui.lm2:4156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4156) · [overview.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-153)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_18f1794e22b038e3).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3439 (nuklear: nk_checkbox_flags_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3439) · [LMX adapter: ui.lm2:4156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4156)

- [`ui\nk_checkbox_flags_text`](../../docs/core_catalog/bindings/ui.lm2#L3700)

  **Call shape [`nk_checkbox_flags_text`](../../docs/core_catalog/bindings/ui.lm2#L3700):**

  ```lm2
  ui\nuklear\nk_checkbox_flags_text(input_arg1 input_arg2 input_arg3 input_flags input_value)
  ```

  **Implementation in header:** [nuklear.h:25907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25907) · [LMX adapter: ui.lm2:3686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3686)

  Source: [nuklear.h:3440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3440) · [LMX adapter: ui.lm2:3686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3686) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3686)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ee71eed95c34f7af).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3440 (nuklear: nk_checkbox_flags_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3440) · [LMX adapter: ui.lm2:3686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3686)

- [`ui\nk_checkbox_label`](../../docs/core_catalog/bindings/ui.lm2#L4100)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_checkbox_label`](../../docs/core_catalog/bindings/ui.lm2#L4100):**

  ```lm2
  ui\nuklear\nk_checkbox_label(input_arg1 input_arg2 input_active)
  ```

  **Implementation in header:** [nuklear.h:25933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25933) · [LMX adapter: ui.lm2:4090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4090)

  Source: [nuklear.h:3435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3435) · [LMX adapter: ui.lm2:4090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4090) · [overview.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-58)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e2b46fb10d451634).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3435 (nuklear: nk_checkbox_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3435) · [LMX adapter: ui.lm2:4090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4090)

- [`ui\nk_checkbox_label_align`](../../docs/core_catalog/bindings/ui.lm2#L4125)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_checkbox_label_align`](../../docs/core_catalog/bindings/ui.lm2#L4125):**

  ```lm2
  ui\nuklear\nk_checkbox_label_align(input_ctx input_label input_active input_widget_alignment input_text_alignment)
  ```

  **Implementation in header:** [nuklear.h:25937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25937) · [LMX adapter: ui.lm2:4113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4113)

  Source: [nuklear.h:3436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3436) · [LMX adapter: ui.lm2:4113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4113) · [overview.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-281)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b5907a8a2eddd3d4).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3436 (nuklear: nk_checkbox_label_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3436) · [LMX adapter: ui.lm2:4113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4113)

- [`ui\nk_checkbox_text`](../../docs/core_catalog/bindings/ui.lm2#L3643)

  **Call shape [`nk_checkbox_text`](../../docs/core_catalog/bindings/ui.lm2#L3643):**

  ```lm2
  ui\nuklear\nk_checkbox_text(input_arg1 input_arg2 input_arg3 input_active)
  ```

  **Implementation in header:** [nuklear.h:25883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25883) · [LMX adapter: ui.lm2:3631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3631)

  Source: [nuklear.h:3437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3437) · [LMX adapter: ui.lm2:3631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3631) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3631)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_294c93c0a03b23e7).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3437 (nuklear: nk_checkbox_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3437) · [LMX adapter: ui.lm2:3631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3631)

- [`ui\nk_checkbox_text_align`](../../docs/core_catalog/bindings/ui.lm2#L3671)

  **Call shape [`nk_checkbox_text_align`](../../docs/core_catalog/bindings/ui.lm2#L3671):**

  ```lm2
  ui\nuklear\nk_checkbox_text_align(input_ctx input_text input_len input_active input_widget_alignment input_text_alignment)
  ```

  **Implementation in header:** [nuklear.h:25895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25895) · [LMX adapter: ui.lm2:3657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3657)

  Source: [nuklear.h:3438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3438) · [LMX adapter: ui.lm2:3657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3657) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3657)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_49ece4d902450412).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3438 (nuklear: nk_checkbox_text_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3438) · [LMX adapter: ui.lm2:3657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3657)

- [`ui\nk_option_label`](../../docs/core_catalog/bindings/ui.lm2#L3794)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_option_label`](../../docs/core_catalog/bindings/ui.lm2#L3794):**

  ```lm2
  ui\nuklear\nk_option_label(input_arg1 input_arg2 input_active)
  ```

  **Implementation in header:** [nuklear.h:26032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-26032) · [LMX adapter: ui.lm2:3776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3776)

  Source: [nuklear.h:3450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3450) · [LMX adapter: ui.lm2:3776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3776) · [overview.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-286)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_dd3a8455263e0a03).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3450 (nuklear: nk_option_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3450) · [LMX adapter: ui.lm2:3776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3776)

- [`ui\nk_option_label_align`](../../docs/core_catalog/bindings/ui.lm2#L3811)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_option_label_align`](../../docs/core_catalog/bindings/ui.lm2#L3811):**

  ```lm2
  ui\nuklear\nk_option_label_align(input_ctx input_label input_active input_widget_alignment input_text_alignment)
  ```

  **Implementation in header:** [nuklear.h:26037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-26037) · [LMX adapter: ui.lm2:3799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3799)

  Source: [nuklear.h:3451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3451) · [LMX adapter: ui.lm2:3799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3799) · [overview.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-291)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_131e5afb640fe035).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3451 (nuklear: nk_option_label_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3451) · [LMX adapter: ui.lm2:3799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3799)

- [`ui\nk_option_text`](../../docs/core_catalog/bindings/ui.lm2#L3295)

  **Call shape [`nk_option_text`](../../docs/core_catalog/bindings/ui.lm2#L3295):**

  ```lm2
  ui\nuklear\nk_option_text(input_arg1 input_arg2 input_arg3 input_active)
  ```

  **Implementation in header:** [nuklear.h:25952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25952) · [LMX adapter: ui.lm2:3274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3274)

  Source: [nuklear.h:3452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3452) · [LMX adapter: ui.lm2:3274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3274) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3274)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_6664d30f4a28e96e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3452 (nuklear: nk_option_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3452) · [LMX adapter: ui.lm2:3274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3274)

- [`ui\nk_option_text_align`](../../docs/core_catalog/bindings/ui.lm2#L3333)

  **Call shape [`nk_option_text_align`](../../docs/core_catalog/bindings/ui.lm2#L3333):**

  ```lm2
  ui\nuklear\nk_option_text_align(input_ctx input_text input_len input_is_active input_widget_alignment input_text_alignment)
  ```

  **Implementation in header:** [nuklear.h:25980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25980) · [LMX adapter: ui.lm2:3319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3319)

  Source: [nuklear.h:3453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3453) · [LMX adapter: ui.lm2:3319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3319) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3319)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_7ddaa50ab77d856a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3453 (nuklear: nk_option_text_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3453) · [LMX adapter: ui.lm2:3319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3319)

- [`ui\nk_radio_label`](../../docs/core_catalog/bindings/ui.lm2#L4108)

  **Call shape [`nk_radio_label`](../../docs/core_catalog/bindings/ui.lm2#L4108):**

  ```lm2
  ui\nuklear\nk_radio_label(input_arg1 input_arg2 input_active)
  ```

  **Implementation in header:** [nuklear.h:26042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-26042) · [LMX adapter: ui.lm2:4090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4090)

  Source: [nuklear.h:3446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3446) · [LMX adapter: ui.lm2:4090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4090) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:4090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4090)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_24dc51396ac1ec6f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3446 (nuklear: nk_radio_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3446) · [LMX adapter: ui.lm2:4090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4090)

- [`ui\nk_radio_label_align`](../../docs/core_catalog/bindings/ui.lm2#L4134)

  **Call shape [`nk_radio_label_align`](../../docs/core_catalog/bindings/ui.lm2#L4134):**

  ```lm2
  ui\nuklear\nk_radio_label_align(input_ctx input_label input_active input_widget_alignment input_text_alignment)
  ```

  **Implementation in header:** [nuklear.h:26047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-26047) · [LMX adapter: ui.lm2:4113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4113)

  Source: [nuklear.h:3447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3447) · [LMX adapter: ui.lm2:4113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4113) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:4113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4113)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e56820687cfa7b30).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3447 (nuklear: nk_radio_label_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3447) · [LMX adapter: ui.lm2:4113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4113)

- [`ui\nk_radio_text`](../../docs/core_catalog/bindings/ui.lm2#L3652)

  **Call shape [`nk_radio_text`](../../docs/core_catalog/bindings/ui.lm2#L3652):**

  ```lm2
  ui\nuklear\nk_radio_text(input_arg1 input_arg2 input_arg3 input_active)
  ```

  **Implementation in header:** [nuklear.h:26008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-26008) · [LMX adapter: ui.lm2:3631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3631)

  Source: [nuklear.h:3448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3448) · [LMX adapter: ui.lm2:3631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3631) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3631)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1fbbdaafed5aafc4).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3448 (nuklear: nk_radio_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3448) · [LMX adapter: ui.lm2:3631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3631)

- [`ui\nk_radio_text_align`](../../docs/core_catalog/bindings/ui.lm2#L3681)

  **Call shape [`nk_radio_text_align`](../../docs/core_catalog/bindings/ui.lm2#L3681):**

  ```lm2
  ui\nuklear\nk_radio_text_align(input_ctx input_text input_len input_active input_widget_alignment input_text_alignment)
  ```

  **Implementation in header:** [nuklear.h:26020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-26020) · [LMX adapter: ui.lm2:3657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3657)

  Source: [nuklear.h:3449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3449) · [LMX adapter: ui.lm2:3657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3657) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3657)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1e80fe78526c0410).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3449 (nuklear: nk_radio_text_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3449) · [LMX adapter: ui.lm2:3657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3657)

- [`ui\nk_select_label`](../../docs/core_catalog/bindings/ui.lm2#L3962)

  **Call shape [`nk_select_label`](../../docs/core_catalog/bindings/ui.lm2#L3962):**

  ```lm2
  ui\nuklear\nk_select_label(input_arg1 input_arg2 input_align input_value)
  ```

  **Implementation in header:** [nuklear.h:26358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-26358) · [LMX adapter: ui.lm2:3950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3950)

  Source: [nuklear.h:3466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3466) · [LMX adapter: ui.lm2:3950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3950) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3950)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_26eaeb97705499dc).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3466 (nuklear: nk_select_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3466) · [LMX adapter: ui.lm2:3950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3950)

- [`ui\nk_select_text`](../../docs/core_catalog/bindings/ui.lm2#L3483)

  **Call shape [`nk_select_text`](../../docs/core_catalog/bindings/ui.lm2#L3483):**

  ```lm2
  ui\nuklear\nk_select_text(input_arg1 input_arg2 input_arg3 input_align input_value)
  ```

  **Implementation in header:** [nuklear.h:26344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-26344) · [LMX adapter: ui.lm2:3469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3469)

  Source: [nuklear.h:3467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3467) · [LMX adapter: ui.lm2:3469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3469) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3469)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_2af1cb34b1eae6de).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3467 (nuklear: nk_select_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3467) · [LMX adapter: ui.lm2:3469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3469)

- [`ui\nk_selectable_label`](../../docs/core_catalog/bindings/ui.lm2#L3979)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_selectable_label`](../../docs/core_catalog/bindings/ui.lm2#L3979):**

  ```lm2
  ui\nuklear\nk_selectable_label(input_arg1 input_arg2 input_align input_value)
  ```

  **Implementation in header:** [nuklear.h:26349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-26349) · [LMX adapter: ui.lm2:3967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3967)

  Source: [nuklear.h:3459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3459) · [LMX adapter: ui.lm2:3967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3967) · [overview.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-361)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_21a72346b4434d3f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3459 (nuklear: nk_selectable_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3459) · [LMX adapter: ui.lm2:3967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3967)

- [`ui\nk_selectable_text`](../../docs/core_catalog/bindings/ui.lm2#L3502)

  **Call shape [`nk_selectable_text`](../../docs/core_catalog/bindings/ui.lm2#L3502):**

  ```lm2
  ui\nuklear\nk_selectable_text(input_arg1 input_arg2 input_arg3 input_align input_value)
  ```

  **Implementation in header:** [nuklear.h:26252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-26252) · [LMX adapter: ui.lm2:3488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3488)

  Source: [nuklear.h:3460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3460) · [LMX adapter: ui.lm2:3488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3488) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3488)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d06786296caa69b4).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3460 (nuklear: nk_selectable_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3460) · [LMX adapter: ui.lm2:3488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3488)

### Menus, popups and lists

A container opens a selection region and associates it with the current interface item.

| Arguments | Purpose and use |
| --- | --- |
| `arg1` (`ctx`) | The context for the menu, list or popup. |
| `selected`, `arg3` (`len`), `arg2` (`label`), `arg2` (`text`), `title`, `title_len` (`len`), `arg2` (`title`) | The selected-value or item label. Text forms take its byte length. |
| `items_separated_by_zeros`, `selected`, `count` | Input strings are NUL-separated; count specifies the item count. Combo_string takes the selected index by value and returns its replacement; combobox_string updates selected through a pointer. |
| `size`, `item_height`, `arg3` (`size`) | The row height and expanded list/menu size. |
| `alignment` (`align`), `arg2` (`flags`), `trigger_bounds`, `align`, `align` (`alignment`) | Align controls text alignment. Contextual_begin takes flags and trigger_bounds, the rectangle that activates its context menu. |

- [`ui\nk_combo_begin_label`](../../docs/core_catalog/bindings/ui.lm2#L4346)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_combo_begin_label`](../../docs/core_catalog/bindings/ui.lm2#L4346):**

  ```lm2
  ui\nuklear\nk_combo_begin_label(input_arg1 input_selected input_size)
  ```

  **Implementation in header:** [nuklear.h:30487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-30487) · [LMX adapter: ui.lm2:4336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4336)

  Source: [nuklear.h:3804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3804) · [LMX adapter: ui.lm2:4336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4336) · [overview.c:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-479)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_53c0c62f9f7503bf).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3804 (nuklear: nk_combo_begin_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3804) · [LMX adapter: ui.lm2:4336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4336)

- [`ui\nk_combo_begin_text`](../../docs/core_catalog/bindings/ui.lm2#L3753)

  **Call shape [`nk_combo_begin_text`](../../docs/core_catalog/bindings/ui.lm2#L3753):**

  ```lm2
  ui\nuklear\nk_combo_begin_text(input_arg1 input_selected input_arg3 input_size)
  ```

  **Implementation in header:** [nuklear.h:30379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-30379) · [LMX adapter: ui.lm2:3741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3741)

  Source: [nuklear.h:3803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3803) · [LMX adapter: ui.lm2:3741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3741) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3741)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_40fdf2d488d4cbbe).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3803 (nuklear: nk_combo_begin_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3803) · [LMX adapter: ui.lm2:3741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3741)

- [`ui\nk_combo_item_label`](../../docs/core_catalog/bindings/ui.lm2#L3853)

  **Call shape [`nk_combo_item_label`](../../docs/core_catalog/bindings/ui.lm2#L3853):**

  ```lm2
  ui\nuklear\nk_combo_item_label(input_arg1 input_arg2 input_alignment)
  ```

  **Implementation in header:** [nuklear.h:31003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31003) · [LMX adapter: ui.lm2:3843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3843)

  Source: [nuklear.h:3812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3812) · [LMX adapter: ui.lm2:3843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3843) · [nuklear.h:3812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3812) · [LMX adapter: ui.lm2:3843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3843)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_76cf8b2d1f4ce806).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3812 (nuklear: nk_combo_item_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3812) · [LMX adapter: ui.lm2:3843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3843)

- [`ui\nk_combo_item_text`](../../docs/core_catalog/bindings/ui.lm2#L3375)

  **Call shape [`nk_combo_item_text`](../../docs/core_catalog/bindings/ui.lm2#L3375):**

  ```lm2
  ui\nuklear\nk_combo_item_text(input_arg1 input_arg2 input_arg3 input_alignment)
  ```

  **Implementation in header:** [nuklear.h:30998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-30998) · [LMX adapter: ui.lm2:3363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3363)

  Source: [nuklear.h:3813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3813) · [LMX adapter: ui.lm2:3363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3363) · [nuklear.h:3813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3813) · [LMX adapter: ui.lm2:3363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3363)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d645d04a0d9b83d3).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3813 (nuklear: nk_combo_item_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3813) · [LMX adapter: ui.lm2:3363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3363)

- [`ui\nk_combo_string`](../../docs/core_catalog/bindings/ui.lm2#L3269)

  **Call shape [`nk_combo_string`](../../docs/core_catalog/bindings/ui.lm2#L3269):**

  ```lm2
  ui\nuklear\nk_combo_string(input_arg1 input_items_separated_by_zeros input_selected input_count input_item_height input_size)
  ```

  **Implementation in header:** [nuklear.h:31108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31108) · [LMX adapter: ui.lm2:3255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3255)

  Source: [nuklear.h:3792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3792) · [LMX adapter: ui.lm2:3255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3255) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3255)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ae9e7c1c7cc22229).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3792 (nuklear: nk_combo_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3792) · [LMX adapter: ui.lm2:3255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3255)

- [`ui\nk_combobox_string`](../../docs/core_catalog/bindings/ui.lm2#L4085)

  **Call shape [`nk_combobox_string`](../../docs/core_catalog/bindings/ui.lm2#L4085):**

  ```lm2
  ui\nuklear\nk_combobox_string(input_arg1 input_items_separated_by_zeros input_selected input_count input_item_height input_size)
  ```

  **Implementation in header:** [nuklear.h:31149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31149) · [LMX adapter: ui.lm2:4070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4070)

  Source: [nuklear.h:3795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3795) · [LMX adapter: ui.lm2:4070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4070) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:4070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4070)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1652549cdc73b70c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3795 (nuklear: nk_combobox_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3795) · [LMX adapter: ui.lm2:4070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4070)

- [`ui\nk_contextual_begin`](../../docs/core_catalog/bindings/ui.lm2#L5519)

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

  **Call shape [`nk_contextual_begin`](../../docs/core_catalog/bindings/ui.lm2#L5519):**

  ```lm2
  ui\nuklear\nk_contextual_begin(input_arg1 input_arg2 input_arg3 input_trigger_bounds)
  ```

  **Implementation in header:** [nuklear.h:21733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21733) · [LMX adapter: ui.lm2:5506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5506)

  Source: [nuklear.h:3825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3825) · [LMX adapter: ui.lm2:5506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5506) · [node_editor.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fnode_editor.c&lang=en#line-320)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_4cb6b045dfb82907).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3825 (nuklear: nk_contextual_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3825) · [LMX adapter: ui.lm2:5506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5506)

- [`ui\nk_contextual_close`](../../docs/core_catalog/bindings/ui.lm2#L7981)

  **Call shape [`nk_contextual_close`](../../docs/core_catalog/bindings/ui.lm2#L7981):**

  ```lm2
  ui\nuklear\nk_contextual_close(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:21904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21904) · [LMX adapter: ui.lm2:7952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7952)

  Source: [nuklear.h:3832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3832) · [LMX adapter: ui.lm2:7952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7952) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:7952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7952)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_8b1de52ddfbd8943).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3832 (nuklear: nk_contextual_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3832) · [LMX adapter: ui.lm2:7952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7952)

- [`ui\nk_contextual_end`](../../docs/core_catalog/bindings/ui.lm2#L7987)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_contextual_end`](../../docs/core_catalog/bindings/ui.lm2#L7987):**

  ```lm2
  ui\nuklear\nk_contextual_end(input_arg1)
  ```

  <a id="worked-capi_de30ae870a43683a"></a>
  **LMX example · `nk_contextual_end`**

  Count calls to `nk_contextual_end` while processing the next item.

  ```lm2
  if: hasItem
      ui\nuklear\nk_contextual_end(inputStructNkContext1)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **Implementation in header:** [nuklear.h:21913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21913) · [LMX adapter: ui.lm2:7952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7952)

  Source: [nuklear.h:3833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3833) · [LMX adapter: ui.lm2:7952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7952) · [node_editor.c:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fnode_editor.c&lang=en#line-328)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_de30ae870a43683a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3833 (nuklear: nk_contextual_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3833) · [LMX adapter: ui.lm2:7952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7952)

- [`ui\nk_contextual_item_label`](../../docs/core_catalog/bindings/ui.lm2#L3826)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_contextual_item_label`](../../docs/core_catalog/bindings/ui.lm2#L3826):**

  ```lm2
  ui\nuklear\nk_contextual_item_label(input_arg1 input_arg2 input_align)
  ```

  **Implementation in header:** [nuklear.h:21827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21827) · [LMX adapter: ui.lm2:3816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3816)

  Source: [nuklear.h:3827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3827) · [LMX adapter: ui.lm2:3816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3816) · [node_editor.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fnode_editor.c&lang=en#line-323)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_6c98fba67cb75096).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3827 (nuklear: nk_contextual_item_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3827) · [LMX adapter: ui.lm2:3816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3816)

- [`ui\nk_contextual_item_text`](../../docs/core_catalog/bindings/ui.lm2#L3350)

  **Call shape [`nk_contextual_item_text`](../../docs/core_catalog/bindings/ui.lm2#L3350):**

  ```lm2
  ui\nuklear\nk_contextual_item_text(input_arg1 input_arg2 input_arg3 input_align)
  ```

  **Implementation in header:** [nuklear.h:21797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21797) · [LMX adapter: ui.lm2:3338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3338)

  Source: [nuklear.h:3826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3826) · [LMX adapter: ui.lm2:3338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3338) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3338)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_106788335b145aba).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3826 (nuklear: nk_contextual_item_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3826) · [LMX adapter: ui.lm2:3338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3338)

- [`ui\nk_menu_begin_label`](../../docs/core_catalog/bindings/ui.lm2#L4048)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_menu_begin_label`](../../docs/core_catalog/bindings/ui.lm2#L4048):**

  ```lm2
  ui\nuklear\nk_menu_begin_label(input_arg1 input_arg2 input_align input_size)
  ```

  **Implementation in header:** [nuklear.h:22087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22087) · [LMX adapter: ui.lm2:4036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4036)

  Source: [nuklear.h:3861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3861) · [LMX adapter: ui.lm2:4036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4036) · [overview.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_f5bf541e7b95f252).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3861 (nuklear: nk_menu_begin_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3861) · [LMX adapter: ui.lm2:4036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4036)

- [`ui\nk_menu_begin_text`](../../docs/core_catalog/bindings/ui.lm2#L3579)

  **Call shape [`nk_menu_begin_text`](../../docs/core_catalog/bindings/ui.lm2#L3579):**

  ```lm2
  ui\nuklear\nk_menu_begin_text(input_arg1 input_title input_title_len input_align input_size)
  ```

  **Implementation in header:** [nuklear.h:22063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22063) · [LMX adapter: ui.lm2:3565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3565)

  Source: [nuklear.h:3860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3860) · [LMX adapter: ui.lm2:3565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3565) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3565)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_c15071c9433d579c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3860 (nuklear: nk_menu_begin_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3860) · [LMX adapter: ui.lm2:3565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3565)

- [`ui\nk_menu_item_label`](../../docs/core_catalog/bindings/ui.lm2#L3861)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_menu_item_label`](../../docs/core_catalog/bindings/ui.lm2#L3861):**

  ```lm2
  ui\nuklear\nk_menu_item_label(input_arg1 input_arg2 input_alignment)
  ```

  **Implementation in header:** [nuklear.h:22212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22212) · [LMX adapter: ui.lm2:3843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3843)

  Source: [nuklear.h:3869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3869) · [LMX adapter: ui.lm2:3843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3843) · [overview.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-52)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_47d4f413bbbf5faa).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3869 (nuklear: nk_menu_item_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3869) · [LMX adapter: ui.lm2:3843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3843)

- [`ui\nk_menu_item_text`](../../docs/core_catalog/bindings/ui.lm2#L3359)

  **Call shape [`nk_menu_item_text`](../../docs/core_catalog/bindings/ui.lm2#L3359):**

  ```lm2
  ui\nuklear\nk_menu_item_text(input_arg1 input_arg2 input_arg3 input_align)
  ```

  **Implementation in header:** [nuklear.h:22207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22207) · [LMX adapter: ui.lm2:3338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3338)

  Source: [nuklear.h:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3868) · [LMX adapter: ui.lm2:3338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3338) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3338)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_57450877b75547a0).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3868 (nuklear: nk_menu_item_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3868) · [LMX adapter: ui.lm2:3338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3338)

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

- [`ui\nk_font_atlas_add`](../../docs/core_catalog/bindings/ui.lm2#L7031)

  **Call shape [`nk_font_atlas_add`](../../docs/core_catalog/bindings/ui.lm2#L7031):**

  ```lm2
  ui\nuklear\nk_font_atlas_add(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:17830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-17830) · [LMX adapter: ui.lm2:7022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7022)

  Source: [nuklear.h:4365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4365) · [LMX adapter: ui.lm2:7022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7022) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4333) · [LMX adapter: ui.lm2:7022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7022)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ae0ce3f9f8bff94a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4365 (nuklear: nk_font_atlas_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4365) · [LMX adapter: ui.lm2:7022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7022)

- [`ui\nk_font_atlas_add_compressed`](../../docs/core_catalog/bindings/ui.lm2#L6970)

  **Call shape [`nk_font_atlas_add_compressed`](../../docs/core_catalog/bindings/ui.lm2#L6970):**

  ```lm2
  ui\nuklear\nk_font_atlas_add_compressed(input_arg1 input_memory input_size input_height input_arg5)
  ```

  **Implementation in header:** [nuklear.h:17968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-17968) · [LMX adapter: ui.lm2:6955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6955)

  Source: [nuklear.h:4373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4373) · [LMX adapter: ui.lm2:6955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6955) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4333) · [LMX adapter: ui.lm2:6955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6955)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_588b4bd87727164c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4373 (nuklear: nk_font_atlas_add_compressed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4373) · [LMX adapter: ui.lm2:6955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6955)

- [`ui\nk_font_atlas_add_compressed_base85`](../../docs/core_catalog/bindings/ui.lm2#L6902)

  **Call shape [`nk_font_atlas_add_compressed_base85`](../../docs/core_catalog/bindings/ui.lm2#L6902):**

  ```lm2
  ui\nuklear\nk_font_atlas_add_compressed_base85(input_arg1 input_data input_height input_config)
  ```

  **Implementation in header:** [nuklear.h:18003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18003) · [LMX adapter: ui.lm2:6889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6889)

  Source: [nuklear.h:4374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4374) · [LMX adapter: ui.lm2:6889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6889) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4333) · [LMX adapter: ui.lm2:6889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6889)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_5e3941c507a1c551).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4374 (nuklear: nk_font_atlas_add_compressed_base85)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4374) · [LMX adapter: ui.lm2:6889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6889)

- [`ui\nk_font_atlas_add_default`](../../docs/core_catalog/bindings/ui.lm2#L6935)

  **Call shape [`nk_font_atlas_add_default`](../../docs/core_catalog/bindings/ui.lm2#L6935):**

  ```lm2
  ui\nuklear\nk_font_atlas_add_default(input_arg1 input_height input_arg3)
  ```

  **Implementation in header:** [nuklear.h:18034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18034) · [LMX adapter: ui.lm2:6924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6924)

  Source: [nuklear.h:4367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4367) · [LMX adapter: ui.lm2:6924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6924) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4333) · [LMX adapter: ui.lm2:6924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6924)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_2ee2e31dace481c9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4367 (nuklear: nk_font_atlas_add_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4367) · [LMX adapter: ui.lm2:6924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6924)

- [`ui\nk_font_atlas_add_from_file`](../../docs/core_catalog/bindings/ui.lm2#L6919)

  **Call shape [`nk_font_atlas_add_from_file`](../../docs/core_catalog/bindings/ui.lm2#L6919):**

  ```lm2
  ui\nuklear\nk_font_atlas_add_from_file(input_atlas input_file_path input_height input_arg4)
  ```

  **Implementation in header:** [nuklear.h:17942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-17942) · [LMX adapter: ui.lm2:6906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6906)

  Source: [nuklear.h:4371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4371) · [LMX adapter: ui.lm2:6906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6906) · [nuklear.h:4288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4288) · [LMX adapter: ui.lm2:6906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6906)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b5b652c2b1f975c7).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4371 (nuklear: nk_font_atlas_add_from_file)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4371) · [LMX adapter: ui.lm2:6906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6906)

- [`ui\nk_font_atlas_add_from_memory`](../../docs/core_catalog/bindings/ui.lm2#L6989)

  **Call shape [`nk_font_atlas_add_from_memory`](../../docs/core_catalog/bindings/ui.lm2#L6989):**

  ```lm2
  ui\nuklear\nk_font_atlas_add_from_memory(input_atlas input_memory input_size input_height input_config)
  ```

  **Implementation in header:** [nuklear.h:17917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-17917) · [LMX adapter: ui.lm2:6974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6974)

  Source: [nuklear.h:4369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4369) · [LMX adapter: ui.lm2:6974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6974) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4333) · [LMX adapter: ui.lm2:6974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6974)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_bff94ae6b120038b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4369 (nuklear: nk_font_atlas_add_from_memory)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4369) · [LMX adapter: ui.lm2:6974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6974)

- [`ui\nk_font_atlas_bake`](../../docs/core_catalog/bindings/ui.lm2#L7047)

  **Call shape [`nk_font_atlas_bake`](../../docs/core_catalog/bindings/ui.lm2#L7047):**

  ```lm2
  ui\nuklear\nk_font_atlas_bake(input_arg1 input_width input_height input_arg4)
  ```

  **Implementation in header:** [nuklear.h:18047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18047) · [LMX adapter: ui.lm2:7036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7036)

  Source: [nuklear.h:4375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4375) · [LMX adapter: ui.lm2:7036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7036) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4333) · [LMX adapter: ui.lm2:7036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7036)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_528070c148d3b8d9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4375 (nuklear: nk_font_atlas_bake)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4375) · [LMX adapter: ui.lm2:7036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7036)

- [`ui\nk_font_atlas_begin`](../../docs/core_catalog/bindings/ui.lm2#L8203)

  **Call shape [`nk_font_atlas_begin`](../../docs/core_catalog/bindings/ui.lm2#L8203):**

  ```lm2
  ui\nuklear\nk_font_atlas_begin(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:17813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-17813) · [LMX adapter: ui.lm2:8198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8198)

  Source: [nuklear.h:4363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4363) · [LMX adapter: ui.lm2:8198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8198) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4333) · [LMX adapter: ui.lm2:8198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8198)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_3ff98ecb6b62586e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4363 (nuklear: nk_font_atlas_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4363) · [LMX adapter: ui.lm2:8198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8198)

- [`ui\nk_font_atlas_cleanup`](../../docs/core_catalog/bindings/ui.lm2#L8224)

  **Call shape [`nk_font_atlas_cleanup`](../../docs/core_catalog/bindings/ui.lm2#L8224):**

  ```lm2
  ui\nuklear\nk_font_atlas_cleanup(input_atlas)
  ```

  **Implementation in header:** [nuklear.h:18219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18219) · [LMX adapter: ui.lm2:8219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8219)

  Source: [nuklear.h:4378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4378) · [LMX adapter: ui.lm2:8219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8219) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4333) · [LMX adapter: ui.lm2:8219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8219)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_225195f93b9f65a6).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4378 (nuklear: nk_font_atlas_cleanup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4378) · [LMX adapter: ui.lm2:8219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8219)

- [`ui\nk_font_atlas_clear`](../../docs/core_catalog/bindings/ui.lm2#L8209)

  **Call shape [`nk_font_atlas_clear`](../../docs/core_catalog/bindings/ui.lm2#L8209):**

  ```lm2
  ui\nuklear\nk_font_atlas_clear(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:18241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18241) · [LMX adapter: ui.lm2:8198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8198)

  Source: [nuklear.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4379) · [LMX adapter: ui.lm2:8198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8198) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4333) · [LMX adapter: ui.lm2:8198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8198)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a5d1eb8b17162fdf).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4379 (nuklear: nk_font_atlas_clear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4379) · [LMX adapter: ui.lm2:8198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8198)

- [`ui\nk_font_atlas_end`](../../docs/core_catalog/bindings/ui.lm2#L6950)

  **Call shape [`nk_font_atlas_end`](../../docs/core_catalog/bindings/ui.lm2#L6950):**

  ```lm2
  ui\nuklear\nk_font_atlas_end(input_arg1 input_tex input_arg3)
  ```

  **Implementation in header:** [nuklear.h:18184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18184) · [LMX adapter: ui.lm2:6940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6940)

  Source: [nuklear.h:4376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4376) · [LMX adapter: ui.lm2:6940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6940) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4333) · [LMX adapter: ui.lm2:6940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6940)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_961bd8f842e69dda).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4376 (nuklear: nk_font_atlas_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4376) · [LMX adapter: ui.lm2:6940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6940)

- [`ui\nk_font_atlas_init`](../../docs/core_catalog/bindings/ui.lm2#L7002)

  **Call shape [`nk_font_atlas_init`](../../docs/core_catalog/bindings/ui.lm2#L7002):**

  ```lm2
  ui\nuklear\nk_font_atlas_init(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:17791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-17791) · [LMX adapter: ui.lm2:6994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6994)

  Source: [nuklear.h:4361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4361) · [LMX adapter: ui.lm2:6994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6994) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4333) · [LMX adapter: ui.lm2:6994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6994)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_465a9237e88e7986).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4361 (nuklear: nk_font_atlas_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4361) · [LMX adapter: ui.lm2:6994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6994)

- [`ui\nk_font_atlas_init_custom`](../../docs/core_catalog/bindings/ui.lm2#L7017)

  **Call shape [`nk_font_atlas_init_custom`](../../docs/core_catalog/bindings/ui.lm2#L7017):**

  ```lm2
  ui\nuklear\nk_font_atlas_init_custom(input_arg1 input_persistent input_transient)
  ```

  **Implementation in header:** [nuklear.h:17801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-17801) · [LMX adapter: ui.lm2:7007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7007)

  Source: [nuklear.h:4362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4362) · [LMX adapter: ui.lm2:7007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7007) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4333) · [LMX adapter: ui.lm2:7007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7007)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d3986a1d2121be9b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4362 (nuklear: nk_font_atlas_init_custom)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4362) · [LMX adapter: ui.lm2:7007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7007)

- [`ui\nk_font_atlas_init_default`](../../docs/core_catalog/bindings/ui.lm2#L8215)

  **Call shape [`nk_font_atlas_init_default`](../../docs/core_catalog/bindings/ui.lm2#L8215):**

  ```lm2
  ui\nuklear\nk_font_atlas_init_default(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:17777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-17777) · [LMX adapter: ui.lm2:8198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8198)

  Source: [nuklear.h:4359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4359) · [LMX adapter: ui.lm2:8198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8198) · [nuklear.h:4333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4333) · [LMX adapter: ui.lm2:8198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8198)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_3133e2c8868ab7fd).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4359 (nuklear: nk_font_atlas_init_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4359) · [LMX adapter: ui.lm2:8198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8198)

- [`ui\nk_font_chinese_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L7471)

  **Call shape [`nk_font_chinese_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L7471):**

  ```lm2
  ui\nuklear\nk_font_chinese_glyph_ranges()
  ```

  **Implementation in header:** [nuklear.h:16974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-16974) · [LMX adapter: ui.lm2:7466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7466)

  Source: [nuklear.h:4354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4354) · [LMX adapter: ui.lm2:7466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7466)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a0d61ec036cfb78d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4354 (nuklear: nk_font_chinese_glyph_ranges)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4354) · [LMX adapter: ui.lm2:7466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7466)

- [`ui\nk_font_config`](../../docs/core_catalog/bindings/ui.lm2#L1127)

  **Call shape [`nk_font_config`](../../docs/core_catalog/bindings/ui.lm2#L1127):**

  ```lm2
  ui\nuklear\nk_font_config(input_pixel_height)
  ```

  **Implementation in header:** [nuklear.h:17755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-17755) · [LMX adapter: ui.lm2:1122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1122)

  Source: [nuklear.h:4364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4364) · [LMX adapter: ui.lm2:1122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1122) · [nuklear.h:4364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4364) · [LMX adapter: ui.lm2:1122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1122)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_c55e0a5ecff3945d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4364 (nuklear: nk_font_config)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4364) · [LMX adapter: ui.lm2:1122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1122)

- [`ui\nk_font_cyrillic_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L7476)

  **Call shape [`nk_font_cyrillic_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L7476):**

  ```lm2
  ui\nuklear\nk_font_cyrillic_glyph_ranges()
  ```

  **Implementation in header:** [nuklear.h:16987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-16987) · [LMX adapter: ui.lm2:7466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7466)

  Source: [nuklear.h:4355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4355) · [LMX adapter: ui.lm2:7466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7466)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_42965cd47e7fdef5).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4355 (nuklear: nk_font_cyrillic_glyph_ranges)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4355) · [LMX adapter: ui.lm2:7466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7466)

- [`ui\nk_font_default_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L7482)

  some language glyph codepoint ranges

  **Call shape [`nk_font_default_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L7482):**

  ```lm2
  ui\nuklear\nk_font_default_glyph_ranges()
  ```

  <a id="worked-capi_14eb968b7c6df019"></a>
  **LMX example · `nk_font_default_glyph_ranges`**

  Save the address returned by `nk_font_default_glyph_ranges` and check it before accessing the data.

  ```lm2
  const: address :@ui\nuklear\nk_rune ui\nuklear\nk_font_default_glyph_ranges()
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **Implementation in header:** [nuklear.h:16968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-16968) · [LMX adapter: ui.lm2:7466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7466)

  Source: [nuklear.h:4352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4352) · [LMX adapter: ui.lm2:7466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7466) · [nuklear.h:4353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4353) · [LMX adapter: ui.lm2:7466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7466)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_14eb968b7c6df019).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4353 (nuklear: nk_font_default_glyph_ranges)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4353) · [LMX adapter: ui.lm2:7466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7466)

- [`ui\nk_font_find_glyph`](../../docs/core_catalog/bindings/ui.lm2#L1900)

  **Call shape [`nk_font_find_glyph`](../../docs/core_catalog/bindings/ui.lm2#L1900):**

  ```lm2
  ui\nuklear\nk_font_find_glyph(input_arg1 input_unicode)
  ```

  **Implementation in header:** [nuklear.h:17400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-17400) · [LMX adapter: ui.lm2:1892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1892)

  Source: [nuklear.h:4377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4377) · [LMX adapter: ui.lm2:1892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1892) · [nuklear.h:4316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4316) · [LMX adapter: ui.lm2:1892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1892)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_5500517c5e5ea639).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4377 (nuklear: nk_font_find_glyph)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4377) · [LMX adapter: ui.lm2:1892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1892)

- [`ui\nk_font_korean_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L7487)

  **Call shape [`nk_font_korean_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L7487):**

  ```lm2
  ui\nuklear\nk_font_korean_glyph_ranges()
  ```

  **Implementation in header:** [nuklear.h:16999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-16999) · [LMX adapter: ui.lm2:7466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7466)

  Source: [nuklear.h:4356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4356) · [LMX adapter: ui.lm2:7466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7466)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_5bb1001f66b73c18).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4356 (nuklear: nk_font_korean_glyph_ranges)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4356) · [LMX adapter: ui.lm2:7466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7466)

- [`ui\nk_input_glyph`](../../docs/core_catalog/bindings/ui.lm2#L4451)

  Converts an encoded unicode rune into UTF-8 and copies the result into an internal text buffer.

  **Call shape [`nk_input_glyph`](../../docs/core_catalog/bindings/ui.lm2#L4451):**

  ```lm2
  ui\nuklear\nk_input_glyph(input_arg1 input_arg2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: Stores up to NK_INPUT_MAX bytes between `nk_input_begin` and `nk_input_end`.

  ```c
  void nk_input_glyph(struct nk_context *ctx, const nk_glyph g);
  ```

  </details>

  **Implementation in header:** [nuklear.h:18387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18387) · [LMX adapter: ui.lm2:4444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4444)

  Source: [nuklear.h:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-926) · [LMX adapter: ui.lm2:4444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4444) · [nuklear.h:939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-939) · [LMX adapter: ui.lm2:4444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4444)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_7a7545ccb702493b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:939 (nuklear: nk_input_glyph)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-939) · [LMX adapter: ui.lm2:4444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4444)

- [`ui\nk_style_pop_font`](../../docs/core_catalog/bindings/ui.lm2#L7924)

  **Call shape [`nk_style_pop_font`](../../docs/core_catalog/bindings/ui.lm2#L7924):**

  ```lm2
  ui\nuklear\nk_style_pop_font(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:19486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-19486) · [LMX adapter: ui.lm2:7894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7894)

  Source: [nuklear.h:3946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3946) · [LMX adapter: ui.lm2:7894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7894) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:7894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7894)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_6b6b41f47e14c91a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3946 (nuklear: nk_style_pop_font)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3946) · [LMX adapter: ui.lm2:7894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7894)

- [`ui\nk_style_push_font`](../../docs/core_catalog/bindings/ui.lm2#L5901)

  **Call shape [`nk_style_push_font`](../../docs/core_catalog/bindings/ui.lm2#L5901):**

  ```lm2
  ui\nuklear\nk_style_push_font(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:19466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-19466) · [LMX adapter: ui.lm2:5882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5882)

  Source: [nuklear.h:3939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3939) · [LMX adapter: ui.lm2:5882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5882) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:5882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5882)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_4a0a2f6e00d6f60c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3939 (nuklear: nk_style_push_font)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3939) · [LMX adapter: ui.lm2:5882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5882)

- [`ui\nk_style_set_font`](../../docs/core_catalog/bindings/ui.lm2#L5913)

  **Call shape [`nk_style_set_font`](../../docs/core_catalog/bindings/ui.lm2#L5913):**

  ```lm2
  ui\nuklear\nk_style_set_font(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:19453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-19453) · [LMX adapter: ui.lm2:5905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5905)

  Source: [nuklear.h:3934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3934) · [LMX adapter: ui.lm2:5905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5905) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:5905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5905)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_9690dc8b64844b99).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3934 (nuklear: nk_style_set_font)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3934) · [LMX adapter: ui.lm2:5905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5905)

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

- [`ui\nk_str_append_str_char`](../../docs/core_catalog/bindings/ui.lm2#L7085)

  **Call shape [`nk_str_append_str_char`](../../docs/core_catalog/bindings/ui.lm2#L7085):**

  ```lm2
  ui\nuklear\nk_str_append_str_char(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:8892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8892) · [LMX adapter: ui.lm2:7077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7077)

  Source: [nuklear.h:4496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4496) · [LMX adapter: ui.lm2:7077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7077) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4482) · [LMX adapter: ui.lm2:7077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7077)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_c5ca31253640f840).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4496 (nuklear: nk_str_append_str_char)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4496) · [LMX adapter: ui.lm2:7077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7077)

- [`ui\nk_str_append_text_char`](../../docs/core_catalog/bindings/ui.lm2#L7107)

  **Call shape [`nk_str_append_text_char`](../../docs/core_catalog/bindings/ui.lm2#L7107):**

  ```lm2
  ui\nuklear\nk_str_append_text_char(input_arg1 input_arg2 input_arg3)
  ```

  **Implementation in header:** [nuklear.h:8879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8879) · [LMX adapter: ui.lm2:7097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7097)

  Source: [nuklear.h:4495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4495) · [LMX adapter: ui.lm2:7097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7097) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4482) · [LMX adapter: ui.lm2:7097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7097)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b08bcf42e0780803).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4495 (nuklear: nk_str_append_text_char)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4495) · [LMX adapter: ui.lm2:7097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7097)

- [`ui\nk_str_at_char`](../../docs/core_catalog/bindings/ui.lm2#L7139)

  **Call shape [`nk_str_at_char`](../../docs/core_catalog/bindings/ui.lm2#L7139):**

  ```lm2
  ui\nuklear\nk_str_at_char(input_arg1 input_pos)
  ```

  **Implementation in header:** [nuklear.h:9158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9158) · [LMX adapter: ui.lm2:7131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7131)

  Source: [nuklear.h:4517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4517) · [LMX adapter: ui.lm2:7131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7131) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4482) · [LMX adapter: ui.lm2:7131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7131)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_0aa659f5434cfad8).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4517 (nuklear: nk_str_at_char)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4517) · [LMX adapter: ui.lm2:7131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7131)

- [`ui\nk_str_at_char_const`](../../docs/core_catalog/bindings/ui.lm2#L2080)

  **Call shape [`nk_str_at_char_const`](../../docs/core_catalog/bindings/ui.lm2#L2080):**

  ```lm2
  ui\nuklear\nk_str_at_char_const(input_arg1 input_pos)
  ```

  **Implementation in header:** [nuklear.h:9201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9201) · [LMX adapter: ui.lm2:2072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2072)

  Source: [nuklear.h:4520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4520) · [LMX adapter: ui.lm2:2072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2072) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4482) · [LMX adapter: ui.lm2:2072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2072)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_009d8c5143397d56).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4520 (nuklear: nk_str_at_char_const)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4520) · [LMX adapter: ui.lm2:2072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2072)

- [`ui\nk_str_at_const`](../../docs/core_catalog/bindings/ui.lm2#L2109)

  **Call shape [`nk_str_at_const`](../../docs/core_catalog/bindings/ui.lm2#L2109):**

  ```lm2
  ui\nuklear\nk_str_at_const(input_arg1 input_pos input_unicode input_len)
  ```

  **Implementation in header:** [nuklear.h:9208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9208) · [LMX adapter: ui.lm2:2097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2097)

  Source: [nuklear.h:4521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4521) · [LMX adapter: ui.lm2:2097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2097) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4482) · [LMX adapter: ui.lm2:2097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2097)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_8ef7f14653648a81).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4521 (nuklear: nk_str_at_const)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4521) · [LMX adapter: ui.lm2:2097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2097)

- [`ui\nk_str_clear`](../../docs/core_catalog/bindings/ui.lm2#L8253)

  **Call shape [`nk_str_clear`](../../docs/core_catalog/bindings/ui.lm2#L8253):**

  ```lm2
  ui\nuklear\nk_str_clear(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:9280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9280) · [LMX adapter: ui.lm2:8248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8248)

  Source: [nuklear.h:4492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4492) · [LMX adapter: ui.lm2:8248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8248) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4482) · [LMX adapter: ui.lm2:8248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8248)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_fe0c7ac3c626f6ef).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4492 (nuklear: nk_str_clear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4492) · [LMX adapter: ui.lm2:8248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8248)

- [`ui\nk_str_delete_chars`](../../docs/core_catalog/bindings/ui.lm2#L7230)

  **Call shape [`nk_str_delete_chars`](../../docs/core_catalog/bindings/ui.lm2#L7230):**

  ```lm2
  ui\nuklear\nk_str_delete_chars(input_arg1 input_pos input_len)
  ```

  **Implementation in header:** [nuklear.h:9117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9117) · [LMX adapter: ui.lm2:7222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7222)

  Source: [nuklear.h:4514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4514) · [LMX adapter: ui.lm2:7222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7222) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4482) · [LMX adapter: ui.lm2:7222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7222)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_71d9501b68fa36b2).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4514 (nuklear: nk_str_delete_chars)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4514) · [LMX adapter: ui.lm2:7222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7222)

- [`ui\nk_str_free`](../../docs/core_catalog/bindings/ui.lm2#L8259)

  **Call shape [`nk_str_free`](../../docs/core_catalog/bindings/ui.lm2#L8259):**

  ```lm2
  ui\nuklear\nk_str_free(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:9287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9287) · [LMX adapter: ui.lm2:8248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8248)

  Source: [nuklear.h:4493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4493) · [LMX adapter: ui.lm2:8248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8248) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4482) · [LMX adapter: ui.lm2:8248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8248)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b9bac94579067d58).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4493 (nuklear: nk_str_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4493) · [LMX adapter: ui.lm2:8248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8248)

- [`ui\nk_str_get`](../../docs/core_catalog/bindings/ui.lm2#L8244)

  **Call shape [`nk_str_get`](../../docs/core_catalog/bindings/ui.lm2#L8244):**

  ```lm2
  ui\nuklear\nk_str_get(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:9252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9252) · [LMX adapter: ui.lm2:8238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8238)

  Source: [nuklear.h:4523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4523) · [LMX adapter: ui.lm2:8238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8238) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4482) · [LMX adapter: ui.lm2:8238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8238)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_221c7ae77b2a0d45).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4523 (nuklear: nk_str_get)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4523) · [LMX adapter: ui.lm2:8238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8238)

- [`ui\nk_str_get_const`](../../docs/core_catalog/bindings/ui.lm2#L7841)

  **Call shape [`nk_str_get_const`](../../docs/core_catalog/bindings/ui.lm2#L7841):**

  ```lm2
  ui\nuklear\nk_str_get_const(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:9259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9259) · [LMX adapter: ui.lm2:7835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7835)

  Source: [nuklear.h:4524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4524) · [LMX adapter: ui.lm2:7835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7835) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4482) · [LMX adapter: ui.lm2:7835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7835)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_8c5438742e7f03ec).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4524 (nuklear: nk_str_get_const)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4524) · [LMX adapter: ui.lm2:7835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7835)

- [`ui\nk_str_init`](../../docs/core_catalog/bindings/ui.lm2#L7344)

  **Call shape [`nk_str_init`](../../docs/core_catalog/bindings/ui.lm2#L7344):**

  ```lm2
  ui\nuklear\nk_str_init(input_arg1 input_arg2 input_size)
  ```

  **Implementation in header:** [nuklear.h:8867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8867) · [LMX adapter: ui.lm2:7334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7334)

  Source: [nuklear.h:4490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4490) · [LMX adapter: ui.lm2:7334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7334) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4482) · [LMX adapter: ui.lm2:7334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7334)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_5648aa1b78e6d76e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4490 (nuklear: nk_str_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4490) · [LMX adapter: ui.lm2:7334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7334)

- [`ui\nk_str_init_default`](../../docs/core_catalog/bindings/ui.lm2#L8265)

  **Call shape [`nk_str_init_default`](../../docs/core_catalog/bindings/ui.lm2#L8265):**

  ```lm2
  ui\nuklear\nk_str_init_default(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:8855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8855) · [LMX adapter: ui.lm2:8248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8248)

  Source: [nuklear.h:4488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4488) · [LMX adapter: ui.lm2:8248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8248) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4482) · [LMX adapter: ui.lm2:8248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8248)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_8c7d9a8b063cae77).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4488 (nuklear: nk_str_init_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4488) · [LMX adapter: ui.lm2:8248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8248)

- [`ui\nk_str_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L7301)

  **Call shape [`nk_str_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L7301):**

  ```lm2
  ui\nuklear\nk_str_init_fixed(input_arg1 input_memory input_size)
  ```

  **Implementation in header:** [nuklear.h:8873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8873) · [LMX adapter: ui.lm2:7292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7292)

  Source: [nuklear.h:4491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4491) · [LMX adapter: ui.lm2:7292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7292) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4482) · [LMX adapter: ui.lm2:7292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7292)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b447b950c2ca3d52).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4491 (nuklear: nk_str_init_fixed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4491) · [LMX adapter: ui.lm2:7292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7292)

  <a id="scenario-more_systems_nuklear_utf8_edit"></a>
  **Delete a UTF-8 character from an editing buffer**

  Put “AéB” in a Nuklear string buffer. It contains three characters but four UTF-8 bytes because é occupies two bytes.

  ```lm3
  include: "../bindings/ui.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsNuklearUtf8Edit:
      return: int
      run:
          memory :[32]char
          text :ui\nuklear\struct_nk_str
          ui\nuklear\nk_str_init_fixed(@text @memory[0] 32)
          Standard\assert(ui\nuklear\nk_str_append_text_utf8(@text "AéB" 3) = 3)
          Standard\assert(ui\nuklear\nk_str_len(@text) = 3 && ui\nuklear\nk_str_len_char(@text) = 4)
          ui\nuklear\nk_str_delete_runes(@text 1 1)
          Standard\assert(ui\nuklear\nk_str_len(@text) = 2 && ui\nuklear\nk_str_len_char(@text) = 2)
          Standard\assert(Standard\memcmp(ui\nuklear\nk_str_get_const(@text) "AB" 2) = 0)
          ui\nuklear\nk_str_free(@text)
          Standard\puts("Nuklear UTF-8 edit: A\u00e9B -> AB")
          return: 0
  ```

  Deleting character 1 leaves “AB”. Both the character count and byte count then equal two.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_nuklear_utf8_edit.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_nuklear_utf8_edit.lm3&lang=en&ref=main#line-1)

- [`ui\nk_str_insert_at_char`](../../docs/core_catalog/bindings/ui.lm2#L7190)

  **Call shape [`nk_str_insert_at_char`](../../docs/core_catalog/bindings/ui.lm2#L7190):**

  ```lm2
  ui\nuklear\nk_str_insert_at_char(input_arg1 input_pos input_arg3 input_arg4)
  ```

  **Implementation in header:** [nuklear.h:8958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8958) · [LMX adapter: ui.lm2:7178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7178)

  Source: [nuklear.h:4502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4502) · [LMX adapter: ui.lm2:7178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7178) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4482) · [LMX adapter: ui.lm2:7178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7178)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d5dd134eaff9f054).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4502 (nuklear: nk_str_insert_at_char)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4502) · [LMX adapter: ui.lm2:7178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7178)

- [`ui\nk_str_insert_str_char`](../../docs/core_catalog/bindings/ui.lm2#L7165)

  **Call shape [`nk_str_insert_str_char`](../../docs/core_catalog/bindings/ui.lm2#L7165):**

  ```lm2
  ui\nuklear\nk_str_insert_str_char(input_arg1 input_pos input_arg3)
  ```

  **Implementation in header:** [nuklear.h:9017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9017) · [LMX adapter: ui.lm2:7155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7155)

  Source: [nuklear.h:4506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4506) · [LMX adapter: ui.lm2:7155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7155) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4482) · [LMX adapter: ui.lm2:7155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7155)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_6300bdbab0fb0972).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4506 (nuklear: nk_str_insert_str_char)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4506) · [LMX adapter: ui.lm2:7155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7155)

- [`ui\nk_str_insert_text_char`](../../docs/core_catalog/bindings/ui.lm2#L7208)

  **Call shape [`nk_str_insert_text_char`](../../docs/core_catalog/bindings/ui.lm2#L7208):**

  ```lm2
  ui\nuklear\nk_str_insert_text_char(input_arg1 input_pos input_arg3 input_arg4)
  ```

  **Implementation in header:** [nuklear.h:9012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9012) · [LMX adapter: ui.lm2:7178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7178)

  Source: [nuklear.h:4505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4505) · [LMX adapter: ui.lm2:7178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7178) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4482) · [LMX adapter: ui.lm2:7178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7178)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_7019699817a0121f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4505 (nuklear: nk_str_insert_text_char)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4505) · [LMX adapter: ui.lm2:7178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7178)

- [`ui\nk_str_len`](../../docs/core_catalog/bindings/ui.lm2#L7851)

  **Call shape [`nk_str_len`](../../docs/core_catalog/bindings/ui.lm2#L7851):**

  ```lm2
  ui\nuklear\nk_str_len(input_arg1)
  ```

  <a id="worked-capi_0d50edddd812c115"></a>
  **LMX example · `nk_str_len`**

  Compare the result of `nk_str_len` with a threshold of 16, including the boundary.

  ```lm2
  int: measured := ui\nuklear\nk_str_len(inputStructNkStr1), atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **Implementation in header:** [nuklear.h:9266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9266) · [LMX adapter: ui.lm2:7845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7845)

  Source: [nuklear.h:4525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4525) · [LMX adapter: ui.lm2:7845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7845) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4482) · [LMX adapter: ui.lm2:7845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7845)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_0d50edddd812c115).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4525 (nuklear: nk_str_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4525) · [LMX adapter: ui.lm2:7845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7845)

- [`ui\nk_str_len_char`](../../docs/core_catalog/bindings/ui.lm2#L7857)

  **Call shape [`nk_str_len_char`](../../docs/core_catalog/bindings/ui.lm2#L7857):**

  ```lm2
  ui\nuklear\nk_str_len_char(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:9273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9273) · [LMX adapter: ui.lm2:7845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7845)

  Source: [nuklear.h:4526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4526) · [LMX adapter: ui.lm2:7845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7845) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4482) · [LMX adapter: ui.lm2:7845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7845)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_6d099b19ea273bb1).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4526 (nuklear: nk_str_len_char)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4526) · [LMX adapter: ui.lm2:7845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7845)

- [`ui\nk_str_remove_chars`](../../docs/core_catalog/bindings/ui.lm2#L7127)

  **Call shape [`nk_str_remove_chars`](../../docs/core_catalog/bindings/ui.lm2#L7127):**

  ```lm2
  ui\nuklear\nk_str_remove_chars(input_arg1 input_len)
  ```

  **Implementation in header:** [nuklear.h:9086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9086) · [LMX adapter: ui.lm2:7120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7120)

  Source: [nuklear.h:4512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4512) · [LMX adapter: ui.lm2:7120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7120) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4482) · [LMX adapter: ui.lm2:7120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7120)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_41ded7d6bd659bac).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4512 (nuklear: nk_str_remove_chars)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4512) · [LMX adapter: ui.lm2:7120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7120)

- [`ui\nk_stricmp`](../../docs/core_catalog/bindings/ui.lm2#L934)

  **Call shape [`nk_stricmp`](../../docs/core_catalog/bindings/ui.lm2#L934):**

  ```lm2
  ui\nuklear\nk_stricmp(input_s1 input_s2)
  ```

  **Implementation in header:** [nuklear.h:7101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-7101) · [LMX adapter: ui.lm2:928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-928)

  Source: [nuklear.h:4069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4069) · [LMX adapter: ui.lm2:928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-928) · [nuklear.h:4069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4069) · [LMX adapter: ui.lm2:928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-928)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_528ac2690a93368c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4069 (nuklear: nk_stricmp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4069) · [LMX adapter: ui.lm2:928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-928)

- [`ui\nk_stricmpn`](../../docs/core_catalog/bindings/ui.lm2#L1272)

  **Call shape [`nk_stricmpn`](../../docs/core_catalog/bindings/ui.lm2#L1272):**

  ```lm2
  ui\nuklear\nk_stricmpn(input_s1 input_s2 input_n)
  ```

  **Implementation in header:** [nuklear.h:7123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-7123) · [LMX adapter: ui.lm2:1264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1264)

  Source: [nuklear.h:4070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4070) · [LMX adapter: ui.lm2:1264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1264) · [nuklear.h:4070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4070) · [LMX adapter: ui.lm2:1264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1264)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_41dd82314cc43c2f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4070 (nuklear: nk_stricmpn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4070) · [LMX adapter: ui.lm2:1264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1264)

- [`ui\nk_strlen`](../../docs/core_catalog/bindings/ui.lm2#L943)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_strlen`](../../docs/core_catalog/bindings/ui.lm2#L943):**

  ```lm2
  ui\nuklear\nk_strlen(input_str)
  ```

  **Implementation in header:** [nuklear.h:7001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-7001) · [LMX adapter: ui.lm2:938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-938)

  Source: [nuklear.h:4068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4068) · [LMX adapter: ui.lm2:938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-938) · [overview.c:1148](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-1148)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_de420af4d5515780).

  **Further reading:** [DevDocs: strlen (related C operation)](https://devdocs.io/c/string/byte/strlen) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4068 (nuklear: nk_strlen)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4068) · [LMX adapter: ui.lm2:938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-938)

- [`ui\nk_strmatch_fuzzy_string`](../../docs/core_catalog/bindings/ui.lm2#L1285)

  **Call shape [`nk_strmatch_fuzzy_string`](../../docs/core_catalog/bindings/ui.lm2#L1285):**

  ```lm2
  ui\nuklear\nk_strmatch_fuzzy_string(input_str input_pattern input_out_score)
  ```

  **Implementation in header:** [nuklear.h:7308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-7308) · [LMX adapter: ui.lm2:1277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1277)

  Source: [nuklear.h:4079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4079) · [LMX adapter: ui.lm2:1277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1277) · [nuklear.h:4079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4079) · [LMX adapter: ui.lm2:1277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1277)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_4d1435ccfb2d161b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4079 (nuklear: nk_strmatch_fuzzy_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4079) · [LMX adapter: ui.lm2:1277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1277)

- [`ui\nk_strmatch_fuzzy_text`](../../docs/core_catalog/bindings/ui.lm2#L1313)

  **Call shape [`nk_strmatch_fuzzy_text`](../../docs/core_catalog/bindings/ui.lm2#L1313):**

  ```lm2
  ui\nuklear\nk_strmatch_fuzzy_text(input_txt input_txt_len input_pattern input_out_score)
  ```

  **Implementation in header:** [nuklear.h:7187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-7187) · [LMX adapter: ui.lm2:1302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1302)

  Source: [nuklear.h:4080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4080) · [LMX adapter: ui.lm2:1302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1302) · [nuklear.h:4080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4080) · [LMX adapter: ui.lm2:1302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1302)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_303abd7fd70b68e9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4080 (nuklear: nk_strmatch_fuzzy_text)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4080) · [LMX adapter: ui.lm2:1302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1302)

- [`ui\nk_strtod`](../../docs/core_catalog/bindings/ui.lm2#L1356)

  **Call shape [`nk_strtod`](../../docs/core_catalog/bindings/ui.lm2#L1356):**

  ```lm2
  ui\nuklear\nk_strtod(input_str input_endptr)
  ```

  **Implementation in header:** [nuklear.h:7034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-7034) · [LMX adapter: ui.lm2:1349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1349)

  Source: [nuklear.h:4076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4076) · [LMX adapter: ui.lm2:1349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1349) · [nuklear.h:4076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4076) · [LMX adapter: ui.lm2:1349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1349)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_15c7c28291af5bbc).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4076 (nuklear: nk_strtod)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4076) · [LMX adapter: ui.lm2:1349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1349)

- [`ui\nk_strtof`](../../docs/core_catalog/bindings/ui.lm2#L1367)

  **Call shape [`nk_strtof`](../../docs/core_catalog/bindings/ui.lm2#L1367):**

  ```lm2
  ui\nuklear\nk_strtof(input_str input_endptr)
  ```

  **Implementation in header:** [nuklear.h:7092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-7092) · [LMX adapter: ui.lm2:1360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1360)

  Source: [nuklear.h:4072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4072) · [LMX adapter: ui.lm2:1360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1360) · [nuklear.h:4072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4072) · [LMX adapter: ui.lm2:1360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1360)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a99b60b3fa344e95).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4072 (nuklear: nk_strtof)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4072) · [LMX adapter: ui.lm2:1360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1360)

- [`ui\nk_strtoi`](../../docs/core_catalog/bindings/ui.lm2#L1378)

  **Call shape [`nk_strtoi`](../../docs/core_catalog/bindings/ui.lm2#L1378):**

  ```lm2
  ui\nuklear\nk_strtoi(input_str input_endptr)
  ```

  **Implementation in header:** [nuklear.h:7009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-7009) · [LMX adapter: ui.lm2:1371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1371)

  Source: [nuklear.h:4071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4071) · [LMX adapter: ui.lm2:1371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1371) · [nuklear.h:4071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4071) · [LMX adapter: ui.lm2:1371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1371)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_3beaea7a9d583664).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4071 (nuklear: nk_strtoi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4071) · [LMX adapter: ui.lm2:1371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1371)

<a id="example-capi_de420af4d5515780"></a>
#### LMX example · `nk_strlen`

Find the buffer size needed to copy the C string `LMX` with its terminator.

```lm2
CaptionStorage:
    const: text :@char
    return: int
    run:
        length :int ui\nuklear\nk_strlen(text)
        return: length + 1
```

The text occupies 3 bytes. Including the terminator brings the total to 4.

[`nk_strlen`](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_de420af4d5515780) · [Reference inputs](../../docs/core_catalog/bindings/graphics_nuklear.help.lm2#L46) · [Call check](../../docs/core_catalog/bindings/graphics_nuklear.help.lm2#L59)

**Practical examples**

- [Delete a UTF-8 character from an editing buffer](../../docs/core_catalog/bindings/help/graphics_nuklear.md#scenario-more_systems_nuklear_utf8_edit)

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

- [`ui\nk_str_append_str_runes`](../../docs/core_catalog/bindings/ui.lm2#L7314)

  **Call shape [`nk_str_append_str_runes`](../../docs/core_catalog/bindings/ui.lm2#L7314):**

  ```lm2
  ui\nuklear\nk_str_append_str_runes(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:8943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8943) · [LMX adapter: ui.lm2:7306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7306)

  Source: [nuklear.h:4500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4500) · [LMX adapter: ui.lm2:7306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7306) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4482) · [LMX adapter: ui.lm2:7306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7306)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_67f3750148e9ab0d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4500 (nuklear: nk_str_append_str_runes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4500) · [LMX adapter: ui.lm2:7306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7306)

- [`ui\nk_str_append_str_utf8`](../../docs/core_catalog/bindings/ui.lm2#L7092)

  **Call shape [`nk_str_append_str_utf8`](../../docs/core_catalog/bindings/ui.lm2#L7092):**

  ```lm2
  ui\nuklear\nk_str_append_str_utf8(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:8909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8909) · [LMX adapter: ui.lm2:7077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7077)

  Source: [nuklear.h:4498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4498) · [LMX adapter: ui.lm2:7077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7077) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4482) · [LMX adapter: ui.lm2:7077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7077)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ab44dee372834552).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4498 (nuklear: nk_str_append_str_utf8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4498) · [LMX adapter: ui.lm2:7077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7077)

- [`ui\nk_str_append_text_runes`](../../docs/core_catalog/bindings/ui.lm2#L7329)

  **Call shape [`nk_str_append_text_runes`](../../docs/core_catalog/bindings/ui.lm2#L7329):**

  ```lm2
  ui\nuklear\nk_str_append_text_runes(input_arg1 input_arg2 input_arg3)
  ```

  **Implementation in header:** [nuklear.h:8927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8927) · [LMX adapter: ui.lm2:7319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7319)

  Source: [nuklear.h:4499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4499) · [LMX adapter: ui.lm2:7319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7319) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4482) · [LMX adapter: ui.lm2:7319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7319)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d18ecd9a1ba2b650).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4499 (nuklear: nk_str_append_text_runes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4499) · [LMX adapter: ui.lm2:7319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7319)

- [`ui\nk_str_append_text_utf8`](../../docs/core_catalog/bindings/ui.lm2#L7115)

  **Call shape [`nk_str_append_text_utf8`](../../docs/core_catalog/bindings/ui.lm2#L7115):**

  ```lm2
  ui\nuklear\nk_str_append_text_utf8(input_arg1 input_arg2 input_arg3)
  ```

  **Implementation in header:** [nuklear.h:8897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8897) · [LMX adapter: ui.lm2:7097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7097)

  Source: [nuklear.h:4497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4497) · [LMX adapter: ui.lm2:7097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7097) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4482) · [LMX adapter: ui.lm2:7097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7097)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b944ea843a35d78a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4497 (nuklear: nk_str_append_text_utf8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4497) · [LMX adapter: ui.lm2:7097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7097)

- [`ui\nk_str_at_rune`](../../docs/core_catalog/bindings/ui.lm2#L7287)

  **Call shape [`nk_str_at_rune`](../../docs/core_catalog/bindings/ui.lm2#L7287):**

  ```lm2
  ui\nuklear\nk_str_at_rune(input_arg1 input_pos input_unicode input_len)
  ```

  **Implementation in header:** [nuklear.h:9165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9165) · [LMX adapter: ui.lm2:7275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7275)

  Source: [nuklear.h:4518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4518) · [LMX adapter: ui.lm2:7275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7275) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4482) · [LMX adapter: ui.lm2:7275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7275)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b0efcf5327eee886).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4518 (nuklear: nk_str_at_rune)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4518) · [LMX adapter: ui.lm2:7275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7275)

- [`ui\nk_str_delete_runes`](../../docs/core_catalog/bindings/ui.lm2#L7238)

  **Call shape [`nk_str_delete_runes`](../../docs/core_catalog/bindings/ui.lm2#L7238):**

  ```lm2
  ui\nuklear\nk_str_delete_runes(input_arg1 input_pos input_len)
  ```

  **Implementation in header:** [nuklear.h:9134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9134) · [LMX adapter: ui.lm2:7222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7222)

  Source: [nuklear.h:4515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4515) · [LMX adapter: ui.lm2:7222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7222) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4482) · [LMX adapter: ui.lm2:7222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7222)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d03bf49accdd465c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4515 (nuklear: nk_str_delete_runes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4515) · [LMX adapter: ui.lm2:7222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7222)

- [`ui\nk_str_insert_at_rune`](../../docs/core_catalog/bindings/ui.lm2#L7199)

  **Call shape [`nk_str_insert_at_rune`](../../docs/core_catalog/bindings/ui.lm2#L7199):**

  ```lm2
  ui\nuklear\nk_str_insert_at_rune(input_arg1 input_pos input_arg3 input_arg4)
  ```

  **Implementation in header:** [nuklear.h:8993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8993) · [LMX adapter: ui.lm2:7178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7178)

  Source: [nuklear.h:4503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4503) · [LMX adapter: ui.lm2:7178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7178) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4482) · [LMX adapter: ui.lm2:7178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7178)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b50effded4a6df5f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4503 (nuklear: nk_str_insert_at_rune)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4503) · [LMX adapter: ui.lm2:7178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7178)

- [`ui\nk_str_insert_str_runes`](../../docs/core_catalog/bindings/ui.lm2#L7253)

  **Call shape [`nk_str_insert_str_runes`](../../docs/core_catalog/bindings/ui.lm2#L7253):**

  ```lm2
  ui\nuklear\nk_str_insert_str_runes(input_arg1 input_pos input_arg3)
  ```

  **Implementation in header:** [nuklear.h:9071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9071) · [LMX adapter: ui.lm2:7243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7243)

  Source: [nuklear.h:4510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4510) · [LMX adapter: ui.lm2:7243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7243) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4482) · [LMX adapter: ui.lm2:7243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7243)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_bf437a01d4c32765).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4510 (nuklear: nk_str_insert_str_runes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4510) · [LMX adapter: ui.lm2:7243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7243)

- [`ui\nk_str_insert_str_utf8`](../../docs/core_catalog/bindings/ui.lm2#L7173)

  **Call shape [`nk_str_insert_str_utf8`](../../docs/core_catalog/bindings/ui.lm2#L7173):**

  ```lm2
  ui\nuklear\nk_str_insert_str_utf8(input_arg1 input_pos input_arg3)
  ```

  **Implementation in header:** [nuklear.h:9037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9037) · [LMX adapter: ui.lm2:7155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7155)

  Source: [nuklear.h:4508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4508) · [LMX adapter: ui.lm2:7155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7155) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4482) · [LMX adapter: ui.lm2:7155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7155)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_cfba6f4d0a574645).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4508 (nuklear: nk_str_insert_str_utf8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4508) · [LMX adapter: ui.lm2:7155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7155)

- [`ui\nk_str_insert_text_runes`](../../docs/core_catalog/bindings/ui.lm2#L7270)

  **Call shape [`nk_str_insert_text_runes`](../../docs/core_catalog/bindings/ui.lm2#L7270):**

  ```lm2
  ui\nuklear\nk_str_insert_text_runes(input_arg1 input_pos input_arg3 input_arg4)
  ```

  **Implementation in header:** [nuklear.h:9055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9055) · [LMX adapter: ui.lm2:7258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7258)

  Source: [nuklear.h:4509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4509) · [LMX adapter: ui.lm2:7258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7258) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4482) · [LMX adapter: ui.lm2:7258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7258)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_55515f68e834d37b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4509 (nuklear: nk_str_insert_text_runes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4509) · [LMX adapter: ui.lm2:7258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7258)

- [`ui\nk_str_insert_text_utf8`](../../docs/core_catalog/bindings/ui.lm2#L7217)

  **Call shape [`nk_str_insert_text_utf8`](../../docs/core_catalog/bindings/ui.lm2#L7217):**

  ```lm2
  ui\nuklear\nk_str_insert_text_utf8(input_arg1 input_pos input_arg3 input_arg4)
  ```

  **Implementation in header:** [nuklear.h:9022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9022) · [LMX adapter: ui.lm2:7178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7178)

  Source: [nuklear.h:4507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4507) · [LMX adapter: ui.lm2:7178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7178) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4482) · [LMX adapter: ui.lm2:7178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7178)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d4ae6936700f7362).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4507 (nuklear: nk_str_insert_text_utf8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4507) · [LMX adapter: ui.lm2:7178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7178)

- [`ui\nk_str_remove_runes`](../../docs/core_catalog/bindings/ui.lm2#L7150)

  **Call shape [`nk_str_remove_runes`](../../docs/core_catalog/bindings/ui.lm2#L7150):**

  ```lm2
  ui\nuklear\nk_str_remove_runes(input_str input_len)
  ```

  **Implementation in header:** [nuklear.h:9096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9096) · [LMX adapter: ui.lm2:7143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7143)

  Source: [nuklear.h:4513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4513) · [LMX adapter: ui.lm2:7143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7143) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4482) · [LMX adapter: ui.lm2:7143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7143)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_84984517c89e8617).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4513 (nuklear: nk_str_remove_runes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4513) · [LMX adapter: ui.lm2:7143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7143)

- [`ui\nk_str_rune_at`](../../docs/core_catalog/bindings/ui.lm2#L2092)

  **Call shape [`nk_str_rune_at`](../../docs/core_catalog/bindings/ui.lm2#L2092):**

  ```lm2
  ui\nuklear\nk_str_rune_at(input_arg1 input_pos)
  ```

  **Implementation in header:** [nuklear.h:9244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-9244) · [LMX adapter: ui.lm2:2084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2084)

  Source: [nuklear.h:4519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4519) · [LMX adapter: ui.lm2:2084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2084) · [nuklear.h:4482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4482) · [LMX adapter: ui.lm2:2084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2084)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_c799a8f91cfdb4be).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4519 (nuklear: nk_str_rune_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4519) · [LMX adapter: ui.lm2:2084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-2084)

- [`ui\nk_utf_at`](../../docs/core_catalog/bindings/ui.lm2#L1330)

  **Call shape [`nk_utf_at`](../../docs/core_catalog/bindings/ui.lm2#L1330):**

  ```lm2
  ui\nuklear\nk_utf_at(input_buffer input_length input_index input_unicode input_len)
  ```

  **Implementation in header:** [nuklear.h:8530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8530) · [LMX adapter: ui.lm2:1318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1318)

  Source: [nuklear.h:4089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4089) · [LMX adapter: ui.lm2:1318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1318) · [nuklear.h:4089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4089) · [LMX adapter: ui.lm2:1318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1318)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ccef0908ebf2c811).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4089 (nuklear: nk_utf_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4089) · [LMX adapter: ui.lm2:1318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1318)

- [`ui\nk_utf_decode`](../../docs/core_catalog/bindings/ui.lm2#L1344)

  **Call shape [`nk_utf_decode`](../../docs/core_catalog/bindings/ui.lm2#L1344):**

  ```lm2
  ui\nuklear\nk_utf_decode(input_arg1 input_arg2 input_arg3)
  ```

  **Implementation in header:** [nuklear.h:8459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8459) · [LMX adapter: ui.lm2:1335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1335)

  Source: [nuklear.h:4086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4086) · [LMX adapter: ui.lm2:1335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1335) · [nuklear.h:4086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4086) · [LMX adapter: ui.lm2:1335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1335)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_27724940f9cd028a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4086 (nuklear: nk_utf_decode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4086) · [LMX adapter: ui.lm2:1335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1335)

- [`ui\nk_utf_encode`](../../docs/core_catalog/bindings/ui.lm2#L1506)

  **Call shape [`nk_utf_encode`](../../docs/core_catalog/bindings/ui.lm2#L1506):**

  ```lm2
  ui\nuklear\nk_utf_encode(input_arg1 input_arg2 input_arg3)
  ```

  **Implementation in header:** [nuklear.h:8492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8492) · [LMX adapter: ui.lm2:1497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1497)

  Source: [nuklear.h:4087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4087) · [LMX adapter: ui.lm2:1497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1497) · [nuklear.h:4087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4087) · [LMX adapter: ui.lm2:1497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1497)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_40dc31df401139f1).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4087 (nuklear: nk_utf_encode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4087) · [LMX adapter: ui.lm2:1497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1497)

- [`ui\nk_utf_len`](../../docs/core_catalog/bindings/ui.lm2#L1297)

  **Call shape [`nk_utf_len`](../../docs/core_catalog/bindings/ui.lm2#L1297):**

  ```lm2
  ui\nuklear\nk_utf_len(input_arg1 input_byte_len)
  ```

  <a id="worked-capi_a9639d1458ff17a8"></a>
  **LMX example · `nk_utf_len`**

  Compare the result of `nk_utf_len` with a threshold of 16, including the boundary.

  ```lm2
  int:
      measured := ui\nuklear\nk_utf_len(inputCharPtr1 byte_len)
      atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **Implementation in header:** [nuklear.h:8507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8507) · [LMX adapter: ui.lm2:1290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1290)

  Source: [nuklear.h:4088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4088) · [LMX adapter: ui.lm2:1290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1290) · [nuklear.h:8507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-8507) · [LMX adapter: ui.lm2:1290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1290)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a9639d1458ff17a8).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:4088 (nuklear: nk_utf_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-4088) · [LMX adapter: ui.lm2:1290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1290)

[All operator groups](../operators.en.md) · [User interfaces](ui.en.md)
