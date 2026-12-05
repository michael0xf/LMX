# Стили CSS

Стили CSS — библиотека LibCSS.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

| Аргументы | Назначение и использование |
| --- | --- |
| `sheet`, `ctx`, `parent`, `stylesheet`, `child` | Таблица стилей, контекст выбора или computed style. Parent/child задают стороны композиции стилей, node — элемент, для которого выполняется выбор. |
| `url`, `media`, `origin`, `index`, `disabled`, `data`, `len`, `params` | CSS-текст с длиной, базовый URL и параметры таблицы. Origin/media/index задают происхождение, условия и место таблицы в каскаде; disabled отключает её участие. |

- [`document\css\css_select_ctx_append_sheet`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3154)
- [`document\css\css_select_ctx_count_sheets`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3169)
- [`document\css\css_select_ctx_get_sheet`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3206)
- [`document\css\css_select_ctx_insert_sheet`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3220)
- [`document\css\css_select_ctx_remove_sheet`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3236)
- [`document\css\css_stylesheet_append_data`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3323)
- [`document\css\css_stylesheet_create`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3337)
- [`document\css\css_stylesheet_data_done`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3350)
- [`document\css\css_stylesheet_destroy`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3362)
- [`document\css\css_stylesheet_get_disabled`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3374)
- [`document\css\css_stylesheet_get_language_level`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3387)
- [`document\css\css_stylesheet_get_title`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3400)
- [`document\css\css_stylesheet_get_url`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3413)
- [`document\css\css_stylesheet_next_pending_import`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3426)
- [`document\css\css_stylesheet_quirks_allowed`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3439)
- [`document\css\css_stylesheet_register_import`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3452)
- [`document\css\css_stylesheet_set_disabled`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3465)
- [`document\css\css_stylesheet_size`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3478)
- [`document\css\css_stylesheet_used_quirks`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3491)

<a id="purpose-selection"></a>
## Выбор и каскад стилей

После выбора стиля computed-методы читают вычисленные свойства: размеры, размещение, цвета и текст. Результаты наследования и композиции стилей обрабатываются отдельно от разбора CSS.

### Размещение и размеры

| Аргументы | Назначение и использование |
| --- | --- |
| `style`, `root` | Таблица стилей, контекст выбора или computed style. Parent/child задают стороны композиции стилей, node — элемент, для которого выполняется выбор. |
| `length`, `unit`, `color`, `hlength`, `hunit`, `vlength`, `vunit`, `number` | Места для вычисленных свойств. Размер возвращается вместе с unit, цвет — отдельно; в computed-методах результат вызова также различает состояние свойства (например auto) и явное значение. |
| `unit_ctx`, `available_px`, `px_out` | Контекст единиц, доступный размер и DPI для перевода CSS-размеров. Px_out/device_pixels принимают размер после преобразования. |

- [`document\css\css_computed_align_content`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L1480)
- [`document\css\css_computed_align_items`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L1492)
- [`document\css\css_computed_align_self`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L1504)
- [`document\css\css_computed_background_position`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L1554)
- [`document\css\css_computed_border_bottom_color`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L1582)
- [`document\css\css_computed_border_bottom_style`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L1595)
- [`document\css\css_computed_border_bottom_width`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L1607)
- [`document\css\css_computed_border_collapse`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L1621)
- [`document\css\css_computed_border_left_color`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L1633)
- [`document\css\css_computed_border_left_style`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L1646)
- [`document\css\css_computed_border_left_width`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L1658)
- [`document\css\css_computed_border_right_color`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L1672)
- [`document\css\css_computed_border_right_style`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L1685)
- [`document\css\css_computed_border_right_width`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L1697)
- [`document\css\css_computed_border_spacing`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L1711)
- [`document\css\css_computed_border_top_color`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L1727)
- [`document\css\css_computed_border_top_style`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L1740)
- [`document\css\css_computed_border_top_width`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L1752)
- [`document\css\css_computed_bottom`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L1766)
- [`document\css\css_computed_box_sizing`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L1780)
- [`document\css\css_computed_clear`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L1840)
- [`document\css\css_computed_column_count`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L1878)
- [`document\css\css_computed_column_fill`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L1891)
- [`document\css\css_computed_column_gap`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L1903)
- [`document\css\css_computed_column_rule_color`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L1917)
- [`document\css\css_computed_column_rule_style`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L1930)
- [`document\css\css_computed_column_rule_width`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L1942)
- [`document\css\css_computed_column_span`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L1956)
- [`document\css\css_computed_column_width`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L1968)
- [`document\css\css_computed_display`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2046)
- [`document\css\css_computed_display_static`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2059)
- [`document\css\css_computed_flex_basis`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2096)
- [`document\css\css_computed_flex_direction`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2110)
- [`document\css\css_computed_flex_grow`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2122)
- [`document\css\css_computed_flex_shrink`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2135)
- [`document\css\css_computed_flex_wrap`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2148)
- [`document\css\css_computed_float`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2160)
- [`document\css\css_computed_height`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2251)
- [`document\css\css_computed_justify_content`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2265)
- [`document\css\css_computed_left`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2277)
- [`document\css\css_computed_line_height`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2305)
- [`document\css\css_computed_list_style_position`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2332)
- [`document\css\css_computed_margin_bottom`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2356)
- [`document\css\css_computed_margin_left`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2370)
- [`document\css\css_computed_margin_right`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2384)
- [`document\css\css_computed_margin_top`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2398)
- [`document\css\css_computed_max_height`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2412)
- [`document\css\css_computed_max_width`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2426)
- [`document\css\css_computed_min_height`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2440)
- [`document\css\css_computed_min_width`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2454)
- [`document\css\css_computed_order`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2481)
- [`document\css\css_computed_outline_width`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2532)
- [`document\css\css_computed_overflow_x`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2546)
- [`document\css\css_computed_overflow_y`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2558)
- [`document\css\css_computed_padding_bottom`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2570)
- [`document\css\css_computed_padding_left`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2584)
- [`document\css\css_computed_padding_right`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2598)
- [`document\css\css_computed_padding_top`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2612)
- [`document\css\css_computed_position`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2662)
- [`document\css\css_computed_right`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2687)
- [`document\css\css_computed_text_align`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2767)
- [`document\css\css_computed_top`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2817)
- [`document\css\css_computed_vertical_align`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2843)
- [`document\css\css_computed_width`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2894)
- [`document\css\css_computed_width_px`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2908) — Получить значение свойства ширины в пикселях устройства.

### Фон, границы и видимость

| Аргументы | Назначение и использование |
| --- | --- |
| `style` | Таблица стилей, контекст выбора или computed style. Parent/child задают стороны композиции стилей, node — элемент, для которого выполняется выбор. |
| `color`, `opacity`, `z_index` | Места для вычисленных свойств. Размер возвращается вместе с unit, цвет — отдельно; в computed-методах результат вызова также различает состояние свойства (например auto) и явное значение. |

- [`document\css\css_computed_background_attachment`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L1516)
- [`document\css\css_computed_background_color`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L1528)
- [`document\css\css_computed_background_image`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L1541)
- [`document\css\css_computed_background_repeat`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L1570)
- [`document\css\css_computed_color`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L1865)
- [`document\css\css_computed_fill_opacity`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2083)
- [`document\css\css_computed_opacity`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2468)
- [`document\css\css_computed_outline_color`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2507)
- [`document\css\css_computed_outline_style`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2520)
- [`document\css\css_computed_stroke_opacity`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2715)
- [`document\css\css_computed_visibility`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2857)
- [`document\css\css_computed_z_index`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2949)

### Шрифт и текст

| Аргументы | Назначение и использование |
| --- | --- |
| `style`, `ctx` | Таблица стилей, контекст выбора или computed style. Parent/child задают стороны композиции стилей, node — элемент, для которого выполняется выбор. |
| `length`, `unit`, `names` | Места для вычисленных свойств. Размер возвращается вместе с unit, цвет — отдельно; в computed-методах результат вызова также различает состояние свойства (например auto) и явное значение. |
| `unit_ctx` | Контекст единиц, доступный размер и DPI для перевода CSS-размеров. Px_out/device_pixels принимают размер после преобразования. |
| `result`, `results`, `media` | Callbacks доступа к дереву с пользовательским pw и результат выбора стиля. Для изменения узла action/clone_node уточняют событие, относящееся к сохранённым данным libcss. |

- [`document\css\css_computed_font_family`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2172)
- [`document\css\css_computed_font_size`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2185)
- [`document\css\css_computed_font_style`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2199)
- [`document\css\css_computed_font_variant`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2211)
- [`document\css\css_computed_font_weight`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2223)
- [`document\css\css_computed_letter_spacing`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2291)
- [`document\css\css_computed_text_decoration`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2779)
- [`document\css\css_computed_text_indent`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2791)
- [`document\css\css_computed_text_transform`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2805)
- [`document\css\css_computed_white_space`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2869)
- [`document\css\css_computed_word_spacing`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2923)
- [`document\css\css_computed_writing_mode`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2937)
- [`document\css\css_select_font_faces`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3264)
- [`document\css\css_select_font_faces_results_destroy`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3280)

### Выбор, композиция и другие свойства

| Аргументы | Назначение и использование |
| --- | --- |
| `style`, `ctx`, `node`, `parent`, `child`, `inline_style` | Таблица стилей, контекст выбора или computed style. Parent/child задают стороны композиции стилей, node — элемент, для которого выполняется выбор. |
| `length`, `unit`, `value`, `rect`, `content` | Места для вычисленных свойств. Размер возвращается вместе с unit, цвет — отдельно; в computed-методах результат вызова также различает состояние свойства (например auto) и явное значение. |
| `unit_ctx` | Контекст единиц, доступный размер и DPI для перевода CSS-размеров. Px_out/device_pixels принимают размер после преобразования. |
| `handler`, `pw`, `result`, `results`, `media`, `action`, `clone_node`, `libcss_node_data` | Callbacks доступа к дереву с пользовательским pw и результат выбора стиля. Для изменения узла action/clone_node уточняют событие, относящееся к сохранённым данным libcss. |

- [`document\css\css_computed_break_after`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L1792)
- [`document\css\css_computed_break_before`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L1804)
- [`document\css\css_computed_break_inside`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L1816)
- [`document\css\css_computed_caption_side`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L1828)
- [`document\css\css_computed_clip`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L1852)
- [`document\css\css_computed_content`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L1982)
- [`document\css\css_computed_counter_increment`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L1995)
- [`document\css\css_computed_counter_reset`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2008)
- [`document\css\css_computed_cursor`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2021)
- [`document\css\css_computed_direction`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2034)
- [`document\css\css_computed_empty_cells`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2071)
- [`document\css\css_computed_format_list_style`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2235) — Сформировать текстовое представление значения по стилю списка.
- [`document\css\css_computed_list_style_image`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2319)
- [`document\css\css_computed_list_style_type`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2344)
- [`document\css\css_computed_orphans`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2494)
- [`document\css\css_computed_page_break_after`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2626)
- [`document\css\css_computed_page_break_before`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2638)
- [`document\css\css_computed_page_break_inside`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2650)
- [`document\css\css_computed_quotes`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2674)
- [`document\css\css_computed_row_gap`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2701)
- [`document\css\css_computed_style_compose`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2728)
- [`document\css\css_computed_style_destroy`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2743)
- [`document\css\css_computed_table_layout`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2755)
- [`document\css\css_computed_unicode_bidi`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2831)
- [`document\css\css_computed_widows`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2881)
- [`document\css\css_libcss_node_data_handler`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3112) — Обработать данные libcss_node_data при изменении или удалении узла DOM.
- [`document\css\css_select_ctx_create`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3182)
- [`document\css\css_select_ctx_destroy`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3194)
- [`document\css\css_select_default_style`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3249)
- [`document\css\css_select_results_destroy`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3292)
- [`document\css\css_select_style`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3304)

<a id="purpose-properties"></a>
## Свойства и значения

Font face описывает семейство шрифта и доступные источники. Преобразования единиц связывают CSS-значения с размером на устройстве, сохраняя нужные параметры масштаба.

| Аргументы | Назначение и использование |
| --- | --- |
| `ctx`, `style` | Таблица стилей, контекст выбора или computed style. Parent/child задают стороны композиции стилей, node — элемент, для которого выполняется выбор. |
| `length`, `unit` | Места для вычисленных свойств. Размер возвращается вместе с unit, цвет — отдельно; в computed-методах результат вызова также различает состояние свойства (например auto) и явное значение. |
| `device_dpi`, `css_pixels`, `device_pixels` | Контекст единиц, доступный размер и DPI для перевода CSS-размеров. Px_out/device_pixels принимают размер после преобразования. |
| `font_face`, `src`, `font_family`, `count`, `index`, `location` | Font face и его источники: index выбирает источник, location возвращает его адрес, font_family — имя семейства. |

- [`document\css\css_font_face_count_srcs`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2999)
- [`document\css\css_font_face_font_style`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3012)
- [`document\css\css_font_face_font_weight`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3024)
- [`document\css\css_font_face_get_font_family`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3036)
- [`document\css\css_font_face_get_src`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3049)
- [`document\css\css_font_face_src_format`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3063)
- [`document\css\css_font_face_src_get_location`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3075)
- [`document\css\css_font_face_src_location_type`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3088)
- [`document\css\css_unit_css2device_px`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3517) — Преобразовать пиксели CSS в физические пиксели.
- [`document\css\css_unit_device2css_px`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3530) — Преобразовать пиксели устройства в пиксели CSS.
- [`document\css\css_unit_font_size_len2pt`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3543) — Преобразовать длину в пункты `pt`.
- [`document\css\css_unit_len2css_px`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3558) — Преобразовать длину в пиксели CSS.
- [`document\css\css_unit_len2device_px`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3573) — Преобразовать длину в пиксели устройства.

<a id="purpose-resources"></a>
## Контексты и ресурсы

Числа libcss представлены с фиксированной точкой. Преобразование из целого или float создаёт это представление, а арифметические операции сохраняют его масштаб.

| Аргументы | Назначение и использование |
| --- | --- |
| `x`, `y`, `a`, `value`, `error` | Операнды арифметики с фиксированной точкой или значение преобразования. Error передают функции получения текста ошибки CSS. |

- [`document\css\css_add_fixed`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L1467)
- [`document\css\css_divide_fixed`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2962)
- [`document\css\css_error_to_string`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2975)
- [`document\css\css_float_to_fixed`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2987)
- [`document\css\css_int_to_fixed`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3100)
- [`document\css\css_multiply_fixed`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3129)
- [`document\css\css_round_fixed`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3142) — Округлить css_fixed до ближайшего целого.
- [`document\css\css_subtract_fixed`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3504)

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
