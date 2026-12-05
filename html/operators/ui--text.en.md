# Text, fonts and editing

Text, fonts and editing — the microui and Nuklear libraries.

[All operator groups](../operators.en.md) · [User interfaces](ui.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `ui`.

Text display uses a selected font and its metrics; editing also maintains a cursor, selection and change history. UTF-8 helpers convert between bytes and characters; text measurement determines the space needed for display.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| microui | [Help](../../docs/core_catalog/bindings/graphics_microui.help.lmx) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L12) | Build immediate-mode UI command lists with explicit context and rectangle state. |
| Nuklear | [Help](../../docs/core_catalog/bindings/graphics_nuklear.help.lmx) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L1293) | Build immediate-mode interfaces with explicit contexts, input state and drawing commands; text helpers are also available. |

<a id="purpose-text"></a>
## Text, fonts and editing

### Editing and selection

Editor state retains text, cursor position, selection and editing actions.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `arg1` (`ctx`) | The context receiving text input or containing the editor. |
| `text`, `regexp` | Mu_input_text takes input text; nk_strfilter matches text against regexp. |
| `buf`, `bufsz`, `opt`, `id`, `r` | Microui reads and updates buf with a capacity of bufsz bytes; id/r selects the editor and rectangle, while opt supplies options. |
| `arg2` (`flags`), `arg3` (`edit`), `arg4` (`filter`), `flags`, `arg6` (`filter`), `arg5` (`filter`) | Flags selects editor mode; filter admits or rejects input code points. Edit is the persistent editor state. |
| `buffer` (`memory`), `len`, `max`, `buffer` | Edit_string reads and updates the text buffer: len is the current byte length through a pointer, and max is capacity. Zero_terminated uses a trailing NUL instead of a separate len. |
| `arg1` (`box`), `unicode` | Filter functions read editor state box and the candidate Unicode code point. |
| `arg1` (`state`), `arg2` (`alloc`), `size`, `memory` | State holds text, selection and undo history. Init takes an allocator and initial byte capacity size; init_fixed uses external memory of that capacity. |
| `where`, `len` | Textedit_delete removes len code points starting at where. |
| `arg2` (`ctext`), `len` | Paste replaces the selection with ctext. The bundled implementation uses len both as a byte count in nk_utf_len and as a code-point count during insertion; these counts agree for ASCII. This function therefore has no consistent length contract for arbitrary UTF-8. |
| `arg2` (`text`), `total_len` | Textedit_text takes total_len UTF-8 bytes and applies the installed input filter. |

- [`ui\mu_input_text`](../../docs/core_catalog/bindings/ui.lm2#L19787)
- [`ui\mu_textbox_ex`](../../docs/core_catalog/bindings/ui.lm2#L19813)
- [`ui\mu_textbox_raw`](../../docs/core_catalog/bindings/ui.lm2#L19814)
- [`ui\nk_edit_buffer`](../../docs/core_catalog/bindings/ui.lm2#L19967)
- [`ui\nk_edit_focus`](../../docs/core_catalog/bindings/ui.lm2#L19968)
- [`ui\nk_edit_string`](../../docs/core_catalog/bindings/ui.lm2#L19969)
- [`ui\nk_edit_string_zero_terminated`](../../docs/core_catalog/bindings/ui.lm2#L19970)
- [`ui\nk_edit_unfocus`](../../docs/core_catalog/bindings/ui.lm2#L19971)
- [`ui\nk_filter_ascii`](../../docs/core_catalog/bindings/ui.lm2#L19979)
- [`ui\nk_filter_binary`](../../docs/core_catalog/bindings/ui.lm2#L19980)
- [`ui\nk_filter_decimal`](../../docs/core_catalog/bindings/ui.lm2#L19981)
- [`ui\nk_filter_default`](../../docs/core_catalog/bindings/ui.lm2#L19982)
- [`ui\nk_filter_float`](../../docs/core_catalog/bindings/ui.lm2#L19983)
- [`ui\nk_filter_hex`](../../docs/core_catalog/bindings/ui.lm2#L19984)
- [`ui\nk_filter_oct`](../../docs/core_catalog/bindings/ui.lm2#L19985)
- [`ui\nk_strfilter`](../../docs/core_catalog/bindings/ui.lm2#L20245)
- [`ui\nk_textedit_cut`](../../docs/core_catalog/bindings/ui.lm2#L20297)
- [`ui\nk_textedit_delete`](../../docs/core_catalog/bindings/ui.lm2#L20298)
- [`ui\nk_textedit_delete_selection`](../../docs/core_catalog/bindings/ui.lm2#L20299)
- [`ui\nk_textedit_free`](../../docs/core_catalog/bindings/ui.lm2#L20300)
- [`ui\nk_textedit_init`](../../docs/core_catalog/bindings/ui.lm2#L20301)
- [`ui\nk_textedit_init_default`](../../docs/core_catalog/bindings/ui.lm2#L20302)
- [`ui\nk_textedit_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L20303)
- [`ui\nk_textedit_paste`](../../docs/core_catalog/bindings/ui.lm2#L20304)
- [`ui\nk_textedit_redo`](../../docs/core_catalog/bindings/ui.lm2#L20305)
- [`ui\nk_textedit_select_all`](../../docs/core_catalog/bindings/ui.lm2#L20306)
- [`ui\nk_textedit_text`](../../docs/core_catalog/bindings/ui.lm2#L20307)
- [`ui\nk_textedit_undo`](../../docs/core_catalog/bindings/ui.lm2#L20308)

### Labels and text output

Text is supplied with its output region and selected appearance.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `arg1` (`ctx`) | The context displaying the label, text or link. |
| `text`, `arg2` (`str`), `title`, `len`, `arg3` (`len`) | Input text. Label forms read a NUL-terminated string; text forms take an explicit byte length len. |
| `align` (`alignment`), `align`, `arg4` (`color`), `arg3` (`color`), `arg2` (`flags`), `arg2` (`color`), `arg2` (`style`), `arg5` (`color`), `arg4` (`alignment`) | Alignment, color or a link-style description controls appearance. Wrap fits text to available width. |
| `arg3` (`fmt`), `arg4` (`args`), `arg4` (`fmt`), `arg5` (`args`), `arg2` (`fmt`), `arg3` (`args`) | V formatting forms take a format string fmt and a prepared argument list args. |
| `arg1`, `arg2`, `arg3`, `varargs` | Nk_labelf: arg1 is the context, arg2 alignment, arg3 the format; varargs supplies its values. |
| `arg1`, `arg2`, `arg3`, `arg4`, `varargs` | Nk_labelf_colored: arg1 is the context, arg2 alignment, arg3 color, arg4 the format, and varargs its values. |
| `arg1`, `arg2`, `arg3`, `varargs` | Nk_labelf_colored_wrap: arg1 is the context, arg2 color, arg3 the format, and varargs its values. |
| `arg1`, `arg2`, `varargs` | Nk_labelf_wrap: arg1 is the context, arg2 the format, and varargs its values. |

- [`ui\mu_label`](../../docs/core_catalog/bindings/ui.lm2#L19788)
- [`ui\mu_text`](../../docs/core_catalog/bindings/ui.lm2#L19812)
- [`ui\nk_label`](../../docs/core_catalog/bindings/ui.lm2#L20073)
- [`ui\nk_label_colored`](../../docs/core_catalog/bindings/ui.lm2#L20074)
- [`ui\nk_label_colored_wrap`](../../docs/core_catalog/bindings/ui.lm2#L20075)
- [`ui\nk_label_wrap`](../../docs/core_catalog/bindings/ui.lm2#L20076)
- [`ui\nk_labelf`](../../docs/core_catalog/bindings/ui.lm2#L20077)
- [`ui\nk_labelf_colored`](../../docs/core_catalog/bindings/ui.lm2#L20078)
- [`ui\nk_labelf_colored_wrap`](../../docs/core_catalog/bindings/ui.lm2#L20079)
- [`ui\nk_labelf_wrap`](../../docs/core_catalog/bindings/ui.lm2#L20080)
- [`ui\nk_labelfv`](../../docs/core_catalog/bindings/ui.lm2#L20081)
- [`ui\nk_labelfv_colored`](../../docs/core_catalog/bindings/ui.lm2#L20082)
- [`ui\nk_labelfv_colored_wrap`](../../docs/core_catalog/bindings/ui.lm2#L20083)
- [`ui\nk_labelfv_wrap`](../../docs/core_catalog/bindings/ui.lm2#L20084)
- [`ui\nk_link_label`](../../docs/core_catalog/bindings/ui.lm2#L20108)
- [`ui\nk_link_label_colored`](../../docs/core_catalog/bindings/ui.lm2#L20109)
- [`ui\nk_link_label_styled`](../../docs/core_catalog/bindings/ui.lm2#L20112)
- [`ui\nk_link_text`](../../docs/core_catalog/bindings/ui.lm2#L20114)
- [`ui\nk_link_text_colored`](../../docs/core_catalog/bindings/ui.lm2#L20115)
- [`ui\nk_link_text_styled`](../../docs/core_catalog/bindings/ui.lm2#L20118)
- [`ui\nk_text`](../../docs/core_catalog/bindings/ui.lm2#L20293)
- [`ui\nk_text_colored`](../../docs/core_catalog/bindings/ui.lm2#L20294)
- [`ui\nk_text_wrap`](../../docs/core_catalog/bindings/ui.lm2#L20295)
- [`ui\nk_text_wrap_colored`](../../docs/core_catalog/bindings/ui.lm2#L20296)

### Buttons and toggles

A button reports activation, while a toggle edits selection state.

| Arguments | Purpose and use |
| --- | --- |
| `arg1` (`ctx`), `ctx` | The current UI context. |
| `title`, `len`, `arg2` (`label`), `arg2` (`text`), `arg3` (`len`), `label`, `text`, `arg2` (`str`) | Button/toggle text; text forms take len bytes, while label forms take a NUL-terminated string. |
| `arg2` (`style`), `widget_alignment`, `text_alignment`, `align` | The style description and separate alignment of the widget and its text. |
| `flags`, `value`, `active`, `active` (`is_active`), `is_active` | Check/option/select takes the current state by value and returns the result. Checkbox/radio/selectable takes a pointer and updates state in place. For *_flags, flags is the flag set and value is the affected bitmask. |

- [`ui\nk_button_label`](../../docs/core_catalog/bindings/ui.lm2#L19846)
- [`ui\nk_button_label_styled`](../../docs/core_catalog/bindings/ui.lm2#L19847)
- [`ui\nk_button_text`](../../docs/core_catalog/bindings/ui.lm2#L19857)
- [`ui\nk_button_text_styled`](../../docs/core_catalog/bindings/ui.lm2#L19858)
- [`ui\nk_check_flags_label`](../../docs/core_catalog/bindings/ui.lm2#L19866)
- [`ui\nk_check_flags_text`](../../docs/core_catalog/bindings/ui.lm2#L19867)
- [`ui\nk_check_label`](../../docs/core_catalog/bindings/ui.lm2#L19868)
- [`ui\nk_check_text`](../../docs/core_catalog/bindings/ui.lm2#L19869)
- [`ui\nk_check_text_align`](../../docs/core_catalog/bindings/ui.lm2#L19870)
- [`ui\nk_checkbox_flags_label`](../../docs/core_catalog/bindings/ui.lm2#L19871)
- [`ui\nk_checkbox_flags_text`](../../docs/core_catalog/bindings/ui.lm2#L19872)
- [`ui\nk_checkbox_label`](../../docs/core_catalog/bindings/ui.lm2#L19873)
- [`ui\nk_checkbox_label_align`](../../docs/core_catalog/bindings/ui.lm2#L19874)
- [`ui\nk_checkbox_text`](../../docs/core_catalog/bindings/ui.lm2#L19875)
- [`ui\nk_checkbox_text_align`](../../docs/core_catalog/bindings/ui.lm2#L19876)
- [`ui\nk_option_label`](../../docs/core_catalog/bindings/ui.lm2#L20145)
- [`ui\nk_option_label_align`](../../docs/core_catalog/bindings/ui.lm2#L20146)
- [`ui\nk_option_text`](../../docs/core_catalog/bindings/ui.lm2#L20147)
- [`ui\nk_option_text_align`](../../docs/core_catalog/bindings/ui.lm2#L20148)
- [`ui\nk_radio_label`](../../docs/core_catalog/bindings/ui.lm2#L20166)
- [`ui\nk_radio_label_align`](../../docs/core_catalog/bindings/ui.lm2#L20167)
- [`ui\nk_radio_text`](../../docs/core_catalog/bindings/ui.lm2#L20168)
- [`ui\nk_radio_text_align`](../../docs/core_catalog/bindings/ui.lm2#L20169)
- [`ui\nk_select_label`](../../docs/core_catalog/bindings/ui.lm2#L20196)
- [`ui\nk_select_text`](../../docs/core_catalog/bindings/ui.lm2#L20199)
- [`ui\nk_selectable_label`](../../docs/core_catalog/bindings/ui.lm2#L20202)
- [`ui\nk_selectable_text`](../../docs/core_catalog/bindings/ui.lm2#L20205)

### Menus, popups and lists

A container opens a selection region and associates it with the current interface item.

| Arguments | Purpose and use |
| --- | --- |
| `arg1` (`ctx`) | The context for the menu, list or popup. |
| `selected`, `arg3` (`len`), `arg2` (`label`), `arg2` (`text`), `title`, `title_len` (`len`), `arg2` (`title`) | The selected-value or item label. Text forms take its byte length. |
| `items_separated_by_zeros`, `selected`, `count` | Input strings are NUL-separated; count specifies the item count. Combo_string takes the selected index by value and returns its replacement; combobox_string updates selected through a pointer. |
| `size`, `item_height`, `arg3` (`size`) | The row height and expanded list/menu size. |
| `alignment` (`align`), `arg2` (`flags`), `trigger_bounds`, `align`, `align` (`alignment`) | Align controls text alignment. Contextual_begin takes flags and trigger_bounds, the rectangle that activates its context menu. |

- [`ui\nk_combo_begin_label`](../../docs/core_catalog/bindings/ui.lm2#L19907)
- [`ui\nk_combo_begin_text`](../../docs/core_catalog/bindings/ui.lm2#L19911)
- [`ui\nk_combo_item_label`](../../docs/core_catalog/bindings/ui.lm2#L19917)
- [`ui\nk_combo_item_text`](../../docs/core_catalog/bindings/ui.lm2#L19920)
- [`ui\nk_combo_string`](../../docs/core_catalog/bindings/ui.lm2#L19922)
- [`ui\nk_combobox_string`](../../docs/core_catalog/bindings/ui.lm2#L19926)
- [`ui\nk_contextual_begin`](../../docs/core_catalog/bindings/ui.lm2#L19927)
- [`ui\nk_contextual_close`](../../docs/core_catalog/bindings/ui.lm2#L19928)
- [`ui\nk_contextual_end`](../../docs/core_catalog/bindings/ui.lm2#L19929)
- [`ui\nk_contextual_item_label`](../../docs/core_catalog/bindings/ui.lm2#L19932)
- [`ui\nk_contextual_item_text`](../../docs/core_catalog/bindings/ui.lm2#L19935)
- [`ui\nk_menu_begin_label`](../../docs/core_catalog/bindings/ui.lm2#L20125)
- [`ui\nk_menu_begin_text`](../../docs/core_catalog/bindings/ui.lm2#L20129)
- [`ui\nk_menu_item_label`](../../docs/core_catalog/bindings/ui.lm2#L20134)
- [`ui\nk_menu_item_text`](../../docs/core_catalog/bindings/ui.lm2#L20137)

### Fonts and metrics

A font supplies glyph images and dimensions used to lay out text.

| Arguments | Purpose and use |
| --- | --- |
| `arg1` (`atlas`), `atlas` | The persistent atlas: init → begin → add → bake → end; cleanup frees temporary data, and clear releases atlas resources. |
| `arg2` (`alloc`), `persistent` (`permanent`), `transient` (`temporary`) | A general allocator, or separate allocators for permanent and temporary atlas data. |
| `arg2` (`config`), `height`, `arg5` (`config`), `config`, `height` (`pixel_height`), `arg3` (`config`), `arg4` (`config`), `pixel_height` | The font configuration and glyph pixel height when adding a font. |
| `memory` (`compressed_data`), `size` (`compressed_size`), `data` (`data_base85`), `file_path`, `memory`, `size` | Input font data and its byte size, a Base85 string, or a file path. |
| `width`, `height`, `arg4` (`fmt`) | Bake returns atlas pixels and writes width/height through output pointers; fmt selects the pixel format. |
| `tex` (`texture`), `arg3` (`tex_null`) | End takes the uploaded texture handle; tex_null receives the white-pixel description used to draw primitives. |
| `arg1` (`font`), `unicode`, `arg2` (`font`) | Find_glyph looks up Unicode in font. Style_set/push_font takes the UI font description. |
| `arg1` (`ctx`), `arg2` (`glyph`) | The context for font selection or input of one UTF-8 glyph. |

- [`ui\nk_font_atlas_add`](../../docs/core_catalog/bindings/ui.lm2#L19986)
- [`ui\nk_font_atlas_add_compressed`](../../docs/core_catalog/bindings/ui.lm2#L19987)
- [`ui\nk_font_atlas_add_compressed_base85`](../../docs/core_catalog/bindings/ui.lm2#L19988)
- [`ui\nk_font_atlas_add_default`](../../docs/core_catalog/bindings/ui.lm2#L19989)
- [`ui\nk_font_atlas_add_from_file`](../../docs/core_catalog/bindings/ui.lm2#L19990)
- [`ui\nk_font_atlas_add_from_memory`](../../docs/core_catalog/bindings/ui.lm2#L19991)
- [`ui\nk_font_atlas_bake`](../../docs/core_catalog/bindings/ui.lm2#L19992)
- [`ui\nk_font_atlas_begin`](../../docs/core_catalog/bindings/ui.lm2#L19993)
- [`ui\nk_font_atlas_cleanup`](../../docs/core_catalog/bindings/ui.lm2#L19994)
- [`ui\nk_font_atlas_clear`](../../docs/core_catalog/bindings/ui.lm2#L19995)
- [`ui\nk_font_atlas_end`](../../docs/core_catalog/bindings/ui.lm2#L19996)
- [`ui\nk_font_atlas_init`](../../docs/core_catalog/bindings/ui.lm2#L19997)
- [`ui\nk_font_atlas_init_custom`](../../docs/core_catalog/bindings/ui.lm2#L19998)
- [`ui\nk_font_atlas_init_default`](../../docs/core_catalog/bindings/ui.lm2#L19999)
- [`ui\nk_font_chinese_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L20000)
- [`ui\nk_font_config`](../../docs/core_catalog/bindings/ui.lm2#L20001)
- [`ui\nk_font_cyrillic_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L20002)
- [`ui\nk_font_default_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L20003) — some language glyph codepoint ranges
- [`ui\nk_font_find_glyph`](../../docs/core_catalog/bindings/ui.lm2#L20004)
- [`ui\nk_font_korean_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L20005)
- [`ui\nk_input_glyph`](../../docs/core_catalog/bindings/ui.lm2#L20045) — Converts an encoded unicode rune into UTF-8 and copies the result into an internal text buffer.
- [`ui\nk_style_pop_font`](../../docs/core_catalog/bindings/ui.lm2#L20275)
- [`ui\nk_style_push_font`](../../docs/core_catalog/bindings/ui.lm2#L20281)
- [`ui\nk_style_set_font`](../../docs/core_catalog/bindings/ui.lm2#L20285)

### Text buffers and conversions

A buffer retains mutable text; operations insert, remove and read its contents.

| Arguments | Purpose and use |
| --- | --- |
| `arg1` (`s`), `arg1` (`str`) | The persistent nk_str object to modify, read or release. |
| `arg2` (`alloc`), `size`, `memory` | Init takes an allocator and initial byte capacity; init_fixed uses the supplied size-byte memory. |
| `arg2` (`str`), `arg3` (`len`), `arg3` (`str`), `arg4` (`len`), `arg3` (`text`) | Append_text_char and insert_at_char read len input bytes; str forms read a NUL-terminated string. Insert_text_char uses len as a UTF-8 code-point count. |
| `pos`, `len` | At_char/insert_at_char/delete_chars address bytes; remove_chars removes len trailing bytes. Insert_text_char/insert_str_char selects pos by code points. |
| `pos`, `unicode`, `len` | At_const selects a code point by pos, writes it to unicode, and writes its UTF-8 byte length to len. |
| `s1`, `s2`, `n` | Input strings for case-insensitive comparison; n bounds the compared byte count. |
| `str`, `pattern`, `out_score`, `txt`, `txt_len` | Input text and a fuzzy-search pattern; txt_len is the text byte count, and out_score receives the match score. |
| `str`, `endptr` | The input numeric string; endptr receives the first unparsed character address. Strlen returns the input string’s byte length. |

Nk_str_len returns the code-point count; nk_str_len_char returns the byte count.

- [`ui\nk_str_append_str_char`](../../docs/core_catalog/bindings/ui.lm2#L20213)
- [`ui\nk_str_append_text_char`](../../docs/core_catalog/bindings/ui.lm2#L20216)
- [`ui\nk_str_at_char`](../../docs/core_catalog/bindings/ui.lm2#L20219)
- [`ui\nk_str_at_char_const`](../../docs/core_catalog/bindings/ui.lm2#L20220)
- [`ui\nk_str_at_const`](../../docs/core_catalog/bindings/ui.lm2#L20221)
- [`ui\nk_str_clear`](../../docs/core_catalog/bindings/ui.lm2#L20223)
- [`ui\nk_str_delete_chars`](../../docs/core_catalog/bindings/ui.lm2#L20224)
- [`ui\nk_str_free`](../../docs/core_catalog/bindings/ui.lm2#L20226)
- [`ui\nk_str_get`](../../docs/core_catalog/bindings/ui.lm2#L20227)
- [`ui\nk_str_get_const`](../../docs/core_catalog/bindings/ui.lm2#L20228)
- [`ui\nk_str_init`](../../docs/core_catalog/bindings/ui.lm2#L20229)
- [`ui\nk_str_init_default`](../../docs/core_catalog/bindings/ui.lm2#L20230)
- [`ui\nk_str_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L20231)
- [`ui\nk_str_insert_at_char`](../../docs/core_catalog/bindings/ui.lm2#L20232)
- [`ui\nk_str_insert_str_char`](../../docs/core_catalog/bindings/ui.lm2#L20234)
- [`ui\nk_str_insert_text_char`](../../docs/core_catalog/bindings/ui.lm2#L20237)
- [`ui\nk_str_len`](../../docs/core_catalog/bindings/ui.lm2#L20240)
- [`ui\nk_str_len_char`](../../docs/core_catalog/bindings/ui.lm2#L20241)
- [`ui\nk_str_remove_chars`](../../docs/core_catalog/bindings/ui.lm2#L20242)
- [`ui\nk_stricmp`](../../docs/core_catalog/bindings/ui.lm2#L20246)
- [`ui\nk_stricmpn`](../../docs/core_catalog/bindings/ui.lm2#L20247)
- [`ui\nk_strlen`](../../docs/core_catalog/bindings/ui.lm2#L20248)
- [`ui\nk_strmatch_fuzzy_string`](../../docs/core_catalog/bindings/ui.lm2#L20249)
- [`ui\nk_strmatch_fuzzy_text`](../../docs/core_catalog/bindings/ui.lm2#L20250)
- [`ui\nk_strtod`](../../docs/core_catalog/bindings/ui.lm2#L20259)
- [`ui\nk_strtof`](../../docs/core_catalog/bindings/ui.lm2#L20260)
- [`ui\nk_strtoi`](../../docs/core_catalog/bindings/ui.lm2#L20261)

<a id="example-capi_de420af4d5515780"></a>
#### Example: `ui\nk_strlen`

Measure the ASCII string LMX as 3 bytes.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: ui\nuklear\prepared\nk_strlen(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `str` | NUL-terminated ASCII string "LMX". |

The example check expects: `3`.

[LMX example](../../docs/core_catalog/bindings/graphics_nuklear.help.lmx#L45) · [LMX test](../../docs/core_catalog/bindings/graphics_nuklear.help.lmx#L61)


### UTF-8 and characters

Encoding and decoding connect a byte sequence with a character code point.

| Arguments | Purpose and use |
| --- | --- |
| `arg1` (`str`), `arg1` (`s`), `str` | The persistent nk_str object containing UTF-8 text. |
| `arg2` (`runes`), `arg2` (`text`), `arg3` (`cstr`), `arg3` (`runes`), `arg3` (`text`) | Input UTF-8 text or an nk_rune code-point array. Str forms are zero-terminated. |
| `arg3` (`len`), `pos`, `len`, `arg4` (`len`) | Positions and lengths in *_runes and *_text_utf8 count code points. For insert_at_rune, pos counts code points, but inserted cstr length len counts bytes. |
| `pos`, `unicode`, `len` | At_rune selects a code point by pos, writes unicode and its byte length through len. |
| `buffer`, `length`, `index`, `unicode`, `len` | Utf_at reads a length-byte buffer; index selects a code point, while output unicode/len receives its value and byte width. |
| `arg1` (`c`), `arg2` (`u`), `arg3` (`clen`), `arg1` (`u`), `arg2` (`c`) | Utf_decode reads up to clen c bytes and writes code point u; utf_encode takes u by value and writes UTF-8 to c of clen-byte capacity. |
| `arg1` (`str`), `byte_len` (`len`) | Utf_len reads byte_len input UTF-8 bytes and returns the code-point count. |

- [`ui\nk_str_append_str_runes`](../../docs/core_catalog/bindings/ui.lm2#L20214)
- [`ui\nk_str_append_str_utf8`](../../docs/core_catalog/bindings/ui.lm2#L20215)
- [`ui\nk_str_append_text_runes`](../../docs/core_catalog/bindings/ui.lm2#L20217)
- [`ui\nk_str_append_text_utf8`](../../docs/core_catalog/bindings/ui.lm2#L20218)
- [`ui\nk_str_at_rune`](../../docs/core_catalog/bindings/ui.lm2#L20222)
- [`ui\nk_str_delete_runes`](../../docs/core_catalog/bindings/ui.lm2#L20225)
- [`ui\nk_str_insert_at_rune`](../../docs/core_catalog/bindings/ui.lm2#L20233)
- [`ui\nk_str_insert_str_runes`](../../docs/core_catalog/bindings/ui.lm2#L20235)
- [`ui\nk_str_insert_str_utf8`](../../docs/core_catalog/bindings/ui.lm2#L20236)
- [`ui\nk_str_insert_text_runes`](../../docs/core_catalog/bindings/ui.lm2#L20238)
- [`ui\nk_str_insert_text_utf8`](../../docs/core_catalog/bindings/ui.lm2#L20239)
- [`ui\nk_str_remove_runes`](../../docs/core_catalog/bindings/ui.lm2#L20243)
- [`ui\nk_str_rune_at`](../../docs/core_catalog/bindings/ui.lm2#L20244)
- [`ui\nk_utf_at`](../../docs/core_catalog/bindings/ui.lm2#L20328)
- [`ui\nk_utf_decode`](../../docs/core_catalog/bindings/ui.lm2#L20329)
- [`ui\nk_utf_encode`](../../docs/core_catalog/bindings/ui.lm2#L20330)
- [`ui\nk_utf_len`](../../docs/core_catalog/bindings/ui.lm2#L20331)

[All operator groups](../operators.en.md) · [User interfaces](ui.en.md)
