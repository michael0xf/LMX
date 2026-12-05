# Controls and widgets

Controls and widgets — the microui and Nuklear libraries.

[All operator groups](../operators.en.md) · [User interfaces](ui.en.md)

Group: `ui`.

A widget receives its current state and reports interaction. Place it in an active window or container, provide the editable value and handle changes; dropdowns and popups add their own content regions.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| microui | [Help](../../docs/core_catalog/bindings/graphics_microui.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_microui.lm3) | Build immediate-mode UI command lists with explicit context and rectangle state. |
| Nuklear | [Help](../../docs/core_catalog/bindings/graphics_nuklear.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_nuklear.lm3) | Build immediate-mode interfaces with explicit contexts, input state and drawing commands; text helpers are also available. |

<a id="purpose-widgets"></a>
## Controls and widgets

### Trees and expandable sections

A tree node or header expands a nested widget region.

- `ui\mu_begin_treenode_ex`
- `ui\mu_end_treenode`
- `ui\mu_header_ex`
- `ui\nk_tree_element_pop`
- `ui\nk_tree_element_push_hashed`
- `ui\nk_tree_pop`
- `ui\nk_tree_push_hashed`
- `ui\nk_tree_state_pop`
- `ui\nk_tree_state_push`

### Buttons and toggles

A button reports activation, while a toggle edits selection state.

- `ui\mu_button_ex`
- `ui\mu_checkbox`
- `ui\nk_button_color`
- `ui\nk_button_pop_behavior`
- `ui\nk_button_push_behavior`
- `ui\nk_button_set_behavior`
- `ui\nk_input_button` — Mirrors the state of a specific mouse button to nuklear

### Numeric values

A widget defines the range and step for editing a value.

- `ui\mu_number_ex`
- `ui\mu_slider_ex`
- `ui\nk_color_pick`
- `ui\nk_color_picker`
- `ui\nk_knob_float`
- `ui\nk_knob_int`
- `ui\nk_prog`
- `ui\nk_progress`
- `ui\nk_property_double`
- `ui\nk_property_float`
- `ui\nk_property_int`
- `ui\nk_propertyd`
- `ui\nk_propertyf`
- `ui\nk_propertyi`
- `ui\nk_slide_float`
- `ui\nk_slide_int`
- `ui\nk_slider_float`
- `ui\nk_slider_int`

### Widget state and dimensions

Queries read widget bounds and interaction; settings control whether it is enabled.

- `ui\mu_update_control`
- `ui\nk_widget`
- `ui\nk_widget_disable_begin`
- `ui\nk_widget_disable_end`
- `ui\nk_widget_has_mouse_click_down`
- `ui\nk_widget_height`
- `ui\nk_widget_is_hovered`
- `ui\nk_widget_is_mouse_clicked`
- `ui\nk_widget_width`

### Plots and numeric indicators

A plot accepts a sequence of values, while an indicator displays a current value.

- `ui\nk_chart_add_slot`
- `ui\nk_chart_add_slot_colored`
- `ui\nk_chart_begin`
- `ui\nk_chart_begin_colored`
- `ui\nk_chart_end`
- `ui\nk_chart_push`
- `ui\nk_chart_push_slot`
- `ui\nk_plot`
- `ui\nk_plot_function`
- `ui\nk_value_bool`
- `ui\nk_value_color_byte`
- `ui\nk_value_color_float`
- `ui\nk_value_color_hex`
- `ui\nk_value_float`
- `ui\nk_value_int`
- `ui\nk_value_uint`

### Menus, popups and lists

A container opens a selection region and associates it with the current interface item.

- `ui\nk_combo`
- `ui\nk_combo_begin_color`
- `ui\nk_combo_callback`
- `ui\nk_combo_close`
- `ui\nk_combo_end`
- `ui\nk_combo_separator`
- `ui\nk_combobox`
- `ui\nk_combobox_callback`
- `ui\nk_combobox_separator`
- `ui\nk_do_tooltip`
- `ui\nk_do_tooltip_delay`
- `ui\nk_do_tooltip_delay_clicked`
- `ui\nk_menu_close`
- `ui\nk_menu_end`
- `ui\nk_menubar_begin`
- `ui\nk_menubar_end`
- `ui\nk_tooltip`
- `ui\nk_tooltip_begin`
- `ui\nk_tooltip_begin_offset`
- `ui\nk_tooltip_end`
- `ui\nk_tooltip_offset`
- `ui\nk_tooltipf`
- `ui\nk_tooltipf_offset`
- `ui\nk_tooltipfv`
- `ui\nk_tooltipfv_offset`

[All operator groups](../operators.en.md) · [User interfaces](ui.en.md)
