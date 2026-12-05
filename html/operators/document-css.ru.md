# Стили CSS

Стили CSS — библиотека LibCSS.

[Все группы операторов](../operators.ru.md)

Группа: `document\css`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| LibCSS | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libcss.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3) | [Каталог](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx) |

## Содержание

- [Таблицы стилей](#purpose-stylesheet)
- [Выбор и каскад стилей](#purpose-selection)
- [Свойства и значения](#purpose-properties)
- [Контексты и ресурсы](#purpose-resources)

<a id="purpose-stylesheet"></a>
## Таблицы стилей

- [`document\css\css_select_ctx_append_sheet`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L196)
- [`document\css\css_select_ctx_count_sheets`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L197)
- [`document\css\css_select_ctx_get_sheet`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L200)
- [`document\css\css_select_ctx_insert_sheet`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L201)
- [`document\css\css_select_ctx_remove_sheet`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L202)
- [`document\css\css_stylesheet_append_data`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L208)
- [`document\css\css_stylesheet_create`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L209)
- [`document\css\css_stylesheet_data_done`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L210)
- [`document\css\css_stylesheet_destroy`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L211)
- [`document\css\css_stylesheet_get_disabled`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L212)
- [`document\css\css_stylesheet_get_language_level`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L213)
- [`document\css\css_stylesheet_get_title`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L214)
- [`document\css\css_stylesheet_get_url`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L215)
- [`document\css\css_stylesheet_next_pending_import`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L216)
- [`document\css\css_stylesheet_quirks_allowed`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L217)
- [`document\css\css_stylesheet_register_import`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L218)
- [`document\css\css_stylesheet_set_disabled`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L219)
- [`document\css\css_stylesheet_size`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L220)
- [`document\css\css_stylesheet_used_quirks`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L221)

<a id="purpose-selection"></a>
## Выбор и каскад стилей

- [`document\css\css_computed_align_content`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L65)
- [`document\css\css_computed_align_items`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L66)
- [`document\css\css_computed_align_self`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L67)
- [`document\css\css_computed_background_attachment`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L68)
- [`document\css\css_computed_background_color`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L69)
- [`document\css\css_computed_background_image`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L70)
- [`document\css\css_computed_background_position`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L71)
- [`document\css\css_computed_background_repeat`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L72)
- [`document\css\css_computed_border_bottom_color`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L73)
- [`document\css\css_computed_border_bottom_style`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L74)
- [`document\css\css_computed_border_bottom_width`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L75)
- [`document\css\css_computed_border_collapse`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L76)
- [`document\css\css_computed_border_left_color`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L77)
- [`document\css\css_computed_border_left_style`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L78)
- [`document\css\css_computed_border_left_width`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L79)
- [`document\css\css_computed_border_right_color`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L80)
- [`document\css\css_computed_border_right_style`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L81)
- [`document\css\css_computed_border_right_width`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L82)
- [`document\css\css_computed_border_spacing`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L83)
- [`document\css\css_computed_border_top_color`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L84)
- [`document\css\css_computed_border_top_style`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L85)
- [`document\css\css_computed_border_top_width`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L86)
- [`document\css\css_computed_bottom`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L87)
- [`document\css\css_computed_box_sizing`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L88)
- [`document\css\css_computed_break_after`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L89)
- [`document\css\css_computed_break_before`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L90)
- [`document\css\css_computed_break_inside`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L91)
- [`document\css\css_computed_caption_side`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L92)
- [`document\css\css_computed_clear`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L93)
- [`document\css\css_computed_clip`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L94)
- [`document\css\css_computed_color`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L95)
- [`document\css\css_computed_column_count`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L96)
- [`document\css\css_computed_column_fill`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L97)
- [`document\css\css_computed_column_gap`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L98)
- [`document\css\css_computed_column_rule_color`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L99)
- [`document\css\css_computed_column_rule_style`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L100)
- [`document\css\css_computed_column_rule_width`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L101)
- [`document\css\css_computed_column_span`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L102)
- [`document\css\css_computed_column_width`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L103)
- [`document\css\css_computed_content`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L104)
- [`document\css\css_computed_counter_increment`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L105)
- [`document\css\css_computed_counter_reset`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L106)
- [`document\css\css_computed_cursor`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L107)
- [`document\css\css_computed_direction`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L108)
- [`document\css\css_computed_display`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L109)
- [`document\css\css_computed_display_static`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L110)
- [`document\css\css_computed_empty_cells`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L111)
- [`document\css\css_computed_fill_opacity`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L112)
- [`document\css\css_computed_flex_basis`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L113)
- [`document\css\css_computed_flex_direction`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L114)
- [`document\css\css_computed_flex_grow`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L115)
- [`document\css\css_computed_flex_shrink`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L116)
- [`document\css\css_computed_flex_wrap`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L117)
- [`document\css\css_computed_float`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L118)
- [`document\css\css_computed_font_family`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L119)
- [`document\css\css_computed_font_size`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L120)
- [`document\css\css_computed_font_style`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L121)
- [`document\css\css_computed_font_variant`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L122)
- [`document\css\css_computed_font_weight`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L123)
- [`document\css\css_computed_format_list_style`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L124) — Сформировать текстовое представление значения по стилю списка.
- [`document\css\css_computed_height`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L125)
- [`document\css\css_computed_justify_content`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L126)
- [`document\css\css_computed_left`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L127)
- [`document\css\css_computed_letter_spacing`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L128)
- [`document\css\css_computed_line_height`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L129)
- [`document\css\css_computed_list_style_image`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L130)
- [`document\css\css_computed_list_style_position`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L131)
- [`document\css\css_computed_list_style_type`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L132)
- [`document\css\css_computed_margin_bottom`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L133)
- [`document\css\css_computed_margin_left`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L134)
- [`document\css\css_computed_margin_right`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L135)
- [`document\css\css_computed_margin_top`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L136)
- [`document\css\css_computed_max_height`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L137)
- [`document\css\css_computed_max_width`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L138)
- [`document\css\css_computed_min_height`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L139)
- [`document\css\css_computed_min_width`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L140)
- [`document\css\css_computed_opacity`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L141)
- [`document\css\css_computed_order`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L142)
- [`document\css\css_computed_orphans`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L143)
- [`document\css\css_computed_outline_color`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L144)
- [`document\css\css_computed_outline_style`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L145)
- [`document\css\css_computed_outline_width`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L146)
- [`document\css\css_computed_overflow_x`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L147)
- [`document\css\css_computed_overflow_y`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L148)
- [`document\css\css_computed_padding_bottom`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L149)
- [`document\css\css_computed_padding_left`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L150)
- [`document\css\css_computed_padding_right`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L151)
- [`document\css\css_computed_padding_top`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L152)
- [`document\css\css_computed_page_break_after`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L153)
- [`document\css\css_computed_page_break_before`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L154)
- [`document\css\css_computed_page_break_inside`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L155)
- [`document\css\css_computed_position`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L156)
- [`document\css\css_computed_quotes`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L157)
- [`document\css\css_computed_right`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L158)
- [`document\css\css_computed_row_gap`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L159)
- [`document\css\css_computed_stroke_opacity`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L160)
- [`document\css\css_computed_style_compose`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L161)
- [`document\css\css_computed_style_destroy`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L162)
- [`document\css\css_computed_table_layout`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L163)
- [`document\css\css_computed_text_align`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L164)
- [`document\css\css_computed_text_decoration`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L165)
- [`document\css\css_computed_text_indent`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L166)
- [`document\css\css_computed_text_transform`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L167)
- [`document\css\css_computed_top`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L168)
- [`document\css\css_computed_unicode_bidi`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L169)
- [`document\css\css_computed_vertical_align`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L170)
- [`document\css\css_computed_visibility`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L171)
- [`document\css\css_computed_white_space`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L172)
- [`document\css\css_computed_widows`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L173)
- [`document\css\css_computed_width`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L174)
- [`document\css\css_computed_width_px`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L175) — Получить значение свойства ширины в пикселях устройства.
- [`document\css\css_computed_word_spacing`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L176)
- [`document\css\css_computed_writing_mode`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L177)
- [`document\css\css_computed_z_index`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L178)
- [`document\css\css_libcss_node_data_handler`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L193) — Обработать данные libcss_node_data при изменении или удалении узла DOM.
- [`document\css\css_select_ctx_create`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L198)
- [`document\css\css_select_ctx_destroy`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L199)
- [`document\css\css_select_default_style`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L203)
- [`document\css\css_select_font_faces`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L204)
- [`document\css\css_select_font_faces_results_destroy`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L205)
- [`document\css\css_select_results_destroy`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L206)
- [`document\css\css_select_style`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L207)

<a id="purpose-properties"></a>
## Свойства и значения

- [`document\css\css_font_face_count_srcs`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L182)
- [`document\css\css_font_face_font_style`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L183)
- [`document\css\css_font_face_font_weight`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L184)
- [`document\css\css_font_face_get_font_family`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L185)
- [`document\css\css_font_face_get_src`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L186)
- [`document\css\css_font_face_src_format`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L187)
- [`document\css\css_font_face_src_get_location`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L188)
- [`document\css\css_font_face_src_location_type`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L189)
- [`document\css\css_unit_css2device_px`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L223) — Преобразовать пиксели CSS в физические пиксели.
- [`document\css\css_unit_device2css_px`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L224) — Преобразовать пиксели устройства в пиксели CSS.
- [`document\css\css_unit_font_size_len2pt`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L225) — Преобразовать длину в пункты `pt`.
- [`document\css\css_unit_len2css_px`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L226) — Преобразовать длину в пиксели CSS.
- [`document\css\css_unit_len2device_px`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L227) — Преобразовать длину в пиксели устройства.

<a id="purpose-resources"></a>
## Контексты и ресурсы

- [`document\css\css_add_fixed`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L63)
- [`document\css\css_divide_fixed`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L179)
- [`document\css\css_error_to_string`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L180)
- [`document\css\css_float_to_fixed`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L181)
- [`document\css\css_int_to_fixed`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L192)
- [`document\css\css_multiply_fixed`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L194)
- [`document\css\css_round_fixed`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L195) — Округлить css_fixed до ближайшего целого.
- [`document\css\css_subtract_fixed`](../../docs/core_catalog/catalog/netsurf_extra_libcss.lmx#L222)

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

[Пример и проверка результата](../../docs/core_catalog/bindings/netsurf_extra_libcss.help.lmx)

[Все группы операторов](../operators.ru.md)
