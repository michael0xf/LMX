# CSS styles

CSS styles — the LibCSS library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\css`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LibCSS | [Help](../../docs/core_catalog/bindings/netsurf_extra_libcss.help.lmx) | [Adapters](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3) | Parse and select CSS using fixed-point numeric representations for supported CSS values. |

## Contents

- [Stylesheets](#purpose-stylesheet)
- [Style selection and cascade](#purpose-selection)
- [Properties and values](#purpose-properties)
- [Contexts and resources](#purpose-resources)

<a id="purpose-stylesheet"></a>
## Stylesheets

Create a stylesheet, feed its text and signal the end of data. A selection context retains stylesheet order, which participates in the cascade.

| Arguments | Meaning and use |
| --- | --- |
| `sheet`, `ctx`, `parent`, `stylesheet`, `child` | A stylesheet, selection context or computed style. Parent/child identifies style-composition inputs; node is the element being selected. |
| `url`, `media`, `origin`, `index`, `disabled`, `data`, `len`, `params` | CSS bytes and length, base URL and sheet settings. Origin/media/index sets origin, conditions and cascade position; disabled excludes the sheet from selection. |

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
## Style selection and cascade

After style selection, computed accessors read resolved properties: sizing, layout, colors and text. Inheritance and style composition are handled separately from CSS parsing.

### Layout and sizing

| Arguments | Meaning and use |
| --- | --- |
| `style`, `root` | A stylesheet, selection context or computed style. Parent/child identifies style-composition inputs; node is the element being selected. |
| `length`, `unit`, `color`, `hlength`, `hunit`, `vlength`, `vunit`, `number` | Computed-property result locations. A length is returned with its unit and a color separately; computed-method return values also distinguish property states such as auto from explicit values. |
| `unit_ctx`, `available_px`, `px_out` | Unit context, available size and DPI for converting CSS dimensions. Px_out/device_pixels receives the converted size. |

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
- [`document\css\css_computed_width_px`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2908) — Get the width property value in device pixels.

### Backgrounds, borders and visibility

| Arguments | Meaning and use |
| --- | --- |
| `style` | A stylesheet, selection context or computed style. Parent/child identifies style-composition inputs; node is the element being selected. |
| `color`, `opacity`, `z_index` | Computed-property result locations. A length is returned with its unit and a color separately; computed-method return values also distinguish property states such as auto from explicit values. |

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

### Fonts and text

| Arguments | Meaning and use |
| --- | --- |
| `style`, `ctx` | A stylesheet, selection context or computed style. Parent/child identifies style-composition inputs; node is the element being selected. |
| `length`, `unit`, `names` | Computed-property result locations. A length is returned with its unit and a color separately; computed-method return values also distinguish property states such as auto from explicit values. |
| `unit_ctx` | Unit context, available size and DPI for converting CSS dimensions. Px_out/device_pixels receives the converted size. |
| `result`, `results`, `media` | Tree-access callbacks with user state pw and the style-selection result. For node changes, action/clone_node specifies the event affecting cached libcss node data. |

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

### Selection, composition and other properties

| Arguments | Meaning and use |
| --- | --- |
| `style`, `ctx`, `node`, `parent`, `child`, `inline_style` | A stylesheet, selection context or computed style. Parent/child identifies style-composition inputs; node is the element being selected. |
| `length`, `unit`, `value`, `rect`, `content` | Computed-property result locations. A length is returned with its unit and a color separately; computed-method return values also distinguish property states such as auto from explicit values. |
| `unit_ctx` | Unit context, available size and DPI for converting CSS dimensions. Px_out/device_pixels receives the converted size. |
| `handler`, `pw`, `result`, `results`, `media`, `action`, `clone_node`, `libcss_node_data` | Tree-access callbacks with user state pw and the style-selection result. For node changes, action/clone_node specifies the event affecting cached libcss node data. |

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
- [`document\css\css_computed_format_list_style`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2235) — Format a value into a text string controled by a list style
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
- [`document\css\css_libcss_node_data_handler`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3112) — Handle libcss_node_data on DOM changes/deletion.
- [`document\css\css_select_ctx_create`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3182)
- [`document\css\css_select_ctx_destroy`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3194)
- [`document\css\css_select_default_style`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3249)
- [`document\css\css_select_results_destroy`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3292)
- [`document\css\css_select_style`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3304)

<a id="purpose-properties"></a>
## Properties and values

A font face describes a font family and its available sources. Unit conversions relate CSS values to device dimensions using the required scale information.

| Arguments | Meaning and use |
| --- | --- |
| `ctx`, `style` | A stylesheet, selection context or computed style. Parent/child identifies style-composition inputs; node is the element being selected. |
| `length`, `unit` | Computed-property result locations. A length is returned with its unit and a color separately; computed-method return values also distinguish property states such as auto from explicit values. |
| `device_dpi`, `css_pixels`, `device_pixels` | Unit context, available size and DPI for converting CSS dimensions. Px_out/device_pixels receives the converted size. |
| `font_face`, `src`, `font_family`, `count`, `index`, `location` | A font face and its sources: index selects a source, location returns its address and font_family returns the family name. |

- [`document\css\css_font_face_count_srcs`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2999)
- [`document\css\css_font_face_font_style`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3012)
- [`document\css\css_font_face_font_weight`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3024)
- [`document\css\css_font_face_get_font_family`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3036)
- [`document\css\css_font_face_get_src`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3049)
- [`document\css\css_font_face_src_format`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3063)
- [`document\css\css_font_face_src_get_location`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3075)
- [`document\css\css_font_face_src_location_type`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3088)
- [`document\css\css_unit_css2device_px`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3517) — Convert css pixels to physical pixels.
- [`document\css\css_unit_device2css_px`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3530) — Convert device pixels to css pixels.
- [`document\css\css_unit_font_size_len2pt`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3543) — Convert a length to points (pt).
- [`document\css\css_unit_len2css_px`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3558) — Convert a length to CSS pixels.
- [`document\css\css_unit_len2device_px`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3573) — Convert a length to device pixels.

<a id="purpose-resources"></a>
## Contexts and resources

libcss numbers use fixed-point representation. Integer or float conversion creates that representation; arithmetic operations preserve its scale.

| Arguments | Meaning and use |
| --- | --- |
| `x`, `y`, `a`, `value`, `error` | Fixed-point arithmetic operands or a conversion value. Error is passed to the CSS error-text function. |

- [`document\css\css_add_fixed`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L1467)
- [`document\css\css_divide_fixed`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2962)
- [`document\css\css_error_to_string`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2975)
- [`document\css\css_float_to_fixed`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L2987)
- [`document\css\css_int_to_fixed`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3100)
- [`document\css\css_multiply_fixed`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3129)
- [`document\css\css_round_fixed`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3142) — Round a css_fixed value to the nearest whole number.
- [`document\css\css_subtract_fixed`](../../docs/core_catalog/bindings/netsurf_extra_libcss.lm3#L3504)

<a id="example-capi_d727ee68b3b0352c"></a>
### Example: `document\css\css_int_to_fixed`

Integer 2 becomes fixed-point payload 2048 with ten fractional bits.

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

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `a` | `2` — Integer source value. |

The example check expects: `2048`.

[LMX example](../../docs/core_catalog/bindings/netsurf_extra_libcss.help.lmx#L44) · [LMX test](../../docs/core_catalog/bindings/netsurf_extra_libcss.help.lmx#L61)

[All operator groups](../operators.en.md)
