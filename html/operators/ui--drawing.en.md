# Drawing and draw lists

Drawing and draw lists — the microui and Nuklear libraries.

[All operator groups](../operators.en.md) · [User interfaces](ui.en.md)

Group: `ui`.

Drawing builds commands for lines, shapes, text and images. A path can be accumulated point by point, then stroked or filled; clipping restricts output to the current region. Pass the completed command list to the renderer.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| microui | [Help](../../docs/core_catalog/bindings/graphics_microui.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_microui.lm3) | Build immediate-mode UI command lists with explicit context and rectangle state. |
| Nuklear | [Help](../../docs/core_catalog/bindings/graphics_nuklear.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_nuklear.lm3) | Build immediate-mode interfaces with explicit contexts, input state and drawing commands; text helpers are also available. |

<a id="purpose-drawing"></a>
## Drawing and draw lists

### Filled shapes

Operations fill the specified shape with a selected color.

- `ui\mu_draw_box`
- `ui\mu_draw_rect`
- `ui\mu_rect`
- `ui\nk_draw_list_fill_circle`
- `ui\nk_draw_list_fill_poly_convex`
- `ui\nk_draw_list_fill_rect`
- `ui\nk_draw_list_fill_triangle`
- `ui\nk_fill_circle`
- `ui\nk_fill_polygon`
- `ui\nk_fill_rect`
- `ui\nk_fill_triangle`
- `ui\nk_get_null_rect`
- `ui\nk_input_any_mouse_click_in_rect`
- `ui\nk_input_has_mouse_click_down_in_rect`
- `ui\nk_input_has_mouse_click_in_rect`
- `ui\nk_input_is_mouse_click_down_in_rect`
- `ui\nk_input_is_mouse_click_in_rect`
- `ui\nk_input_is_mouse_hovering_delay_rect`
- `ui\nk_input_is_mouse_hovering_rect`
- `ui\nk_input_is_mouse_hovering_still_delay_clicked_rect`
- `ui\nk_input_is_mouse_hovering_still_delay_rect`
- `ui\nk_input_is_mouse_hovering_still_rect`
- `ui\nk_input_is_mouse_prev_hovering_rect`
- `ui\nk_layout_space_rect_to_local`
- `ui\nk_layout_space_rect_to_screen`
- `ui\nk_rect`
- `ui\nk_rect_pos`
- `ui\nk_rect_size`
- `ui\nk_recta`
- `ui\nk_recti`
- `ui\nk_rectiv`
- `ui\nk_rectv`
- `ui\nk_triangle_from_direction`

### Command lists and output buffers

Commands are collected in a buffer that the renderer consumes.

- `ui\mu_draw_control_frame`
- `ui\mu_draw_icon`
- `ui\nk__draw_begin` — Returns a draw vertex command buffer iterator to iterate over the vertex draw command buffer
- `ui\nk__draw_end`
- `ui\nk__draw_list_begin`
- `ui\nk__draw_list_end`
- `ui\nk__draw_list_next`
- `ui\nk__draw_next`
- `ui\nk_draw_list_init`
- `ui\nk_draw_list_push_userdata`
- `ui\nk_draw_list_setup`
- `ui\nk_push_custom`
- `ui\nk_rule_horizontal`
- `ui\nk_window_get_canvas`

### Labels and text output

Text is supplied with its output region and selected appearance.

- `ui\mu_draw_control_text`
- `ui\mu_draw_text`
- `ui\nk_contextual_item_symbol_label`
- `ui\nk_contextual_item_symbol_text`
- `ui\nk_draw_list_add_text`
- `ui\nk_draw_text`
- `ui\nk_link_text_hover_underline`
- `ui\nk_link_text_no_underline`
- `ui\nk_link_text_underline`

### Clipping and scrolling

Clipping bounds and scroll offsets determine the visible part of the content.

- `ui\mu_get_clip_rect`
- `ui\mu_pop_clip_rect`
- `ui\mu_push_clip_rect`

### Widgets with an image or symbol

These variants supply an image or symbol together with the usual widget data.

- `ui\nk_button_image`
- `ui\nk_button_image_label`
- `ui\nk_button_image_label_styled`
- `ui\nk_button_image_styled`
- `ui\nk_button_image_text`
- `ui\nk_button_image_text_styled`
- `ui\nk_button_symbol`
- `ui\nk_button_symbol_label`
- `ui\nk_button_symbol_label_styled`
- `ui\nk_button_symbol_styled`
- `ui\nk_button_symbol_text`
- `ui\nk_button_symbol_text_styled`
- `ui\nk_combo_begin_image`
- `ui\nk_combo_begin_image_label`
- `ui\nk_combo_begin_image_text`
- `ui\nk_combo_begin_symbol`
- `ui\nk_combo_begin_symbol_label`
- `ui\nk_combo_begin_symbol_text`
- `ui\nk_combo_item_image_label`
- `ui\nk_combo_item_image_text`
- `ui\nk_combo_item_symbol_label`
- `ui\nk_combo_item_symbol_text`
- `ui\nk_input_has_mouse_click_in_button_rect`
- `ui\nk_menu_begin_image`
- `ui\nk_menu_begin_image_label`
- `ui\nk_menu_begin_image_text`
- `ui\nk_menu_begin_symbol`
- `ui\nk_menu_begin_symbol_label`
- `ui\nk_menu_begin_symbol_text`
- `ui\nk_menu_item_image_label`
- `ui\nk_menu_item_image_text`
- `ui\nk_menu_item_symbol_label`
- `ui\nk_menu_item_symbol_text`
- `ui\nk_select_image_label`
- `ui\nk_select_image_text`
- `ui\nk_select_symbol_label`
- `ui\nk_select_symbol_text`
- `ui\nk_selectable_image_label`
- `ui\nk_selectable_image_text`
- `ui\nk_selectable_symbol_label`
- `ui\nk_selectable_symbol_text`
- `ui\nk_tree_element_image_push_hashed`
- `ui\nk_tree_image_push_hashed`
- `ui\nk_tree_state_image_push`

### Images and subimages

An image refers to a renderer resource; a subimage selects a rectangular region.

- `ui\nk_contextual_item_image_label`
- `ui\nk_contextual_item_image_text`
- `ui\nk_draw_image`
- `ui\nk_draw_list_add_image`
- `ui\nk_draw_nine_slice`
- `ui\nk_image`
- `ui\nk_image_color`
- `ui\nk_image_handle`
- `ui\nk_image_id`
- `ui\nk_image_is_subimage`
- `ui\nk_image_ptr`
- `ui\nk_nine_slice_handle`
- `ui\nk_nine_slice_id`
- `ui\nk_nine_slice_is_sub9slice`
- `ui\nk_nine_slice_ptr`
- `ui\nk_style_item_image`
- `ui\nk_style_item_nine_slice`
- `ui\nk_sub9slice_handle`
- `ui\nk_sub9slice_id`
- `ui\nk_sub9slice_ptr`
- `ui\nk_subimage_handle`
- `ui\nk_subimage_id`
- `ui\nk_subimage_ptr`

### Colors and conversions

Color operations set components and convert between supported representations.

- `ui\nk_draw_list_fill_rect_multi_color`
- `ui\nk_fill_rect_multi_color`

### Lines and outlines

Operations specify path points and outline parameters.

- `ui\nk_draw_list_path_arc_to`
- `ui\nk_draw_list_path_arc_to_fast`
- `ui\nk_draw_list_path_clear`
- `ui\nk_draw_list_path_curve_to`
- `ui\nk_draw_list_path_fill`
- `ui\nk_draw_list_path_line_to`
- `ui\nk_draw_list_path_rect_to`
- `ui\nk_draw_list_path_stroke`
- `ui\nk_draw_list_stroke_circle`
- `ui\nk_draw_list_stroke_curve`
- `ui\nk_draw_list_stroke_line`
- `ui\nk_draw_list_stroke_poly_line`
- `ui\nk_draw_list_stroke_rect`
- `ui\nk_draw_list_stroke_triangle`
- `ui\nk_fill_arc`
- `ui\nk_link_label_hover_underline`
- `ui\nk_link_label_no_underline`
- `ui\nk_link_label_underline`
- `ui\nk_stroke_arc`
- `ui\nk_stroke_circle`
- `ui\nk_stroke_curve`
- `ui\nk_stroke_line`
- `ui\nk_stroke_polygon`
- `ui\nk_stroke_polyline`
- `ui\nk_stroke_rect`
- `ui\nk_stroke_triangle`

[All operator groups](../operators.en.md) · [User interfaces](ui.en.md)
