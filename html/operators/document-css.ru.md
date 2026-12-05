# Стили CSS

Стили CSS — библиотека LibCSS.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\css`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LibCSS | [Справка](../../docs/core_catalog/bindings/netsurf_extra_libcss.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L29000) | Разбор CSS и подбор стилей с представлением поддерживаемых числовых значений в формате с фиксированной точкой. |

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

- [`document\css\css_select_ctx_append_sheet`](../../docs/core_catalog/bindings/document.lm2#L29182)
- [`document\css\css_select_ctx_count_sheets`](../../docs/core_catalog/bindings/document.lm2#L29268)
- [`document\css\css_select_ctx_get_sheet`](../../docs/core_catalog/bindings/document.lm2#L29223)
- [`document\css\css_select_ctx_insert_sheet`](../../docs/core_catalog/bindings/document.lm2#L29210)
- [`document\css\css_select_ctx_remove_sheet`](../../docs/core_catalog/bindings/document.lm2#L29323)
- [`document\css\css_stylesheet_append_data`](../../docs/core_catalog/bindings/document.lm2#L29195)
- [`document\css\css_stylesheet_create`](../../docs/core_catalog/bindings/document.lm2#L29371)
- [`document\css\css_stylesheet_data_done`](../../docs/core_catalog/bindings/document.lm2#L29441)
- [`document\css\css_stylesheet_destroy`](../../docs/core_catalog/bindings/document.lm2#L29446)
- [`document\css\css_stylesheet_get_disabled`](../../docs/core_catalog/bindings/document.lm2#L29468)
- [`document\css\css_stylesheet_get_language_level`](../../docs/core_catalog/bindings/document.lm2#L29479)
- [`document\css\css_stylesheet_get_title`](../../docs/core_catalog/bindings/document.lm2#L29512)
- [`document\css\css_stylesheet_get_url`](../../docs/core_catalog/bindings/document.lm2#L29523)
- [`document\css\css_stylesheet_next_pending_import`](../../docs/core_catalog/bindings/document.lm2#L29406)
- [`document\css\css_stylesheet_quirks_allowed`](../../docs/core_catalog/bindings/document.lm2#L29457)
- [`document\css\css_stylesheet_register_import`](../../docs/core_catalog/bindings/document.lm2#L29382)
- [`document\css\css_stylesheet_set_disabled`](../../docs/core_catalog/bindings/document.lm2#L29088)
- [`document\css\css_stylesheet_size`](../../docs/core_catalog/bindings/document.lm2#L29501)
- [`document\css\css_stylesheet_used_quirks`](../../docs/core_catalog/bindings/document.lm2#L29490)

<a id="purpose-selection"></a>
## Выбор и каскад стилей

После выбора стиля computed-методы читают вычисленные свойства: размеры, размещение, цвета и текст. Результаты наследования и композиции стилей обрабатываются отдельно от разбора CSS.

### Размещение и размеры

| Аргументы | Назначение и использование |
| --- | --- |
| `style`, `root` | Таблица стилей, контекст выбора или computed style. Parent/child задают стороны композиции стилей, node — элемент, для которого выполняется выбор. |
| `length`, `unit`, `color`, `hlength`, `hunit`, `vlength`, `vunit`, `number` | Места для вычисленных свойств. Размер возвращается вместе с unit, цвет — отдельно; в computed-методах результат вызова также различает состояние свойства (например auto) и явное значение. |
| `unit_ctx`, `available_px`, `px_out` | Контекст единиц, доступный размер и DPI для перевода CSS-размеров. Px_out/device_pixels принимают размер после преобразования. |

- [`document\css\css_computed_align_content`](../../docs/core_catalog/bindings/document.lm2#L29559)
- [`document\css\css_computed_align_items`](../../docs/core_catalog/bindings/document.lm2#L29564)
- [`document\css\css_computed_align_self`](../../docs/core_catalog/bindings/document.lm2#L29569)
- [`document\css\css_computed_background_position`](../../docs/core_catalog/bindings/document.lm2#L29898)
- [`document\css\css_computed_border_bottom_color`](../../docs/core_catalog/bindings/document.lm2#L29805)
- [`document\css\css_computed_border_bottom_style`](../../docs/core_catalog/bindings/document.lm2#L29584)
- [`document\css\css_computed_border_bottom_width`](../../docs/core_catalog/bindings/document.lm2#L29915)
- [`document\css\css_computed_border_collapse`](../../docs/core_catalog/bindings/document.lm2#L29589)
- [`document\css\css_computed_border_left_color`](../../docs/core_catalog/bindings/document.lm2#L29810)
- [`document\css\css_computed_border_left_style`](../../docs/core_catalog/bindings/document.lm2#L29594)
- [`document\css\css_computed_border_left_width`](../../docs/core_catalog/bindings/document.lm2#L29920)
- [`document\css\css_computed_border_right_color`](../../docs/core_catalog/bindings/document.lm2#L29815)
- [`document\css\css_computed_border_right_style`](../../docs/core_catalog/bindings/document.lm2#L29599)
- [`document\css\css_computed_border_right_width`](../../docs/core_catalog/bindings/document.lm2#L29925)
- [`document\css\css_computed_border_spacing`](../../docs/core_catalog/bindings/document.lm2#L29903)
- [`document\css\css_computed_border_top_color`](../../docs/core_catalog/bindings/document.lm2#L29820)
- [`document\css\css_computed_border_top_style`](../../docs/core_catalog/bindings/document.lm2#L29604)
- [`document\css\css_computed_border_top_width`](../../docs/core_catalog/bindings/document.lm2#L29930)
- [`document\css\css_computed_bottom`](../../docs/core_catalog/bindings/document.lm2#L29935)
- [`document\css\css_computed_box_sizing`](../../docs/core_catalog/bindings/document.lm2#L29609)
- [`document\css\css_computed_clear`](../../docs/core_catalog/bindings/document.lm2#L29634)
- [`document\css\css_computed_column_count`](../../docs/core_catalog/bindings/document.lm2#L29846)
- [`document\css\css_computed_column_fill`](../../docs/core_catalog/bindings/document.lm2#L29639)
- [`document\css\css_computed_column_gap`](../../docs/core_catalog/bindings/document.lm2#L29940)
- [`document\css\css_computed_column_rule_color`](../../docs/core_catalog/bindings/document.lm2#L29830)
- [`document\css\css_computed_column_rule_style`](../../docs/core_catalog/bindings/document.lm2#L29644)
- [`document\css\css_computed_column_rule_width`](../../docs/core_catalog/bindings/document.lm2#L29945)
- [`document\css\css_computed_column_span`](../../docs/core_catalog/bindings/document.lm2#L29649)
- [`document\css\css_computed_column_width`](../../docs/core_catalog/bindings/document.lm2#L29950)
- [`document\css\css_computed_display`](../../docs/core_catalog/bindings/document.lm2#L29099)
- [`document\css\css_computed_display_static`](../../docs/core_catalog/bindings/document.lm2#L29659)
- [`document\css\css_computed_flex_basis`](../../docs/core_catalog/bindings/document.lm2#L29955)
- [`document\css\css_computed_flex_direction`](../../docs/core_catalog/bindings/document.lm2#L29669)
- [`document\css\css_computed_flex_grow`](../../docs/core_catalog/bindings/document.lm2#L30102)
- [`document\css\css_computed_flex_shrink`](../../docs/core_catalog/bindings/document.lm2#L30107)
- [`document\css\css_computed_flex_wrap`](../../docs/core_catalog/bindings/document.lm2#L29674)
- [`document\css\css_computed_float`](../../docs/core_catalog/bindings/document.lm2#L29679)
- [`document\css\css_computed_height`](../../docs/core_catalog/bindings/document.lm2#L29965)
- [`document\css\css_computed_justify_content`](../../docs/core_catalog/bindings/document.lm2#L29699)
- [`document\css\css_computed_left`](../../docs/core_catalog/bindings/document.lm2#L29970)
- [`document\css\css_computed_line_height`](../../docs/core_catalog/bindings/document.lm2#L29980)
- [`document\css\css_computed_list_style_position`](../../docs/core_catalog/bindings/document.lm2#L29704)
- [`document\css\css_computed_margin_bottom`](../../docs/core_catalog/bindings/document.lm2#L29985)
- [`document\css\css_computed_margin_left`](../../docs/core_catalog/bindings/document.lm2#L29990)
- [`document\css\css_computed_margin_right`](../../docs/core_catalog/bindings/document.lm2#L29995)
- [`document\css\css_computed_margin_top`](../../docs/core_catalog/bindings/document.lm2#L30000)
- [`document\css\css_computed_max_height`](../../docs/core_catalog/bindings/document.lm2#L30005)
- [`document\css\css_computed_max_width`](../../docs/core_catalog/bindings/document.lm2#L30010)
- [`document\css\css_computed_min_height`](../../docs/core_catalog/bindings/document.lm2#L30015)
- [`document\css\css_computed_min_width`](../../docs/core_catalog/bindings/document.lm2#L30020)
- [`document\css\css_computed_order`](../../docs/core_catalog/bindings/document.lm2#L30129)
- [`document\css\css_computed_outline_width`](../../docs/core_catalog/bindings/document.lm2#L30025)
- [`document\css\css_computed_overflow_x`](../../docs/core_catalog/bindings/document.lm2#L29719)
- [`document\css\css_computed_overflow_y`](../../docs/core_catalog/bindings/document.lm2#L29724)
- [`document\css\css_computed_padding_bottom`](../../docs/core_catalog/bindings/document.lm2#L30030)
- [`document\css\css_computed_padding_left`](../../docs/core_catalog/bindings/document.lm2#L30035)
- [`document\css\css_computed_padding_right`](../../docs/core_catalog/bindings/document.lm2#L30040)
- [`document\css\css_computed_padding_top`](../../docs/core_catalog/bindings/document.lm2#L30045)
- [`document\css\css_computed_position`](../../docs/core_catalog/bindings/document.lm2#L29744)
- [`document\css\css_computed_right`](../../docs/core_catalog/bindings/document.lm2#L30050)
- [`document\css\css_computed_text_align`](../../docs/core_catalog/bindings/document.lm2#L29759)
- [`document\css\css_computed_top`](../../docs/core_catalog/bindings/document.lm2#L30065)
- [`document\css\css_computed_vertical_align`](../../docs/core_catalog/bindings/document.lm2#L30070)
- [`document\css\css_computed_width`](../../docs/core_catalog/bindings/document.lm2#L30075)
- [`document\css\css_computed_width_px`](../../docs/core_catalog/bindings/document.lm2#L29168) — Получить значение свойства ширины в пикселях устройства.

### Фон, границы и видимость

| Аргументы | Назначение и использование |
| --- | --- |
| `style` | Таблица стилей, контекст выбора или computed style. Parent/child задают стороны композиции стилей, node — элемент, для которого выполняется выбор. |
| `color`, `opacity`, `z_index` | Места для вычисленных свойств. Размер возвращается вместе с unit, цвет — отдельно; в computed-методах результат вызова также различает состояние свойства (например auto) и явное значение. |

- [`document\css\css_computed_background_attachment`](../../docs/core_catalog/bindings/document.lm2#L29574)
- [`document\css\css_computed_background_color`](../../docs/core_catalog/bindings/document.lm2#L29800)
- [`document\css\css_computed_background_image`](../../docs/core_catalog/bindings/document.lm2#L30184)
- [`document\css\css_computed_background_repeat`](../../docs/core_catalog/bindings/document.lm2#L29579)
- [`document\css\css_computed_color`](../../docs/core_catalog/bindings/document.lm2#L29825)
- [`document\css\css_computed_fill_opacity`](../../docs/core_catalog/bindings/document.lm2#L29884)
- [`document\css\css_computed_opacity`](../../docs/core_catalog/bindings/document.lm2#L30118)
- [`document\css\css_computed_outline_color`](../../docs/core_catalog/bindings/document.lm2#L29835)
- [`document\css\css_computed_outline_style`](../../docs/core_catalog/bindings/document.lm2#L29714)
- [`document\css\css_computed_stroke_opacity`](../../docs/core_catalog/bindings/document.lm2#L30173)
- [`document\css\css_computed_visibility`](../../docs/core_catalog/bindings/document.lm2#L29779)
- [`document\css\css_computed_z_index`](../../docs/core_catalog/bindings/document.lm2#L30222)

### Шрифт и текст

| Аргументы | Назначение и использование |
| --- | --- |
| `style`, `ctx` | Таблица стилей, контекст выбора или computed style. Parent/child задают стороны композиции стилей, node — элемент, для которого выполняется выбор. |
| `length`, `unit`, `names` | Места для вычисленных свойств. Размер возвращается вместе с unit, цвет — отдельно; в computed-методах результат вызова также различает состояние свойства (например auto) и явное значение. |
| `unit_ctx` | Контекст единиц, доступный размер и DPI для перевода CSS-размеров. Px_out/device_pixels принимают размер после преобразования. |
| `result`, `results`, `media` | Callbacks доступа к дереву с пользовательским pw и результат выбора стиля. Для изменения узла action/clone_node уточняют событие, относящееся к сохранённым данным libcss. |

- [`document\css\css_computed_font_family`](../../docs/core_catalog/bindings/document.lm2#L30091)
- [`document\css\css_computed_font_size`](../../docs/core_catalog/bindings/document.lm2#L29960)
- [`document\css\css_computed_font_style`](../../docs/core_catalog/bindings/document.lm2#L29684)
- [`document\css\css_computed_font_variant`](../../docs/core_catalog/bindings/document.lm2#L29689)
- [`document\css\css_computed_font_weight`](../../docs/core_catalog/bindings/document.lm2#L29694)
- [`document\css\css_computed_letter_spacing`](../../docs/core_catalog/bindings/document.lm2#L29975)
- [`document\css\css_computed_text_decoration`](../../docs/core_catalog/bindings/document.lm2#L29764)
- [`document\css\css_computed_text_indent`](../../docs/core_catalog/bindings/document.lm2#L30060)
- [`document\css\css_computed_text_transform`](../../docs/core_catalog/bindings/document.lm2#L29769)
- [`document\css\css_computed_white_space`](../../docs/core_catalog/bindings/document.lm2#L29784)
- [`document\css\css_computed_word_spacing`](../../docs/core_catalog/bindings/document.lm2#L30080)
- [`document\css\css_computed_writing_mode`](../../docs/core_catalog/bindings/document.lm2#L29789)
- [`document\css\css_select_font_faces`](../../docs/core_catalog/bindings/document.lm2#L29295)
- [`document\css\css_select_font_faces_results_destroy`](../../docs/core_catalog/bindings/document.lm2#L29426)

### Выбор, композиция и другие свойства

| Аргументы | Назначение и использование |
| --- | --- |
| `style`, `ctx`, `node`, `parent`, `child`, `inline_style` | Таблица стилей, контекст выбора или computed style. Parent/child задают стороны композиции стилей, node — элемент, для которого выполняется выбор. |
| `length`, `unit`, `value`, `rect`, `content` | Места для вычисленных свойств. Размер возвращается вместе с unit, цвет — отдельно; в computed-методах результат вызова также различает состояние свойства (например auto) и явное значение. |
| `unit_ctx` | Контекст единиц, доступный размер и DPI для перевода CSS-размеров. Px_out/device_pixels принимают размер после преобразования. |
| `handler`, `pw`, `result`, `results`, `media`, `action`, `clone_node`, `libcss_node_data` | Callbacks доступа к дереву с пользовательским pw и результат выбора стиля. Для изменения узла action/clone_node уточняют событие, относящееся к сохранённым данным libcss. |

- [`document\css\css_computed_break_after`](../../docs/core_catalog/bindings/document.lm2#L29614)
- [`document\css\css_computed_break_before`](../../docs/core_catalog/bindings/document.lm2#L29619)
- [`document\css\css_computed_break_inside`](../../docs/core_catalog/bindings/document.lm2#L29624)
- [`document\css\css_computed_caption_side`](../../docs/core_catalog/bindings/document.lm2#L29629)
- [`document\css\css_computed_clip`](../../docs/core_catalog/bindings/document.lm2#L30162)
- [`document\css\css_computed_content`](../../docs/core_catalog/bindings/document.lm2#L29857)
- [`document\css\css_computed_counter_increment`](../../docs/core_catalog/bindings/document.lm2#L29868)
- [`document\css\css_computed_counter_reset`](../../docs/core_catalog/bindings/document.lm2#L29873)
- [`document\css\css_computed_cursor`](../../docs/core_catalog/bindings/document.lm2#L30200)
- [`document\css\css_computed_direction`](../../docs/core_catalog/bindings/document.lm2#L29654)
- [`document\css\css_computed_empty_cells`](../../docs/core_catalog/bindings/document.lm2#L29664)
- [`document\css\css_computed_format_list_style`](../../docs/core_catalog/bindings/document.lm2#L29114) — Сформировать текстовое представление значения по стилю списка.
- [`document\css\css_computed_list_style_image`](../../docs/core_catalog/bindings/document.lm2#L30189)
- [`document\css\css_computed_list_style_type`](../../docs/core_catalog/bindings/document.lm2#L29709)
- [`document\css\css_computed_orphans`](../../docs/core_catalog/bindings/document.lm2#L30140)
- [`document\css\css_computed_page_break_after`](../../docs/core_catalog/bindings/document.lm2#L29729)
- [`document\css\css_computed_page_break_before`](../../docs/core_catalog/bindings/document.lm2#L29734)
- [`document\css\css_computed_page_break_inside`](../../docs/core_catalog/bindings/document.lm2#L29739)
- [`document\css\css_computed_quotes`](../../docs/core_catalog/bindings/document.lm2#L30151)
- [`document\css\css_computed_row_gap`](../../docs/core_catalog/bindings/document.lm2#L30055)
- [`document\css\css_computed_style_compose`](../../docs/core_catalog/bindings/document.lm2#L29395)
- [`document\css\css_computed_style_destroy`](../../docs/core_catalog/bindings/document.lm2#L29749)
- [`document\css\css_computed_table_layout`](../../docs/core_catalog/bindings/document.lm2#L29754)
- [`document\css\css_computed_unicode_bidi`](../../docs/core_catalog/bindings/document.lm2#L29774)
- [`document\css\css_computed_widows`](../../docs/core_catalog/bindings/document.lm2#L30211)
- [`document\css\css_libcss_node_data_handler`](../../docs/core_catalog/bindings/document.lm2#L29130) — Обработать данные libcss_node_data при изменении или удалении узла DOM.
- [`document\css\css_select_ctx_create`](../../docs/core_catalog/bindings/document.lm2#L29416)
- [`document\css\css_select_ctx_destroy`](../../docs/core_catalog/bindings/document.lm2#L29257)
- [`document\css\css_select_default_style`](../../docs/core_catalog/bindings/document.lm2#L29281)
- [`document\css\css_select_results_destroy`](../../docs/core_catalog/bindings/document.lm2#L29431)
- [`document\css\css_select_style`](../../docs/core_catalog/bindings/document.lm2#L29312)

<a id="purpose-properties"></a>
## Свойства и значения

Font face описывает семейство шрифта и доступные источники. Преобразования единиц связывают CSS-значения с размером на устройстве, сохраняя нужные параметры масштаба.

| Аргументы | Назначение и использование |
| --- | --- |
| `ctx`, `style` | Таблица стилей, контекст выбора или computed style. Parent/child задают стороны композиции стилей, node — элемент, для которого выполняется выбор. |
| `length`, `unit` | Места для вычисленных свойств. Размер возвращается вместе с unit, цвет — отдельно; в computed-методах результат вызова также различает состояние свойства (например auto) и явное значение. |
| `device_dpi`, `css_pixels`, `device_pixels` | Контекст единиц, доступный размер и DPI для перевода CSS-размеров. Px_out/device_pixels принимают размер после преобразования. |
| `font_face`, `src`, `font_family`, `count`, `index`, `location` | Font face и его источники: index выбирает источник, location возвращает его адрес, font_family — имя семейства. |

- [`document\css\css_font_face_count_srcs`](../../docs/core_catalog/bindings/document.lm2#L29349)
- [`document\css\css_font_face_font_style`](../../docs/core_catalog/bindings/document.lm2#L29333)
- [`document\css\css_font_face_font_weight`](../../docs/core_catalog/bindings/document.lm2#L29338)
- [`document\css\css_font_face_get_font_family`](../../docs/core_catalog/bindings/document.lm2#L29360)
- [`document\css\css_font_face_get_src`](../../docs/core_catalog/bindings/document.lm2#L29235)
- [`document\css\css_font_face_src_format`](../../docs/core_catalog/bindings/document.lm2#L29533)
- [`document\css\css_font_face_src_get_location`](../../docs/core_catalog/bindings/document.lm2#L29549)
- [`document\css\css_font_face_src_location_type`](../../docs/core_catalog/bindings/document.lm2#L29538)
- [`document\css\css_unit_css2device_px`](../../docs/core_catalog/bindings/document.lm2#L29018) — Преобразовать пиксели CSS в физические пиксели.
- [`document\css\css_unit_device2css_px`](../../docs/core_catalog/bindings/document.lm2#L29029) — Преобразовать пиксели устройства в пиксели CSS.
- [`document\css\css_unit_font_size_len2pt`](../../docs/core_catalog/bindings/document.lm2#L29144) — Преобразовать длину в пункты `pt`.
- [`document\css\css_unit_len2css_px`](../../docs/core_catalog/bindings/document.lm2#L29149) — Преобразовать длину в пиксели CSS.
- [`document\css\css_unit_len2device_px`](../../docs/core_catalog/bindings/document.lm2#L29154) — Преобразовать длину в пиксели устройства.

<a id="purpose-resources"></a>
## Контексты и ресурсы

Числа libcss представлены с фиксированной точкой. Преобразование из целого или float создаёт это представление, а арифметические операции сохраняют его масштаб.

| Аргументы | Назначение и использование |
| --- | --- |
| `x`, `y`, `a`, `value`, `error` | Операнды арифметики с фиксированной точкой или значение преобразования. Error передают функции получения текста ошибки CSS. |

- [`document\css\css_add_fixed`](../../docs/core_catalog/bindings/document.lm2#L29050)
- [`document\css\css_divide_fixed`](../../docs/core_catalog/bindings/document.lm2#L29055)
- [`document\css\css_error_to_string`](../../docs/core_catalog/bindings/document.lm2#L29246)
- [`document\css\css_float_to_fixed`](../../docs/core_catalog/bindings/document.lm2#L29006)
- [`document\css\css_int_to_fixed`](../../docs/core_catalog/bindings/document.lm2#L29076)
- [`document\css\css_multiply_fixed`](../../docs/core_catalog/bindings/document.lm2#L29060)
- [`document\css\css_round_fixed`](../../docs/core_catalog/bindings/document.lm2#L29039) — Округлить css_fixed до ближайшего целого.
- [`document\css\css_subtract_fixed`](../../docs/core_catalog/bindings/document.lm2#L29065)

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
