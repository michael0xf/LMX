# Controls and widgets

Controls and widgets — the microui and Nuklear libraries.

[All operator groups](../operators.en.md) · [User interfaces](ui.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `ui`.

A widget receives its current state and reports interaction. Place it in an active window or container, provide the editable value and handle changes; dropdowns and popups add their own content regions.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| microui | [Help](../../docs/core_catalog/bindings/graphics_microui.help.lm2) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L9) | Build immediate-mode UI command lists with explicit context and rectangle state. |
| Nuklear | [Help](../../docs/core_catalog/bindings/graphics_nuklear.help.lm2) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L916) | Build immediate-mode interfaces with explicit contexts, input state and drawing commands; text helpers are also available. |

<a id="purpose-widgets"></a>
## Controls and widgets

### Trees and expandable sections

A tree node or header expands a nested widget region.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `arg1` (`ctx`) | The tree context; each successful push/begin has a matching pop/end. |
| `label`, `opt`, `arg2` (`type`), `title` | The node label and tree-element kind; opt supplies Microui options. |
| `initial_state`, `selected`, `state` | Initial_state supplies initial collapse state. State and selected are pointers: the widget reads and updates expansion and selection. |
| `hash`, `len`, `seed`, `seed` (`line`) | The len input hash bytes and seed form a stable node ID independent of the displayed title. |

- [`ui\mu_begin_treenode_ex`](../../docs/core_catalog/bindings/ui.lm2#L118)

  **Call shape [`mu_begin_treenode_ex`](../../docs/core_catalog/bindings/ui.lm2#L118):**

  ```lm2
  ui\microui\mu_begin_treenode_ex(input_ctx input_label input_opt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [microui.c:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-972)

  Source: [microui.h:286](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L286) · [microui.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L286)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_0a37f6f91a932946).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_begin_treenode_ex](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L286)

- [`ui\mu_end_treenode`](../../docs/core_catalog/bindings/ui.lm2#L777)

  **Call shape [`mu_end_treenode`](../../docs/core_catalog/bindings/ui.lm2#L777):**

  ```lm2
  ui\microui\mu_end_treenode(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [microui.c:982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-982)

  Source: [microui.h:287](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L287)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_d8c8b7ec74853b0a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_end_treenode](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L287)

- [`ui\mu_header_ex`](../../docs/core_catalog/bindings/ui.lm2#L125)

  **Call shape [`mu_header_ex`](../../docs/core_catalog/bindings/ui.lm2#L125):**

  ```lm2
  ui\microui\mu_header_ex(input_ctx input_label input_opt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [microui.c:967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-967)

  Source: [microui.h:285](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L285) · [microui.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L285)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_db951bd3d78f0130).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_header_ex](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L285)

- [`ui\nk_tree_element_pop`](../../docs/core_catalog/bindings/ui.lm2#L8965)

  **Upstream usage excerpt:**

  ```c
                  sel_nodes[i] = node_select;
          }
          nk_layout_row_static(ctx, 18, 100, 1);
          for (j = 0; j < 4; ++j)
              nk_selectable_symbol_label(ctx, NK_SYMBOL_CIRCLE_SOLID, (sel_nodes[j]) ? "Selected": "Unselected", NK_TEXT_RIGHT, &sel_nodes[j]);
          nk_tree_element_pop(ctx);
      }
      nk_layout_row_static(ctx, 18, 100, 1);
      for (i = 1; i < 8; ++i)
          nk_selectable_symbol_label(ctx, NK_SYMBOL_CIRCLE_SOLID, (selected[i]) ? "Selected": "Unselected", NK_TEXT_RIGHT, &selected[i]);
      nk_tree_element_pop(ctx);
  }
  nk_tree_pop(ctx);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_tree_element_pop`](../../docs/core_catalog/bindings/ui.lm2#L8965):**

  ```lm2
  ui\nuklear\nk_tree_element_pop(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:23364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23364)

  Source: [nuklear.h:3286](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3286) · [overview.c:1123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L1123)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1e7d4b45c273d94c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_tree_element_pop](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3286)

- [`ui\nk_tree_element_push_hashed`](../../docs/core_catalog/bindings/ui.lm2#L5605)

  **Call shape [`nk_tree_element_push_hashed`](../../docs/core_catalog/bindings/ui.lm2#L5605):**

  ```lm2
  ui\nuklear\nk_tree_element_push_hashed(input_arg1 input_arg2 input_title input_initial_state input_selected input_hash input_len input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:23350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23350)

  Source: [nuklear.h:3284](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3284) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ccecac541ae04e23).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_tree_element_push_hashed](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3284)

- [`ui\nk_tree_pop`](../../docs/core_catalog/bindings/ui.lm2#L8972)

  # # nk_tree_pop Ends a collapsabale UI section ```c void nk_tree_pop(struct nk_context*); ```

  **Upstream usage excerpt:**

  ```c
      nk_menu_item_label(ctx, "New", NK_TEXT_LEFT);
      nk_menu_item_label(ctx, "Open", NK_TEXT_LEFT);
      nk_menu_item_label(ctx, "Save", NK_TEXT_LEFT);
      nk_menu_item_label(ctx, "Close", NK_TEXT_LEFT);
      nk_menu_item_label(ctx, "Exit", NK_TEXT_LEFT);
      nk_tree_pop(ctx);
  } else menu_state = (menu_state == MENU_FILE) ? MENU_NONE: menu_state;

  state = (menu_state == MENU_EDIT) ? NK_MAXIMIZED: NK_MINIMIZED;
  if (nk_tree_state_push(ctx, NK_TREE_TAB, "EDIT", &state)) {
      menu_state = MENU_EDIT;
      nk_menu_item_label(ctx, "Copy", NK_TEXT_LEFT);
      nk_menu_item_label(ctx, "Delete", NK_TEXT_LEFT);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_tree_pop`](../../docs/core_catalog/bindings/ui.lm2#L8972):**

  ```lm2
  ui\nuklear\nk_tree_pop(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:23207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23207)

  Source: [nuklear.h:3219](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3219) · [nuklear.h:3230](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3230)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_32608a5b40f2167e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_tree_pop](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3230)

- [`ui\nk_tree_push_hashed`](../../docs/core_catalog/bindings/ui.lm2#L5580)

  # # nk_tree_push_hashed Start a collapsible UI section with internal state management with full control over internal unique ID used to store state ```c nk_bool nk_tree_push_hashed(struct nk_context*, enum nk_tree_type, const char *title, enum nk_collapse_states initial_state, const char *hash, int len,int seed); ```

  **Result:** `true(1)` if visible and fillable with widgets or `false(0)` otherwise

  **Call shape [`nk_tree_push_hashed`](../../docs/core_catalog/bindings/ui.lm2#L5580):**

  ```lm2
  ui\nuklear\nk_tree_push_hashed(input_arg1 input_arg2 input_title input_initial_state input_hash input_len input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:23193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23193)

  Source: [nuklear.h:3129](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3129) · [nuklear.h:3149](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3149)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_efd02c6a1e819926).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_tree_push_hashed](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3149)

- [`ui\nk_tree_state_pop`](../../docs/core_catalog/bindings/ui.lm2#L8979)

  # # nk_tree_state_pop Ends a collapsabale UI section ```c void nk_tree_state_pop(struct nk_context*); ```

  **Call shape [`nk_tree_state_pop`](../../docs/core_catalog/bindings/ui.lm2#L8979):**

  ```lm2
  ui\nuklear\nk_tree_state_pop(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:23174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23174)

  Source: [nuklear.h:3269](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3269) · [nuklear.h:3280](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3280)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ba3a825a2699b783).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_tree_state_pop](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3280)

- [`ui\nk_tree_state_push`](../../docs/core_catalog/bindings/ui.lm2#L5627)

  # # nk_tree_state_push Start a collapsible UI section with external state management ```c nk_bool nk_tree_state_push(struct nk_context*, enum nk_tree_type, const char *title, enum nk_collapse_states *state); ```

  **Result:** `true(1)` if visible and fillable with widgets or `false(0)` otherwise

  **Upstream usage excerpt:**

  ```c
  enum menu_state {MENU_NONE,MENU_FILE, MENU_EDIT,MENU_VIEW,MENU_CHART};
  static enum menu_state menu_state = MENU_NONE;
  enum nk_collapse_states state;

  state = (menu_state == MENU_FILE) ? NK_MAXIMIZED: NK_MINIMIZED;
  if (nk_tree_state_push(ctx, NK_TREE_TAB, "FILE", &state)) {
      menu_state = MENU_FILE;
      nk_menu_item_label(ctx, "New", NK_TEXT_LEFT);
      nk_menu_item_label(ctx, "Open", NK_TEXT_LEFT);
      nk_menu_item_label(ctx, "Save", NK_TEXT_LEFT);
      nk_menu_item_label(ctx, "Close", NK_TEXT_LEFT);
      nk_menu_item_label(ctx, "Exit", NK_TEXT_LEFT);
      nk_tree_pop(ctx);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_tree_state_push`](../../docs/core_catalog/bindings/ui.lm2#L5627):**

  ```lm2
  ui\nuklear\nk_tree_state_push(input_arg1 input_arg2 input_title input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:23162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23162)

  Source: [nuklear.h:3232](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3232) · [nuklear.h:3248](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3248)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_2ab42c87768c7937).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_tree_state_push](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3248)

### Buttons and toggles

A button reports activation, while a toggle edits selection state.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `arg1` (`ctx`) | The context creating a button or recording a mouse event. |
| `label`, `icon`, `opt`, `state`, `arg2` (`color`) | Microui takes a label, icon ID and options; checkbox updates state through a pointer. Nk_button_color takes the button color. |
| `arg2` (`behavior`) | The NK_BUTTON_DEFAULT or NK_BUTTON_REPEATER response mode; push/pop changes it temporarily. |
| `arg2` (`id`), `x`, `y`, `down` | Input_button takes a mouse-button ID, coordinates and the new down state. |

- [`ui\mu_button_ex`](../../docs/core_catalog/bindings/ui.lm2#L153)

  **Call shape [`mu_button_ex`](../../docs/core_catalog/bindings/ui.lm2#L153):**

  ```lm2
  ui\microui\mu_button_ex(input_ctx input_label input_icon input_opt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [microui.c:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-732)

  Source: [microui.h:279](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L279) · [microui.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L279)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_bb254a3d1f6ce65d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_button_ex](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L279)

- [`ui\mu_checkbox`](../../docs/core_catalog/bindings/ui.lm2#L200)

  **Call shape [`mu_checkbox`](../../docs/core_catalog/bindings/ui.lm2#L200):**

  ```lm2
  ui\microui\mu_checkbox(input_ctx input_label input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [microui.c:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-750)

  Source: [microui.h:280](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L280) · [microui.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L280)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_45100e8e7c3ae024).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_checkbox](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L280)

- [`ui\nk_button_color`](../../docs/core_catalog/bindings/ui.lm2#L6815)

  **Upstream usage excerpt:**

  ```c
          updated = it;
      }

      /* ================= NODE CONTENT =====================*/
      nk_layout_row_dynamic(ctx, 25, 1);
      nk_button_color(ctx, it->color);
      it->color.r = (nk_byte)nk_propertyi(ctx, "#R:", 0, it->color.r, 255, 1,1);
      it->color.g = (nk_byte)nk_propertyi(ctx, "#G:", 0, it->color.g, 255, 1,1);
      it->color.b = (nk_byte)nk_propertyi(ctx, "#B:", 0, it->color.b, 255, 1,1);
      it->color.a = (nk_byte)nk_propertyi(ctx, "#A:", 0, it->color.a, 255, 1,1);
      /* ====================================================*/
      nk_group_end(ctx);
  }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_button_color`](../../docs/core_catalog/bindings/ui.lm2#L6815):**

  ```lm2
  ui\nuklear\nk_button_color(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:25420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25420)

  Source: [nuklear.h:3407](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3407) · [node_editor.c:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/node_editor.c#L207)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b2aadb8d339da16d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_button_color](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3407)

- [`ui\nk_button_pop_behavior`](../../docs/core_catalog/bindings/ui.lm2#L8732)

  **Call shape [`nk_button_pop_behavior`](../../docs/core_catalog/bindings/ui.lm2#L8732):**

  ```lm2
  ui\nuklear\nk_button_pop_behavior(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:25359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25359)

  Source: [nuklear.h:3424](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3424) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d2e8a8b76dcd5aee).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_button_pop_behavior](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3424)

- [`ui\nk_button_push_behavior`](../../docs/core_catalog/bindings/ui.lm2#L5100)

  **Call shape [`nk_button_push_behavior`](../../docs/core_catalog/bindings/ui.lm2#L5100):**

  ```lm2
  ui\nuklear\nk_button_push_behavior(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:25339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25339)

  Source: [nuklear.h:3423](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3423) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_29170fb70026f651).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_button_push_behavior](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3423)

- [`ui\nk_button_set_behavior`](../../docs/core_catalog/bindings/ui.lm2#L5111)

  **Upstream usage excerpt:**

  ```c
  {
      /* Buttons Widgets */
      nk_layout_row_static(ctx, 30, 100, 3);
      if (nk_button_label(ctx, "Button"))
          fprintf(stdout, "Button pressed!\n");
      nk_button_set_behavior(ctx, NK_BUTTON_REPEATER);
      if (nk_button_label(ctx, "Repeater"))
          fprintf(stdout, "Repeater is being pressed!\n");
      nk_button_set_behavior(ctx, NK_BUTTON_DEFAULT);
      nk_button_color(ctx, nk_rgb(0,0,255));

      nk_layout_row_static(ctx, 25, 25, 8);
      nk_button_symbol(ctx, NK_SYMBOL_CIRCLE_SOLID);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_button_set_behavior`](../../docs/core_catalog/bindings/ui.lm2#L5111):**

  ```lm2
  ui\nuklear\nk_button_set_behavior(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:25332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25332)

  Source: [nuklear.h:3422](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3422) · [overview.c:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L222)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_42dd631e3aa3ca11).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_button_set_behavior](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3422)

- [`ui\nk_input_button`](../../docs/core_catalog/bindings/ui.lm2#L5129)

  Mirrors the state of a specific mouse button to nuklear

  **Call shape [`nk_input_button`](../../docs/core_catalog/bindings/ui.lm2#L5129):**

  ```lm2
  ui\nuklear\nk_input_button(input_arg1 input_arg2 input_x input_y input_down)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:18352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18352)

  Source: [nuklear.h:876](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L876) · [nuklear.h:890](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L890)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b4630e8e1da6baa5).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_input_button](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L890)

### Numeric values

A widget defines the range and step for editing a value.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `arg1` (`ctx`) | The context for a numeric widget or color picker. |
| `value`, `val` (`value`), `val`, `cur` | In *_slider, knob, property_* and progress, a pointer holds the current value and receives the new one. Slide/propertyf/i/d/prog takes a value directly and returns its replacement. |
| `step`, `low`, `high`, `min` (`min_value`), `max` (`max_value`), `step` (`value_step`), `min`, `max` | The allowed range and adjustment step, measured in the value’s own units. |
| `fmt`, `opt`, `arg3` (`fmt`), `name` | Name labels a property; Microui fmt formats the number and opt supplies options. A color picker’s fmt selects NK_RGB or NK_RGBA. |
| `zero_direction`, `dead_zone_degrees`, `inc_per_pixel` | Inc_per_pixel is the value change per motion pixel. Zero_direction sets the knob’s zero heading; dead_zone_degrees is its inactive sector in degrees. |
| `arg2` (`color`) | Color_picker takes a color by value and returns the selected color; color_pick reads and updates it through a pointer. Nk_colorf components range from 0 to 1. |
| `modifyable`, `modifyable` (`is_modifyable`) | Permits user changes to the progress value. |

- [`ui\mu_number_ex`](../../docs/core_catalog/bindings/ui.lm2#L591)

  **Call shape [`mu_number_ex`](../../docs/core_catalog/bindings/ui.lm2#L591):**

  ```lm2
  ui\microui\mu_number_ex(input_ctx input_value input_step input_fmt input_opt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [microui.c:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-894)

  Source: [microui.h:284](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L284) · [microui.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L284)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_583ebf2abbe13ba1).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_number_ex](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L284)

- [`ui\mu_slider_ex`](../../docs/core_catalog/bindings/ui.lm2#L613)

  **Call shape [`mu_slider_ex`](../../docs/core_catalog/bindings/ui.lm2#L613):**

  ```lm2
  ui\microui\mu_slider_ex(input_ctx input_value input_low input_high input_step input_fmt input_opt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [microui.c:852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-852)

  Source: [microui.h:283](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L283) · [microui.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L283)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_f31ff2ffb4c9cfce).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_slider_ex](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L283)

- [`ui\nk_color_pick`](../../docs/core_catalog/bindings/ui.lm2#L6730)

  **Call shape [`nk_color_pick`](../../docs/core_catalog/bindings/ui.lm2#L6730):**

  ```lm2
  ui\nuklear\nk_color_pick(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:30284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-30284)

  Source: [nuklear.h:3505](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3505) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_72a025a7ef8ba719).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_color_pick](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3505)

- [`ui\nk_color_picker`](../../docs/core_catalog/bindings/ui.lm2#L6876)

  **Upstream usage excerpt:**

  ```c
  if (nk_combo_begin_color(ctx, nk_rgb_cf(combo_color2), nk_vec2(200,400))) {
      enum color_mode {COL_RGB, COL_HSV};
      static int col_mode = COL_RGB;
      #ifndef DEMO_DO_NOT_USE_COLOR_PICKER
      nk_layout_row_dynamic(ctx, 120, 1);
      combo_color2 = nk_color_picker(ctx, combo_color2, NK_RGBA);
      #endif

      nk_layout_row_dynamic(ctx, 25, 2);
      col_mode = nk_option_label(ctx, "RGB", col_mode == COL_RGB) ? COL_RGB : col_mode;
      col_mode = nk_option_label(ctx, "HSV", col_mode == COL_HSV) ? COL_HSV : col_mode;

      nk_layout_row_dynamic(ctx, 25, 1);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_color_picker`](../../docs/core_catalog/bindings/ui.lm2#L6876):**

  ```lm2
  ui\nuklear\nk_color_picker(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:30312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-30312)

  Source: [nuklear.h:3504](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3504) · [overview.c:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L452)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_bf1da5449abed81a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_color_picker](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3504)

- [`ui\nk_knob_float`](../../docs/core_catalog/bindings/ui.lm2#L5925)

  **Upstream usage excerpt:**

  ```c

  nk_layout_row(ctx, NK_STATIC, 40, 2, ratio);
  nk_labelf(ctx, NK_TEXT_LEFT, "Knob int: %d", int_knob);
  nk_knob_int(ctx, 0, &int_knob, 10, 1, NK_DOWN, 60.0f);
  nk_labelf(ctx, NK_TEXT_LEFT, "Knob float: %.2f", float_knob);
  nk_knob_float(ctx, 0, &float_knob, 5.0, 0.5f, NK_DOWN, 60.0f);

  nk_layout_row(ctx, NK_STATIC, 25, 2, ratio);
  nk_label(ctx, "Property float:", NK_TEXT_LEFT);
  nk_property_float(ctx, "Float:", 0, &property_float, 64.0f, 0.1f, 0.2f);
  nk_label(ctx, "Property int:", NK_TEXT_LEFT);
  nk_property_int(ctx, "Int:", 0, &property_int, 100, 1, 1);
  nk_label(ctx, "Property neg:", NK_TEXT_LEFT);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_knob_float`](../../docs/core_catalog/bindings/ui.lm2#L5925):**

  ```lm2
  ui\nuklear\nk_knob_float(input_arg1 input_min input_val input_max input_step input_zero_direction input_dead_zone_degrees)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:26852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-26852)

  Source: [nuklear.h:3488](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3488) · [overview.c:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L308)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d1a5123aba165859).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_knob_float](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3488)

- [`ui\nk_knob_int`](../../docs/core_catalog/bindings/ui.lm2#L6012)

  **Upstream usage excerpt:**

  ```c
  nk_labelf(ctx, NK_TEXT_LEFT, "Progressbar: %u" , (int)prog_value);
  nk_progress(ctx, &prog_value, 100, NK_MODIFIABLE);

  nk_layout_row(ctx, NK_STATIC, 40, 2, ratio);
  nk_labelf(ctx, NK_TEXT_LEFT, "Knob int: %d", int_knob);
  nk_knob_int(ctx, 0, &int_knob, 10, 1, NK_DOWN, 60.0f);
  nk_labelf(ctx, NK_TEXT_LEFT, "Knob float: %.2f", float_knob);
  nk_knob_float(ctx, 0, &float_knob, 5.0, 0.5f, NK_DOWN, 60.0f);

  nk_layout_row(ctx, NK_STATIC, 25, 2, ratio);
  nk_label(ctx, "Property float:", NK_TEXT_LEFT);
  nk_property_float(ctx, "Float:", 0, &property_float, 64.0f, 0.1f, 0.2f);
  nk_label(ctx, "Property int:", NK_TEXT_LEFT);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_knob_int`](../../docs/core_catalog/bindings/ui.lm2#L6012):**

  ```lm2
  ui\nuklear\nk_knob_int(input_arg1 input_min input_val input_max input_step input_zero_direction input_dead_zone_degrees)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:26888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-26888)

  Source: [nuklear.h:3489](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3489) · [overview.c:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L306)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_3a1adb3d0c8396ac).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_knob_int](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3489)

- [`ui\nk_prog`](../../docs/core_catalog/bindings/ui.lm2#L6222)

  **Call shape [`nk_prog`](../../docs/core_catalog/bindings/ui.lm2#L6222):**

  ```lm2
  ui\nuklear\nk_prog(input_arg1 input_cur input_max input_modifyable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:27050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-27050)

  Source: [nuklear.h:3497](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3497) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ba299f9dd1b55b4a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_prog](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3497)

- [`ui\nk_progress`](../../docs/core_catalog/bindings/ui.lm2#L6624)

  **Upstream usage excerpt:**

  ```c
      nk_layout_row_dynamic(ctx, 25, 1);
      if (nk_menu_item_label(ctx, "Hide", NK_TEXT_LEFT))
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
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_progress`](../../docs/core_catalog/bindings/ui.lm2#L6624):**

  ```lm2
  ui\nuklear\nk_progress(input_arg1 input_cur input_max input_modifyable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:27019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-27019)

  Source: [nuklear.h:3496](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3496) · [overview.c:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a3f157ba6e1ee000).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_progress](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3496)

- [`ui\nk_property_double`](../../docs/core_catalog/bindings/ui.lm2#L3577)

  # # nk_property_double Double property directly modifying a passed in value

  **Result:** `true(1)` if the value changed

  **Call shape [`nk_property_double`](../../docs/core_catalog/bindings/ui.lm2#L3577):**

  ```lm2
  ui\nuklear\nk_property_double(input_arg1 input_name input_min input_val input_max input_step input_inc_per_pixel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:29722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-29722)

  Source: [nuklear.h:3630](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3630) · [nuklear.h:3652](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3652)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_0ba32387f8b34bce).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_property_double](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3652)

- [`ui\nk_property_float`](../../docs/core_catalog/bindings/ui.lm2#L3753)

  # # nk_property_float Float property directly modifying a passed in value

  **Result:** `true(1)` if the value changed

  **Upstream usage excerpt:**

  ```c
  nk_labelf(ctx, NK_TEXT_LEFT, "Knob float: %.2f", float_knob);
  nk_knob_float(ctx, 0, &float_knob, 5.0, 0.5f, NK_DOWN, 60.0f);

  nk_layout_row(ctx, NK_STATIC, 25, 2, ratio);
  nk_label(ctx, "Property float:", NK_TEXT_LEFT);
  nk_property_float(ctx, "Float:", 0, &property_float, 64.0f, 0.1f, 0.2f);
  nk_label(ctx, "Property int:", NK_TEXT_LEFT);
  nk_property_int(ctx, "Int:", 0, &property_int, 100, 1, 1);
  nk_label(ctx, "Property neg:", NK_TEXT_LEFT);
  nk_property_int(ctx, "Neg:", -10, &property_neg, 10, 1, 1);

  nk_layout_row_dynamic(ctx, 25, 1);
  nk_label(ctx, "Range:", NK_TEXT_LEFT);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_property_float`](../../docs/core_catalog/bindings/ui.lm2#L3753):**

  ```lm2
  ui\nuklear\nk_property_float(input_arg1 input_name input_min input_val input_max input_step input_inc_per_pixel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:29705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-29705)

  Source: [nuklear.h:3606](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3606) · [nuklear.h:3628](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3628)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_388c0dbb79f3c57b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_property_float](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3628)

- [`ui\nk_property_int`](../../docs/core_catalog/bindings/ui.lm2#L4228)

  Properties Properties are the main value modification widgets in Nuklear. Changing a value can be achieved by dragging, adding/removing incremental steps on button click or by directly typing a number.

  **Result:** `true(1)` if the value changed

  **Upstream usage excerpt:**

  ```c

  nk_layout_row(ctx, NK_STATIC, 25, 2, ratio);
  nk_label(ctx, "Property float:", NK_TEXT_LEFT);
  nk_property_float(ctx, "Float:", 0, &property_float, 64.0f, 0.1f, 0.2f);
  nk_label(ctx, "Property int:", NK_TEXT_LEFT);
  nk_property_int(ctx, "Int:", 0, &property_int, 100, 1, 1);
  nk_label(ctx, "Property neg:", NK_TEXT_LEFT);
  nk_property_int(ctx, "Neg:", -10, &property_neg, 10, 1, 1);

  nk_layout_row_dynamic(ctx, 25, 1);
  nk_label(ctx, "Range:", NK_TEXT_LEFT);
  nk_layout_row_dynamic(ctx, 25, 3);
  nk_property_float(ctx, "#min:", 0, &range_float_min, range_float_max, 1.0f, 0.2f);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_property_int`](../../docs/core_catalog/bindings/ui.lm2#L4228):**

  ```lm2
  ui\nuklear\nk_property_int(input_arg1 input_name input_min input_val input_max input_step input_inc_per_pixel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:29688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-29688)

  Source: [nuklear.h:3511](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3511) · [nuklear.h:3604](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3604)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ab3d76a2782a8fc3).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_property_int](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3604)

- [`ui\nk_propertyd`](../../docs/core_catalog/bindings/ui.lm2#L3552)

  # # nk_propertyd Float property modifying a passed in value and returning the new value

  **Result:** the new modified double value

  **Call shape [`nk_propertyd`](../../docs/core_catalog/bindings/ui.lm2#L3552):**

  ```lm2
  ui\nuklear\nk_propertyd(input_arg1 input_name input_min input_val input_max input_step input_inc_per_pixel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:29767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-29767)

  Source: [nuklear.h:3698](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3698) · [nuklear.h:3718](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3718)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_55bed1b9610e37be).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_propertyd](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3718)

- [`ui\nk_propertyf`](../../docs/core_catalog/bindings/ui.lm2#L3728)

  # # nk_propertyf Float property modifying a passed in value and returning the new value

  **Result:** the new modified float value

  **Upstream usage excerpt:**

  ```c
  col_mode = nk_option_label(ctx, "RGB", col_mode == COL_RGB) ? COL_RGB : col_mode;
  col_mode = nk_option_label(ctx, "HSV", col_mode == COL_HSV) ? COL_HSV : col_mode;

  nk_layout_row_dynamic(ctx, 25, 1);
  if (col_mode == COL_RGB) {
      combo_color2.r = nk_propertyf(ctx, "#R:", 0, combo_color2.r, 1.0f, 0.01f,0.005f);
      combo_color2.g = nk_propertyf(ctx, "#G:", 0, combo_color2.g, 1.0f, 0.01f,0.005f);
      combo_color2.b = nk_propertyf(ctx, "#B:", 0, combo_color2.b, 1.0f, 0.01f,0.005f);
      combo_color2.a = nk_propertyf(ctx, "#A:", 0, combo_color2.a, 1.0f, 0.01f,0.005f);
  } else {
      float hsva[4];
      nk_colorf_hsva_fv(hsva, combo_color2);
      hsva[0] = nk_propertyf(ctx, "#H:", 0, hsva[0], 1.0f, 0.01f,0.05f);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_propertyf`](../../docs/core_catalog/bindings/ui.lm2#L3728):**

  ```lm2
  ui\nuklear\nk_propertyf(input_arg1 input_name input_min input_val input_max input_step input_inc_per_pixel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:29753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-29753)

  Source: [nuklear.h:3676](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3676) · [nuklear.h:3696](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3696)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_659ec75029032d58).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_propertyf](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3696)

- [`ui\nk_propertyi`](../../docs/core_catalog/bindings/ui.lm2#L3846)

  # # nk_propertyi Integer property modifying a passed in value and returning the new value

  **Result:** the new modified integer value

  **Upstream usage excerpt:**

  ```c
      }

      /* ================= NODE CONTENT =====================*/
      nk_layout_row_dynamic(ctx, 25, 1);
      nk_button_color(ctx, it->color);
      it->color.r = (nk_byte)nk_propertyi(ctx, "#R:", 0, it->color.r, 255, 1,1);
      it->color.g = (nk_byte)nk_propertyi(ctx, "#G:", 0, it->color.g, 255, 1,1);
      it->color.b = (nk_byte)nk_propertyi(ctx, "#B:", 0, it->color.b, 255, 1,1);
      it->color.a = (nk_byte)nk_propertyi(ctx, "#A:", 0, it->color.a, 255, 1,1);
      /* ====================================================*/
      nk_group_end(ctx);
  }
  {
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_propertyi`](../../docs/core_catalog/bindings/ui.lm2#L3846):**

  ```lm2
  ui\nuklear\nk_propertyi(input_arg1 input_name input_min input_val input_max input_step input_inc_per_pixel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:29739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-29739)

  Source: [nuklear.h:3654](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3654) · [nuklear.h:3674](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3674)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_82aec9f2ce36c76b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_propertyi](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3674)

- [`ui\nk_slide_float`](../../docs/core_catalog/bindings/ui.lm2#L5835)

  **Call shape [`nk_slide_float`](../../docs/core_catalog/bindings/ui.lm2#L5835):**

  ```lm2
  ui\nuklear\nk_slide_float(input_arg1 input_min input_val input_max input_step)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:26623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-26623)

  Source: [nuklear.h:3478](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3478) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_5327ff951976f18c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_slide_float](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3478)

- [`ui\nk_slide_int`](../../docs/core_catalog/bindings/ui.lm2#L5970)

  **Upstream usage excerpt:**

  ```c
  /* slider color combobox */
  if (nk_combo_begin_color(ctx, combo_color, nk_vec2(200,200))) {
      float ratios[] = {0.15f, 0.85f};
      nk_layout_row(ctx, NK_DYNAMIC, 30, 2, ratios);
      nk_label(ctx, "R:", NK_TEXT_LEFT);
      combo_color.r = (nk_byte)nk_slide_int(ctx, 0, combo_color.r, 255, 5);
      nk_label(ctx, "G:", NK_TEXT_LEFT);
      combo_color.g = (nk_byte)nk_slide_int(ctx, 0, combo_color.g, 255, 5);
      nk_label(ctx, "B:", NK_TEXT_LEFT);
      combo_color.b = (nk_byte)nk_slide_int(ctx, 0, combo_color.b, 255, 5);
      nk_label(ctx, "A:", NK_TEXT_LEFT);
      combo_color.a = (nk_byte)nk_slide_int(ctx, 0, combo_color.a , 255, 5);
      nk_combo_end(ctx);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_slide_int`](../../docs/core_catalog/bindings/ui.lm2#L5970):**

  ```lm2
  ui\nuklear\nk_slide_int(input_arg1 input_min input_val input_max input_step)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:26628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-26628)

  Source: [nuklear.h:3479](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3479) · [overview.c:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L437)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_8e4737d20d182237).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_slide_int](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3479)

- [`ui\nk_slider_float`](../../docs/core_catalog/bindings/ui.lm2#L5902)

  **Upstream usage excerpt:**

  ```c
  nk_layout_row(ctx, NK_STATIC, 30, 2, ratio);
  nk_labelf(ctx, NK_TEXT_LEFT, "Slider int");
  nk_slider_int(ctx, 0, &int_slider, 10, 1);

  nk_label(ctx, "Slider float", NK_TEXT_LEFT);
  nk_slider_float(ctx, 0, &float_slider, 5.0, 0.5f);
  nk_labelf(ctx, NK_TEXT_LEFT, "Progressbar: %u" , (int)prog_value);
  nk_progress(ctx, &prog_value, 100, NK_MODIFIABLE);

  nk_layout_row(ctx, NK_STATIC, 40, 2, ratio);
  nk_labelf(ctx, NK_TEXT_LEFT, "Knob int: %d", int_knob);
  nk_knob_int(ctx, 0, &int_knob, 10, 1, NK_DOWN, 60.0f);
  nk_labelf(ctx, NK_TEXT_LEFT, "Knob float: %.2f", float_knob);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_slider_float`](../../docs/core_catalog/bindings/ui.lm2#L5902):**

  ```lm2
  ui\nuklear\nk_slider_float(input_arg1 input_min input_val input_max input_step)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:26589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-26589)

  Source: [nuklear.h:3480](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3480) · [overview.c:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L300)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_cc48ebd6850611ef).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_slider_float](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3480)

- [`ui\nk_slider_int`](../../docs/core_catalog/bindings/ui.lm2#L5989)

  **Upstream usage excerpt:**

  ```c
      if (nk_menu_item_label(ctx, "Hide", NK_TEXT_LEFT))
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
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_slider_int`](../../docs/core_catalog/bindings/ui.lm2#L5989):**

  ```lm2
  ui\nuklear\nk_slider_int(input_arg1 input_min input_val input_max input_step)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:26635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-26635)

  Source: [nuklear.h:3481](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3481) · [overview.c:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_f0dc553455fd9bfe).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_slider_int](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3481)

### Widget state and dimensions

Queries read widget bounds and interaction; settings control whether it is enabled.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `arg2` (`ctx`), `arg1` (`ctx`) | The current-widget context; disable_begin/end temporarily disables interaction with enclosed widgets. |
| `id`, `rect`, `opt` | Mu_update_control takes an item ID, rectangle and options to update its interaction state. |
| `arg1` (`bounds`) | Nk_widget writes the allocated widget rectangle to output bounds. |
| `arg2` (`btn`), `down` | The selected mouse button and press state to test. |

- [`ui\mu_update_control`](../../docs/core_catalog/bindings/ui.lm2#L398)

  **Call shape [`mu_update_control`](../../docs/core_catalog/bindings/ui.lm2#L398):**

  ```lm2
  ui\microui\mu_update_control(input_ctx input_id input_rect input_opt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [microui.c:679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-679)

  Source: [microui.h:266](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L266) · [microui.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/microui/src/microui.h#L266)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_d89900f84e1126cc).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: microui: mu_update_control](https://github.com/rxi/microui/blob/0850aba860959c3e75fb3e97120ca92957f9d057/src/microui.h#L266)

- [`ui\nk_widget`](../../docs/core_catalog/bindings/ui.lm2#L7761)

  **Upstream usage excerpt:**

  ```c
      /* allocate the complete window space for drawing */
      {
          struct nk_rect total_space;
          total_space = nk_window_get_content_region(ctx);
          nk_layout_row_dynamic(ctx, total_space.h, 1);
          nk_widget(&total_space, ctx);
          canvas->painter = nk_window_get_canvas(ctx);
      }

      return nk_true;
  }

  static void
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_widget`](../../docs/core_catalog/bindings/ui.lm2#L7761):**

  ```lm2
  ui\nuklear\nk_widget(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:23846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23846)

  Source: [nuklear.h:3325](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3325) · [canvas.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/canvas.c#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_7137042199abccbc).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_widget](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3325)

- [`ui\nk_widget_disable_begin`](../../docs/core_catalog/bindings/ui.lm2#L9002)

  **Upstream usage excerpt:**

  ```c
      nk_checkbox_label(ctx, "Disable widgets", &disable_widgets);
      nk_tree_pop(ctx);
  }

  if (disable_widgets)
          nk_widget_disable_begin(ctx);

  if (nk_tree_push(ctx, NK_TREE_TAB, "Widgets", NK_MINIMIZED))
  {
      enum options {A,B,C};
      static nk_bool checkbox_left_text_left;
      static nk_bool checkbox_centered_text_right;
      static nk_bool checkbox_right_text_right;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_widget_disable_begin`](../../docs/core_catalog/bindings/ui.lm2#L9002):**

  ```lm2
  ui\nuklear\nk_widget_disable_begin(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:23927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23927)

  Source: [nuklear.h:3336](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3336) · [overview.c:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L165)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_7e593afa9f63654c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_widget_disable_begin](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3336)

- [`ui\nk_widget_disable_end`](../../docs/core_catalog/bindings/ui.lm2#L9007)

  **Upstream usage excerpt:**

  ```c
      nk_link_label(ctx, "Centered link", NK_TEXT_CENTERED);
      nk_link_label(ctx, "Right aligned link", NK_TEXT_RIGHT);

      nk_widget_disable_begin(ctx);
      nk_link_label(ctx, "Disabled link", NK_TEXT_LEFT);
      nk_widget_disable_end(ctx);
      nk_tree_pop(ctx);
  }

  if (nk_tree_push(ctx, NK_TREE_NODE, "Button", NK_MINIMIZED))
  {
      /* Buttons Widgets */
      nk_layout_row_static(ctx, 30, 100, 3);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_widget_disable_end`](../../docs/core_catalog/bindings/ui.lm2#L9007):**

  ```lm2
  ui\nuklear\nk_widget_disable_end(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:23991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23991)

  Source: [nuklear.h:3337](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3337) · [overview.c:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L212)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1e227fafbaafc8ad).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_widget_disable_end](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3337)

- [`ui\nk_widget_has_mouse_click_down`](../../docs/core_catalog/bindings/ui.lm2#L2198)

  **Call shape [`nk_widget_has_mouse_click_down`](../../docs/core_catalog/bindings/ui.lm2#L2198):**

  ```lm2
  ui\nuklear\nk_widget_has_mouse_click_down(input_arg1 input_arg2 input_down)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:23823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23823)

  Source: [nuklear.h:3334](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3334) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_6257222150e73413).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_widget_has_mouse_click_down](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3334)

- [`ui\nk_widget_height`](../../docs/core_catalog/bindings/ui.lm2#L8423)

  **Call shape [`nk_widget_height`](../../docs/core_catalog/bindings/ui.lm2#L8423):**

  ```lm2
  ui\nuklear\nk_widget_height(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:23765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23765)

  Source: [nuklear.h:3331](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3331) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e1a3889ec7cf8385).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_widget_height](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3331)

- [`ui\nk_widget_is_hovered`](../../docs/core_catalog/bindings/ui.lm2#L8439)

  **Call shape [`nk_widget_is_hovered`](../../docs/core_catalog/bindings/ui.lm2#L8439):**

  ```lm2
  ui\nuklear\nk_widget_is_hovered(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:23777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23777)

  Source: [nuklear.h:3332](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3332) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_7ea49e098da3ca97).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_widget_is_hovered](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3332)

- [`ui\nk_widget_is_mouse_clicked`](../../docs/core_catalog/bindings/ui.lm2#L2183)

  **Call shape [`nk_widget_is_mouse_clicked`](../../docs/core_catalog/bindings/ui.lm2#L2183):**

  ```lm2
  ui\nuklear\nk_widget_is_mouse_clicked(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:23800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23800)

  Source: [nuklear.h:3333](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3333) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_10b6a923c4fc0907).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_widget_is_mouse_clicked](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3333)

- [`ui\nk_widget_width`](../../docs/core_catalog/bindings/ui.lm2#L8429)

  **Call shape [`nk_widget_width`](../../docs/core_catalog/bindings/ui.lm2#L8429):**

  ```lm2
  ui\nuklear\nk_widget_width(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:23753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23753)

  Source: [nuklear.h:3330](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3330) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a690eca7f174f7ec).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_widget_width](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3330)

### Plots and numeric indicators

A plot accepts a sequence of values, while an indicator displays a current value.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `arg1` (`ctx`) | The context for the chart or textual value indicator. |
| `arg2` (`type`), `count`, `min_value`, `max_value`, `num` (`count`), `min` (`min_value`), `max` (`max_value`) | The chart kind, point count and scale bounds. |
| `arg3` (`color`), `active` (`highlight`), `arg3` (`c`) | The line/bar color and active-point color; for value_color, the color being displayed. |
| `arg2` (`value`), `arg3` (`slot`), `values`, `offset`, `arg3` (`value`) | Push adds one value to slot; plot reads values. Offset is the starting position for circular array traversal. |
| `userdata`, `value_getter` | Plot_function calls value_getter with userdata and a point index instead of reading an array. |
| `prefix`, `prefix` (`p`) | The text preceding the displayed value. |

- [`ui\nk_chart_add_slot`](../../docs/core_catalog/bindings/ui.lm2#L5054)

  **Upstream usage excerpt:**

  ```c
  }

  /* mixed chart */
  nk_layout_row_dynamic(ctx, 100, 1);
  if (nk_chart_begin(ctx, NK_CHART_COLUMN, 32, 0.0f, 1.0f)) {
      nk_chart_add_slot(ctx, NK_CHART_LINES, 32, -1.0f, 1.0f);
      nk_chart_add_slot(ctx, NK_CHART_LINES, 32, -1.0f, 1.0f);
      for (id = 0, i = 0; i < 32; ++i) {
          nk_chart_push_slot(ctx, (float)fabs(sin(id)), 0);
          nk_chart_push_slot(ctx, (float)cos(id), 1);
          nk_chart_push_slot(ctx, (float)sin(id), 2);
          id += step;
      }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_chart_add_slot`](../../docs/core_catalog/bindings/ui.lm2#L5054):**

  ```lm2
  ui\nuklear\nk_chart_add_slot(input_ctx input_arg2 input_count input_min_value input_max_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:29893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-29893)

  Source: [nuklear.h:3768](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3768) · [overview.c:769](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L769)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_27bd45722d95311d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_chart_add_slot](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3768)

- [`ui\nk_chart_add_slot_colored`](../../docs/core_catalog/bindings/ui.lm2#L5075)

  **Upstream usage excerpt:**

  ```c
  nk_chart_end(ctx);

  /* mixed colored chart */
  nk_layout_row_dynamic(ctx, 100, 1);
  if (nk_chart_begin_colored(ctx, NK_CHART_LINES, nk_rgb(255,0,0), nk_rgb(150,0,0), 32, 0.0f, 1.0f)) {
      nk_chart_add_slot_colored(ctx, NK_CHART_LINES, nk_rgb(0,0,255), nk_rgb(0,0,150),32, -1.0f, 1.0f);
      nk_chart_add_slot_colored(ctx, NK_CHART_LINES, nk_rgb(0,255,0), nk_rgb(0,150,0), 32, -1.0f, 1.0f);
      for (id = 0, i = 0; i < 32; ++i) {
          nk_chart_push_slot(ctx, (float)fabs(sin(id)), 0);
          nk_chart_push_slot(ctx, (float)cos(id), 1);
          nk_chart_push_slot(ctx, (float)sin(id), 2);
          id += step;
      }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_chart_add_slot_colored`](../../docs/core_catalog/bindings/ui.lm2#L5075):**

  ```lm2
  ui\nuklear\nk_chart_add_slot_colored(input_ctx input_arg2 input_arg3 input_active input_count input_min_value input_max_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:29865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-29865)

  Source: [nuklear.h:3769](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3769) · [overview.c:783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L783)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_9b3316e9131ee8ee).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_chart_add_slot_colored](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3769)

- [`ui\nk_chart_begin`](../../docs/core_catalog/bindings/ui.lm2#L5166)

  **Upstream usage excerpt:**

  ```c
      if (nk_tree_state_push(ctx, NK_TREE_TAB, "CHART", &state)) {
          size_t i = 0;
          const float values[]={26.0f,13.0f,30.0f,15.0f,25.0f,10.0f,20.0f,40.0f,12.0f,8.0f,22.0f,28.0f};
          menu_state = MENU_CHART;
          nk_layout_row_dynamic(ctx, 150, 1);
          nk_chart_begin(ctx, NK_CHART_COLUMN, NK_LEN(values), 0, 50);
          for (i = 0; i < NK_LEN(values); ++i)
              nk_chart_push(ctx, values[i]);
          nk_chart_end(ctx);
          nk_tree_pop(ctx);
      } else menu_state = (menu_state == MENU_CHART) ? MENU_NONE: menu_state;
      nk_menu_end(ctx);
  }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_chart_begin`](../../docs/core_catalog/bindings/ui.lm2#L5166):**

  ```lm2
  ui\nuklear\nk_chart_begin(input_arg1 input_arg2 input_num input_min input_max)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:29858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-29858)

  Source: [nuklear.h:3766](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3766) · [overview.c:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L105)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_865053a488ca5a0b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_chart_begin](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3766)

- [`ui\nk_chart_begin_colored`](../../docs/core_catalog/bindings/ui.lm2#L5209)

  **Upstream usage excerpt:**

  ```c
  }
  nk_chart_end(ctx);

  /* mixed colored chart */
  nk_layout_row_dynamic(ctx, 100, 1);
  if (nk_chart_begin_colored(ctx, NK_CHART_LINES, nk_rgb(255,0,0), nk_rgb(150,0,0), 32, 0.0f, 1.0f)) {
      nk_chart_add_slot_colored(ctx, NK_CHART_LINES, nk_rgb(0,0,255), nk_rgb(0,0,150),32, -1.0f, 1.0f);
      nk_chart_add_slot_colored(ctx, NK_CHART_LINES, nk_rgb(0,255,0), nk_rgb(0,150,0), 32, -1.0f, 1.0f);
      for (id = 0, i = 0; i < 32; ++i) {
          nk_chart_push_slot(ctx, (float)fabs(sin(id)), 0);
          nk_chart_push_slot(ctx, (float)cos(id), 1);
          nk_chart_push_slot(ctx, (float)sin(id), 2);
          id += step;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_chart_begin_colored`](../../docs/core_catalog/bindings/ui.lm2#L5209):**

  ```lm2
  ui\nuklear\nk_chart_begin_colored(input_arg1 input_arg2 input_arg3 input_active input_num input_min input_max)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:29791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-29791)

  Source: [nuklear.h:3767](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3767) · [overview.c:782](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L782)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_bed8b4f8030e3121).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_chart_begin_colored](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3767)

- [`ui\nk_chart_end`](../../docs/core_catalog/bindings/ui.lm2#L8789)

  **Upstream usage excerpt:**

  ```c
          menu_state = MENU_CHART;
          nk_layout_row_dynamic(ctx, 150, 1);
          nk_chart_begin(ctx, NK_CHART_COLUMN, NK_LEN(values), 0, 50);
          for (i = 0; i < NK_LEN(values); ++i)
              nk_chart_push(ctx, values[i]);
          nk_chart_end(ctx);
          nk_tree_pop(ctx);
      } else menu_state = (menu_state == MENU_CHART) ? MENU_NONE: menu_state;
      nk_menu_end(ctx);
  }
  /* menu widgets */
  nk_layout_row_push(ctx, 70);
  nk_progress(ctx, &mprog, 100, NK_MODIFIABLE);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_chart_end`](../../docs/core_catalog/bindings/ui.lm2#L8789):**

  ```lm2
  ui\nuklear\nk_chart_end(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:30051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-30051)

  Source: [nuklear.h:3772](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3772) · [overview.c:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_4b2713901acb3abe).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_chart_end](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3772)

- [`ui\nk_chart_push`](../../docs/core_catalog/bindings/ui.lm2#L5723)

  **Upstream usage excerpt:**

  ```c
          const float values[]={26.0f,13.0f,30.0f,15.0f,25.0f,10.0f,20.0f,40.0f,12.0f,8.0f,22.0f,28.0f};
          menu_state = MENU_CHART;
          nk_layout_row_dynamic(ctx, 150, 1);
          nk_chart_begin(ctx, NK_CHART_COLUMN, NK_LEN(values), 0, 50);
          for (i = 0; i < NK_LEN(values); ++i)
              nk_chart_push(ctx, values[i]);
          nk_chart_end(ctx);
          nk_tree_pop(ctx);
      } else menu_state = (menu_state == MENU_CHART) ? MENU_NONE: menu_state;
      nk_menu_end(ctx);
  }
  /* menu widgets */
  nk_layout_row_push(ctx, 70);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_chart_push`](../../docs/core_catalog/bindings/ui.lm2#L5723):**

  ```lm2
  ui\nuklear\nk_chart_push(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:30046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-30046)

  Source: [nuklear.h:3770](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3770) · [overview.c:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_53730b20aa755b1a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_chart_push](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3770)

- [`ui\nk_chart_push_slot`](../../docs/core_catalog/bindings/ui.lm2#L5850)

  **Upstream usage excerpt:**

  ```c
  nk_layout_row_dynamic(ctx, 100, 1);
  if (nk_chart_begin(ctx, NK_CHART_COLUMN, 32, 0.0f, 1.0f)) {
      nk_chart_add_slot(ctx, NK_CHART_LINES, 32, -1.0f, 1.0f);
      nk_chart_add_slot(ctx, NK_CHART_LINES, 32, -1.0f, 1.0f);
      for (id = 0, i = 0; i < 32; ++i) {
          nk_chart_push_slot(ctx, (float)fabs(sin(id)), 0);
          nk_chart_push_slot(ctx, (float)cos(id), 1);
          nk_chart_push_slot(ctx, (float)sin(id), 2);
          id += step;
      }
  }
  nk_chart_end(ctx);

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_chart_push_slot`](../../docs/core_catalog/bindings/ui.lm2#L5850):**

  ```lm2
  ui\nuklear\nk_chart_push_slot(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:30020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-30020)

  Source: [nuklear.h:3771](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3771) · [overview.c:772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L772)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_15f8311bae7e4048).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_chart_push_slot](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3771)

- [`ui\nk_plot`](../../docs/core_catalog/bindings/ui.lm2#L5147)

  **Call shape [`nk_plot`](../../docs/core_catalog/bindings/ui.lm2#L5147):**

  ```lm2
  ui\nuklear\nk_plot(input_arg1 input_arg2 input_values input_count input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:30067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-30067)

  Source: [nuklear.h:3773](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3773) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_484044f824c0bad6).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_plot](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3773)

- [`ui\nk_plot_function`](../../docs/core_catalog/bindings/ui.lm2#L5186)

  **Call shape [`nk_plot_function`](../../docs/core_catalog/bindings/ui.lm2#L5186):**

  ```lm2
  ui\nuklear\nk_plot_function(input_arg1 input_arg2 input_userdata input_value_getter input_count input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:30092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-30092)

  Source: [nuklear.h:3774](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3774) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_40482db08a3d1a60).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_plot_function](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3774)

- [`ui\nk_value_bool`](../../docs/core_catalog/bindings/ui.lm2#L3780)

  **Call shape [`nk_value_bool`](../../docs/core_catalog/bindings/ui.lm2#L3780):**

  ```lm2
  ui\nuklear\nk_value_bool(input_arg1 input_prefix input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:24278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24278)

  Source: [nuklear.h:3375](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3375) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_2924798567e57118).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_value_bool](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3375)

- [`ui\nk_value_color_byte`](../../docs/core_catalog/bindings/ui.lm2#L4827)

  **Call shape [`nk_value_color_byte`](../../docs/core_catalog/bindings/ui.lm2#L4827):**

  ```lm2
  ui\nuklear\nk_value_color_byte(input_arg1 input_prefix input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:24299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24299)

  Source: [nuklear.h:3379](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3379) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_3f65388a67432577).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_value_color_byte](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3379)

- [`ui\nk_value_color_float`](../../docs/core_catalog/bindings/ui.lm2#L4835)

  **Call shape [`nk_value_color_float`](../../docs/core_catalog/bindings/ui.lm2#L4835):**

  ```lm2
  ui\nuklear\nk_value_color_float(input_arg1 input_prefix input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:24304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24304)

  Source: [nuklear.h:3380](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3380) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_fb87ab334baf4aea).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_value_color_float](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3380)

- [`ui\nk_value_color_hex`](../../docs/core_catalog/bindings/ui.lm2#L4843)

  **Call shape [`nk_value_color_hex`](../../docs/core_catalog/bindings/ui.lm2#L4843):**

  ```lm2
  ui\nuklear\nk_value_color_hex(input_arg1 input_prefix input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:24311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24311)

  Source: [nuklear.h:3381](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3381) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b6fcbc01b4a3a433).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_value_color_hex](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3381)

- [`ui\nk_value_float`](../../docs/core_catalog/bindings/ui.lm2#L3703)

  **Call shape [`nk_value_float`](../../docs/core_catalog/bindings/ui.lm2#L3703):**

  ```lm2
  ui\nuklear\nk_value_float(input_arg1 input_prefix input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:24293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24293)

  Source: [nuklear.h:3378](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3378) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_4e5e2dadefae1841).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_value_float](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3378)

- [`ui\nk_value_int`](../../docs/core_catalog/bindings/ui.lm2#L3788)

  **Call shape [`nk_value_int`](../../docs/core_catalog/bindings/ui.lm2#L3788):**

  ```lm2
  ui\nuklear\nk_value_int(input_arg1 input_prefix input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:24283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24283)

  Source: [nuklear.h:3376](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3376) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a93ded5c6fc6d38c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_value_int](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3376)

- [`ui\nk_value_uint`](../../docs/core_catalog/bindings/ui.lm2#L5020)

  **Call shape [`nk_value_uint`](../../docs/core_catalog/bindings/ui.lm2#L5020):**

  ```lm2
  ui\nuklear\nk_value_uint(input_arg1 input_prefix input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:24288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24288)

  Source: [nuklear.h:3377](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3377) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_0c820a467410a3b2).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_value_uint](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3377)

### Menus, popups and lists

A container opens a selection region and associates it with the current interface item.

| Arguments | Purpose and use |
| --- | --- |
| `arg1` (`ctx`), `ctx` | The menu, combo-box or tooltip context. |
| `items`, `count`, `items_separated_by_separator`, `separator` | Input items: a string array or a separator-delimited string. Count supplies the item count. |
| `item_getter`, `userdata`, `arg3` (`userdata`) | The handler receives userdata and an index, then writes a pointer to the item text. |
| `selected` | Combo takes the index by value and returns its replacement; combobox reads and updates selected through a pointer. |
| `item_height`, `size`, `color` | The item height and list size; combo_begin_color uses color for its collapsed button. |
| `arg2` (`text`), `arg3` (`bounds`), `arg4` (`timer`), `timer`, `arg5` (`clicked`), `text` | Tooltip text and hover bounds. Delay forms read and update timer across frames; clicked suppresses the tooltip after a click and resets on mouse motion. |
| `width`, `arg2` (`width`), `arg3` (`position`), `arg4` (`offset`), `position`, `offset`, `arg2` (`position`), `arg3` (`offset`) | The tooltip width, position relative to its anchor, and extra offset. |
| `arg2` (`fmt`), `arg3` (`args`), `arg4` (`fmt`), `arg5` (`args`) | The format and value list for tooltipfv forms. |
| `arg1`, `arg2`, `varargs` | Tooltipf: arg1 is the context, arg2 the format, and varargs its values. |
| `arg1`, `arg2`, `arg3`, `arg4`, `varargs` | Tooltipf_offset: arg1 is the context, arg2 position, arg3 offset, arg4 the format, and varargs its values. |

- [`ui\nk_combo`](../../docs/core_catalog/bindings/ui.lm2#L3506)

  **Upstream usage excerpt:**

  ```c
          /* style selector */
          nk_layout_row_dynamic(ctx, 0, 2);
          {
              int new_theme;
              nk_label(ctx, "Style:", NK_TEXT_LEFT);
              new_theme = nk_combo(ctx, themes, NK_LEN(themes), current_theme, 25, nk_vec2(200, 200));
              if (new_theme != current_theme) {
                  current_theme = new_theme;
                  set_style(ctx, current_theme);
              }
          }
  #endif

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_combo`](../../docs/core_catalog/bindings/ui.lm2#L3506):**

  ```lm2
  ui\nuklear\nk_combo(input_arg1 input_items input_count input_selected input_item_height input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:31040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31040)

  Source: [nuklear.h:3790](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3790) · [overview.c:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L141)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ca90941e8e168346).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_combo](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3790)

- [`ui\nk_combo_begin_color`](../../docs/core_catalog/bindings/ui.lm2#L6861)

  **Upstream usage excerpt:**

  ```c
  /* default combobox */
  nk_layout_row_static(ctx, 25, 200, 1);
  current_weapon = nk_combo(ctx, weapons, NK_LEN(weapons), current_weapon, 25, nk_vec2(200,200));

  /* slider color combobox */
  if (nk_combo_begin_color(ctx, combo_color, nk_vec2(200,200))) {
      float ratios[] = {0.15f, 0.85f};
      nk_layout_row(ctx, NK_DYNAMIC, 30, 2, ratios);
      nk_label(ctx, "R:", NK_TEXT_LEFT);
      combo_color.r = (nk_byte)nk_slide_int(ctx, 0, combo_color.r, 255, 5);
      nk_label(ctx, "G:", NK_TEXT_LEFT);
      combo_color.g = (nk_byte)nk_slide_int(ctx, 0, combo_color.g, 255, 5);
      nk_label(ctx, "B:", NK_TEXT_LEFT);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_combo_begin_color`](../../docs/core_catalog/bindings/ui.lm2#L6861):**

  ```lm2
  ui\nuklear\nk_combo_begin_color(input_arg1 input_color input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:30492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-30492)

  Source: [nuklear.h:3805](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3805) · [overview.c:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L433)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a69e5af71ed344d4).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_combo_begin_color](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3805)

- [`ui\nk_combo_callback`](../../docs/core_catalog/bindings/ui.lm2#L6035)

  **Call shape [`nk_combo_callback`](../../docs/core_catalog/bindings/ui.lm2#L6035):**

  ```lm2
  ui\nuklear\nk_combo_callback(input_arg1 input_item_getter input_userdata input_selected input_count input_item_height input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:31114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31114)

  Source: [nuklear.h:3793](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3793) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_42f621e299bda0b9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_combo_callback](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3793)

- [`ui\nk_combo_close`](../../docs/core_catalog/bindings/ui.lm2#L8801)

  **Upstream usage excerpt:**

  ```c
      nk_chart_begin(ctx, NK_CHART_COLUMN, NK_LEN(values), 0, 50);
      for (i = 0; i < NK_LEN(values); ++i) {
          nk_flags res = nk_chart_push(ctx, values[i]);
          if (res & NK_CHART_CLICKED) {
              chart_selection = values[i];
              nk_combo_close(ctx);
          }
      }
      nk_chart_end(ctx);
      nk_combo_end(ctx);
  }

  {
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_combo_close`](../../docs/core_catalog/bindings/ui.lm2#L8801):**

  ```lm2
  ui\nuklear\nk_combo_close(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:31035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31035)

  Source: [nuklear.h:3818](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3818) · [overview.c:521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L521)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d30abf6929b573d7).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_combo_close](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3818)

- [`ui\nk_combo_end`](../../docs/core_catalog/bindings/ui.lm2#L8807)

  **Upstream usage excerpt:**

  ```c
      combo_color.g = (nk_byte)nk_slide_int(ctx, 0, combo_color.g, 255, 5);
      nk_label(ctx, "B:", NK_TEXT_LEFT);
      combo_color.b = (nk_byte)nk_slide_int(ctx, 0, combo_color.b, 255, 5);
      nk_label(ctx, "A:", NK_TEXT_LEFT);
      combo_color.a = (nk_byte)nk_slide_int(ctx, 0, combo_color.a , 255, 5);
      nk_combo_end(ctx);
  }
  /* complex color combobox */
  if (nk_combo_begin_color(ctx, nk_rgb_cf(combo_color2), nk_vec2(200,400))) {
      enum color_mode {COL_RGB, COL_HSV};
      static int col_mode = COL_RGB;
      #ifndef DEMO_DO_NOT_USE_COLOR_PICKER
      nk_layout_row_dynamic(ctx, 120, 1);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_combo_end`](../../docs/core_catalog/bindings/ui.lm2#L8807):**

  ```lm2
  ui\nuklear\nk_combo_end(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:31031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31031)

  Source: [nuklear.h:3819](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3819) · [overview.c:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L444)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a35b8ffd64cc5f2c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_combo_end](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3819)

- [`ui\nk_combo_separator`](../../docs/core_catalog/bindings/ui.lm2#L3869)

  **Call shape [`nk_combo_separator`](../../docs/core_catalog/bindings/ui.lm2#L3869):**

  ```lm2
  ui\nuklear\nk_combo_separator(input_arg1 input_items_separated_by_separator input_separator input_selected input_count input_item_height input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:31065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31065)

  Source: [nuklear.h:3791](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3791) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d8e484dd41f90981).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_combo_separator](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3791)

- [`ui\nk_combobox`](../../docs/core_catalog/bindings/ui.lm2#L3527)

  **Call shape [`nk_combobox`](../../docs/core_catalog/bindings/ui.lm2#L3527):**

  ```lm2
  ui\nuklear\nk_combobox(input_arg1 input_items input_count input_selected input_item_height input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:31141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31141)

  Source: [nuklear.h:3794](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3794) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_35209b56bf1d7a93).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_combobox](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3794)

- [`ui\nk_combobox_callback`](../../docs/core_catalog/bindings/ui.lm2#L6058)

  **Call shape [`nk_combobox_callback`](../../docs/core_catalog/bindings/ui.lm2#L6058):**

  ```lm2
  ui\nuklear\nk_combobox_callback(input_arg1 input_item_getter input_arg3 input_selected input_count input_item_height input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:31166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31166)

  Source: [nuklear.h:3797](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3797) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_8557bd3d43426aec).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_combobox_callback](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3797)

- [`ui\nk_combobox_separator`](../../docs/core_catalog/bindings/ui.lm2#L4251)

  **Call shape [`nk_combobox_separator`](../../docs/core_catalog/bindings/ui.lm2#L4251):**

  ```lm2
  ui\nuklear\nk_combobox_separator(input_arg1 input_items_separated_by_separator input_separator input_selected input_count input_item_height input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:31157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31157)

  Source: [nuklear.h:3796](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3796) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_cbea3c5b0d43875b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_combobox_separator](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3796)

- [`ui\nk_do_tooltip`](../../docs/core_catalog/bindings/ui.lm2#L4892)

  **Call shape [`nk_do_tooltip`](../../docs/core_catalog/bindings/ui.lm2#L4892):**

  ```lm2
  ui\nuklear\nk_do_tooltip(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:31285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31285)

  Source: [nuklear.h:3841](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3841) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_c33651fc4f5b146f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_do_tooltip](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3841)

- [`ui\nk_do_tooltip_delay`](../../docs/core_catalog/bindings/ui.lm2#L4945)

  **Upstream usage excerpt:**

  ```c
      nk_tooltip(ctx, "This is a default tooltip");
  }

  bounds = nk_widget_bounds(ctx);
  nk_label(ctx, "Hover motionless for a default delayed tooltip", NK_TEXT_LEFT);
  nk_do_tooltip_delay(ctx, "This is a delayed tooltip", bounds, &delay_timer);

  bounds = nk_widget_bounds(ctx);
  nk_label(ctx, "Hover motionless longer a custom delayed tooltip", NK_TEXT_LEFT);
  if (nk_input_is_mouse_hovering_still_delay_rect(ctx, bounds, &delay_timer, 1.5)) {
      nk_tooltip(ctx, "This is a custom delayed tooltip");
  }

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_do_tooltip_delay`](../../docs/core_catalog/bindings/ui.lm2#L4945):**

  ```lm2
  ui\nuklear\nk_do_tooltip_delay(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:31298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31298)

  Source: [nuklear.h:3842](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3842) · [overview.c:887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L887)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_03820609ff2f353d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_do_tooltip_delay](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3842)

- [`ui\nk_do_tooltip_delay_clicked`](../../docs/core_catalog/bindings/ui.lm2#L4963)

  **Upstream usage excerpt:**

  ```c

  bounds = nk_widget_bounds(ctx);
  if (nk_button_label(ctx, "Delayed tooltip with click sensitivity")) {
      clicked = nk_true;
  }
  nk_do_tooltip_delay_clicked(ctx, "disappears when clicked, timer starts when you move again", bounds, &delay_timer, &clicked);


  bounds = nk_widget_bounds(ctx);
  nk_label(ctx, "Hover for Gnome-like tooltip", NK_TEXT_LEFT);
  if (nk_input_is_mouse_hovering_rect(in, bounds)) {
      struct nk_vec2 offset = { 0, -15 };
      nk_tooltip_offset(ctx, "Gnome bottom centers plus a -y offset", NK_BOTTOM_CENTER, offset);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_do_tooltip_delay_clicked`](../../docs/core_catalog/bindings/ui.lm2#L4963):**

  ```lm2
  ui\nuklear\nk_do_tooltip_delay_clicked(input_arg1 input_arg2 input_arg3 input_timer input_arg5)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:31312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31312)

  Source: [nuklear.h:3843](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3843) · [overview.c:899](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L899)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_31de100e81900ee8).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_do_tooltip_delay_clicked](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3843)

- [`ui\nk_menu_close`](../../docs/core_catalog/bindings/ui.lm2#L8905)

  **Call shape [`nk_menu_close`](../../docs/core_catalog/bindings/ui.lm2#L8905):**

  ```lm2
  ui\nuklear\nk_menu_close(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:22238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22238)

  Source: [nuklear.h:3874](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3874) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_3df82973286b0ac0).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_menu_close](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3874)

- [`ui\nk_menu_end`](../../docs/core_catalog/bindings/ui.lm2#L8911)

  **Upstream usage excerpt:**

  ```c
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
      static enum menu_state menu_state = MENU_NONE;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_menu_end`](../../docs/core_catalog/bindings/ui.lm2#L8911):**

  ```lm2
  ui\nuklear\nk_menu_end(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:22243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22243)

  Source: [nuklear.h:3875](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3875) · [overview.c:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_3009e3ae6440a38c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_menu_end](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3875)

- [`ui\nk_menubar_begin`](../../docs/core_catalog/bindings/ui.lm2#L8917)

  **Upstream usage excerpt:**

  ```c
  /* menubar */
  enum menu_states {MENU_DEFAULT, MENU_WINDOWS};
  static nk_size mprog = 60;
  static int mslider = 10;
  static nk_bool mcheck = nk_true;
  nk_menubar_begin(ctx);

  /* menu #1 */
  nk_layout_row_begin(ctx, NK_STATIC, 25, 5);
  nk_layout_row_push(ctx, 45);
  if (nk_menu_begin_label(ctx, "MENU", NK_TEXT_LEFT, nk_vec2(120, 200)))
  {
      static size_t prog = 40;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_menubar_begin`](../../docs/core_catalog/bindings/ui.lm2#L8917):**

  ```lm2
  ui\nuklear\nk_menubar_begin(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:21960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21960)

  Source: [nuklear.h:3858](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3858) · [overview.c:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_3baf14e597a549af).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_menubar_begin](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3858)

- [`ui\nk_menubar_end`](../../docs/core_catalog/bindings/ui.lm2#L8923)

  **Upstream usage excerpt:**

  ```c
      /* menu widgets */
      nk_layout_row_push(ctx, 70);
      nk_progress(ctx, &mprog, 100, NK_MODIFIABLE);
      nk_slider_int(ctx, 0, &mslider, 16, 1);
      nk_checkbox_label(ctx, "check", &mcheck);
      nk_menubar_end(ctx);
  }

  if (show_app_about)
  {
      /* about popup */
      static struct nk_rect s = {20, 100, 300, 190};
      if (nk_popup_begin(ctx, NK_POPUP_STATIC, "About", NK_WINDOW_CLOSABLE, s))
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_menubar_end`](../../docs/core_catalog/bindings/ui.lm2#L8923):**

  ```lm2
  ui\nuklear\nk_menubar_end(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:21997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21997)

  Source: [nuklear.h:3859](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3859) · [overview.c:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_2b6f6c2b1ebb6941).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_menubar_end](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3859)

- [`ui\nk_tooltip`](../../docs/core_catalog/bindings/ui.lm2#L3408)

  **Upstream usage excerpt:**

  ```c
  /* tooltips */
  nk_layout_row_static(ctx, 30, 400, 1);
  bounds = nk_widget_bounds(ctx);
  nk_label(ctx, "Hover for default tooltip", NK_TEXT_LEFT);
  if (nk_input_is_mouse_hovering_rect(in, bounds)) {
      nk_tooltip(ctx, "This is a default tooltip");
  }

  bounds = nk_widget_bounds(ctx);
  nk_label(ctx, "Hover motionless for a default delayed tooltip", NK_TEXT_LEFT);
  nk_do_tooltip_delay(ctx, "This is a delayed tooltip", bounds, &delay_timer);

  bounds = nk_widget_bounds(ctx);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_tooltip`](../../docs/core_catalog/bindings/ui.lm2#L3408):**

  ```lm2
  ui\nuklear\nk_tooltip(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:31359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31359)

  Source: [nuklear.h:3839](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3839) · [overview.c:882](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L882)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_050a942ddf9b75c0).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_tooltip](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3839)

- [`ui\nk_tooltip_begin`](../../docs/core_catalog/bindings/ui.lm2#L5786)

  **Call shape [`nk_tooltip_begin`](../../docs/core_catalog/bindings/ui.lm2#L5786):**

  ```lm2
  ui\nuklear\nk_tooltip_begin(input_arg1 input_width)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:31184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31184)

  Source: [nuklear.h:3850](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3850) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_24b33a5b77607f00).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_tooltip_begin](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3850)

- [`ui\nk_tooltip_begin_offset`](../../docs/core_catalog/bindings/ui.lm2#L5816)

  **Call shape [`nk_tooltip_begin_offset`](../../docs/core_catalog/bindings/ui.lm2#L5816):**

  ```lm2
  ui\nuklear\nk_tooltip_begin_offset(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:31191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31191)

  Source: [nuklear.h:3851](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3851) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_6c42ef2bcd1775c5).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_tooltip_begin_offset](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3851)

- [`ui\nk_tooltip_end`](../../docs/core_catalog/bindings/ui.lm2#L8959)

  **Call shape [`nk_tooltip_end`](../../docs/core_catalog/bindings/ui.lm2#L8959):**

  ```lm2
  ui\nuklear\nk_tooltip_end(input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:31271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31271)

  Source: [nuklear.h:3852](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3852) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a5c1dfa34906a8fb).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_tooltip_end](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3852)

- [`ui\nk_tooltip_offset`](../../docs/core_catalog/bindings/ui.lm2#L3689)

  **Upstream usage excerpt:**

  ```c

  bounds = nk_widget_bounds(ctx);
  nk_label(ctx, "Hover for Gnome-like tooltip", NK_TEXT_LEFT);
  if (nk_input_is_mouse_hovering_rect(in, bounds)) {
      struct nk_vec2 offset = { 0, -15 };
      nk_tooltip_offset(ctx, "Gnome bottom centers plus a -y offset", NK_BOTTOM_CENTER, offset);
  }
  bounds = nk_widget_bounds(ctx);
  nk_label(ctx, "Hover for a bottom left tooltip", NK_TEXT_LEFT);
  if (nk_input_is_mouse_hovering_rect(in, bounds)) {
      struct nk_vec2 offset = { 0, 0 };
      nk_tooltip_offset(ctx, "Bottom left positioning", NK_BOTTOM_LEFT, offset);
  }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Call shape [`nk_tooltip_offset`](../../docs/core_catalog/bindings/ui.lm2#L3689):**

  ```lm2
  ui\nuklear\nk_tooltip_offset(input_ctx input_text input_position input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:31321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31321)

  Source: [nuklear.h:3840](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3840) · [overview.c:906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L906)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_6c0a3b5f6601844a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_tooltip_offset](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3840)

- [`ui\nk_tooltipf`](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b0309f1d9e234ef1)

  **Call form `nk_tooltipf`:** variadic arguments require a finite typed specialization

  **Upstream usage excerpt:**

  ```c
      }
      nk_chart_end(ctx);
  }

  if (index != -1)
      nk_tooltipf(ctx, "Value: %.2f", (float)cos((float)index*step));
  if (line_index != -1) {
      nk_layout_row_dynamic(ctx, 20, 1);
      nk_labelf(ctx, NK_TEXT_LEFT, "Selected value: %.2f", (float)cos((float)index*step));
  }

  /* column chart */
  nk_layout_row_dynamic(ctx, 100, 1);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT OR Unlicense. Execution: NOT_RUN. Source prerequisites: Приложение-хозяин предоставляет nk_context, ввод, цикл кадров и отрисовку команд.

  **Implementation in header:** [nuklear.h:31374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31374)

  Source: [nuklear.h:3845](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3845) · [overview.c:740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/nuklear/demo/common/overview.c#L740)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b0309f1d9e234ef1).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_tooltipf](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3845)

- [`ui\nk_tooltipf_offset`](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_40bb0246da276755)

  **Call form `nk_tooltipf_offset`:** variadic arguments require a finite typed specialization

  **Implementation in header:** [nuklear.h:31366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31366)

  Source: [nuklear.h:3847](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3847) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_40bb0246da276755).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_tooltipf_offset](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3847)

- [`ui\nk_tooltipfv`](../../docs/core_catalog/bindings/ui.lm2#L6271)

  **Call shape [`nk_tooltipfv`](../../docs/core_catalog/bindings/ui.lm2#L6271):**

  ```lm2
  ui\nuklear\nk_tooltipfv(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:31389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31389)

  Source: [nuklear.h:3846](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3846) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a08c719a748a7a68).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_tooltipfv](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3846)

- [`ui\nk_tooltipfv_offset`](../../docs/core_catalog/bindings/ui.lm2#L5552)

  **Call shape [`nk_tooltipfv_offset`](../../docs/core_catalog/bindings/ui.lm2#L5552):**

  ```lm2
  ui\nuklear\nk_tooltipfv_offset(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [nuklear.h:31382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31382)

  Source: [nuklear.h:3848](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3848) · [nuklear.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/nuklear/nuklear.h#L549)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_4d756c1bd6accc83).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [Repository: nuklear: nk_tooltipfv_offset](https://github.com/Immediate-Mode-UI/Nuklear/blob/f101764f7a2ec99e0db7895d148069eda96cce2b/nuklear.h#L3848)

[All operator groups](../operators.en.md) · [User interfaces](ui.en.md)
