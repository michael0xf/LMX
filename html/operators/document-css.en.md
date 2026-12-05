# CSS styles

CSS styles — the LibCSS library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\css`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LibCSS | [Help](../../docs/core_catalog/bindings/netsurf_extra_libcss.help.lmx) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L29000) | Parse and select CSS using fixed-point numeric representations for supported CSS values. |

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
## Style selection and cascade

After style selection, computed accessors read resolved properties: sizing, layout, colors and text. Inheritance and style composition are handled separately from CSS parsing.

### Layout and sizing

| Arguments | Meaning and use |
| --- | --- |
| `style`, `root` | A stylesheet, selection context or computed style. Parent/child identifies style-composition inputs; node is the element being selected. |
| `length`, `unit`, `color`, `hlength`, `hunit`, `vlength`, `vunit`, `number` | Computed-property result locations. A length is returned with its unit and a color separately; computed-method return values also distinguish property states such as auto from explicit values. |
| `unit_ctx`, `available_px`, `px_out` | Unit context, available size and DPI for converting CSS dimensions. Px_out/device_pixels receives the converted size. |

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
- [`document\css\css_computed_width_px`](../../docs/core_catalog/bindings/document.lm2#L29168) — Get the width property value in device pixels.

### Backgrounds, borders and visibility

| Arguments | Meaning and use |
| --- | --- |
| `style` | A stylesheet, selection context or computed style. Parent/child identifies style-composition inputs; node is the element being selected. |
| `color`, `opacity`, `z_index` | Computed-property result locations. A length is returned with its unit and a color separately; computed-method return values also distinguish property states such as auto from explicit values. |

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

### Fonts and text

| Arguments | Meaning and use |
| --- | --- |
| `style`, `ctx` | A stylesheet, selection context or computed style. Parent/child identifies style-composition inputs; node is the element being selected. |
| `length`, `unit`, `names` | Computed-property result locations. A length is returned with its unit and a color separately; computed-method return values also distinguish property states such as auto from explicit values. |
| `unit_ctx` | Unit context, available size and DPI for converting CSS dimensions. Px_out/device_pixels receives the converted size. |
| `result`, `results`, `media` | Tree-access callbacks with user state pw and the style-selection result. For node changes, action/clone_node specifies the event affecting cached libcss node data. |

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

### Selection, composition and other properties

| Arguments | Meaning and use |
| --- | --- |
| `style`, `ctx`, `node`, `parent`, `child`, `inline_style` | A stylesheet, selection context or computed style. Parent/child identifies style-composition inputs; node is the element being selected. |
| `length`, `unit`, `value`, `rect`, `content` | Computed-property result locations. A length is returned with its unit and a color separately; computed-method return values also distinguish property states such as auto from explicit values. |
| `unit_ctx` | Unit context, available size and DPI for converting CSS dimensions. Px_out/device_pixels receives the converted size. |
| `handler`, `pw`, `result`, `results`, `media`, `action`, `clone_node`, `libcss_node_data` | Tree-access callbacks with user state pw and the style-selection result. For node changes, action/clone_node specifies the event affecting cached libcss node data. |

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
- [`document\css\css_computed_format_list_style`](../../docs/core_catalog/bindings/document.lm2#L29114) — Format a value into a text string controled by a list style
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
- [`document\css\css_libcss_node_data_handler`](../../docs/core_catalog/bindings/document.lm2#L29130) — Handle libcss_node_data on DOM changes/deletion.
- [`document\css\css_select_ctx_create`](../../docs/core_catalog/bindings/document.lm2#L29416)
- [`document\css\css_select_ctx_destroy`](../../docs/core_catalog/bindings/document.lm2#L29257)
- [`document\css\css_select_default_style`](../../docs/core_catalog/bindings/document.lm2#L29281)
- [`document\css\css_select_results_destroy`](../../docs/core_catalog/bindings/document.lm2#L29431)
- [`document\css\css_select_style`](../../docs/core_catalog/bindings/document.lm2#L29312)

<a id="purpose-properties"></a>
## Properties and values

A font face describes a font family and its available sources. Unit conversions relate CSS values to device dimensions using the required scale information.

| Arguments | Meaning and use |
| --- | --- |
| `ctx`, `style` | A stylesheet, selection context or computed style. Parent/child identifies style-composition inputs; node is the element being selected. |
| `length`, `unit` | Computed-property result locations. A length is returned with its unit and a color separately; computed-method return values also distinguish property states such as auto from explicit values. |
| `device_dpi`, `css_pixels`, `device_pixels` | Unit context, available size and DPI for converting CSS dimensions. Px_out/device_pixels receives the converted size. |
| `font_face`, `src`, `font_family`, `count`, `index`, `location` | A font face and its sources: index selects a source, location returns its address and font_family returns the family name. |

- [`document\css\css_font_face_count_srcs`](../../docs/core_catalog/bindings/document.lm2#L29349)
- [`document\css\css_font_face_font_style`](../../docs/core_catalog/bindings/document.lm2#L29333)
- [`document\css\css_font_face_font_weight`](../../docs/core_catalog/bindings/document.lm2#L29338)
- [`document\css\css_font_face_get_font_family`](../../docs/core_catalog/bindings/document.lm2#L29360)
- [`document\css\css_font_face_get_src`](../../docs/core_catalog/bindings/document.lm2#L29235)
- [`document\css\css_font_face_src_format`](../../docs/core_catalog/bindings/document.lm2#L29533)
- [`document\css\css_font_face_src_get_location`](../../docs/core_catalog/bindings/document.lm2#L29549)
- [`document\css\css_font_face_src_location_type`](../../docs/core_catalog/bindings/document.lm2#L29538)
- [`document\css\css_unit_css2device_px`](../../docs/core_catalog/bindings/document.lm2#L29018) — Convert css pixels to physical pixels.
- [`document\css\css_unit_device2css_px`](../../docs/core_catalog/bindings/document.lm2#L29029) — Convert device pixels to css pixels.
- [`document\css\css_unit_font_size_len2pt`](../../docs/core_catalog/bindings/document.lm2#L29144) — Convert a length to points (pt).
- [`document\css\css_unit_len2css_px`](../../docs/core_catalog/bindings/document.lm2#L29149) — Convert a length to CSS pixels.
- [`document\css\css_unit_len2device_px`](../../docs/core_catalog/bindings/document.lm2#L29154) — Convert a length to device pixels.

<a id="purpose-resources"></a>
## Contexts and resources

libcss numbers use fixed-point representation. Integer or float conversion creates that representation; arithmetic operations preserve its scale.

| Arguments | Meaning and use |
| --- | --- |
| `x`, `y`, `a`, `value`, `error` | Fixed-point arithmetic operands or a conversion value. Error is passed to the CSS error-text function. |

- [`document\css\css_add_fixed`](../../docs/core_catalog/bindings/document.lm2#L29050)
- [`document\css\css_divide_fixed`](../../docs/core_catalog/bindings/document.lm2#L29055)
- [`document\css\css_error_to_string`](../../docs/core_catalog/bindings/document.lm2#L29246)
- [`document\css\css_float_to_fixed`](../../docs/core_catalog/bindings/document.lm2#L29006)
- [`document\css\css_int_to_fixed`](../../docs/core_catalog/bindings/document.lm2#L29076)
- [`document\css\css_multiply_fixed`](../../docs/core_catalog/bindings/document.lm2#L29060)
- [`document\css\css_round_fixed`](../../docs/core_catalog/bindings/document.lm2#L29039) — Round a css_fixed value to the nearest whole number.
- [`document\css\css_subtract_fixed`](../../docs/core_catalog/bindings/document.lm2#L29065)

<a id="example-capi_d727ee68b3b0352c"></a>
### Example: `document\css\css_int_to_fixed`

Integer 2 becomes fixed-point payload 2048 with ten fractional bits.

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

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `a` | `2` — Integer source value. |

The example check expects: `2048`.

[LMX example](../../docs/core_catalog/bindings/netsurf_extra_libcss.help.lmx#L46) · [LMX test](../../docs/core_catalog/bindings/netsurf_extra_libcss.help.lmx#L62)

[All operator groups](../operators.en.md)
