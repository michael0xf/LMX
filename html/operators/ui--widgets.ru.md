# Элементы управления

Элементы управления — библиотеки microui и Nuklear.

[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)

Группа: `ui`.

Элемент управления получает текущее состояние и возвращает результат взаимодействия. Разместите его в активном окне или контейнере, передайте редактируемое значение и обработайте изменение; выпадающие списки и popup добавляют собственную область содержимого.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| microui | [Справка](../../docs/core_catalog/bindings/graphics_microui.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_microui.lm3) | Построение списков UI-команд с явным контекстом и состоянием прямоугольников. |
| Nuklear | [Справка](../../docs/core_catalog/bindings/graphics_nuklear.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_nuklear.lm3) | Построение immediate-mode интерфейсов с явными контекстами, состоянием ввода и командами рисования. |

<a id="purpose-widgets"></a>
## Элементы управления

### Деревья и раскрываемые разделы

Узел дерева или заголовок раскрывает вложенную область элементов.

- `ui\mu_begin_treenode_ex`
- `ui\mu_end_treenode`
- `ui\mu_header_ex`
- `ui\nk_tree_element_pop`
- `ui\nk_tree_element_push_hashed`
- `ui\nk_tree_pop`
- `ui\nk_tree_push_hashed`
- `ui\nk_tree_state_pop`
- `ui\nk_tree_state_push`

### Кнопки и переключатели

Кнопка сообщает об активации, а переключатель редактирует состояние выбора.

- `ui\mu_button_ex`
- `ui\mu_checkbox`
- `ui\nk_button_color`
- `ui\nk_button_pop_behavior`
- `ui\nk_button_push_behavior`
- `ui\nk_button_set_behavior`
- `ui\nk_input_button` — Передать состояние заданной кнопки мыши.

### Числовые значения

Элемент задаёт диапазон и шаг изменения редактируемого значения.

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

### Состояние и размеры элемента

Запросы читают область и взаимодействие с элементом; настройки управляют его доступностью.

- `ui\mu_update_control`
- `ui\nk_widget`
- `ui\nk_widget_disable_begin`
- `ui\nk_widget_disable_end`
- `ui\nk_widget_has_mouse_click_down`
- `ui\nk_widget_height`
- `ui\nk_widget_is_hovered`
- `ui\nk_widget_is_mouse_clicked`
- `ui\nk_widget_width`

### Графики и числовые индикаторы

График принимает последовательность значений, а индикатор отображает текущее значение.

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

### Меню, popup и списки

Контейнер открывает область выбора и связывает её с текущим элементом интерфейса.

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

[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)
