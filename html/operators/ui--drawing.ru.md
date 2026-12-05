# Рисование и draw lists

Рисование и draw lists — библиотеки microui и Nuklear.

[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)

Группа: `ui`.

Рисование формирует команды для линий, фигур, текста и изображений. Контур можно накапливать по точкам, затем обвести или заполнить; clip ограничивает результат текущей областью. Готовый список команд передают renderer.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| microui | [Справка](../../docs/core_catalog/bindings/graphics_microui.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_microui.lm3) | Построение списков UI-команд с явным контекстом и состоянием прямоугольников. |
| Nuklear | [Справка](../../docs/core_catalog/bindings/graphics_nuklear.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/graphics_nuklear.lm3) | Построение immediate-mode интерфейсов с явными контекстами, состоянием ввода и командами рисования. |

<a id="purpose-drawing"></a>
## Рисование и draw lists

### Заполненные фигуры

Операции формируют заполнение указанной фигуры выбранным цветом.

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

### Списки команд и выходные буферы

Команды собираются в буфер, который затем читает renderer.

- `ui\mu_draw_control_frame`
- `ui\mu_draw_icon`
- `ui\nk__draw_begin` — Получить итератор буфера команд отрисовки вершин.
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

### Подписи и вывод текста

Текст передаётся вместе с областью вывода и выбранным оформлением.

- `ui\mu_draw_control_text`
- `ui\mu_draw_text`
- `ui\nk_contextual_item_symbol_label`
- `ui\nk_contextual_item_symbol_text`
- `ui\nk_draw_list_add_text`
- `ui\nk_draw_text`
- `ui\nk_link_text_hover_underline`
- `ui\nk_link_text_no_underline`
- `ui\nk_link_text_underline`

### Видимая область и прокрутка

Ограничение области и смещение прокрутки определяют видимую часть содержимого.

- `ui\mu_get_clip_rect`
- `ui\mu_pop_clip_rect`
- `ui\mu_push_clip_rect`

### Элементы с изображением или символом

Эти варианты передают изображение или символ вместе с данными обычного элемента.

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

### Изображения и фрагменты

Изображение связывается с ресурсом renderer; subimage выбирает его прямоугольный фрагмент.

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

### Цвета и преобразования

Цветовые операции задают компоненты и преобразуют их между поддерживаемыми представлениями.

- `ui\nk_draw_list_fill_rect_multi_color`
- `ui\nk_fill_rect_multi_color`

### Линии и обводка

Операции задают точки контура и параметры его обводки.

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

[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)
