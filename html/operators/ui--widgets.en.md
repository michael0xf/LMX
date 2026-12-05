# Controls and widgets

Controls and widgets — the microui and Nuklear libraries.

[All operator groups](../operators.en.md) · [User interfaces](ui.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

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

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `arg1` (`ctx`) | The tree context; each successful push/begin has a matching pop/end. |
| `label`, `opt`, `arg2` (`type`), `title` | The node label and tree-element kind; opt supplies Microui options. |
| `initial_state`, `selected`, `state` | Initial_state supplies initial collapse state. State and selected are pointers: the widget reads and updates expansion and selection. |
| `hash`, `len`, `seed`, `seed` (`line`) | The len input hash bytes and seed form a stable node ID independent of the displayed title. |

- [`ui\mu_begin_treenode_ex`](../../docs/core_catalog/bindings/graphics_microui.lm3#L615)
- [`ui\mu_end_treenode`](../../docs/core_catalog/bindings/graphics_microui.lm3#L842)
- [`ui\mu_header_ex`](../../docs/core_catalog/bindings/graphics_microui.lm3#L917)
- [`ui\nk_tree_element_pop`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12258)
- [`ui\nk_tree_element_push_hashed`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12270)
- [`ui\nk_tree_pop`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12308)
- [`ui\nk_tree_push_hashed`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12320)
- [`ui\nk_tree_state_pop`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12354)
- [`ui\nk_tree_state_push`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12366)

### Buttons and toggles

A button reports activation, while a toggle edits selection state.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `arg1` (`ctx`) | The context creating a button or recording a mouse event. |
| `label`, `icon`, `opt`, `state`, `arg2` (`color`) | Microui takes a label, icon ID and options; checkbox updates state through a pointer. Nk_button_color takes the button color. |
| `arg2` (`behavior`) | The NK_BUTTON_DEFAULT or NK_BUTTON_REPEATER response mode; push/pop changes it temporarily. |
| `arg2` (`id`), `x`, `y`, `down` | Input_button takes a mouse-button ID, coordinates and the new down state. |

- [`ui\mu_button_ex`](../../docs/core_catalog/bindings/graphics_microui.lm3#L657)
- [`ui\mu_checkbox`](../../docs/core_catalog/bindings/graphics_microui.lm3#L685)
- [`ui\nk_button_color`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L5403)
- [`ui\nk_button_pop_behavior`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L5534)
- [`ui\nk_button_push_behavior`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L5546)
- [`ui\nk_button_set_behavior`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L5559)
- [`ui\nk_input_button`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8331) — Mirrors the state of a specific mouse button to nuklear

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

- [`ui\mu_number_ex`](../../docs/core_catalog/bindings/graphics_microui.lm3#L1170)
- [`ui\mu_slider_ex`](../../docs/core_catalog/bindings/graphics_microui.lm3#L1349)
- [`ui\nk_color_pick`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6248)
- [`ui\nk_color_picker`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6262)
- [`ui\nk_knob_float`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8725)
- [`ui\nk_knob_int`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8743)
- [`ui\nk_prog`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L9951)
- [`ui\nk_progress`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L9966)
- [`ui\nk_property_double`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L9981)
- [`ui\nk_property_float`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L9999)
- [`ui\nk_property_int`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10017)
- [`ui\nk_propertyd`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10035)
- [`ui\nk_propertyf`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10053)
- [`ui\nk_propertyi`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10071)
- [`ui\nk_slide_float`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10694)
- [`ui\nk_slide_int`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10710)
- [`ui\nk_slider_float`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10726)
- [`ui\nk_slider_int`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10742)

### Widget state and dimensions

Queries read widget bounds and interaction; settings control whether it is enabled.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `arg2` (`ctx`), `arg1` (`ctx`) | The current-widget context; disable_begin/end temporarily disables interaction with enclosed widgets. |
| `id`, `rect`, `opt` | Mu_update_control takes an item ID, rectangle and options to update its interaction state. |
| `arg1` (`bounds`) | Nk_widget writes the allocated widget rectangle to output bounds. |
| `arg2` (`btn`), `down` | The selected mouse button and press state to test. |

- [`ui\mu_update_control`](../../docs/core_catalog/bindings/graphics_microui.lm3#L1412)
- [`ui\nk_widget`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12602)
- [`ui\nk_widget_disable_begin`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12627)
- [`ui\nk_widget_disable_end`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12639)
- [`ui\nk_widget_has_mouse_click_down`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12651)
- [`ui\nk_widget_height`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12665)
- [`ui\nk_widget_is_hovered`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12677)
- [`ui\nk_widget_is_mouse_clicked`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12689)
- [`ui\nk_widget_width`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12726)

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

- [`ui\nk_chart_add_slot`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L5692)
- [`ui\nk_chart_add_slot_colored`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L5708)
- [`ui\nk_chart_begin`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L5726)
- [`ui\nk_chart_begin_colored`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L5742)
- [`ui\nk_chart_end`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L5760)
- [`ui\nk_chart_push`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L5772)
- [`ui\nk_chart_push_slot`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L5785)
- [`ui\nk_plot`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L9850)
- [`ui\nk_plot_function`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L9866)
- [`ui\nk_value_bool`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12454)
- [`ui\nk_value_color_byte`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12468)
- [`ui\nk_value_color_float`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12482)
- [`ui\nk_value_color_hex`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12496)
- [`ui\nk_value_float`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12510)
- [`ui\nk_value_int`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12524)
- [`ui\nk_value_uint`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12538)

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

- [`ui\nk_combo`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6317)
- [`ui\nk_combo_begin_color`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6334)
- [`ui\nk_combo_callback`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6467)
- [`ui\nk_combo_close`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6485)
- [`ui\nk_combo_end`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6497)
- [`ui\nk_combo_separator`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6600)
- [`ui\nk_combobox`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6635)
- [`ui\nk_combobox_callback`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6652)
- [`ui\nk_combobox_separator`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6670)
- [`ui\nk_do_tooltip`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6851)
- [`ui\nk_do_tooltip_delay`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6865)
- [`ui\nk_do_tooltip_delay_clicked`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6880)
- [`ui\nk_menu_close`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L9575)
- [`ui\nk_menu_end`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L9587)
- [`ui\nk_menubar_begin`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L9690)
- [`ui\nk_menubar_end`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L9702)
- [`ui\nk_tooltip`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12110)
- [`ui\nk_tooltip_begin`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12123)
- [`ui\nk_tooltip_begin_offset`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12136)
- [`ui\nk_tooltip_end`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12151)
- [`ui\nk_tooltip_offset`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12163)
- [`ui\nk_tooltipf`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12178)
- [`ui\nk_tooltipf_offset`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12192)
- [`ui\nk_tooltipfv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12208)
- [`ui\nk_tooltipfv_offset`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12222)

[All operator groups](../operators.en.md) · [User interfaces](ui.en.md)
