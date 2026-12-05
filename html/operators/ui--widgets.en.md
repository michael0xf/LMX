# Controls and widgets

Controls and widgets — the microui and Nuklear libraries.

[All operator groups](../operators.en.md) · [User interfaces](ui.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `ui`.

A widget receives its current state and reports interaction. Place it in an active window or container, provide the editable value and handle changes; dropdowns and popups add their own content regions.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| microui | [Help](../../docs/core_catalog/bindings/graphics_microui.help.lmx) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L12) | Build immediate-mode UI command lists with explicit context and rectangle state. |
| Nuklear | [Help](../../docs/core_catalog/bindings/graphics_nuklear.help.lmx) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L1293) | Build immediate-mode interfaces with explicit contexts, input state and drawing commands; text helpers are also available. |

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

- [`ui\mu_begin_treenode_ex`](../../docs/core_catalog/bindings/ui.lm2#L19757)
- [`ui\mu_end_treenode`](../../docs/core_catalog/bindings/ui.lm2#L19773)
- [`ui\mu_header_ex`](../../docs/core_catalog/bindings/ui.lm2#L19779)
- [`ui\nk_tree_element_pop`](../../docs/core_catalog/bindings/ui.lm2#L20319)
- [`ui\nk_tree_element_push_hashed`](../../docs/core_catalog/bindings/ui.lm2#L20320)
- [`ui\nk_tree_pop`](../../docs/core_catalog/bindings/ui.lm2#L20322)
- [`ui\nk_tree_push_hashed`](../../docs/core_catalog/bindings/ui.lm2#L20323)
- [`ui\nk_tree_state_pop`](../../docs/core_catalog/bindings/ui.lm2#L20325)
- [`ui\nk_tree_state_push`](../../docs/core_catalog/bindings/ui.lm2#L20326)

### Buttons and toggles

A button reports activation, while a toggle edits selection state.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `arg1` (`ctx`) | The context creating a button or recording a mouse event. |
| `label`, `icon`, `opt`, `state`, `arg2` (`color`) | Microui takes a label, icon ID and options; checkbox updates state through a pointer. Nk_button_color takes the button color. |
| `arg2` (`behavior`) | The NK_BUTTON_DEFAULT or NK_BUTTON_REPEATER response mode; push/pop changes it temporarily. |
| `arg2` (`id`), `x`, `y`, `down` | Input_button takes a mouse-button ID, coordinates and the new down state. |

- [`ui\mu_button_ex`](../../docs/core_catalog/bindings/ui.lm2#L19760)
- [`ui\mu_checkbox`](../../docs/core_catalog/bindings/ui.lm2#L19762)
- [`ui\nk_button_color`](../../docs/core_catalog/bindings/ui.lm2#L19839)
- [`ui\nk_button_pop_behavior`](../../docs/core_catalog/bindings/ui.lm2#L19848)
- [`ui\nk_button_push_behavior`](../../docs/core_catalog/bindings/ui.lm2#L19849)
- [`ui\nk_button_set_behavior`](../../docs/core_catalog/bindings/ui.lm2#L19850)
- [`ui\nk_input_button`](../../docs/core_catalog/bindings/ui.lm2#L20042) — Mirrors the state of a specific mouse button to nuklear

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

- [`ui\mu_number_ex`](../../docs/core_catalog/bindings/ui.lm2#L19798)
- [`ui\mu_slider_ex`](../../docs/core_catalog/bindings/ui.lm2#L19811)
- [`ui\nk_color_pick`](../../docs/core_catalog/bindings/ui.lm2#L19897)
- [`ui\nk_color_picker`](../../docs/core_catalog/bindings/ui.lm2#L19898)
- [`ui\nk_knob_float`](../../docs/core_catalog/bindings/ui.lm2#L20071)
- [`ui\nk_knob_int`](../../docs/core_catalog/bindings/ui.lm2#L20072)
- [`ui\nk_prog`](../../docs/core_catalog/bindings/ui.lm2#L20156)
- [`ui\nk_progress`](../../docs/core_catalog/bindings/ui.lm2#L20157)
- [`ui\nk_property_double`](../../docs/core_catalog/bindings/ui.lm2#L20158)
- [`ui\nk_property_float`](../../docs/core_catalog/bindings/ui.lm2#L20159)
- [`ui\nk_property_int`](../../docs/core_catalog/bindings/ui.lm2#L20160)
- [`ui\nk_propertyd`](../../docs/core_catalog/bindings/ui.lm2#L20161)
- [`ui\nk_propertyf`](../../docs/core_catalog/bindings/ui.lm2#L20162)
- [`ui\nk_propertyi`](../../docs/core_catalog/bindings/ui.lm2#L20163)
- [`ui\nk_slide_float`](../../docs/core_catalog/bindings/ui.lm2#L20207)
- [`ui\nk_slide_int`](../../docs/core_catalog/bindings/ui.lm2#L20208)
- [`ui\nk_slider_float`](../../docs/core_catalog/bindings/ui.lm2#L20209)
- [`ui\nk_slider_int`](../../docs/core_catalog/bindings/ui.lm2#L20210)

### Widget state and dimensions

Queries read widget bounds and interaction; settings control whether it is enabled.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `arg2` (`ctx`), `arg1` (`ctx`) | The current-widget context; disable_begin/end temporarily disables interaction with enclosed widgets. |
| `id`, `rect`, `opt` | Mu_update_control takes an item ID, rectangle and options to update its interaction state. |
| `arg1` (`bounds`) | Nk_widget writes the allocated widget rectangle to output bounds. |
| `arg2` (`btn`), `down` | The selected mouse button and press state to test. |

- [`ui\mu_update_control`](../../docs/core_catalog/bindings/ui.lm2#L19815)
- [`ui\nk_widget`](../../docs/core_catalog/bindings/ui.lm2#L20343)
- [`ui\nk_widget_disable_begin`](../../docs/core_catalog/bindings/ui.lm2#L20345)
- [`ui\nk_widget_disable_end`](../../docs/core_catalog/bindings/ui.lm2#L20346)
- [`ui\nk_widget_has_mouse_click_down`](../../docs/core_catalog/bindings/ui.lm2#L20347)
- [`ui\nk_widget_height`](../../docs/core_catalog/bindings/ui.lm2#L20348)
- [`ui\nk_widget_is_hovered`](../../docs/core_catalog/bindings/ui.lm2#L20349)
- [`ui\nk_widget_is_mouse_clicked`](../../docs/core_catalog/bindings/ui.lm2#L20350)
- [`ui\nk_widget_width`](../../docs/core_catalog/bindings/ui.lm2#L20353)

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

- [`ui\nk_chart_add_slot`](../../docs/core_catalog/bindings/ui.lm2#L19859)
- [`ui\nk_chart_add_slot_colored`](../../docs/core_catalog/bindings/ui.lm2#L19860)
- [`ui\nk_chart_begin`](../../docs/core_catalog/bindings/ui.lm2#L19861)
- [`ui\nk_chart_begin_colored`](../../docs/core_catalog/bindings/ui.lm2#L19862)
- [`ui\nk_chart_end`](../../docs/core_catalog/bindings/ui.lm2#L19863)
- [`ui\nk_chart_push`](../../docs/core_catalog/bindings/ui.lm2#L19864)
- [`ui\nk_chart_push_slot`](../../docs/core_catalog/bindings/ui.lm2#L19865)
- [`ui\nk_plot`](../../docs/core_catalog/bindings/ui.lm2#L20149)
- [`ui\nk_plot_function`](../../docs/core_catalog/bindings/ui.lm2#L20150)
- [`ui\nk_value_bool`](../../docs/core_catalog/bindings/ui.lm2#L20332)
- [`ui\nk_value_color_byte`](../../docs/core_catalog/bindings/ui.lm2#L20333)
- [`ui\nk_value_color_float`](../../docs/core_catalog/bindings/ui.lm2#L20334)
- [`ui\nk_value_color_hex`](../../docs/core_catalog/bindings/ui.lm2#L20335)
- [`ui\nk_value_float`](../../docs/core_catalog/bindings/ui.lm2#L20336)
- [`ui\nk_value_int`](../../docs/core_catalog/bindings/ui.lm2#L20337)
- [`ui\nk_value_uint`](../../docs/core_catalog/bindings/ui.lm2#L20338)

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

- [`ui\nk_combo`](../../docs/core_catalog/bindings/ui.lm2#L19902)
- [`ui\nk_combo_begin_color`](../../docs/core_catalog/bindings/ui.lm2#L19903)
- [`ui\nk_combo_callback`](../../docs/core_catalog/bindings/ui.lm2#L19912)
- [`ui\nk_combo_close`](../../docs/core_catalog/bindings/ui.lm2#L19913)
- [`ui\nk_combo_end`](../../docs/core_catalog/bindings/ui.lm2#L19914)
- [`ui\nk_combo_separator`](../../docs/core_catalog/bindings/ui.lm2#L19921)
- [`ui\nk_combobox`](../../docs/core_catalog/bindings/ui.lm2#L19923)
- [`ui\nk_combobox_callback`](../../docs/core_catalog/bindings/ui.lm2#L19924)
- [`ui\nk_combobox_separator`](../../docs/core_catalog/bindings/ui.lm2#L19925)
- [`ui\nk_do_tooltip`](../../docs/core_catalog/bindings/ui.lm2#L19937)
- [`ui\nk_do_tooltip_delay`](../../docs/core_catalog/bindings/ui.lm2#L19938)
- [`ui\nk_do_tooltip_delay_clicked`](../../docs/core_catalog/bindings/ui.lm2#L19939)
- [`ui\nk_menu_close`](../../docs/core_catalog/bindings/ui.lm2#L20130)
- [`ui\nk_menu_end`](../../docs/core_catalog/bindings/ui.lm2#L20131)
- [`ui\nk_menubar_begin`](../../docs/core_catalog/bindings/ui.lm2#L20138)
- [`ui\nk_menubar_end`](../../docs/core_catalog/bindings/ui.lm2#L20139)
- [`ui\nk_tooltip`](../../docs/core_catalog/bindings/ui.lm2#L20309)
- [`ui\nk_tooltip_begin`](../../docs/core_catalog/bindings/ui.lm2#L20310)
- [`ui\nk_tooltip_begin_offset`](../../docs/core_catalog/bindings/ui.lm2#L20311)
- [`ui\nk_tooltip_end`](../../docs/core_catalog/bindings/ui.lm2#L20312)
- [`ui\nk_tooltip_offset`](../../docs/core_catalog/bindings/ui.lm2#L20313)
- [`ui\nk_tooltipf`](../../docs/core_catalog/bindings/ui.lm2#L20314)
- [`ui\nk_tooltipf_offset`](../../docs/core_catalog/bindings/ui.lm2#L20315)
- [`ui\nk_tooltipfv`](../../docs/core_catalog/bindings/ui.lm2#L20316)
- [`ui\nk_tooltipfv_offset`](../../docs/core_catalog/bindings/ui.lm2#L20317)

[All operator groups](../operators.en.md) · [User interfaces](ui.en.md)
