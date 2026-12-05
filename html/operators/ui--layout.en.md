# Layout and sizing

Layout and sizing — the microui and Nuklear libraries.

[All operator groups](../operators.en.md) · [User interfaces](ui.en.md)

Group: `ui`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| microui | [Help](../../docs/core_catalog/bindings/graphics_microui.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_microui.lm3) | [Catalog](../../docs/core_catalog/catalog/graphics_microui.lmx) |
| Nuklear | [Help](../../docs/core_catalog/bindings/graphics_nuklear.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_nuklear.lm3) | [Catalog](../../docs/core_catalog/catalog/graphics_nuklear.lmx) |

<a id="purpose-layout"></a>
## Layout and sizing

- [`ui\mu_begin_panel_ex`](../../docs/core_catalog/catalog/graphics_microui.lmx#L47)
- [`ui\mu_check_clip`](../../docs/core_catalog/catalog/graphics_microui.lmx#L56)
- [`ui\mu_end_panel`](../../docs/core_catalog/catalog/graphics_microui.lmx#L67)
- [`ui\mu_input_scroll`](../../docs/core_catalog/catalog/graphics_microui.lmx#L83)
- [`ui\mu_layout_begin_column`](../../docs/core_catalog/catalog/graphics_microui.lmx#L86)
- [`ui\mu_layout_end_column`](../../docs/core_catalog/catalog/graphics_microui.lmx#L87)
- [`ui\mu_layout_height`](../../docs/core_catalog/catalog/graphics_microui.lmx#L88)
- [`ui\mu_layout_next`](../../docs/core_catalog/catalog/graphics_microui.lmx#L89)
- [`ui\mu_layout_row`](../../docs/core_catalog/catalog/graphics_microui.lmx#L90)
- [`ui\mu_layout_set_next`](../../docs/core_catalog/catalog/graphics_microui.lmx#L91)
- [`ui\mu_layout_width`](../../docs/core_catalog/catalog/graphics_microui.lmx#L92)
- [`ui\mu_set_clip`](../../docs/core_catalog/catalog/graphics_microui.lmx#L109)
- [`ui\nk_group_get_scroll`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L554)
- [`ui\nk_group_scrolled_begin`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L555)
- [`ui\nk_group_scrolled_end`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L556)
- [`ui\nk_group_scrolled_offset_begin`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L557)
- [`ui\nk_group_set_scroll`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L558)
- [`ui\nk_input_scroll`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L614) — Copies the last mouse scroll value to nuklear.
- [`ui\nk_layout_ratio_from_pixel`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L639) — Utility functions to calculate window ratio from pixel size
- [`ui\nk_layout_reset_min_row_height`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L640) — Reset the currently used minimum row height back to `font_height + text_padding + padding`
- [`ui\nk_layout_row`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L641) — Specifies row columns in array as either window ratio or size
- [`ui\nk_layout_row_begin`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L642) — Starts a new dynamic or fixed row with given height and columns.
- [`ui\nk_layout_row_dynamic`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L644) — Sets current row layout to share horizontal space between @cols number of widgets evenly.
- [`ui\nk_layout_row_end`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L645) — Finished previously started row
- [`ui\nk_layout_row_push`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L646)
- [`ui\nk_layout_row_static`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L647) — Sets current row layout to fill @cols number of widgets in row with same @item_width horizontal size.
- [`ui\nk_layout_row_template_begin`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L648)
- [`ui\nk_layout_row_template_end`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L649)
- [`ui\nk_layout_row_template_push_dynamic`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L650)
- [`ui\nk_layout_row_template_push_static`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L651)
- [`ui\nk_layout_row_template_push_variable`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L652)
- [`ui\nk_layout_set_min_row_height`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L653) — Sets the currently used minimum row height.
- [`ui\nk_layout_space_begin`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L654)
- [`ui\nk_layout_space_bounds`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L655)
- [`ui\nk_layout_space_end`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L656)
- [`ui\nk_layout_space_push`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L657)
- [`ui\nk_layout_space_to_local`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L660)
- [`ui\nk_layout_space_to_screen`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L661)
- [`ui\nk_layout_widget_bounds`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L662) — Returns the width of the next row allocate by one of the layouting functions
- [`ui\nk_popup_get_scroll`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L741)
- [`ui\nk_popup_set_scroll`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L742)
- [`ui\nk_push_scissor`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L762)
- [`ui\nk_spacer`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L822)
- [`ui\nk_spacing`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L823)
- [`ui\nk_widget_bounds`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1013)
- [`ui\nk_widget_position`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1021)
- [`ui\nk_widget_size`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1022)
- [`ui\nk_window_get_bounds`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1031)
- [`ui\nk_window_get_content_region_size`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1036)
- [`ui\nk_window_get_panel`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1038)
- [`ui\nk_window_get_position`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1039)
- [`ui\nk_window_get_scroll`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1040)
- [`ui\nk_window_get_size`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1041)
- [`ui\nk_window_set_bounds`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1050)
- [`ui\nk_window_set_position`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1052)
- [`ui\nk_window_set_scroll`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1053)
- [`ui\nk_window_set_size`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1054)

<a id="example-capi_05763b940ffc14fe"></a>
### Example: `ui\mu_check_clip`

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

[Example and result check](../../docs/core_catalog/bindings/graphics_microui.help.lmx)

[All operator groups](../operators.en.md) · [User interfaces](ui.en.md)
