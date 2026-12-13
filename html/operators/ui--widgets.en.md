# Controls and widgets

Controls and widgets — the microui and Nuklear libraries.

[All operator groups](../operators.en.md) · [User interfaces](ui.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `ui`.

A widget receives its current state and reports interaction. Place it in an active window or container, provide the editable value and handle changes; dropdowns and popups add their own content regions.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| microui | [Help](../../docs/core_catalog/bindings/graphics_microui.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_microui.md#example) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L9) | Build immediate-mode UI command lists with explicit context and rectangle state. |
| Nuklear | [Help](../../docs/core_catalog/bindings/graphics_nuklear.help.lm2) · [Example](../../docs/core_catalog/bindings/help/graphics_nuklear.md#example) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L916) | Build immediate-mode interfaces with explicit contexts, input state and drawing commands; text helpers are also available. |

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

  **C implementation:** [microui.c:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-972)

  Source: [microui.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-286) · [LMX adapter: ui.lm2:109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-109) · [microui.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-286) · [LMX adapter: ui.lm2:109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-109)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_0a37f6f91a932946).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:286 (microui: mu_begin_treenode_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-286) · [LMX adapter: ui.lm2:109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-109)

- [`ui\mu_end_treenode`](../../docs/core_catalog/bindings/ui.lm2#L777)

  **Call shape [`mu_end_treenode`](../../docs/core_catalog/bindings/ui.lm2#L777):**

  ```lm2
  ui\microui\mu_end_treenode(input_ctx)
  ```

  **C implementation:** [microui.c:982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-982)

  Source: [microui.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-287) · [LMX adapter: ui.lm2:753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-753)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_d8c8b7ec74853b0a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:287 (microui: mu_end_treenode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-287) · [LMX adapter: ui.lm2:753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-753)

- [`ui\mu_header_ex`](../../docs/core_catalog/bindings/ui.lm2#L125)

  **Call shape [`mu_header_ex`](../../docs/core_catalog/bindings/ui.lm2#L125):**

  ```lm2
  ui\microui\mu_header_ex(input_ctx input_label input_opt)
  ```

  **C implementation:** [microui.c:967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-967)

  Source: [microui.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-285) · [LMX adapter: ui.lm2:109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-109) · [microui.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-285) · [LMX adapter: ui.lm2:109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-109)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_db951bd3d78f0130).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:285 (microui: mu_header_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-285) · [LMX adapter: ui.lm2:109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-109)

- [`ui\nk_tree_element_pop`](../../docs/core_catalog/bindings/ui.lm2#L8728)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_tree_element_pop`](../../docs/core_catalog/bindings/ui.lm2#L8728):**

  ```lm2
  ui\nuklear\nk_tree_element_pop(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:23364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23364) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

  Source: [nuklear.h:3286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3286) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547) · [overview.c:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-1123)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1e7d4b45c273d94c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3286 (nuklear: nk_tree_element_pop)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3286) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

- [`ui\nk_tree_element_push_hashed`](../../docs/core_catalog/bindings/ui.lm2#L5355)

  **Call shape [`nk_tree_element_push_hashed`](../../docs/core_catalog/bindings/ui.lm2#L5355):**

  ```lm2
  ui\nuklear\nk_tree_element_push_hashed(input_arg1 input_arg2 input_title input_initial_state input_selected input_hash input_len input_seed)
  ```

  **Implementation in header:** [nuklear.h:23350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23350) · [LMX adapter: ui.lm2:5335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5335)

  Source: [nuklear.h:3284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3284) · [LMX adapter: ui.lm2:5335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5335) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:5335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5335)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ccecac541ae04e23).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3284 (nuklear: nk_tree_element_push_hashed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3284) · [LMX adapter: ui.lm2:5335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5335)

- [`ui\nk_tree_pop`](../../docs/core_catalog/bindings/ui.lm2#L8735)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_tree_pop`](../../docs/core_catalog/bindings/ui.lm2#L8735):**

  ```lm2
  ui\nuklear\nk_tree_pop(input_arg1)
  ```

  <a id="worked-capi_32608a5b40f2167e"></a>
  **LMX example · `nk_tree_pop`**

  Count calls to `nk_tree_pop` while processing the next item.

  ```lm2
  if: hasItem
      ui\nuklear\nk_tree_pop(inputStructNkContext1)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  <details>
  <summary>Details from the library documentation</summary>

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:23207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23207) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

  Source: [nuklear.h:3219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3219) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547) · [nuklear.h:3230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3230) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_32608a5b40f2167e).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3230 (nuklear: nk_tree_pop)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3230) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

- [`ui\nk_tree_push_hashed`](../../docs/core_catalog/bindings/ui.lm2#L5330)

  # # nk_tree_push_hashed Start a collapsible UI section with internal state management with full control over internal unique ID used to store state ```c nk_bool nk_tree_push_hashed(struct nk_context*, enum nk_tree_type, const char *title, enum nk_collapse_states initial_state, const char *hash, int len,int seed); ```

  **Result:** `true(1)` if visible and fillable with widgets or `false(0)` otherwise

  **Call shape [`nk_tree_push_hashed`](../../docs/core_catalog/bindings/ui.lm2#L5330):**

  ```lm2
  ui\nuklear\nk_tree_push_hashed(input_arg1 input_arg2 input_title input_initial_state input_hash input_len input_seed)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:23193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23193) · [LMX adapter: ui.lm2:5307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5307)

  Source: [nuklear.h:3129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3129) · [LMX adapter: ui.lm2:5307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5307) · [nuklear.h:3149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3149) · [LMX adapter: ui.lm2:5307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5307)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_efd02c6a1e819926).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3149 (nuklear: nk_tree_push_hashed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3149) · [LMX adapter: ui.lm2:5307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5307)

- [`ui\nk_tree_state_pop`](../../docs/core_catalog/bindings/ui.lm2#L8742)

  # # nk_tree_state_pop Ends a collapsabale UI section ```c void nk_tree_state_pop(struct nk_context*); ```

  **Call shape [`nk_tree_state_pop`](../../docs/core_catalog/bindings/ui.lm2#L8742):**

  ```lm2
  ui\nuklear\nk_tree_state_pop(input_arg1)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:23174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23174) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

  Source: [nuklear.h:3269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3269) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547) · [nuklear.h:3280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3280) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ba3a825a2699b783).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3280 (nuklear: nk_tree_state_pop)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3280) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

- [`ui\nk_tree_state_push`](../../docs/core_catalog/bindings/ui.lm2#L5377)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_tree_state_push`](../../docs/core_catalog/bindings/ui.lm2#L5377):**

  ```lm2
  ui\nuklear\nk_tree_state_push(input_arg1 input_arg2 input_title input_state)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameter   | Description
  ------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:23162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23162) · [LMX adapter: ui.lm2:5360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5360)

  Source: [nuklear.h:3232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3232) · [LMX adapter: ui.lm2:5360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5360) · [nuklear.h:3248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3248) · [LMX adapter: ui.lm2:5360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5360)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_2ab42c87768c7937).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3248 (nuklear: nk_tree_state_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3248) · [LMX adapter: ui.lm2:5360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5360)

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

  **C implementation:** [microui.c:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-732)

  Source: [microui.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-279) · [LMX adapter: ui.lm2:142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-142) · [microui.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-279) · [LMX adapter: ui.lm2:142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-142)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_bb254a3d1f6ce65d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:279 (microui: mu_button_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-279) · [LMX adapter: ui.lm2:142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-142)

- [`ui\mu_checkbox`](../../docs/core_catalog/bindings/ui.lm2#L200)

  **Call shape [`mu_checkbox`](../../docs/core_catalog/bindings/ui.lm2#L200):**

  ```lm2
  ui\microui\mu_checkbox(input_ctx input_label input_state)
  ```

  **C implementation:** [microui.c:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-750)

  Source: [microui.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-280) · [LMX adapter: ui.lm2:191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-191) · [microui.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-280) · [LMX adapter: ui.lm2:191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-191)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_45100e8e7c3ae024).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:280 (microui: mu_checkbox)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-280) · [LMX adapter: ui.lm2:191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-191)

- [`ui\nk_button_color`](../../docs/core_catalog/bindings/ui.lm2#L6565)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_button_color`](../../docs/core_catalog/bindings/ui.lm2#L6565):**

  ```lm2
  ui\nuklear\nk_button_color(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:25420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25420) · [LMX adapter: ui.lm2:6557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6557)

  Source: [nuklear.h:3407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3407) · [LMX adapter: ui.lm2:6557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6557) · [node_editor.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fnode_editor.c&lang=en#line-207)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b2aadb8d339da16d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3407 (nuklear: nk_button_color)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3407) · [LMX adapter: ui.lm2:6557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6557)

- [`ui\nk_button_pop_behavior`](../../docs/core_catalog/bindings/ui.lm2#L8495)

  **Call shape [`nk_button_pop_behavior`](../../docs/core_catalog/bindings/ui.lm2#L8495):**

  ```lm2
  ui\nuklear\nk_button_pop_behavior(input_arg1)
  ```

  <a id="worked-capi_d2e8a8b76dcd5aee"></a>
  **LMX example · `nk_button_pop_behavior`**

  Record the answer from `nk_button_pop_behavior` and count true results.

  ```lm2
  int: matches := 0
  ui\nuklear\nk_bool: flag := ui\nuklear\nk_button_pop_behavior(inputStructNkContext1)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **Implementation in header:** [nuklear.h:25359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25359) · [LMX adapter: ui.lm2:8489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8489)

  Source: [nuklear.h:3424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3424) · [LMX adapter: ui.lm2:8489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8489) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:8489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8489)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d2e8a8b76dcd5aee).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3424 (nuklear: nk_button_pop_behavior)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3424) · [LMX adapter: ui.lm2:8489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8489)

- [`ui\nk_button_push_behavior`](../../docs/core_catalog/bindings/ui.lm2#L4850)

  **Call shape [`nk_button_push_behavior`](../../docs/core_catalog/bindings/ui.lm2#L4850):**

  ```lm2
  ui\nuklear\nk_button_push_behavior(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:25339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25339) · [LMX adapter: ui.lm2:4842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4842)

  Source: [nuklear.h:3423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3423) · [LMX adapter: ui.lm2:4842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4842) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:4842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4842)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_29170fb70026f651).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3423 (nuklear: nk_button_push_behavior)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3423) · [LMX adapter: ui.lm2:4842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4842)

- [`ui\nk_button_set_behavior`](../../docs/core_catalog/bindings/ui.lm2#L4861)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_button_set_behavior`](../../docs/core_catalog/bindings/ui.lm2#L4861):**

  ```lm2
  ui\nuklear\nk_button_set_behavior(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:25332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-25332) · [LMX adapter: ui.lm2:4854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4854)

  Source: [nuklear.h:3422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3422) · [LMX adapter: ui.lm2:4854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4854) · [overview.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-222)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_42dd631e3aa3ca11).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3422 (nuklear: nk_button_set_behavior)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3422) · [LMX adapter: ui.lm2:4854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4854)

- [`ui\nk_input_button`](../../docs/core_catalog/bindings/ui.lm2#L4879)

  Mirrors the state of a specific mouse button to nuklear

  **Call shape [`nk_input_button`](../../docs/core_catalog/bindings/ui.lm2#L4879):**

  ```lm2
  ui\nuklear\nk_input_button(input_arg1 input_arg2 input_x input_y input_down)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ```c
  void nk_input_button(struct nk_context *ctx, enum nk_buttons btn, int x, int y, nk_bool down);
  ```

  </details>

  **Implementation in header:** [nuklear.h:18352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-18352) · [LMX adapter: ui.lm2:4866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4866)

  Source: [nuklear.h:876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-876) · [LMX adapter: ui.lm2:4866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4866) · [nuklear.h:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-890) · [LMX adapter: ui.lm2:4866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4866)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b4630e8e1da6baa5).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:890 (nuklear: nk_input_button)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-890) · [LMX adapter: ui.lm2:4866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4866)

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

  <a id="worked-capi_583ebf2abbe13ba1"></a>
  **LMX example · `mu_number_ex`**

  Display a number field with step 0.5. Redraw the related graph only if the value changes.

  ```lm2
  ui\microui\mu_Real: step := 0.5
  int: flags := ui\microui\mu_number_ex(ctx amount step format options)
  int: redraw := flags = 4
  ```

  Dragging to a new value sets `MU_RES_CHANGE`, which has value 4. This makes `redraw` equal to 1.

  **C implementation:** [microui.c:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-894)

  Source: [microui.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-284) · [LMX adapter: ui.lm2:578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-578) · [microui.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-284) · [LMX adapter: ui.lm2:578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-578)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_583ebf2abbe13ba1).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:284 (microui: mu_number_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-284) · [LMX adapter: ui.lm2:578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-578)

- [`ui\mu_slider_ex`](../../docs/core_catalog/bindings/ui.lm2#L613)

  **Call shape [`mu_slider_ex`](../../docs/core_catalog/bindings/ui.lm2#L613):**

  ```lm2
  ui\microui\mu_slider_ex(input_ctx input_value input_low input_high input_step input_fmt input_opt)
  ```

  **C implementation:** [microui.c:852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-852)

  Source: [microui.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-283) · [LMX adapter: ui.lm2:596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-596) · [microui.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-283) · [LMX adapter: ui.lm2:596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-596)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_f31ff2ffb4c9cfce).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:283 (microui: mu_slider_ex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-283) · [LMX adapter: ui.lm2:596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-596)

- [`ui\nk_color_pick`](../../docs/core_catalog/bindings/ui.lm2#L6480)

  **Call shape [`nk_color_pick`](../../docs/core_catalog/bindings/ui.lm2#L6480):**

  ```lm2
  ui\nuklear\nk_color_pick(input_arg1 input_arg2 input_arg3)
  ```

  **Implementation in header:** [nuklear.h:30284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-30284) · [LMX adapter: ui.lm2:6470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6470)

  Source: [nuklear.h:3505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3505) · [LMX adapter: ui.lm2:6470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6470) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:6470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6470)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_72a025a7ef8ba719).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3505 (nuklear: nk_color_pick)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3505) · [LMX adapter: ui.lm2:6470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6470)

- [`ui\nk_color_picker`](../../docs/core_catalog/bindings/ui.lm2#L6626)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_color_picker`](../../docs/core_catalog/bindings/ui.lm2#L6626):**

  ```lm2
  ui\nuklear\nk_color_picker(input_arg1 input_arg2 input_arg3)
  ```

  **Implementation in header:** [nuklear.h:30312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-30312) · [LMX adapter: ui.lm2:6616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6616)

  Source: [nuklear.h:3504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3504) · [LMX adapter: ui.lm2:6616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6616) · [overview.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-452)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_bf1da5449abed81a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3504 (nuklear: nk_color_picker)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3504) · [LMX adapter: ui.lm2:6616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6616)

- [`ui\nk_knob_float`](../../docs/core_catalog/bindings/ui.lm2#L5675)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_knob_float`](../../docs/core_catalog/bindings/ui.lm2#L5675):**

  ```lm2
  ui\nuklear\nk_knob_float(input_arg1 input_min input_val input_max input_step input_zero_direction input_dead_zone_degrees)
  ```

  **Implementation in header:** [nuklear.h:26852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-26852) · [LMX adapter: ui.lm2:5657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5657)

  Source: [nuklear.h:3488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3488) · [LMX adapter: ui.lm2:5657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5657) · [overview.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-308)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d1a5123aba165859).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3488 (nuklear: nk_knob_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3488) · [LMX adapter: ui.lm2:5657](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5657)

- [`ui\nk_knob_int`](../../docs/core_catalog/bindings/ui.lm2#L5762)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_knob_int`](../../docs/core_catalog/bindings/ui.lm2#L5762):**

  ```lm2
  ui\nuklear\nk_knob_int(input_arg1 input_min input_val input_max input_step input_zero_direction input_dead_zone_degrees)
  ```

  **Implementation in header:** [nuklear.h:26888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-26888) · [LMX adapter: ui.lm2:5744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5744)

  Source: [nuklear.h:3489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3489) · [LMX adapter: ui.lm2:5744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5744) · [overview.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-306)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_3a1adb3d0c8396ac).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3489 (nuklear: nk_knob_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3489) · [LMX adapter: ui.lm2:5744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5744)

- [`ui\nk_prog`](../../docs/core_catalog/bindings/ui.lm2#L5972)

  **Call shape [`nk_prog`](../../docs/core_catalog/bindings/ui.lm2#L5972):**

  ```lm2
  ui\nuklear\nk_prog(input_arg1 input_cur input_max input_modifyable)
  ```

  **Implementation in header:** [nuklear.h:27050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-27050) · [LMX adapter: ui.lm2:5960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5960)

  Source: [nuklear.h:3497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3497) · [LMX adapter: ui.lm2:5960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5960) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:5960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5960)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ba299f9dd1b55b4a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3497 (nuklear: nk_prog)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3497) · [LMX adapter: ui.lm2:5960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5960)

- [`ui\nk_progress`](../../docs/core_catalog/bindings/ui.lm2#L6374)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_progress`](../../docs/core_catalog/bindings/ui.lm2#L6374):**

  ```lm2
  ui\nuklear\nk_progress(input_arg1 input_cur input_max input_modifyable)
  ```

  **Implementation in header:** [nuklear.h:27019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-27019) · [LMX adapter: ui.lm2:6362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6362)

  Source: [nuklear.h:3496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3496) · [LMX adapter: ui.lm2:6362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6362) · [overview.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-56)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a3f157ba6e1ee000).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3496 (nuklear: nk_progress)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3496) · [LMX adapter: ui.lm2:6362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6362)

- [`ui\nk_property_double`](../../docs/core_catalog/bindings/ui.lm2#L3327)

  # # nk_property_double Double property directly modifying a passed in value

  **Result:** `true(1)` if the value changed

  **Call shape [`nk_property_double`](../../docs/core_catalog/bindings/ui.lm2#L3327):**

  ```lm2
  ui\nuklear\nk_property_double(input_arg1 input_name input_min input_val input_max input_step input_inc_per_pixel)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: To generate a unique property ID using the same label make sure to insert
  a `#` at the beginning. It will not be shown but guarantees correct behavior.

  ```c
  nk_bool nk_property_double(struct nk_context *ctx, const char *name, double min, double *val, double max, double step, double inc_per_pixel);
  ```

  Parameter           | Description
  --------------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:29722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-29722) · [LMX adapter: ui.lm2:3307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3307)

  Source: [nuklear.h:3630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3630) · [LMX adapter: ui.lm2:3307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3307) · [nuklear.h:3652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3652) · [LMX adapter: ui.lm2:3307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3307)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_0ba32387f8b34bce).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3652 (nuklear: nk_property_double)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3652) · [LMX adapter: ui.lm2:3307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3307)

- [`ui\nk_property_float`](../../docs/core_catalog/bindings/ui.lm2#L3503)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_property_float`](../../docs/core_catalog/bindings/ui.lm2#L3503):**

  ```lm2
  ui\nuklear\nk_property_float(input_arg1 input_name input_min input_val input_max input_step input_inc_per_pixel)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: To generate a unique property ID using the same label make sure to insert
  a `#` at the beginning. It will not be shown but guarantees correct behavior.

  ```c
  nk_bool nk_property_float(struct nk_context *ctx, const char *name, float min, float *val, float max, float step, float inc_per_pixel);
  ```

  Parameter           | Description
  --------------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:29705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-29705) · [LMX adapter: ui.lm2:3483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3483)

  Source: [nuklear.h:3606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3606) · [LMX adapter: ui.lm2:3483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3483) · [nuklear.h:3628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3628) · [LMX adapter: ui.lm2:3483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3483)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_388c0dbb79f3c57b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3628 (nuklear: nk_property_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3628) · [LMX adapter: ui.lm2:3483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3483)

- [`ui\nk_property_int`](../../docs/core_catalog/bindings/ui.lm2#L3978)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_property_int`](../../docs/core_catalog/bindings/ui.lm2#L3978):**

  ```lm2
  ui\nuklear\nk_property_int(input_arg1 input_name input_min input_val input_max input_step input_inc_per_pixel)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  # Usage
  Each property requires a unique name for identification that is also used for
  displaying a label. If you want to use the same name multiple times make sure
  add a '#' before your name. The '#' will not be shown but will generate a
  unique ID. Each property also takes in a minimum and maximum value. If you want
  to make use of the complete number range of a type just use the provided
  type limits from `limits.h`. For example `INT_MIN` and `INT_MAX` for
  `nk_property_int` and `nk_propertyi`. In additional each property takes in
  a increment value that will be added or subtracted if either the increment
  decrement button is clicked. Finally there is a value for increment per pixel
  dragged that is added or subtracted from the value.

  ```c
  int value = 0;
  struct nk_context ctx;
  nk_init_xxx(&ctx, ...);
  while (1) {
  // Input
  Event evt;
  nk_input_begin(&ctx);
  while (GetEvent(&evt)) {
  if (evt.type == MOUSE_MOVE)
  nk_input_motion(&ctx, evt.motion.x, evt.motion.y);
  else if (evt.type == [...]) {
  nk_input_xxx(...);
  }
  }
  nk_input_end(&ctx);
  //
  // Window
  if (nk_begin_xxx(...) {
  // Property
  nk_layout_row_dynamic(...);
  nk_property_int(ctx, "ID", INT_MIN, &value, INT_MAX, 1, 1);
  }
  nk_end(ctx);
  //
  // Draw
  const struct nk_command *cmd = 0;
  nk_foreach(cmd, &ctx) {
  switch (cmd->type) {
  case NK_COMMAND_LINE:
  your_draw_line_function(...)
  break;
  case NK_COMMAND_RECT
  your_draw_rect_function(...)
  break;
  case ...:
  // [...]
  }
  nk_clear(&ctx);
  }
  nk_free(&ctx);
  ```

  # Reference
  Function            | Description
  --------------------|-------------------------------------------
  nk_property_int     | Integer property directly modifying a passed in value
  nk_property_float   | Float property directly modifying a passed in value
  nk_property_double  | Double property directly modifying a passed in value
  nk_propertyi        | Integer property returning the modified int value
  nk_propertyf        | Float property returning the modified float value
  nk_propertyd        | Double property returning the modified double value

  # # nk_property_int
  Integer property directly modifying a passed in value

  warning: To generate a unique property ID using the same label make sure to insert
  a `#` at the beginning. It will not be shown but guarantees correct behavior.

  ```c
  nk_bool nk_property_int(struct nk_context *ctx, const char *name, int min, int *val, int max, int step, float inc_per_pixel);
  ```

  Parameter           | Description
  --------------------|-----------------------------------------------------------

  </details>

  **Implementation in header:** [nuklear.h:29688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-29688) · [LMX adapter: ui.lm2:3957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3957)

  Source: [nuklear.h:3511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3511) · [LMX adapter: ui.lm2:3957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3957) · [nuklear.h:3604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3604) · [LMX adapter: ui.lm2:3957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3957)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ab3d76a2782a8fc3).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3604 (nuklear: nk_property_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3604) · [LMX adapter: ui.lm2:3957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3957)

- [`ui\nk_propertyd`](../../docs/core_catalog/bindings/ui.lm2#L3302)

  # # nk_propertyd Float property modifying a passed in value and returning the new value

  **Result:** the new modified double value

  **Call shape [`nk_propertyd`](../../docs/core_catalog/bindings/ui.lm2#L3302):**

  ```lm2
  ui\nuklear\nk_propertyd(input_arg1 input_name input_min input_val input_max input_step input_inc_per_pixel)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: To generate a unique property ID using the same label make sure to insert
  a `#` at the beginning. It will not be shown but guarantees correct behavior.

  ```c
  float nk_propertyd(struct nk_context *ctx, const char *name, double min, double val, double max, double step, double inc_per_pixel);
  ```

  </details>

  **Implementation in header:** [nuklear.h:29767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-29767) · [LMX adapter: ui.lm2:3282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3282)

  Source: [nuklear.h:3698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3698) · [LMX adapter: ui.lm2:3282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3282) · [nuklear.h:3718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3718) · [LMX adapter: ui.lm2:3282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3282)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_55bed1b9610e37be).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3718 (nuklear: nk_propertyd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3718) · [LMX adapter: ui.lm2:3282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3282)

- [`ui\nk_propertyf`](../../docs/core_catalog/bindings/ui.lm2#L3478)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_propertyf`](../../docs/core_catalog/bindings/ui.lm2#L3478):**

  ```lm2
  ui\nuklear\nk_propertyf(input_arg1 input_name input_min input_val input_max input_step input_inc_per_pixel)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: To generate a unique property ID using the same label make sure to insert
  a `#` at the beginning. It will not be shown but guarantees correct behavior.

  ```c
  float nk_propertyf(struct nk_context *ctx, const char *name, float min, float val, float max, float step, float inc_per_pixel);
  ```

  </details>

  **Implementation in header:** [nuklear.h:29753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-29753) · [LMX adapter: ui.lm2:3458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3458)

  Source: [nuklear.h:3676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3676) · [LMX adapter: ui.lm2:3458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3458) · [nuklear.h:3696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3696) · [LMX adapter: ui.lm2:3458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3458)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_659ec75029032d58).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3696 (nuklear: nk_propertyf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3696) · [LMX adapter: ui.lm2:3458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3458)

- [`ui\nk_propertyi`](../../docs/core_catalog/bindings/ui.lm2#L3596)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_propertyi`](../../docs/core_catalog/bindings/ui.lm2#L3596):**

  ```lm2
  ui\nuklear\nk_propertyi(input_arg1 input_name input_min input_val input_max input_step input_inc_per_pixel)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: To generate a unique property ID using the same label make sure to insert
  a `#` at the beginning. It will not be shown but guarantees correct behavior.

  ```c
  int nk_propertyi(struct nk_context *ctx, const char *name, int min, int val, int max, int step, float inc_per_pixel);
  ```

  </details>

  **Implementation in header:** [nuklear.h:29739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-29739) · [LMX adapter: ui.lm2:3576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3576)

  Source: [nuklear.h:3654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3654) · [LMX adapter: ui.lm2:3576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3576) · [nuklear.h:3674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3674) · [LMX adapter: ui.lm2:3576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3576)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_82aec9f2ce36c76b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3674 (nuklear: nk_propertyi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3674) · [LMX adapter: ui.lm2:3576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3576)

- [`ui\nk_slide_float`](../../docs/core_catalog/bindings/ui.lm2#L5585)

  **Call shape [`nk_slide_float`](../../docs/core_catalog/bindings/ui.lm2#L5585):**

  ```lm2
  ui\nuklear\nk_slide_float(input_arg1 input_min input_val input_max input_step)
  ```

  **Implementation in header:** [nuklear.h:26623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-26623) · [LMX adapter: ui.lm2:5571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5571)

  Source: [nuklear.h:3478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3478) · [LMX adapter: ui.lm2:5571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5571) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:5571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5571)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_5327ff951976f18c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3478 (nuklear: nk_slide_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3478) · [LMX adapter: ui.lm2:5571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5571)

- [`ui\nk_slide_int`](../../docs/core_catalog/bindings/ui.lm2#L5720)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_slide_int`](../../docs/core_catalog/bindings/ui.lm2#L5720):**

  ```lm2
  ui\nuklear\nk_slide_int(input_arg1 input_min input_val input_max input_step)
  ```

  **Implementation in header:** [nuklear.h:26628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-26628) · [LMX adapter: ui.lm2:5706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5706)

  Source: [nuklear.h:3479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3479) · [LMX adapter: ui.lm2:5706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5706) · [overview.c:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-437)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_8e4737d20d182237).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3479 (nuklear: nk_slide_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3479) · [LMX adapter: ui.lm2:5706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5706)

- [`ui\nk_slider_float`](../../docs/core_catalog/bindings/ui.lm2#L5652)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_slider_float`](../../docs/core_catalog/bindings/ui.lm2#L5652):**

  ```lm2
  ui\nuklear\nk_slider_float(input_arg1 input_min input_val input_max input_step)
  ```

  **Implementation in header:** [nuklear.h:26589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-26589) · [LMX adapter: ui.lm2:5638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5638)

  Source: [nuklear.h:3480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3480) · [LMX adapter: ui.lm2:5638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5638) · [overview.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-300)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_cc48ebd6850611ef).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3480 (nuklear: nk_slider_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3480) · [LMX adapter: ui.lm2:5638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5638)

- [`ui\nk_slider_int`](../../docs/core_catalog/bindings/ui.lm2#L5739)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_slider_int`](../../docs/core_catalog/bindings/ui.lm2#L5739):**

  ```lm2
  ui\nuklear\nk_slider_int(input_arg1 input_min input_val input_max input_step)
  ```

  **Implementation in header:** [nuklear.h:26635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-26635) · [LMX adapter: ui.lm2:5725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5725)

  Source: [nuklear.h:3481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3481) · [LMX adapter: ui.lm2:5725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5725) · [overview.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-57)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_f0dc553455fd9bfe).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3481 (nuklear: nk_slider_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3481) · [LMX adapter: ui.lm2:5725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5725)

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

  **C implementation:** [microui.c:679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.c&lang=en#line-679)

  Source: [microui.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-266) · [LMX adapter: ui.lm2:388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-388) · [microui.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-266) · [LMX adapter: ui.lm2:388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-388)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_microui.md#method-capi_d89900f84e1126cc).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: microui.h:266 (microui: mu_update_control)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmicroui%2Fsrc%2Fmicroui.h&lang=en#line-266) · [LMX adapter: ui.lm2:388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-388)

- [`ui\nk_widget`](../../docs/core_catalog/bindings/ui.lm2#L7514)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_widget`](../../docs/core_catalog/bindings/ui.lm2#L7514):**

  ```lm2
  ui\nuklear\nk_widget(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:23846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23846) · [LMX adapter: ui.lm2:7506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7506)

  Source: [nuklear.h:3325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3325) · [LMX adapter: ui.lm2:7506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7506) · [canvas.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Fcanvas.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_7137042199abccbc).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3325 (nuklear: nk_widget)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3325) · [LMX adapter: ui.lm2:7506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-7506)

- [`ui\nk_widget_disable_begin`](../../docs/core_catalog/bindings/ui.lm2#L8765)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_widget_disable_begin`](../../docs/core_catalog/bindings/ui.lm2#L8765):**

  ```lm2
  ui\nuklear\nk_widget_disable_begin(input_ctx)
  ```

  **Implementation in header:** [nuklear.h:23927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23927) · [LMX adapter: ui.lm2:8746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8746)

  Source: [nuklear.h:3336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3336) · [LMX adapter: ui.lm2:8746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8746) · [overview.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-165)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_7e593afa9f63654c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3336 (nuklear: nk_widget_disable_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3336) · [LMX adapter: ui.lm2:8746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8746)

- [`ui\nk_widget_disable_end`](../../docs/core_catalog/bindings/ui.lm2#L8770)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_widget_disable_end`](../../docs/core_catalog/bindings/ui.lm2#L8770):**

  ```lm2
  ui\nuklear\nk_widget_disable_end(input_ctx)
  ```

  **Implementation in header:** [nuklear.h:23991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23991) · [LMX adapter: ui.lm2:8746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8746)

  Source: [nuklear.h:3337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3337) · [LMX adapter: ui.lm2:8746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8746) · [overview.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-212)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_1e227fafbaafc8ad).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3337 (nuklear: nk_widget_disable_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3337) · [LMX adapter: ui.lm2:8746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8746)

- [`ui\nk_widget_has_mouse_click_down`](../../docs/core_catalog/bindings/ui.lm2#L1948)

  **Call shape [`nk_widget_has_mouse_click_down`](../../docs/core_catalog/bindings/ui.lm2#L1948):**

  ```lm2
  ui\nuklear\nk_widget_has_mouse_click_down(input_arg1 input_arg2 input_down)
  ```

  **Implementation in header:** [nuklear.h:23823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23823) · [LMX adapter: ui.lm2:1938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1938)

  Source: [nuklear.h:3334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3334) · [LMX adapter: ui.lm2:1938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1938) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:1938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1938)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_6257222150e73413).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3334 (nuklear: nk_widget_has_mouse_click_down)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3334) · [LMX adapter: ui.lm2:1938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1938)

- [`ui\nk_widget_height`](../../docs/core_catalog/bindings/ui.lm2#L8186)

  **Call shape [`nk_widget_height`](../../docs/core_catalog/bindings/ui.lm2#L8186):**

  ```lm2
  ui\nuklear\nk_widget_height(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:23765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23765) · [LMX adapter: ui.lm2:8180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8180)

  Source: [nuklear.h:3331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3331) · [LMX adapter: ui.lm2:8180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8180) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:8180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8180)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_e1a3889ec7cf8385).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3331 (nuklear: nk_widget_height)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3331) · [LMX adapter: ui.lm2:8180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8180)

- [`ui\nk_widget_is_hovered`](../../docs/core_catalog/bindings/ui.lm2#L8202)

  **Call shape [`nk_widget_is_hovered`](../../docs/core_catalog/bindings/ui.lm2#L8202):**

  ```lm2
  ui\nuklear\nk_widget_is_hovered(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:23777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23777) · [LMX adapter: ui.lm2:8196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8196)

  Source: [nuklear.h:3332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3332) · [LMX adapter: ui.lm2:8196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8196) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:8196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8196)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_7ea49e098da3ca97).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3332 (nuklear: nk_widget_is_hovered)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3332) · [LMX adapter: ui.lm2:8196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8196)

- [`ui\nk_widget_is_mouse_clicked`](../../docs/core_catalog/bindings/ui.lm2#L1933)

  **Call shape [`nk_widget_is_mouse_clicked`](../../docs/core_catalog/bindings/ui.lm2#L1933):**

  ```lm2
  ui\nuklear\nk_widget_is_mouse_clicked(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:23800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23800) · [LMX adapter: ui.lm2:1925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1925)

  Source: [nuklear.h:3333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3333) · [LMX adapter: ui.lm2:1925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1925) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:1925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1925)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_10b6a923c4fc0907).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3333 (nuklear: nk_widget_is_mouse_clicked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3333) · [LMX adapter: ui.lm2:1925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-1925)

- [`ui\nk_widget_width`](../../docs/core_catalog/bindings/ui.lm2#L8192)

  **Call shape [`nk_widget_width`](../../docs/core_catalog/bindings/ui.lm2#L8192):**

  ```lm2
  ui\nuklear\nk_widget_width(input_arg1)
  ```

  <a id="worked-capi_a690eca7f174f7ec"></a>
  **LMX example · `nk_widget_width`**

  Measure how far the result of `nk_widget_width` lies from `reference`.

  ```lm2
  float: observed := ui\nuklear\nk_widget_width(inputStructNkContext1)
  float: difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **Implementation in header:** [nuklear.h:23753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-23753) · [LMX adapter: ui.lm2:8180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8180)

  Source: [nuklear.h:3330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3330) · [LMX adapter: ui.lm2:8180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8180) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:8180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8180)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a690eca7f174f7ec).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3330 (nuklear: nk_widget_width)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3330) · [LMX adapter: ui.lm2:8180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8180)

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

- [`ui\nk_chart_add_slot`](../../docs/core_catalog/bindings/ui.lm2#L4804)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_chart_add_slot`](../../docs/core_catalog/bindings/ui.lm2#L4804):**

  ```lm2
  ui\nuklear\nk_chart_add_slot(input_ctx input_arg2 input_count input_min_value input_max_value)
  ```

  **Implementation in header:** [nuklear.h:29893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-29893) · [LMX adapter: ui.lm2:4792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4792)

  Source: [nuklear.h:3768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3768) · [LMX adapter: ui.lm2:4792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4792) · [overview.c:769](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-769)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_27bd45722d95311d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3768 (nuklear: nk_chart_add_slot)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3768) · [LMX adapter: ui.lm2:4792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4792)

- [`ui\nk_chart_add_slot_colored`](../../docs/core_catalog/bindings/ui.lm2#L4825)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_chart_add_slot_colored`](../../docs/core_catalog/bindings/ui.lm2#L4825):**

  ```lm2
  ui\nuklear\nk_chart_add_slot_colored(input_ctx input_arg2 input_arg3 input_active input_count input_min_value input_max_value)
  ```

  **Implementation in header:** [nuklear.h:29865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-29865) · [LMX adapter: ui.lm2:4809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4809)

  Source: [nuklear.h:3769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3769) · [LMX adapter: ui.lm2:4809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4809) · [overview.c:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-783)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_9b3316e9131ee8ee).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3769 (nuklear: nk_chart_add_slot_colored)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3769) · [LMX adapter: ui.lm2:4809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4809)

- [`ui\nk_chart_begin`](../../docs/core_catalog/bindings/ui.lm2#L4916)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_chart_begin`](../../docs/core_catalog/bindings/ui.lm2#L4916):**

  ```lm2
  ui\nuklear\nk_chart_begin(input_arg1 input_arg2 input_num input_min input_max)
  ```

  **Implementation in header:** [nuklear.h:29858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-29858) · [LMX adapter: ui.lm2:4902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4902)

  Source: [nuklear.h:3766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3766) · [LMX adapter: ui.lm2:4902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4902) · [overview.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-105)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_865053a488ca5a0b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3766 (nuklear: nk_chart_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3766) · [LMX adapter: ui.lm2:4902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4902)

- [`ui\nk_chart_begin_colored`](../../docs/core_catalog/bindings/ui.lm2#L4959)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_chart_begin_colored`](../../docs/core_catalog/bindings/ui.lm2#L4959):**

  ```lm2
  ui\nuklear\nk_chart_begin_colored(input_arg1 input_arg2 input_arg3 input_active input_num input_min input_max)
  ```

  **Implementation in header:** [nuklear.h:29791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-29791) · [LMX adapter: ui.lm2:4941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4941)

  Source: [nuklear.h:3767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3767) · [LMX adapter: ui.lm2:4941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4941) · [overview.c:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-782)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_bed8b4f8030e3121).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3767 (nuklear: nk_chart_begin_colored)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3767) · [LMX adapter: ui.lm2:4941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4941)

- [`ui\nk_chart_end`](../../docs/core_catalog/bindings/ui.lm2#L8552)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_chart_end`](../../docs/core_catalog/bindings/ui.lm2#L8552):**

  ```lm2
  ui\nuklear\nk_chart_end(input_arg1)
  ```

  <a id="worked-capi_4b2713901acb3abe"></a>
  **LMX example · `nk_chart_end`**

  Count calls to `nk_chart_end` while processing the next item.

  ```lm2
  if: hasItem
      ui\nuklear\nk_chart_end(inputStructNkContext1)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **Implementation in header:** [nuklear.h:30051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-30051) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

  Source: [nuklear.h:3772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3772) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547) · [overview.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-108)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_4b2713901acb3abe).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3772 (nuklear: nk_chart_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3772) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

- [`ui\nk_chart_push`](../../docs/core_catalog/bindings/ui.lm2#L5473)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_chart_push`](../../docs/core_catalog/bindings/ui.lm2#L5473):**

  ```lm2
  ui\nuklear\nk_chart_push(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:30046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-30046) · [LMX adapter: ui.lm2:5465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5465)

  Source: [nuklear.h:3770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3770) · [LMX adapter: ui.lm2:5465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5465) · [overview.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-107)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_53730b20aa755b1a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3770 (nuklear: nk_chart_push)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3770) · [LMX adapter: ui.lm2:5465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5465)

- [`ui\nk_chart_push_slot`](../../docs/core_catalog/bindings/ui.lm2#L5600)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_chart_push_slot`](../../docs/core_catalog/bindings/ui.lm2#L5600):**

  ```lm2
  ui\nuklear\nk_chart_push_slot(input_arg1 input_arg2 input_arg3)
  ```

  **Implementation in header:** [nuklear.h:30020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-30020) · [LMX adapter: ui.lm2:5590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5590)

  Source: [nuklear.h:3771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3771) · [LMX adapter: ui.lm2:5590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5590) · [overview.c:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-772)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_15f8311bae7e4048).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3771 (nuklear: nk_chart_push_slot)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3771) · [LMX adapter: ui.lm2:5590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5590)

- [`ui\nk_plot`](../../docs/core_catalog/bindings/ui.lm2#L4897)

  **Call shape [`nk_plot`](../../docs/core_catalog/bindings/ui.lm2#L4897):**

  ```lm2
  ui\nuklear\nk_plot(input_arg1 input_arg2 input_values input_count input_offset)
  ```

  **Implementation in header:** [nuklear.h:30067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-30067) · [LMX adapter: ui.lm2:4884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4884)

  Source: [nuklear.h:3773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3773) · [LMX adapter: ui.lm2:4884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4884) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:4884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4884)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_484044f824c0bad6).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3773 (nuklear: nk_plot)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3773) · [LMX adapter: ui.lm2:4884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4884)

- [`ui\nk_plot_function`](../../docs/core_catalog/bindings/ui.lm2#L4936)

  **Call shape [`nk_plot_function`](../../docs/core_catalog/bindings/ui.lm2#L4936):**

  ```lm2
  ui\nuklear\nk_plot_function(input_arg1 input_arg2 input_userdata input_value_getter input_count input_offset)
  ```

  **Implementation in header:** [nuklear.h:30092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-30092) · [LMX adapter: ui.lm2:4921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4921)

  Source: [nuklear.h:3774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3774) · [LMX adapter: ui.lm2:4921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4921) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:4921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4921)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_40482db08a3d1a60).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3774 (nuklear: nk_plot_function)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3774) · [LMX adapter: ui.lm2:4921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4921)

- [`ui\nk_value_bool`](../../docs/core_catalog/bindings/ui.lm2#L3530)

  **Call shape [`nk_value_bool`](../../docs/core_catalog/bindings/ui.lm2#L3530):**

  ```lm2
  ui\nuklear\nk_value_bool(input_arg1 input_prefix input_arg3)
  ```

  **Implementation in header:** [nuklear.h:24278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24278) · [LMX adapter: ui.lm2:3521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3521)

  Source: [nuklear.h:3375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3375) · [LMX adapter: ui.lm2:3521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3521) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3521)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_2924798567e57118).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3375 (nuklear: nk_value_bool)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3375) · [LMX adapter: ui.lm2:3521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3521)

- [`ui\nk_value_color_byte`](../../docs/core_catalog/bindings/ui.lm2#L4577)

  **Call shape [`nk_value_color_byte`](../../docs/core_catalog/bindings/ui.lm2#L4577):**

  ```lm2
  ui\nuklear\nk_value_color_byte(input_arg1 input_prefix input_arg3)
  ```

  **Implementation in header:** [nuklear.h:24299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24299) · [LMX adapter: ui.lm2:4568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4568)

  Source: [nuklear.h:3379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3379) · [LMX adapter: ui.lm2:4568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4568) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:4568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4568)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_3f65388a67432577).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3379 (nuklear: nk_value_color_byte)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3379) · [LMX adapter: ui.lm2:4568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4568)

- [`ui\nk_value_color_float`](../../docs/core_catalog/bindings/ui.lm2#L4585)

  **Call shape [`nk_value_color_float`](../../docs/core_catalog/bindings/ui.lm2#L4585):**

  ```lm2
  ui\nuklear\nk_value_color_float(input_arg1 input_prefix input_arg3)
  ```

  **Implementation in header:** [nuklear.h:24304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24304) · [LMX adapter: ui.lm2:4568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4568)

  Source: [nuklear.h:3380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3380) · [LMX adapter: ui.lm2:4568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4568) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:4568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4568)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_fb87ab334baf4aea).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3380 (nuklear: nk_value_color_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3380) · [LMX adapter: ui.lm2:4568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4568)

- [`ui\nk_value_color_hex`](../../docs/core_catalog/bindings/ui.lm2#L4593)

  **Call shape [`nk_value_color_hex`](../../docs/core_catalog/bindings/ui.lm2#L4593):**

  ```lm2
  ui\nuklear\nk_value_color_hex(input_arg1 input_prefix input_arg3)
  ```

  **Implementation in header:** [nuklear.h:24311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24311) · [LMX adapter: ui.lm2:4568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4568)

  Source: [nuklear.h:3381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3381) · [LMX adapter: ui.lm2:4568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4568) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:4568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4568)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b6fcbc01b4a3a433).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3381 (nuklear: nk_value_color_hex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3381) · [LMX adapter: ui.lm2:4568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4568)

- [`ui\nk_value_float`](../../docs/core_catalog/bindings/ui.lm2#L3453)

  **Call shape [`nk_value_float`](../../docs/core_catalog/bindings/ui.lm2#L3453):**

  ```lm2
  ui\nuklear\nk_value_float(input_arg1 input_prefix input_arg3)
  ```

  **Implementation in header:** [nuklear.h:24293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24293) · [LMX adapter: ui.lm2:3444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3444)

  Source: [nuklear.h:3378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3378) · [LMX adapter: ui.lm2:3444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3444) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3444)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_4e5e2dadefae1841).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3378 (nuklear: nk_value_float)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3378) · [LMX adapter: ui.lm2:3444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3444)

- [`ui\nk_value_int`](../../docs/core_catalog/bindings/ui.lm2#L3538)

  **Call shape [`nk_value_int`](../../docs/core_catalog/bindings/ui.lm2#L3538):**

  ```lm2
  ui\nuklear\nk_value_int(input_arg1 input_prefix input_arg3)
  ```

  **Implementation in header:** [nuklear.h:24283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24283) · [LMX adapter: ui.lm2:3521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3521)

  Source: [nuklear.h:3376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3376) · [LMX adapter: ui.lm2:3521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3521) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3521)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a93ded5c6fc6d38c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3376 (nuklear: nk_value_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3376) · [LMX adapter: ui.lm2:3521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3521)

- [`ui\nk_value_uint`](../../docs/core_catalog/bindings/ui.lm2#L4770)

  **Call shape [`nk_value_uint`](../../docs/core_catalog/bindings/ui.lm2#L4770):**

  ```lm2
  ui\nuklear\nk_value_uint(input_arg1 input_prefix input_arg3)
  ```

  **Implementation in header:** [nuklear.h:24288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-24288) · [LMX adapter: ui.lm2:4761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4761)

  Source: [nuklear.h:3377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3377) · [LMX adapter: ui.lm2:4761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4761) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:4761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4761)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_0c820a467410a3b2).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3377 (nuklear: nk_value_uint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3377) · [LMX adapter: ui.lm2:4761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4761)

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

- [`ui\nk_combo`](../../docs/core_catalog/bindings/ui.lm2#L3256)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_combo`](../../docs/core_catalog/bindings/ui.lm2#L3256):**

  ```lm2
  ui\nuklear\nk_combo(input_arg1 input_items input_count input_selected input_item_height input_size)
  ```

  **Implementation in header:** [nuklear.h:31040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31040) · [LMX adapter: ui.lm2:3240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3240)

  Source: [nuklear.h:3790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3790) · [LMX adapter: ui.lm2:3240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3240) · [overview.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-141)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_ca90941e8e168346).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3790 (nuklear: nk_combo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3790) · [LMX adapter: ui.lm2:3240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3240)

- [`ui\nk_combo_begin_color`](../../docs/core_catalog/bindings/ui.lm2#L6611)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_combo_begin_color`](../../docs/core_catalog/bindings/ui.lm2#L6611):**

  ```lm2
  ui\nuklear\nk_combo_begin_color(input_arg1 input_color input_size)
  ```

  **Implementation in header:** [nuklear.h:30492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-30492) · [LMX adapter: ui.lm2:6601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6601)

  Source: [nuklear.h:3805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3805) · [LMX adapter: ui.lm2:6601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6601) · [overview.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-433)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a69e5af71ed344d4).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3805 (nuklear: nk_combo_begin_color)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3805) · [LMX adapter: ui.lm2:6601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6601)

- [`ui\nk_combo_callback`](../../docs/core_catalog/bindings/ui.lm2#L5785)

  **Call shape [`nk_combo_callback`](../../docs/core_catalog/bindings/ui.lm2#L5785):**

  ```lm2
  ui\nuklear\nk_combo_callback(input_arg1 input_item_getter input_userdata input_selected input_count input_item_height input_size)
  ```

  **Implementation in header:** [nuklear.h:31114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31114) · [LMX adapter: ui.lm2:5767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5767)

  Source: [nuklear.h:3793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3793) · [LMX adapter: ui.lm2:5767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5767) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:5767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5767)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_42f621e299bda0b9).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3793 (nuklear: nk_combo_callback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3793) · [LMX adapter: ui.lm2:5767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5767)

- [`ui\nk_combo_close`](../../docs/core_catalog/bindings/ui.lm2#L8564)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_combo_close`](../../docs/core_catalog/bindings/ui.lm2#L8564):**

  ```lm2
  ui\nuklear\nk_combo_close(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:31035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31035) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

  Source: [nuklear.h:3818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3818) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547) · [overview.c:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-521)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d30abf6929b573d7).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3818 (nuklear: nk_combo_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3818) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

- [`ui\nk_combo_end`](../../docs/core_catalog/bindings/ui.lm2#L8570)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_combo_end`](../../docs/core_catalog/bindings/ui.lm2#L8570):**

  ```lm2
  ui\nuklear\nk_combo_end(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:31031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31031) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

  Source: [nuklear.h:3819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3819) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547) · [overview.c:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-444)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a35b8ffd64cc5f2c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3819 (nuklear: nk_combo_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3819) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

- [`ui\nk_combo_separator`](../../docs/core_catalog/bindings/ui.lm2#L3619)

  **Call shape [`nk_combo_separator`](../../docs/core_catalog/bindings/ui.lm2#L3619):**

  ```lm2
  ui\nuklear\nk_combo_separator(input_arg1 input_items_separated_by_separator input_separator input_selected input_count input_item_height input_size)
  ```

  **Implementation in header:** [nuklear.h:31065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31065) · [LMX adapter: ui.lm2:3601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3601)

  Source: [nuklear.h:3791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3791) · [LMX adapter: ui.lm2:3601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3601) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3601)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_d8e484dd41f90981).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3791 (nuklear: nk_combo_separator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3791) · [LMX adapter: ui.lm2:3601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3601)

- [`ui\nk_combobox`](../../docs/core_catalog/bindings/ui.lm2#L3277)

  **Call shape [`nk_combobox`](../../docs/core_catalog/bindings/ui.lm2#L3277):**

  ```lm2
  ui\nuklear\nk_combobox(input_arg1 input_items input_count input_selected input_item_height input_size)
  ```

  **Implementation in header:** [nuklear.h:31141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31141) · [LMX adapter: ui.lm2:3261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3261)

  Source: [nuklear.h:3794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3794) · [LMX adapter: ui.lm2:3261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3261) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3261)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_35209b56bf1d7a93).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3794 (nuklear: nk_combobox)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3794) · [LMX adapter: ui.lm2:3261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3261)

- [`ui\nk_combobox_callback`](../../docs/core_catalog/bindings/ui.lm2#L5808)

  **Call shape [`nk_combobox_callback`](../../docs/core_catalog/bindings/ui.lm2#L5808):**

  ```lm2
  ui\nuklear\nk_combobox_callback(input_arg1 input_item_getter input_arg3 input_selected input_count input_item_height input_size)
  ```

  **Implementation in header:** [nuklear.h:31166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31166) · [LMX adapter: ui.lm2:5790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5790)

  Source: [nuklear.h:3797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3797) · [LMX adapter: ui.lm2:5790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5790) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:5790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5790)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_8557bd3d43426aec).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3797 (nuklear: nk_combobox_callback)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3797) · [LMX adapter: ui.lm2:5790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5790)

- [`ui\nk_combobox_separator`](../../docs/core_catalog/bindings/ui.lm2#L4001)

  **Call shape [`nk_combobox_separator`](../../docs/core_catalog/bindings/ui.lm2#L4001):**

  ```lm2
  ui\nuklear\nk_combobox_separator(input_arg1 input_items_separated_by_separator input_separator input_selected input_count input_item_height input_size)
  ```

  **Implementation in header:** [nuklear.h:31157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31157) · [LMX adapter: ui.lm2:3983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3983)

  Source: [nuklear.h:3796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3796) · [LMX adapter: ui.lm2:3983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3983) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:3983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3983)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_cbea3c5b0d43875b).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3796 (nuklear: nk_combobox_separator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3796) · [LMX adapter: ui.lm2:3983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3983)

- [`ui\nk_do_tooltip`](../../docs/core_catalog/bindings/ui.lm2#L4642)

  **Call shape [`nk_do_tooltip`](../../docs/core_catalog/bindings/ui.lm2#L4642):**

  ```lm2
  ui\nuklear\nk_do_tooltip(input_arg1 input_arg2 input_arg3)
  ```

  **Implementation in header:** [nuklear.h:31285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31285) · [LMX adapter: ui.lm2:4633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4633)

  Source: [nuklear.h:3841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3841) · [LMX adapter: ui.lm2:4633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4633) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:4633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4633)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_c33651fc4f5b146f).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3841 (nuklear: nk_do_tooltip)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3841) · [LMX adapter: ui.lm2:4633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4633)

- [`ui\nk_do_tooltip_delay`](../../docs/core_catalog/bindings/ui.lm2#L4695)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_do_tooltip_delay`](../../docs/core_catalog/bindings/ui.lm2#L4695):**

  ```lm2
  ui\nuklear\nk_do_tooltip_delay(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Implementation in header:** [nuklear.h:31298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31298) · [LMX adapter: ui.lm2:4684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4684)

  Source: [nuklear.h:3842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3842) · [LMX adapter: ui.lm2:4684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4684) · [overview.c:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-887)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_03820609ff2f353d).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3842 (nuklear: nk_do_tooltip_delay)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3842) · [LMX adapter: ui.lm2:4684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4684)

- [`ui\nk_do_tooltip_delay_clicked`](../../docs/core_catalog/bindings/ui.lm2#L4713)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_do_tooltip_delay_clicked`](../../docs/core_catalog/bindings/ui.lm2#L4713):**

  ```lm2
  ui\nuklear\nk_do_tooltip_delay_clicked(input_arg1 input_arg2 input_arg3 input_timer input_arg5)
  ```

  **Implementation in header:** [nuklear.h:31312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31312) · [LMX adapter: ui.lm2:4700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4700)

  Source: [nuklear.h:3843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3843) · [LMX adapter: ui.lm2:4700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4700) · [overview.c:899](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-899)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_31de100e81900ee8).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3843 (nuklear: nk_do_tooltip_delay_clicked)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3843) · [LMX adapter: ui.lm2:4700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-4700)

- [`ui\nk_menu_close`](../../docs/core_catalog/bindings/ui.lm2#L8668)

  **Call shape [`nk_menu_close`](../../docs/core_catalog/bindings/ui.lm2#L8668):**

  ```lm2
  ui\nuklear\nk_menu_close(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:22238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22238) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

  Source: [nuklear.h:3874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3874) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_3df82973286b0ac0).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3874 (nuklear: nk_menu_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3874) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

- [`ui\nk_menu_end`](../../docs/core_catalog/bindings/ui.lm2#L8674)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_menu_end`](../../docs/core_catalog/bindings/ui.lm2#L8674):**

  ```lm2
  ui\nuklear\nk_menu_end(input_arg1)
  ```

  <a id="worked-capi_3009e3ae6440a38c"></a>
  **LMX example · `nk_menu_end`**

  Count calls to `nk_menu_end` while processing the next item.

  ```lm2
  if: hasItem
      ui\nuklear\nk_menu_end(inputStructNkContext1)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **Implementation in header:** [nuklear.h:22243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-22243) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

  Source: [nuklear.h:3875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3875) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547) · [overview.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-59)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_3009e3ae6440a38c).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3875 (nuklear: nk_menu_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3875) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

- [`ui\nk_menubar_begin`](../../docs/core_catalog/bindings/ui.lm2#L8680)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_menubar_begin`](../../docs/core_catalog/bindings/ui.lm2#L8680):**

  ```lm2
  ui\nuklear\nk_menubar_begin(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:21960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21960) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

  Source: [nuklear.h:3858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3858) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547) · [overview.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-41)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_3baf14e597a549af).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3858 (nuklear: nk_menubar_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3858) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

- [`ui\nk_menubar_end`](../../docs/core_catalog/bindings/ui.lm2#L8686)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_menubar_end`](../../docs/core_catalog/bindings/ui.lm2#L8686):**

  ```lm2
  ui\nuklear\nk_menubar_end(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:21997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-21997) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

  Source: [nuklear.h:3859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3859) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547) · [overview.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-118)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_2b6f6c2b1ebb6941).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3859 (nuklear: nk_menubar_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3859) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

- [`ui\nk_tooltip`](../../docs/core_catalog/bindings/ui.lm2#L3158)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_tooltip`](../../docs/core_catalog/bindings/ui.lm2#L3158):**

  ```lm2
  ui\nuklear\nk_tooltip(input_arg1 input_arg2)
  ```

  **Implementation in header:** [nuklear.h:31359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31359) · [LMX adapter: ui.lm2:3144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3144)

  Source: [nuklear.h:3839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3839) · [LMX adapter: ui.lm2:3144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3144) · [overview.c:882](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-882)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_050a942ddf9b75c0).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3839 (nuklear: nk_tooltip)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3839) · [LMX adapter: ui.lm2:3144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3144)

- [`ui\nk_tooltip_begin`](../../docs/core_catalog/bindings/ui.lm2#L5536)

  **Call shape [`nk_tooltip_begin`](../../docs/core_catalog/bindings/ui.lm2#L5536):**

  ```lm2
  ui\nuklear\nk_tooltip_begin(input_arg1 input_width)
  ```

  **Implementation in header:** [nuklear.h:31184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31184) · [LMX adapter: ui.lm2:5528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5528)

  Source: [nuklear.h:3850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3850) · [LMX adapter: ui.lm2:5528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5528) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:5528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5528)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_24b33a5b77607f00).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3850 (nuklear: nk_tooltip_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3850) · [LMX adapter: ui.lm2:5528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5528)

- [`ui\nk_tooltip_begin_offset`](../../docs/core_catalog/bindings/ui.lm2#L5566)

  **Call shape [`nk_tooltip_begin_offset`](../../docs/core_catalog/bindings/ui.lm2#L5566):**

  ```lm2
  ui\nuklear\nk_tooltip_begin_offset(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Implementation in header:** [nuklear.h:31191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31191) · [LMX adapter: ui.lm2:5554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5554)

  Source: [nuklear.h:3851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3851) · [LMX adapter: ui.lm2:5554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5554) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:5554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5554)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_6c42ef2bcd1775c5).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3851 (nuklear: nk_tooltip_begin_offset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3851) · [LMX adapter: ui.lm2:5554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5554)

- [`ui\nk_tooltip_end`](../../docs/core_catalog/bindings/ui.lm2#L8722)

  **Call shape [`nk_tooltip_end`](../../docs/core_catalog/bindings/ui.lm2#L8722):**

  ```lm2
  ui\nuklear\nk_tooltip_end(input_arg1)
  ```

  **Implementation in header:** [nuklear.h:31271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31271) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

  Source: [nuklear.h:3852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3852) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a5c1dfa34906a8fb).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3852 (nuklear: nk_tooltip_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3852) · [LMX adapter: ui.lm2:8547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-8547)

- [`ui\nk_tooltip_offset`](../../docs/core_catalog/bindings/ui.lm2#L3439)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Call shape [`nk_tooltip_offset`](../../docs/core_catalog/bindings/ui.lm2#L3439):**

  ```lm2
  ui\nuklear\nk_tooltip_offset(input_ctx input_text input_position input_offset)
  ```

  **Implementation in header:** [nuklear.h:31321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31321) · [LMX adapter: ui.lm2:3429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3429)

  Source: [nuklear.h:3840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3840) · [LMX adapter: ui.lm2:3429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3429) · [overview.c:906](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-906)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_6c0a3b5f6601844a).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3840 (nuklear: nk_tooltip_offset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3840) · [LMX adapter: ui.lm2:3429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-3429)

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

  The application supplies `nk_context`, processes input and renders each frame from the resulting commands. Example license — MIT OR Unlicense.

  **Implementation in header:** [nuklear.h:31374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31374) · [LMX description: graphics_nuklear.lmx:964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=en#line-964)

  Source: [nuklear.h:3845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3845) · [LMX description: graphics_nuklear.lmx:964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=en#line-964) · [overview.c:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fnuklear%2Fdemo%2Fcommon%2Foverview.c&lang=en#line-740)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_b0309f1d9e234ef1).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3845 (nuklear: nk_tooltipf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3845) · [LMX description: graphics_nuklear.lmx:964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=en#line-964)

- [`ui\nk_tooltipf_offset`](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_40bb0246da276755)

  **Call form `nk_tooltipf_offset`:** variadic arguments require a finite typed specialization

  **Implementation in header:** [nuklear.h:31366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31366) · [LMX description: graphics_nuklear.lmx:965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=en#line-965)

  Source: [nuklear.h:3847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3847) · [LMX description: graphics_nuklear.lmx:965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=en#line-965) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX description: graphics_nuklear.lmx:965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=en#line-965)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_40bb0246da276755).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3847 (nuklear: nk_tooltipf_offset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3847) · [LMX description: graphics_nuklear.lmx:965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fgraphics_nuklear.lmx&lang=en#line-965)

- [`ui\nk_tooltipfv`](../../docs/core_catalog/bindings/ui.lm2#L6021)

  **Call shape [`nk_tooltipfv`](../../docs/core_catalog/bindings/ui.lm2#L6021):**

  ```lm2
  ui\nuklear\nk_tooltipfv(input_arg1 input_arg2 input_arg3)
  ```

  **Implementation in header:** [nuklear.h:31389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31389) · [LMX adapter: ui.lm2:6004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6004)

  Source: [nuklear.h:3846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3846) · [LMX adapter: ui.lm2:6004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6004) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:6004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6004)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_a08c719a748a7a68).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3846 (nuklear: nk_tooltipfv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3846) · [LMX adapter: ui.lm2:6004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-6004)

- [`ui\nk_tooltipfv_offset`](../../docs/core_catalog/bindings/ui.lm2#L5302)

  **Call shape [`nk_tooltipfv_offset`](../../docs/core_catalog/bindings/ui.lm2#L5302):**

  ```lm2
  ui\nuklear\nk_tooltipfv_offset(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **Implementation in header:** [nuklear.h:31382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-31382) · [LMX adapter: ui.lm2:5289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5289)

  Source: [nuklear.h:3848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3848) · [LMX adapter: ui.lm2:5289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5289) · [nuklear.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-549) · [LMX adapter: ui.lm2:5289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5289)

  [Full method reference](../../docs/core_catalog/bindings/help/graphics_nuklear.md#method-capi_4d756c1bd6accc83).

  **Further reading:** [DevDocs: Structure declaration (related C representation)](https://devdocs.io/c/language/struct) · [Wikipedia: Immediate mode (computer graphics)](https://en.wikipedia.org/wiki/Immediate_mode_%28computer_graphics%29) · [Wikipedia: Graphical user interface](https://en.wikipedia.org/wiki/Graphical_user_interface) · [C source: nuklear.h:3848 (nuklear: nk_tooltipfv_offset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnuklear%2Fnuklear.h&lang=en#line-3848) · [LMX adapter: ui.lm2:5289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=en#line-5289)

[All operator groups](../operators.en.md) · [User interfaces](ui.en.md)
