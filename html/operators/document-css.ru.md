# Стили CSS

Стили CSS — библиотека LibCSS.

[Все группы операторов](../operators.ru.md)

Группа: `document\css`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LibCSS | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libcss.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3) | Разбор CSS и подбор стилей с представлением поддерживаемых числовых значений в формате с фиксированной точкой. |

## Содержание

- [Таблицы стилей](#purpose-stylesheet)
- [Выбор и каскад стилей](#purpose-selection)
- [Свойства и значения](#purpose-properties)
- [Контексты и ресурсы](#purpose-resources)

<a id="purpose-stylesheet"></a>
## Таблицы стилей

Таблицу стилей создают, подают в неё текст и сообщают о конце данных. Контекст выбора хранит порядок таблиц; этот порядок участвует в каскаде.

- `document\css\css_select_ctx_append_sheet`
- `document\css\css_select_ctx_count_sheets`
- `document\css\css_select_ctx_get_sheet`
- `document\css\css_select_ctx_insert_sheet`
- `document\css\css_select_ctx_remove_sheet`
- `document\css\css_stylesheet_append_data`
- `document\css\css_stylesheet_create`
- `document\css\css_stylesheet_data_done`
- `document\css\css_stylesheet_destroy`
- `document\css\css_stylesheet_get_disabled`
- `document\css\css_stylesheet_get_language_level`
- `document\css\css_stylesheet_get_title`
- `document\css\css_stylesheet_get_url`
- `document\css\css_stylesheet_next_pending_import`
- `document\css\css_stylesheet_quirks_allowed`
- `document\css\css_stylesheet_register_import`
- `document\css\css_stylesheet_set_disabled`
- `document\css\css_stylesheet_size`
- `document\css\css_stylesheet_used_quirks`

<a id="purpose-selection"></a>
## Выбор и каскад стилей

После выбора стиля computed-методы читают вычисленные свойства: размеры, размещение, цвета и текст. Результаты наследования и композиции стилей обрабатываются отдельно от разбора CSS.

### Размещение и размеры

- `document\css\css_computed_align_content`
- `document\css\css_computed_align_items`
- `document\css\css_computed_align_self`
- `document\css\css_computed_background_position`
- `document\css\css_computed_border_bottom_color`
- `document\css\css_computed_border_bottom_style`
- `document\css\css_computed_border_bottom_width`
- `document\css\css_computed_border_collapse`
- `document\css\css_computed_border_left_color`
- `document\css\css_computed_border_left_style`
- `document\css\css_computed_border_left_width`
- `document\css\css_computed_border_right_color`
- `document\css\css_computed_border_right_style`
- `document\css\css_computed_border_right_width`
- `document\css\css_computed_border_spacing`
- `document\css\css_computed_border_top_color`
- `document\css\css_computed_border_top_style`
- `document\css\css_computed_border_top_width`
- `document\css\css_computed_bottom`
- `document\css\css_computed_box_sizing`
- `document\css\css_computed_clear`
- `document\css\css_computed_column_count`
- `document\css\css_computed_column_fill`
- `document\css\css_computed_column_gap`
- `document\css\css_computed_column_rule_color`
- `document\css\css_computed_column_rule_style`
- `document\css\css_computed_column_rule_width`
- `document\css\css_computed_column_span`
- `document\css\css_computed_column_width`
- `document\css\css_computed_display`
- `document\css\css_computed_display_static`
- `document\css\css_computed_flex_basis`
- `document\css\css_computed_flex_direction`
- `document\css\css_computed_flex_grow`
- `document\css\css_computed_flex_shrink`
- `document\css\css_computed_flex_wrap`
- `document\css\css_computed_float`
- `document\css\css_computed_height`
- `document\css\css_computed_justify_content`
- `document\css\css_computed_left`
- `document\css\css_computed_line_height`
- `document\css\css_computed_list_style_position`
- `document\css\css_computed_margin_bottom`
- `document\css\css_computed_margin_left`
- `document\css\css_computed_margin_right`
- `document\css\css_computed_margin_top`
- `document\css\css_computed_max_height`
- `document\css\css_computed_max_width`
- `document\css\css_computed_min_height`
- `document\css\css_computed_min_width`
- `document\css\css_computed_order`
- `document\css\css_computed_outline_width`
- `document\css\css_computed_overflow_x`
- `document\css\css_computed_overflow_y`
- `document\css\css_computed_padding_bottom`
- `document\css\css_computed_padding_left`
- `document\css\css_computed_padding_right`
- `document\css\css_computed_padding_top`
- `document\css\css_computed_position`
- `document\css\css_computed_right`
- `document\css\css_computed_text_align`
- `document\css\css_computed_top`
- `document\css\css_computed_vertical_align`
- `document\css\css_computed_width`
- `document\css\css_computed_width_px` — Получить значение свойства ширины в пикселях устройства.

### Фон, границы и видимость

- `document\css\css_computed_background_attachment`
- `document\css\css_computed_background_color`
- `document\css\css_computed_background_image`
- `document\css\css_computed_background_repeat`
- `document\css\css_computed_color`
- `document\css\css_computed_fill_opacity`
- `document\css\css_computed_opacity`
- `document\css\css_computed_outline_color`
- `document\css\css_computed_outline_style`
- `document\css\css_computed_stroke_opacity`
- `document\css\css_computed_visibility`
- `document\css\css_computed_z_index`

### Шрифт и текст

- `document\css\css_computed_font_family`
- `document\css\css_computed_font_size`
- `document\css\css_computed_font_style`
- `document\css\css_computed_font_variant`
- `document\css\css_computed_font_weight`
- `document\css\css_computed_letter_spacing`
- `document\css\css_computed_text_decoration`
- `document\css\css_computed_text_indent`
- `document\css\css_computed_text_transform`
- `document\css\css_computed_white_space`
- `document\css\css_computed_word_spacing`
- `document\css\css_computed_writing_mode`
- `document\css\css_select_font_faces`
- `document\css\css_select_font_faces_results_destroy`

### Выбор, композиция и другие свойства

- `document\css\css_computed_break_after`
- `document\css\css_computed_break_before`
- `document\css\css_computed_break_inside`
- `document\css\css_computed_caption_side`
- `document\css\css_computed_clip`
- `document\css\css_computed_content`
- `document\css\css_computed_counter_increment`
- `document\css\css_computed_counter_reset`
- `document\css\css_computed_cursor`
- `document\css\css_computed_direction`
- `document\css\css_computed_empty_cells`
- `document\css\css_computed_format_list_style` — Сформировать текстовое представление значения по стилю списка.
- `document\css\css_computed_list_style_image`
- `document\css\css_computed_list_style_type`
- `document\css\css_computed_orphans`
- `document\css\css_computed_page_break_after`
- `document\css\css_computed_page_break_before`
- `document\css\css_computed_page_break_inside`
- `document\css\css_computed_quotes`
- `document\css\css_computed_row_gap`
- `document\css\css_computed_style_compose`
- `document\css\css_computed_style_destroy`
- `document\css\css_computed_table_layout`
- `document\css\css_computed_unicode_bidi`
- `document\css\css_computed_widows`
- `document\css\css_libcss_node_data_handler` — Обработать данные libcss_node_data при изменении или удалении узла DOM.
- `document\css\css_select_ctx_create`
- `document\css\css_select_ctx_destroy`
- `document\css\css_select_default_style`
- `document\css\css_select_results_destroy`
- `document\css\css_select_style`

<a id="purpose-properties"></a>
## Свойства и значения

Font face описывает семейство шрифта и доступные источники. Преобразования единиц связывают CSS-значения с размером на устройстве, сохраняя нужные параметры масштаба.

- `document\css\css_font_face_count_srcs`
- `document\css\css_font_face_font_style`
- `document\css\css_font_face_font_weight`
- `document\css\css_font_face_get_font_family`
- `document\css\css_font_face_get_src`
- `document\css\css_font_face_src_format`
- `document\css\css_font_face_src_get_location`
- `document\css\css_font_face_src_location_type`
- `document\css\css_unit_css2device_px` — Преобразовать пиксели CSS в физические пиксели.
- `document\css\css_unit_device2css_px` — Преобразовать пиксели устройства в пиксели CSS.
- `document\css\css_unit_font_size_len2pt` — Преобразовать длину в пункты `pt`.
- `document\css\css_unit_len2css_px` — Преобразовать длину в пиксели CSS.
- `document\css\css_unit_len2device_px` — Преобразовать длину в пиксели устройства.

<a id="purpose-resources"></a>
## Контексты и ресурсы

Числа libcss представлены с фиксированной точкой. Преобразование из целого или float создаёт это представление, а арифметические операции сохраняют его масштаб.

- `document\css\css_add_fixed`
- `document\css\css_divide_fixed`
- `document\css\css_error_to_string`
- `document\css\css_float_to_fixed`
- `document\css\css_int_to_fixed`
- `document\css\css_multiply_fixed`
- `document\css\css_round_fixed` — Округлить css_fixed до ближайшего целого.
- `document\css\css_subtract_fixed`

<a id="example-capi_d727ee68b3b0352c"></a>
### Пример: `document\css\css_int_to_fixed`

Целое 2 преобразуется в значение 2048 с десятью дробными битами.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_netsurf_extra_libcss\capi_d727ee68b3b0352c(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `a` | `2` — Исходное целое значение. |

В проверке примера ожидается: `2048`.

[Пример на LMX](../../docs/core_catalog/bindings/netsurf_extra_libcss.help.lmx#L44) · [Тест на LMX](../../docs/core_catalog/bindings/netsurf_extra_libcss.help.lmx#L61)

[Все группы операторов](../operators.ru.md)
