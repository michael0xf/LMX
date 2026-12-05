# Layout and sizing

Layout and sizing — the microui and Nuklear libraries.

[All operator groups](../operators.en.md) · [User interfaces](ui.en.md)

Group: `ui`.

Layout divides available space into rows, columns and nested containers. Set sizes and row rules before adding widgets; clipping limits the visible area, while scrolling offsets contents within it.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| microui | [Help](../../docs/core_catalog/bindings/graphics_microui.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_microui.lm3) | Build immediate-mode UI command lists with explicit context and rectangle state. |
| Nuklear | [Help](../../docs/core_catalog/bindings/graphics_nuklear.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_nuklear.lm3) | Build immediate-mode interfaces with explicit contexts, input state and drawing commands; text helpers are also available. |

<a id="purpose-layout"></a>
## Layout and sizing

### Rows, columns and containers

Layout rules distribute available space among subsequent widgets.

- `ui\mu_begin_panel_ex`
- `ui\mu_end_panel`
- `ui\mu_layout_begin_column`
- `ui\mu_layout_end_column`
- `ui\mu_layout_height`
- `ui\mu_layout_next`
- `ui\mu_layout_row`
- `ui\mu_layout_set_next`
- `ui\mu_layout_width`
- `ui\nk_layout_ratio_from_pixel` — Utility functions to calculate window ratio from pixel size
- `ui\nk_layout_reset_min_row_height` — Reset the currently used minimum row height back to `font_height + text_padding + padding`
- `ui\nk_layout_row` — Specifies row columns in array as either window ratio or size
- `ui\nk_layout_row_begin` — Starts a new dynamic or fixed row with given height and columns.
- `ui\nk_layout_row_dynamic` — Sets current row layout to share horizontal space between @cols number of widgets evenly.
- `ui\nk_layout_row_end` — Finished previously started row
- `ui\nk_layout_row_push`
- `ui\nk_layout_row_static` — Sets current row layout to fill @cols number of widgets in row with same @item_width horizontal size.
- `ui\nk_layout_row_template_begin`
- `ui\nk_layout_row_template_end`
- `ui\nk_layout_row_template_push_dynamic`
- `ui\nk_layout_row_template_push_static`
- `ui\nk_layout_row_template_push_variable`
- `ui\nk_layout_set_min_row_height` — Sets the currently used minimum row height.
- `ui\nk_layout_space_begin`
- `ui\nk_layout_space_bounds`
- `ui\nk_layout_space_end`
- `ui\nk_layout_space_push`
- `ui\nk_layout_space_to_local`
- `ui\nk_layout_space_to_screen`
- `ui\nk_layout_widget_bounds` — Returns the width of the next row allocate by one of the layouting functions
- `ui\nk_push_scissor`
- `ui\nk_spacer`
- `ui\nk_spacing`
- `ui\nk_widget_bounds`
- `ui\nk_widget_position`
- `ui\nk_widget_size`
- `ui\nk_window_get_bounds`
- `ui\nk_window_get_content_region_size`
- `ui\nk_window_get_panel`
- `ui\nk_window_get_position`
- `ui\nk_window_get_size`
- `ui\nk_window_set_bounds`
- `ui\nk_window_set_position`
- `ui\nk_window_set_size`

### Clipping and scrolling

Clipping bounds and scroll offsets determine the visible part of the content.

- `ui\mu_check_clip`
- `ui\mu_input_scroll`
- `ui\mu_set_clip`
- `ui\nk_group_get_scroll`
- `ui\nk_group_scrolled_begin`
- `ui\nk_group_scrolled_end`
- `ui\nk_group_scrolled_offset_begin`
- `ui\nk_group_set_scroll`
- `ui\nk_input_scroll` — Copies the last mouse scroll value to nuklear.
- `ui\nk_popup_get_scroll`
- `ui\nk_popup_set_scroll`
- `ui\nk_window_get_scroll`
- `ui\nk_window_set_scroll`

<a id="example-capi_05763b940ffc14fe"></a>
#### Example: `ui\mu_check_clip`

Classify rectangle [20,20,2,2] against the current clip [0,0,10,10] as fully clipped.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_graphics_microui\capi_05763b940ffc14fe(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `ctx` | Live mu_Context with a nonempty clip stack whose top is x=0,y=0,w=10,h=10. |
| `r` | By-value mu_Rect with x=20,y=20,w=2,h=2, admitted using the selected ABI layout. |

The example check expects: `2`.

[LMX example](../../docs/core_catalog/bindings/graphics_microui.help.lmx#L46) · [LMX test](../../docs/core_catalog/bindings/graphics_microui.help.lmx#L63)


[All operator groups](../operators.en.md) · [User interfaces](ui.en.md)
