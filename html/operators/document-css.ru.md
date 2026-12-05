# Стили CSS

Стили CSS — библиотека LibCSS.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\css`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LibCSS | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libcss.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L32177) | Разбор CSS и подбор стилей с представлением поддерживаемых числовых значений в формате с фиксированной точкой. |

## Содержание

- [Таблицы стилей](#purpose-stylesheet)
- [Выбор и каскад стилей](#purpose-selection)
- [Свойства и значения](#purpose-properties)
- [Контексты и ресурсы](#purpose-resources)

<a id="purpose-stylesheet"></a>
## Таблицы стилей

Таблицу стилей создают, подают в неё текст и сообщают о конце данных. Контекст выбора хранит порядок таблиц; этот порядок участвует в каскаде.

| Аргументы | Назначение и использование |
| --- | --- |
| `sheet`, `ctx`, `parent`, `stylesheet`, `child` | Таблица стилей, контекст выбора или computed style. Parent/child задают стороны композиции стилей, node — элемент, для которого выполняется выбор. |
| `url`, `media`, `origin`, `index`, `disabled`, `data`, `len`, `params` | CSS-текст с длиной, базовый URL и параметры таблицы. Origin/media/index задают происхождение, условия и место таблицы в каскаде; disabled отключает её участие. |

- [`document\css\css_select_ctx_append_sheet`](../../docs/core_catalog/bindings/document.lm2#L35222)
- [`document\css\css_select_ctx_count_sheets`](../../docs/core_catalog/bindings/document.lm2#L35223)
- [`document\css\css_select_ctx_get_sheet`](../../docs/core_catalog/bindings/document.lm2#L35226)
- [`document\css\css_select_ctx_insert_sheet`](../../docs/core_catalog/bindings/document.lm2#L35227)
- [`document\css\css_select_ctx_remove_sheet`](../../docs/core_catalog/bindings/document.lm2#L35228)
- [`document\css\css_stylesheet_append_data`](../../docs/core_catalog/bindings/document.lm2#L35234)
- [`document\css\css_stylesheet_create`](../../docs/core_catalog/bindings/document.lm2#L35235)
- [`document\css\css_stylesheet_data_done`](../../docs/core_catalog/bindings/document.lm2#L35236)
- [`document\css\css_stylesheet_destroy`](../../docs/core_catalog/bindings/document.lm2#L35237)
- [`document\css\css_stylesheet_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L35238)
- [`document\css\css_stylesheet_get_language_level`](../../docs/core_catalog/bindings/document.lm2#L35239)
- [`document\css\css_stylesheet_get_title`](../../docs/core_catalog/bindings/document.lm2#L35240)
- [`document\css\css_stylesheet_get_url`](../../docs/core_catalog/bindings/document.lm2#L35241)
- [`document\css\css_stylesheet_next_pending_import`](../../docs/core_catalog/bindings/document.lm2#L35242)
- [`document\css\css_stylesheet_quirks_allowed`](../../docs/core_catalog/bindings/document.lm2#L35243)
- [`document\css\css_stylesheet_register_import`](../../docs/core_catalog/bindings/document.lm2#L35244)
- [`document\css\css_stylesheet_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L35245)
- [`document\css\css_stylesheet_size`](../../docs/core_catalog/bindings/document.lm2#L35246)
- [`document\css\css_stylesheet_used_quirks`](../../docs/core_catalog/bindings/document.lm2#L35247)

<a id="purpose-selection"></a>
## Выбор и каскад стилей

После выбора стиля computed-методы читают вычисленные свойства: размеры, размещение, цвета и текст. Результаты наследования и композиции стилей обрабатываются отдельно от разбора CSS.

### Размещение и размеры

| Аргументы | Назначение и использование |
| --- | --- |
| `style`, `root` | Таблица стилей, контекст выбора или computed style. Parent/child задают стороны композиции стилей, node — элемент, для которого выполняется выбор. |
| `length`, `unit`, `color`, `hlength`, `hunit`, `vlength`, `vunit`, `number` | Места для вычисленных свойств. Размер возвращается вместе с unit, цвет — отдельно; в computed-методах результат вызова также различает состояние свойства (например auto) и явное значение. |
| `unit_ctx`, `available_px`, `px_out` | Контекст единиц, доступный размер и DPI для перевода CSS-размеров. Px_out/device_pixels принимают размер после преобразования. |

- [`document\css\css_computed_align_content`](../../docs/core_catalog/bindings/document.lm2#L35093)
- [`document\css\css_computed_align_items`](../../docs/core_catalog/bindings/document.lm2#L35094)
- [`document\css\css_computed_align_self`](../../docs/core_catalog/bindings/document.lm2#L35095)
- [`document\css\css_computed_background_position`](../../docs/core_catalog/bindings/document.lm2#L35099)
- [`document\css\css_computed_border_bottom_color`](../../docs/core_catalog/bindings/document.lm2#L35101)
- [`document\css\css_computed_border_bottom_style`](../../docs/core_catalog/bindings/document.lm2#L35102)
- [`document\css\css_computed_border_bottom_width`](../../docs/core_catalog/bindings/document.lm2#L35103)
- [`document\css\css_computed_border_collapse`](../../docs/core_catalog/bindings/document.lm2#L35104)
- [`document\css\css_computed_border_left_color`](../../docs/core_catalog/bindings/document.lm2#L35105)
- [`document\css\css_computed_border_left_style`](../../docs/core_catalog/bindings/document.lm2#L35106)
- [`document\css\css_computed_border_left_width`](../../docs/core_catalog/bindings/document.lm2#L35107)
- [`document\css\css_computed_border_right_color`](../../docs/core_catalog/bindings/document.lm2#L35108)
- [`document\css\css_computed_border_right_style`](../../docs/core_catalog/bindings/document.lm2#L35109)
- [`document\css\css_computed_border_right_width`](../../docs/core_catalog/bindings/document.lm2#L35110)
- [`document\css\css_computed_border_spacing`](../../docs/core_catalog/bindings/document.lm2#L35111)
- [`document\css\css_computed_border_top_color`](../../docs/core_catalog/bindings/document.lm2#L35112)
- [`document\css\css_computed_border_top_style`](../../docs/core_catalog/bindings/document.lm2#L35113)
- [`document\css\css_computed_border_top_width`](../../docs/core_catalog/bindings/document.lm2#L35114)
- [`document\css\css_computed_bottom`](../../docs/core_catalog/bindings/document.lm2#L35115)
- [`document\css\css_computed_box_sizing`](../../docs/core_catalog/bindings/document.lm2#L35116)
- [`document\css\css_computed_clear`](../../docs/core_catalog/bindings/document.lm2#L35121)
- [`document\css\css_computed_column_count`](../../docs/core_catalog/bindings/document.lm2#L35124)
- [`document\css\css_computed_column_fill`](../../docs/core_catalog/bindings/document.lm2#L35125)
- [`document\css\css_computed_column_gap`](../../docs/core_catalog/bindings/document.lm2#L35126)
- [`document\css\css_computed_column_rule_color`](../../docs/core_catalog/bindings/document.lm2#L35127)
- [`document\css\css_computed_column_rule_style`](../../docs/core_catalog/bindings/document.lm2#L35128)
- [`document\css\css_computed_column_rule_width`](../../docs/core_catalog/bindings/document.lm2#L35129)
- [`document\css\css_computed_column_span`](../../docs/core_catalog/bindings/document.lm2#L35130)
- [`document\css\css_computed_column_width`](../../docs/core_catalog/bindings/document.lm2#L35131)
- [`document\css\css_computed_display`](../../docs/core_catalog/bindings/document.lm2#L35137)
- [`document\css\css_computed_display_static`](../../docs/core_catalog/bindings/document.lm2#L35138)
- [`document\css\css_computed_flex_basis`](../../docs/core_catalog/bindings/document.lm2#L35141)
- [`document\css\css_computed_flex_direction`](../../docs/core_catalog/bindings/document.lm2#L35142)
- [`document\css\css_computed_flex_grow`](../../docs/core_catalog/bindings/document.lm2#L35143)
- [`document\css\css_computed_flex_shrink`](../../docs/core_catalog/bindings/document.lm2#L35144)
- [`document\css\css_computed_flex_wrap`](../../docs/core_catalog/bindings/document.lm2#L35145)
- [`document\css\css_computed_float`](../../docs/core_catalog/bindings/document.lm2#L35146)
- [`document\css\css_computed_height`](../../docs/core_catalog/bindings/document.lm2#L35153)
- [`document\css\css_computed_justify_content`](../../docs/core_catalog/bindings/document.lm2#L35154)
- [`document\css\css_computed_left`](../../docs/core_catalog/bindings/document.lm2#L35155)
- [`document\css\css_computed_line_height`](../../docs/core_catalog/bindings/document.lm2#L35157)
- [`document\css\css_computed_list_style_position`](../../docs/core_catalog/bindings/document.lm2#L35159)
- [`document\css\css_computed_margin_bottom`](../../docs/core_catalog/bindings/document.lm2#L35161)
- [`document\css\css_computed_margin_left`](../../docs/core_catalog/bindings/document.lm2#L35162)
- [`document\css\css_computed_margin_right`](../../docs/core_catalog/bindings/document.lm2#L35163)
- [`document\css\css_computed_margin_top`](../../docs/core_catalog/bindings/document.lm2#L35164)
- [`document\css\css_computed_max_height`](../../docs/core_catalog/bindings/document.lm2#L35165)
- [`document\css\css_computed_max_width`](../../docs/core_catalog/bindings/document.lm2#L35166)
- [`document\css\css_computed_min_height`](../../docs/core_catalog/bindings/document.lm2#L35167)
- [`document\css\css_computed_min_width`](../../docs/core_catalog/bindings/document.lm2#L35168)
- [`document\css\css_computed_order`](../../docs/core_catalog/bindings/document.lm2#L35170)
- [`document\css\css_computed_outline_width`](../../docs/core_catalog/bindings/document.lm2#L35174)
- [`document\css\css_computed_overflow_x`](../../docs/core_catalog/bindings/document.lm2#L35175)
- [`document\css\css_computed_overflow_y`](../../docs/core_catalog/bindings/document.lm2#L35176)
- [`document\css\css_computed_padding_bottom`](../../docs/core_catalog/bindings/document.lm2#L35177)
- [`document\css\css_computed_padding_left`](../../docs/core_catalog/bindings/document.lm2#L35178)
- [`document\css\css_computed_padding_right`](../../docs/core_catalog/bindings/document.lm2#L35179)
- [`document\css\css_computed_padding_top`](../../docs/core_catalog/bindings/document.lm2#L35180)
- [`document\css\css_computed_position`](../../docs/core_catalog/bindings/document.lm2#L35184)
- [`document\css\css_computed_right`](../../docs/core_catalog/bindings/document.lm2#L35186)
- [`document\css\css_computed_text_align`](../../docs/core_catalog/bindings/document.lm2#L35192)
- [`document\css\css_computed_top`](../../docs/core_catalog/bindings/document.lm2#L35196)
- [`document\css\css_computed_vertical_align`](../../docs/core_catalog/bindings/document.lm2#L35198)
- [`document\css\css_computed_width`](../../docs/core_catalog/bindings/document.lm2#L35202)
- [`document\css\css_computed_width_px`](../../docs/core_catalog/bindings/document.lm2#L35203) — Получить значение свойства ширины в пикселях устройства.

### Фон, границы и видимость

| Аргументы | Назначение и использование |
| --- | --- |
| `style` | Таблица стилей, контекст выбора или computed style. Parent/child задают стороны композиции стилей, node — элемент, для которого выполняется выбор. |
| `color`, `opacity`, `z_index` | Места для вычисленных свойств. Размер возвращается вместе с unit, цвет — отдельно; в computed-методах результат вызова также различает состояние свойства (например auto) и явное значение. |

- [`document\css\css_computed_background_attachment`](../../docs/core_catalog/bindings/document.lm2#L35096)
- [`document\css\css_computed_background_color`](../../docs/core_catalog/bindings/document.lm2#L35097)
- [`document\css\css_computed_background_image`](../../docs/core_catalog/bindings/document.lm2#L35098)
- [`document\css\css_computed_background_repeat`](../../docs/core_catalog/bindings/document.lm2#L35100)
- [`document\css\css_computed_color`](../../docs/core_catalog/bindings/document.lm2#L35123)
- [`document\css\css_computed_fill_opacity`](../../docs/core_catalog/bindings/document.lm2#L35140)
- [`document\css\css_computed_opacity`](../../docs/core_catalog/bindings/document.lm2#L35169)
- [`document\css\css_computed_outline_color`](../../docs/core_catalog/bindings/document.lm2#L35172)
- [`document\css\css_computed_outline_style`](../../docs/core_catalog/bindings/document.lm2#L35173)
- [`document\css\css_computed_stroke_opacity`](../../docs/core_catalog/bindings/document.lm2#L35188)
- [`document\css\css_computed_visibility`](../../docs/core_catalog/bindings/document.lm2#L35199)
- [`document\css\css_computed_z_index`](../../docs/core_catalog/bindings/document.lm2#L35206)

### Шрифт и текст

| Аргументы | Назначение и использование |
| --- | --- |
| `style`, `ctx` | Таблица стилей, контекст выбора или computed style. Parent/child задают стороны композиции стилей, node — элемент, для которого выполняется выбор. |
| `length`, `unit`, `names` | Места для вычисленных свойств. Размер возвращается вместе с unit, цвет — отдельно; в computed-методах результат вызова также различает состояние свойства (например auto) и явное значение. |
| `unit_ctx` | Контекст единиц, доступный размер и DPI для перевода CSS-размеров. Px_out/device_pixels принимают размер после преобразования. |
| `result`, `results`, `media` | Callbacks доступа к дереву с пользовательским pw и результат выбора стиля. Для изменения узла action/clone_node уточняют событие, относящееся к сохранённым данным libcss. |

- [`document\css\css_computed_font_family`](../../docs/core_catalog/bindings/document.lm2#L35147)
- [`document\css\css_computed_font_size`](../../docs/core_catalog/bindings/document.lm2#L35148)
- [`document\css\css_computed_font_style`](../../docs/core_catalog/bindings/document.lm2#L35149)
- [`document\css\css_computed_font_variant`](../../docs/core_catalog/bindings/document.lm2#L35150)
- [`document\css\css_computed_font_weight`](../../docs/core_catalog/bindings/document.lm2#L35151)
- [`document\css\css_computed_letter_spacing`](../../docs/core_catalog/bindings/document.lm2#L35156)
- [`document\css\css_computed_text_decoration`](../../docs/core_catalog/bindings/document.lm2#L35193)
- [`document\css\css_computed_text_indent`](../../docs/core_catalog/bindings/document.lm2#L35194)
- [`document\css\css_computed_text_transform`](../../docs/core_catalog/bindings/document.lm2#L35195)
- [`document\css\css_computed_white_space`](../../docs/core_catalog/bindings/document.lm2#L35200)
- [`document\css\css_computed_word_spacing`](../../docs/core_catalog/bindings/document.lm2#L35204)
- [`document\css\css_computed_writing_mode`](../../docs/core_catalog/bindings/document.lm2#L35205)
- [`document\css\css_select_font_faces`](../../docs/core_catalog/bindings/document.lm2#L35230)
- [`document\css\css_select_font_faces_results_destroy`](../../docs/core_catalog/bindings/document.lm2#L35231)

### Выбор, композиция и другие свойства

| Аргументы | Назначение и использование |
| --- | --- |
| `style`, `ctx`, `node`, `parent`, `child`, `inline_style` | Таблица стилей, контекст выбора или computed style. Parent/child задают стороны композиции стилей, node — элемент, для которого выполняется выбор. |
| `length`, `unit`, `value`, `rect`, `content` | Места для вычисленных свойств. Размер возвращается вместе с unit, цвет — отдельно; в computed-методах результат вызова также различает состояние свойства (например auto) и явное значение. |
| `unit_ctx` | Контекст единиц, доступный размер и DPI для перевода CSS-размеров. Px_out/device_pixels принимают размер после преобразования. |
| `handler`, `pw`, `result`, `results`, `media`, `action`, `clone_node`, `libcss_node_data` | Callbacks доступа к дереву с пользовательским pw и результат выбора стиля. Для изменения узла action/clone_node уточняют событие, относящееся к сохранённым данным libcss. |

- [`document\css\css_computed_break_after`](../../docs/core_catalog/bindings/document.lm2#L35117)
- [`document\css\css_computed_break_before`](../../docs/core_catalog/bindings/document.lm2#L35118)
- [`document\css\css_computed_break_inside`](../../docs/core_catalog/bindings/document.lm2#L35119)
- [`document\css\css_computed_caption_side`](../../docs/core_catalog/bindings/document.lm2#L35120)
- [`document\css\css_computed_clip`](../../docs/core_catalog/bindings/document.lm2#L35122)
- [`document\css\css_computed_content`](../../docs/core_catalog/bindings/document.lm2#L35132)
- [`document\css\css_computed_counter_increment`](../../docs/core_catalog/bindings/document.lm2#L35133)
- [`document\css\css_computed_counter_reset`](../../docs/core_catalog/bindings/document.lm2#L35134)
- [`document\css\css_computed_cursor`](../../docs/core_catalog/bindings/document.lm2#L35135)
- [`document\css\css_computed_direction`](../../docs/core_catalog/bindings/document.lm2#L35136)
- [`document\css\css_computed_empty_cells`](../../docs/core_catalog/bindings/document.lm2#L35139)
- [`document\css\css_computed_format_list_style`](../../docs/core_catalog/bindings/document.lm2#L35152) — Сформировать текстовое представление значения по стилю списка.
- [`document\css\css_computed_list_style_image`](../../docs/core_catalog/bindings/document.lm2#L35158)
- [`document\css\css_computed_list_style_type`](../../docs/core_catalog/bindings/document.lm2#L35160)
- [`document\css\css_computed_orphans`](../../docs/core_catalog/bindings/document.lm2#L35171)
- [`document\css\css_computed_page_break_after`](../../docs/core_catalog/bindings/document.lm2#L35181)
- [`document\css\css_computed_page_break_before`](../../docs/core_catalog/bindings/document.lm2#L35182)
- [`document\css\css_computed_page_break_inside`](../../docs/core_catalog/bindings/document.lm2#L35183)
- [`document\css\css_computed_quotes`](../../docs/core_catalog/bindings/document.lm2#L35185)
- [`document\css\css_computed_row_gap`](../../docs/core_catalog/bindings/document.lm2#L35187)
- [`document\css\css_computed_style_compose`](../../docs/core_catalog/bindings/document.lm2#L35189)
- [`document\css\css_computed_style_destroy`](../../docs/core_catalog/bindings/document.lm2#L35190)
- [`document\css\css_computed_table_layout`](../../docs/core_catalog/bindings/document.lm2#L35191)
- [`document\css\css_computed_unicode_bidi`](../../docs/core_catalog/bindings/document.lm2#L35197)
- [`document\css\css_computed_widows`](../../docs/core_catalog/bindings/document.lm2#L35201)
- [`document\css\css_libcss_node_data_handler`](../../docs/core_catalog/bindings/document.lm2#L35219) — Обработать данные libcss_node_data при изменении или удалении узла DOM.
- [`document\css\css_select_ctx_create`](../../docs/core_catalog/bindings/document.lm2#L35224)
- [`document\css\css_select_ctx_destroy`](../../docs/core_catalog/bindings/document.lm2#L35225)
- [`document\css\css_select_default_style`](../../docs/core_catalog/bindings/document.lm2#L35229)
- [`document\css\css_select_results_destroy`](../../docs/core_catalog/bindings/document.lm2#L35232)
- [`document\css\css_select_style`](../../docs/core_catalog/bindings/document.lm2#L35233)

<a id="purpose-properties"></a>
## Свойства и значения

Font face описывает семейство шрифта и доступные источники. Преобразования единиц связывают CSS-значения с размером на устройстве, сохраняя нужные параметры масштаба.

| Аргументы | Назначение и использование |
| --- | --- |
| `ctx`, `style` | Таблица стилей, контекст выбора или computed style. Parent/child задают стороны композиции стилей, node — элемент, для которого выполняется выбор. |
| `length`, `unit` | Места для вычисленных свойств. Размер возвращается вместе с unit, цвет — отдельно; в computed-методах результат вызова также различает состояние свойства (например auto) и явное значение. |
| `device_dpi`, `css_pixels`, `device_pixels` | Контекст единиц, доступный размер и DPI для перевода CSS-размеров. Px_out/device_pixels принимают размер после преобразования. |
| `font_face`, `src`, `font_family`, `count`, `index`, `location` | Font face и его источники: index выбирает источник, location возвращает его адрес, font_family — имя семейства. |

- [`document\css\css_font_face_count_srcs`](../../docs/core_catalog/bindings/document.lm2#L35210)
- [`document\css\css_font_face_font_style`](../../docs/core_catalog/bindings/document.lm2#L35211)
- [`document\css\css_font_face_font_weight`](../../docs/core_catalog/bindings/document.lm2#L35212)
- [`document\css\css_font_face_get_font_family`](../../docs/core_catalog/bindings/document.lm2#L35213)
- [`document\css\css_font_face_get_src`](../../docs/core_catalog/bindings/document.lm2#L35214)
- [`document\css\css_font_face_src_format`](../../docs/core_catalog/bindings/document.lm2#L35215)
- [`document\css\css_font_face_src_get_location`](../../docs/core_catalog/bindings/document.lm2#L35216)
- [`document\css\css_font_face_src_location_type`](../../docs/core_catalog/bindings/document.lm2#L35217)
- [`document\css\css_unit_css2device_px`](../../docs/core_catalog/bindings/document.lm2#L35249) — Преобразовать пиксели CSS в физические пиксели.
- [`document\css\css_unit_device2css_px`](../../docs/core_catalog/bindings/document.lm2#L35250) — Преобразовать пиксели устройства в пиксели CSS.
- [`document\css\css_unit_font_size_len2pt`](../../docs/core_catalog/bindings/document.lm2#L35251) — Преобразовать длину в пункты `pt`.
- [`document\css\css_unit_len2css_px`](../../docs/core_catalog/bindings/document.lm2#L35252) — Преобразовать длину в пиксели CSS.
- [`document\css\css_unit_len2device_px`](../../docs/core_catalog/bindings/document.lm2#L35253) — Преобразовать длину в пиксели устройства.

<a id="purpose-resources"></a>
## Контексты и ресурсы

Числа libcss представлены с фиксированной точкой. Преобразование из целого или float создаёт это представление, а арифметические операции сохраняют его масштаб.

| Аргументы | Назначение и использование |
| --- | --- |
| `x`, `y`, `a`, `value`, `error` | Операнды арифметики с фиксированной точкой или значение преобразования. Error передают функции получения текста ошибки CSS. |

- [`document\css\css_add_fixed`](../../docs/core_catalog/bindings/document.lm2#L35092)
- [`document\css\css_divide_fixed`](../../docs/core_catalog/bindings/document.lm2#L35207)
- [`document\css\css_error_to_string`](../../docs/core_catalog/bindings/document.lm2#L35208)
- [`document\css\css_float_to_fixed`](../../docs/core_catalog/bindings/document.lm2#L35209)
- [`document\css\css_int_to_fixed`](../../docs/core_catalog/bindings/document.lm2#L35218)
- [`document\css\css_multiply_fixed`](../../docs/core_catalog/bindings/document.lm2#L35220)
- [`document\css\css_round_fixed`](../../docs/core_catalog/bindings/document.lm2#L35221) — Округлить css_fixed до ближайшего целого.
- [`document\css\css_subtract_fixed`](../../docs/core_catalog/bindings/document.lm2#L35248)

<a id="example-capi_d727ee68b3b0352c"></a>
### Пример: `document\css\css_int_to_fixed`

Целое 2 преобразуется в значение 2048 с десятью дробными битами.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: document\css\libcss\prepared\css_int_to_fixed(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `a` | `2` — Исходное целое значение. |

В проверке примера ожидается: `2048`.

[Пример на LMX](../../docs/core_catalog/bindings/netsurf_extra_libcss.help.lmx#L46) · [Тест на LMX](../../docs/core_catalog/bindings/netsurf_extra_libcss.help.lmx#L62)

[Все группы операторов](../operators.ru.md)
