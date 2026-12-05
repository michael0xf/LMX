# Layout and sizing

Layout and sizing — the microui and Nuklear libraries.

[All operator groups](../operators.en.md) · [User interfaces](ui.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `ui`.

Layout divides available space into rows, columns and nested containers. Set sizes and row rules before adding widgets; clipping limits the visible area, while scrolling offsets contents within it.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| microui | [Help](../../docs/core_catalog/bindings/graphics_microui.help.lmx) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L12) | Build immediate-mode UI command lists with explicit context and rectangle state. |
| Nuklear | [Help](../../docs/core_catalog/bindings/graphics_nuklear.help.lmx) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L1293) | Build immediate-mode interfaces with explicit contexts, input state and drawing commands; text helpers are also available. |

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

- [`ui\mu_begin_panel_ex`](../../docs/core_catalog/bindings/ui.lm2#L19755)
- [`ui\mu_end_panel`](../../docs/core_catalog/bindings/ui.lm2#L19771)
- [`ui\mu_layout_begin_column`](../../docs/core_catalog/bindings/ui.lm2#L19789)
- [`ui\mu_layout_end_column`](../../docs/core_catalog/bindings/ui.lm2#L19790)
- [`ui\mu_layout_height`](../../docs/core_catalog/bindings/ui.lm2#L19791)
- [`ui\mu_layout_next`](../../docs/core_catalog/bindings/ui.lm2#L19792)
- [`ui\mu_layout_row`](../../docs/core_catalog/bindings/ui.lm2#L19793)
- [`ui\mu_layout_set_next`](../../docs/core_catalog/bindings/ui.lm2#L19794)
- [`ui\mu_layout_width`](../../docs/core_catalog/bindings/ui.lm2#L19795)
- [`ui\nk_layout_ratio_from_pixel`](../../docs/core_catalog/bindings/ui.lm2#L20085) — Utility functions to calculate window ratio from pixel size
- [`ui\nk_layout_reset_min_row_height`](../../docs/core_catalog/bindings/ui.lm2#L20086) — Reset the currently used minimum row height back to `font_height + text_padding + padding`
- [`ui\nk_layout_row`](../../docs/core_catalog/bindings/ui.lm2#L20087) — Specifies row columns in array as either window ratio or size
- [`ui\nk_layout_row_begin`](../../docs/core_catalog/bindings/ui.lm2#L20088) — Starts a new dynamic or fixed row with given height and columns.
- [`ui\nk_layout_row_dynamic`](../../docs/core_catalog/bindings/ui.lm2#L20089) — Sets current row layout to share horizontal space between @cols number of widgets evenly.
- [`ui\nk_layout_row_end`](../../docs/core_catalog/bindings/ui.lm2#L20090) — Finished previously started row
- [`ui\nk_layout_row_push`](../../docs/core_catalog/bindings/ui.lm2#L20091)
- [`ui\nk_layout_row_static`](../../docs/core_catalog/bindings/ui.lm2#L20092) — Sets current row layout to fill @cols number of widgets in row with same @item_width horizontal size.
- [`ui\nk_layout_row_template_begin`](../../docs/core_catalog/bindings/ui.lm2#L20093)
- [`ui\nk_layout_row_template_end`](../../docs/core_catalog/bindings/ui.lm2#L20094)
- [`ui\nk_layout_row_template_push_dynamic`](../../docs/core_catalog/bindings/ui.lm2#L20095)
- [`ui\nk_layout_row_template_push_static`](../../docs/core_catalog/bindings/ui.lm2#L20096)
- [`ui\nk_layout_row_template_push_variable`](../../docs/core_catalog/bindings/ui.lm2#L20097)
- [`ui\nk_layout_set_min_row_height`](../../docs/core_catalog/bindings/ui.lm2#L20098) — Sets the currently used minimum row height.
- [`ui\nk_layout_space_begin`](../../docs/core_catalog/bindings/ui.lm2#L20099)
- [`ui\nk_layout_space_bounds`](../../docs/core_catalog/bindings/ui.lm2#L20100)
- [`ui\nk_layout_space_end`](../../docs/core_catalog/bindings/ui.lm2#L20101)
- [`ui\nk_layout_space_push`](../../docs/core_catalog/bindings/ui.lm2#L20102)
- [`ui\nk_layout_space_to_local`](../../docs/core_catalog/bindings/ui.lm2#L20105)
- [`ui\nk_layout_space_to_screen`](../../docs/core_catalog/bindings/ui.lm2#L20106)
- [`ui\nk_layout_widget_bounds`](../../docs/core_catalog/bindings/ui.lm2#L20107) — Returns the width of the next row allocate by one of the layouting functions
- [`ui\nk_push_scissor`](../../docs/core_catalog/bindings/ui.lm2#L20165)
- [`ui\nk_spacer`](../../docs/core_catalog/bindings/ui.lm2#L20211)
- [`ui\nk_spacing`](../../docs/core_catalog/bindings/ui.lm2#L20212)
- [`ui\nk_widget_bounds`](../../docs/core_catalog/bindings/ui.lm2#L20344)
- [`ui\nk_widget_position`](../../docs/core_catalog/bindings/ui.lm2#L20351)
- [`ui\nk_widget_size`](../../docs/core_catalog/bindings/ui.lm2#L20352)
- [`ui\nk_window_get_bounds`](../../docs/core_catalog/bindings/ui.lm2#L20358)
- [`ui\nk_window_get_content_region_size`](../../docs/core_catalog/bindings/ui.lm2#L20363)
- [`ui\nk_window_get_panel`](../../docs/core_catalog/bindings/ui.lm2#L20365)
- [`ui\nk_window_get_position`](../../docs/core_catalog/bindings/ui.lm2#L20366)
- [`ui\nk_window_get_size`](../../docs/core_catalog/bindings/ui.lm2#L20368)
- [`ui\nk_window_set_bounds`](../../docs/core_catalog/bindings/ui.lm2#L20377)
- [`ui\nk_window_set_position`](../../docs/core_catalog/bindings/ui.lm2#L20379)
- [`ui\nk_window_set_size`](../../docs/core_catalog/bindings/ui.lm2#L20381)

### Clipping and scrolling

Clipping bounds and scroll offsets determine the visible part of the content.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `arg1` (`ctx`) | The context containing the window, group or popup. |
| `r`, `rect` | The rectangle to test against the clipping region or set as the new clip. |
| `x`, `y`, `val` | Input scroll motion: separate x/y components in Microui, or vector val in Nuklear. |
| `id`, `title`, `arg4` (`flags`), `flags` | Id/title identifies a group; flags sets its properties on begin. |
| `x_offset`, `y_offset`, `off` (`scroll`), `offset_x`, `offset_y` | Get_* writes the current scroll through output pointers; set_* takes new values. Group_scrolled_begin/offset_begin reads and updates the supplied scroll state. |

- [`ui\mu_check_clip`](../../docs/core_catalog/bindings/ui.lm2#L19761)
- [`ui\mu_input_scroll`](../../docs/core_catalog/bindings/ui.lm2#L19786)
- [`ui\mu_set_clip`](../../docs/core_catalog/bindings/ui.lm2#L19809)
- [`ui\nk_group_get_scroll`](../../docs/core_catalog/bindings/ui.lm2#L20011)
- [`ui\nk_group_scrolled_begin`](../../docs/core_catalog/bindings/ui.lm2#L20012)
- [`ui\nk_group_scrolled_end`](../../docs/core_catalog/bindings/ui.lm2#L20013)
- [`ui\nk_group_scrolled_offset_begin`](../../docs/core_catalog/bindings/ui.lm2#L20014)
- [`ui\nk_group_set_scroll`](../../docs/core_catalog/bindings/ui.lm2#L20015)
- [`ui\nk_input_scroll`](../../docs/core_catalog/bindings/ui.lm2#L20068) — Copies the last mouse scroll value to nuklear.
- [`ui\nk_popup_get_scroll`](../../docs/core_catalog/bindings/ui.lm2#L20154)
- [`ui\nk_popup_set_scroll`](../../docs/core_catalog/bindings/ui.lm2#L20155)
- [`ui\nk_window_get_scroll`](../../docs/core_catalog/bindings/ui.lm2#L20367)
- [`ui\nk_window_set_scroll`](../../docs/core_catalog/bindings/ui.lm2#L20380)

<a id="example-capi_05763b940ffc14fe"></a>
#### Example: `ui\mu_check_clip`

Classify rectangle [20,20,2,2] against the current clip [0,0,10,10] as fully clipped.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: ui\microui\prepared\mu_check_clip(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `ctx` | Live mu_Context with a nonempty clip stack whose top is x=0,y=0,w=10,h=10. |
| `r` | By-value mu_Rect with x=20,y=20,w=2,h=2, admitted using the selected ABI layout. |

The example check expects: `2`.

[LMX example](../../docs/core_catalog/bindings/graphics_microui.help.lmx#L48) · [LMX test](../../docs/core_catalog/bindings/graphics_microui.help.lmx#L64)


[All operator groups](../operators.en.md) · [User interfaces](ui.en.md)
