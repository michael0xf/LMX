# Text, fonts and editing

Text, fonts and editing — the microui and Nuklear libraries.

[All operator groups](../operators.en.md) · [User interfaces](ui.en.md)

Group: `ui`.

Text display uses a selected font and its metrics; editing also maintains a cursor, selection and change history. UTF-8 helpers convert between bytes and characters; text measurement determines the space needed for display.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| microui | [Help](../../docs/core_catalog/bindings/graphics_microui.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_microui.lm3) | Build immediate-mode UI command lists with explicit context and rectangle state. |
| Nuklear | [Help](../../docs/core_catalog/bindings/graphics_nuklear.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_nuklear.lm3) | Build immediate-mode interfaces with explicit contexts, input state and drawing commands; text helpers are also available. |

<a id="purpose-text"></a>
## Text, fonts and editing

### Editing and selection

Editor state retains text, cursor position, selection and editing actions.

- `ui\mu_input_text`
- `ui\mu_textbox_ex`
- `ui\mu_textbox_raw`
- `ui\nk_edit_buffer`
- `ui\nk_edit_focus`
- `ui\nk_edit_string`
- `ui\nk_edit_string_zero_terminated`
- `ui\nk_edit_unfocus`
- `ui\nk_filter_ascii`
- `ui\nk_filter_binary`
- `ui\nk_filter_decimal`
- `ui\nk_filter_default`
- `ui\nk_filter_float`
- `ui\nk_filter_hex`
- `ui\nk_filter_oct`
- `ui\nk_strfilter`
- `ui\nk_textedit_cut`
- `ui\nk_textedit_delete`
- `ui\nk_textedit_delete_selection`
- `ui\nk_textedit_free`
- `ui\nk_textedit_init`
- `ui\nk_textedit_init_default`
- `ui\nk_textedit_init_fixed`
- `ui\nk_textedit_paste`
- `ui\nk_textedit_redo`
- `ui\nk_textedit_select_all`
- `ui\nk_textedit_text`
- `ui\nk_textedit_undo`

### Labels and text output

Text is supplied with its output region and selected appearance.

- `ui\mu_label`
- `ui\mu_text`
- `ui\nk_label`
- `ui\nk_label_colored`
- `ui\nk_label_colored_wrap`
- `ui\nk_label_wrap`
- `ui\nk_labelf`
- `ui\nk_labelf_colored`
- `ui\nk_labelf_colored_wrap`
- `ui\nk_labelf_wrap`
- `ui\nk_labelfv`
- `ui\nk_labelfv_colored`
- `ui\nk_labelfv_colored_wrap`
- `ui\nk_labelfv_wrap`
- `ui\nk_link_label`
- `ui\nk_link_label_colored`
- `ui\nk_link_label_styled`
- `ui\nk_link_text`
- `ui\nk_link_text_colored`
- `ui\nk_link_text_styled`
- `ui\nk_text`
- `ui\nk_text_colored`
- `ui\nk_text_wrap`
- `ui\nk_text_wrap_colored`

### Buttons and toggles

A button reports activation, while a toggle edits selection state.

- `ui\nk_button_label`
- `ui\nk_button_label_styled`
- `ui\nk_button_text`
- `ui\nk_button_text_styled`
- `ui\nk_check_flags_label`
- `ui\nk_check_flags_text`
- `ui\nk_check_label`
- `ui\nk_check_text`
- `ui\nk_check_text_align`
- `ui\nk_checkbox_flags_label`
- `ui\nk_checkbox_flags_text`
- `ui\nk_checkbox_label`
- `ui\nk_checkbox_label_align`
- `ui\nk_checkbox_text`
- `ui\nk_checkbox_text_align`
- `ui\nk_option_label`
- `ui\nk_option_label_align`
- `ui\nk_option_text`
- `ui\nk_option_text_align`
- `ui\nk_radio_label`
- `ui\nk_radio_label_align`
- `ui\nk_radio_text`
- `ui\nk_radio_text_align`
- `ui\nk_select_label`
- `ui\nk_select_text`
- `ui\nk_selectable_label`
- `ui\nk_selectable_text`

### Menus, popups and lists

A container opens a selection region and associates it with the current interface item.

- `ui\nk_combo_begin_label`
- `ui\nk_combo_begin_text`
- `ui\nk_combo_item_label`
- `ui\nk_combo_item_text`
- `ui\nk_combo_string`
- `ui\nk_combobox_string`
- `ui\nk_contextual_begin`
- `ui\nk_contextual_close`
- `ui\nk_contextual_end`
- `ui\nk_contextual_item_label`
- `ui\nk_contextual_item_text`
- `ui\nk_menu_begin_label`
- `ui\nk_menu_begin_text`
- `ui\nk_menu_item_label`
- `ui\nk_menu_item_text`

### Fonts and metrics

A font supplies glyph images and dimensions used to lay out text.

- `ui\nk_font_atlas_add`
- `ui\nk_font_atlas_add_compressed`
- `ui\nk_font_atlas_add_compressed_base85`
- `ui\nk_font_atlas_add_default`
- `ui\nk_font_atlas_add_from_file`
- `ui\nk_font_atlas_add_from_memory`
- `ui\nk_font_atlas_bake`
- `ui\nk_font_atlas_begin`
- `ui\nk_font_atlas_cleanup`
- `ui\nk_font_atlas_clear`
- `ui\nk_font_atlas_end`
- `ui\nk_font_atlas_init`
- `ui\nk_font_atlas_init_custom`
- `ui\nk_font_atlas_init_default`
- `ui\nk_font_chinese_glyph_ranges`
- `ui\nk_font_config`
- `ui\nk_font_cyrillic_glyph_ranges`
- `ui\nk_font_default_glyph_ranges` — some language glyph codepoint ranges
- `ui\nk_font_find_glyph`
- `ui\nk_font_korean_glyph_ranges`
- `ui\nk_input_glyph` — Converts an encoded unicode rune into UTF-8 and copies the result into an internal text buffer.
- `ui\nk_style_pop_font`
- `ui\nk_style_push_font`
- `ui\nk_style_set_font`

### Text buffers and conversions

A buffer retains mutable text; operations insert, remove and read its contents.

- `ui\nk_str_append_str_char`
- `ui\nk_str_append_text_char`
- `ui\nk_str_at_char`
- `ui\nk_str_at_char_const`
- `ui\nk_str_at_const`
- `ui\nk_str_clear`
- `ui\nk_str_delete_chars`
- `ui\nk_str_free`
- `ui\nk_str_get`
- `ui\nk_str_get_const`
- `ui\nk_str_init`
- `ui\nk_str_init_default`
- `ui\nk_str_init_fixed`
- `ui\nk_str_insert_at_char`
- `ui\nk_str_insert_str_char`
- `ui\nk_str_insert_text_char`
- `ui\nk_str_len`
- `ui\nk_str_len_char`
- `ui\nk_str_remove_chars`
- `ui\nk_stricmp`
- `ui\nk_stricmpn`
- `ui\nk_strlen`
- `ui\nk_strmatch_fuzzy_string`
- `ui\nk_strmatch_fuzzy_text`
- `ui\nk_strtod`
- `ui\nk_strtof`
- `ui\nk_strtoi`

<a id="example-capi_de420af4d5515780"></a>
#### Example: `ui\nk_strlen`

Measure the ASCII string LMX as 3 bytes.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_graphics_nuklear\capi_de420af4d5515780(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `str` | NUL-terminated ASCII string "LMX". |

The example check expects: `3`.

[LMX example](../../docs/core_catalog/bindings/graphics_nuklear.help.lmx#L43) · [LMX test](../../docs/core_catalog/bindings/graphics_nuklear.help.lmx#L60)


### UTF-8 and characters

Encoding and decoding connect a byte sequence with a character code point.

- `ui\nk_str_append_str_runes`
- `ui\nk_str_append_str_utf8`
- `ui\nk_str_append_text_runes`
- `ui\nk_str_append_text_utf8`
- `ui\nk_str_at_rune`
- `ui\nk_str_delete_runes`
- `ui\nk_str_insert_at_rune`
- `ui\nk_str_insert_str_runes`
- `ui\nk_str_insert_str_utf8`
- `ui\nk_str_insert_text_runes`
- `ui\nk_str_insert_text_utf8`
- `ui\nk_str_remove_runes`
- `ui\nk_str_rune_at`
- `ui\nk_utf_at`
- `ui\nk_utf_decode`
- `ui\nk_utf_encode`
- `ui\nk_utf_len`

[All operator groups](../operators.en.md) · [User interfaces](ui.en.md)
