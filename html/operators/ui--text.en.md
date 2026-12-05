# Text, fonts and editing

Text, fonts and editing — the microui and Nuklear libraries.

[All operator groups](../operators.en.md) · [User interfaces](ui.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `ui`.

Text display uses a selected font and its metrics; editing also maintains a cursor, selection and change history. UTF-8 helpers convert between bytes and characters; text measurement determines the space needed for display.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| microui | [Help](../../docs/core_catalog/bindings/graphics_microui.help.lmx) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L9) | Build immediate-mode UI command lists with explicit context and rectangle state. |
| Nuklear | [Help](../../docs/core_catalog/bindings/graphics_nuklear.help.lmx) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L1164) | Build immediate-mode interfaces with explicit contexts, input state and drawing commands; text helpers are also available. |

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

- [`ui\mu_input_text`](../../docs/core_catalog/bindings/ui.lm2#L603)
- [`ui\mu_textbox_ex`](../../docs/core_catalog/bindings/ui.lm2#L311)
- [`ui\mu_textbox_raw`](../../docs/core_catalog/bindings/ui.lm2#L340)
- [`ui\nk_edit_buffer`](../../docs/core_catalog/bindings/ui.lm2#L3701)
- [`ui\nk_edit_focus`](../../docs/core_catalog/bindings/ui.lm2#L3547)
- [`ui\nk_edit_string`](../../docs/core_catalog/bindings/ui.lm2#L3761)
- [`ui\nk_edit_string_zero_terminated`](../../docs/core_catalog/bindings/ui.lm2#L3630)
- [`ui\nk_edit_unfocus`](../../docs/core_catalog/bindings/ui.lm2#L5891)
- [`ui\nk_filter_ascii`](../../docs/core_catalog/bindings/ui.lm2#L3569)
- [`ui\nk_filter_binary`](../../docs/core_catalog/bindings/ui.lm2#L3574)
- [`ui\nk_filter_decimal`](../../docs/core_catalog/bindings/ui.lm2#L3579)
- [`ui\nk_filter_default`](../../docs/core_catalog/bindings/ui.lm2#L3584)
- [`ui\nk_filter_float`](../../docs/core_catalog/bindings/ui.lm2#L3589)
- [`ui\nk_filter_hex`](../../docs/core_catalog/bindings/ui.lm2#L3594)
- [`ui\nk_filter_oct`](../../docs/core_catalog/bindings/ui.lm2#L3599)
- [`ui\nk_strfilter`](../../docs/core_catalog/bindings/ui.lm2#L6751)
- [`ui\nk_textedit_cut`](../../docs/core_catalog/bindings/ui.lm2#L6091)
- [`ui\nk_textedit_delete`](../../docs/core_catalog/bindings/ui.lm2#L1855)
- [`ui\nk_textedit_delete_selection`](../../docs/core_catalog/bindings/ui.lm2#L6096)
- [`ui\nk_textedit_free`](../../docs/core_catalog/bindings/ui.lm2#L6101)
- [`ui\nk_textedit_init`](../../docs/core_catalog/bindings/ui.lm2#L4843)
- [`ui\nk_textedit_init_default`](../../docs/core_catalog/bindings/ui.lm2#L6106)
- [`ui\nk_textedit_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L4865)
- [`ui\nk_textedit_paste`](../../docs/core_catalog/bindings/ui.lm2#L4014)
- [`ui\nk_textedit_redo`](../../docs/core_catalog/bindings/ui.lm2#L6111)
- [`ui\nk_textedit_select_all`](../../docs/core_catalog/bindings/ui.lm2#L6116)
- [`ui\nk_textedit_text`](../../docs/core_catalog/bindings/ui.lm2#L4026)
- [`ui\nk_textedit_undo`](../../docs/core_catalog/bindings/ui.lm2#L6121)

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

- [`ui\mu_label`](../../docs/core_catalog/bindings/ui.lm2#L608)
- [`ui\mu_text`](../../docs/core_catalog/bindings/ui.lm2#L613)
- [`ui\nk_label`](../../docs/core_catalog/bindings/ui.lm2#L4792)
- [`ui\nk_label_colored`](../../docs/core_catalog/bindings/ui.lm2#L5151)
- [`ui\nk_label_colored_wrap`](../../docs/core_catalog/bindings/ui.lm2#L4660)
- [`ui\nk_label_wrap`](../../docs/core_catalog/bindings/ui.lm2#L6227)
- [`ui\nk_labelf`](../../docs/core_catalog/bindings/ui.lm2#L3775)
- [`ui\nk_labelf_colored`](../../docs/core_catalog/bindings/ui.lm2#L3730)
- [`ui\nk_labelf_colored_wrap`](../../docs/core_catalog/bindings/ui.lm2#L3380)
- [`ui\nk_labelf_wrap`](../../docs/core_catalog/bindings/ui.lm2#L3844)
- [`ui\nk_labelfv`](../../docs/core_catalog/bindings/ui.lm2#L3672)
- [`ui\nk_labelfv_colored`](../../docs/core_catalog/bindings/ui.lm2#L3745)
- [`ui\nk_labelfv_colored_wrap`](../../docs/core_catalog/bindings/ui.lm2#L3059)
- [`ui\nk_labelfv_wrap`](../../docs/core_catalog/bindings/ui.lm2#L4940)
- [`ui\nk_link_label`](../../docs/core_catalog/bindings/ui.lm2#L4877)
- [`ui\nk_link_label_colored`](../../docs/core_catalog/bindings/ui.lm2#L5177)
- [`ui\nk_link_label_styled`](../../docs/core_catalog/bindings/ui.lm2#L5094)
- [`ui\nk_link_text`](../../docs/core_catalog/bindings/ui.lm2#L4544)
- [`ui\nk_link_text_colored`](../../docs/core_catalog/bindings/ui.lm2#L4398)
- [`ui\nk_link_text_styled`](../../docs/core_catalog/bindings/ui.lm2#L5316)
- [`ui\nk_text`](../../docs/core_catalog/bindings/ui.lm2#L4531)
- [`ui\nk_text_colored`](../../docs/core_catalog/bindings/ui.lm2#L4384)
- [`ui\nk_text_wrap`](../../docs/core_catalog/bindings/ui.lm2#L3997)
- [`ui\nk_text_wrap_colored`](../../docs/core_catalog/bindings/ui.lm2#L4442)

### Buttons and toggles

A button reports activation, while a toggle edits selection state.

| Arguments | Purpose and use |
| --- | --- |
| `arg1` (`ctx`), `ctx` | The current UI context. |
| `title`, `len`, `arg2` (`label`), `arg2` (`text`), `arg3` (`len`), `label`, `text`, `arg2` (`str`) | Button/toggle text; text forms take len bytes, while label forms take a NUL-terminated string. |
| `arg2` (`style`), `widget_alignment`, `text_alignment`, `align` | The style description and separate alignment of the widget and its text. |
| `flags`, `value`, `active`, `active` (`is_active`), `is_active` | Check/option/select takes the current state by value and returns the result. Checkbox/radio/selectable takes a pointer and updates state in place. For *_flags, flags is the flag set and value is the affected bitmask. |

- [`ui\nk_button_label`](../../docs/core_catalog/bindings/ui.lm2#L6398)
- [`ui\nk_button_label_styled`](../../docs/core_catalog/bindings/ui.lm2#L6323)
- [`ui\nk_button_text`](../../docs/core_catalog/bindings/ui.lm2#L4055)
- [`ui\nk_button_text_styled`](../../docs/core_catalog/bindings/ui.lm2#L4913)
- [`ui\nk_check_flags_label`](../../docs/core_catalog/bindings/ui.lm2#L5647)
- [`ui\nk_check_flags_text`](../../docs/core_catalog/bindings/ui.lm2#L4588)
- [`ui\nk_check_label`](../../docs/core_catalog/bindings/ui.lm2#L4770)
- [`ui\nk_check_text`](../../docs/core_catalog/bindings/ui.lm2#L4482)
- [`ui\nk_check_text_align`](../../docs/core_catalog/bindings/ui.lm2#L4254)
- [`ui\nk_checkbox_flags_label`](../../docs/core_catalog/bindings/ui.lm2#L4927)
- [`ui\nk_checkbox_flags_text`](../../docs/core_catalog/bindings/ui.lm2#L4331)
- [`ui\nk_checkbox_label`](../../docs/core_catalog/bindings/ui.lm2#L6284)
- [`ui\nk_checkbox_label_align`](../../docs/core_catalog/bindings/ui.lm2#L5000)
- [`ui\nk_checkbox_text`](../../docs/core_catalog/bindings/ui.lm2#L4568)
- [`ui\nk_checkbox_text_align`](../../docs/core_catalog/bindings/ui.lm2#L4364)
- [`ui\nk_option_label`](../../docs/core_catalog/bindings/ui.lm2#L4775)
- [`ui\nk_option_label_align`](../../docs/core_catalog/bindings/ui.lm2#L5516)
- [`ui\nk_option_text`](../../docs/core_catalog/bindings/ui.lm2#L4487)
- [`ui\nk_option_text_align`](../../docs/core_catalog/bindings/ui.lm2#L4269)
- [`ui\nk_radio_label`](../../docs/core_catalog/bindings/ui.lm2#L6289)
- [`ui\nk_radio_label_align`](../../docs/core_catalog/bindings/ui.lm2#L5005)
- [`ui\nk_radio_text`](../../docs/core_catalog/bindings/ui.lm2#L4573)
- [`ui\nk_radio_text_align`](../../docs/core_catalog/bindings/ui.lm2#L4369)
- [`ui\nk_select_label`](../../docs/core_catalog/bindings/ui.lm2#L5245)
- [`ui\nk_select_text`](../../docs/core_catalog/bindings/ui.lm2#L4223)
- [`ui\nk_selectable_label`](../../docs/core_catalog/bindings/ui.lm2#L5530)
- [`ui\nk_selectable_text`](../../docs/core_catalog/bindings/ui.lm2#L4284)

### Menus, popups and lists

A container opens a selection region and associates it with the current interface item.

| Arguments | Purpose and use |
| --- | --- |
| `arg1` (`ctx`) | The context for the menu, list or popup. |
| `selected`, `arg3` (`len`), `arg2` (`label`), `arg2` (`text`), `title`, `title_len` (`len`), `arg2` (`title`) | The selected-value or item label. Text forms take its byte length. |
| `items_separated_by_zeros`, `selected`, `count` | Input strings are NUL-separated; count specifies the item count. Combo_string takes the selected index by value and returns its replacement; combobox_string updates selected through a pointer. |
| `size`, `item_height`, `arg3` (`size`) | The row height and expanded list/menu size. |
| `alignment` (`align`), `arg2` (`flags`), `trigger_bounds`, `align`, `align` (`alignment`) | Align controls text alignment. Contextual_begin takes flags and trigger_bounds, the rectangle that activates its context menu. |

- [`ui\nk_combo_begin_label`](../../docs/core_catalog/bindings/ui.lm2#L4721)
- [`ui\nk_combo_begin_text`](../../docs/core_catalog/bindings/ui.lm2#L4468)
- [`ui\nk_combo_item_label`](../../docs/core_catalog/bindings/ui.lm2#L4804)
- [`ui\nk_combo_item_text`](../../docs/core_catalog/bindings/ui.lm2#L4518)
- [`ui\nk_combo_string`](../../docs/core_catalog/bindings/ui.lm2#L4144)
- [`ui\nk_combobox_string`](../../docs/core_catalog/bindings/ui.lm2#L5348)
- [`ui\nk_contextual_begin`](../../docs/core_catalog/bindings/ui.lm2#L3644)
- [`ui\nk_contextual_close`](../../docs/core_catalog/bindings/ui.lm2#L5871)
- [`ui\nk_contextual_end`](../../docs/core_catalog/bindings/ui.lm2#L5876)
- [`ui\nk_contextual_item_label`](../../docs/core_catalog/bindings/ui.lm2#L4787)
- [`ui\nk_contextual_item_text`](../../docs/core_catalog/bindings/ui.lm2#L4500)
- [`ui\nk_menu_begin_label`](../../docs/core_catalog/bindings/ui.lm2#L5164)
- [`ui\nk_menu_begin_text`](../../docs/core_catalog/bindings/ui.lm2#L4412)
- [`ui\nk_menu_item_label`](../../docs/core_catalog/bindings/ui.lm2#L4809)
- [`ui\nk_menu_item_text`](../../docs/core_catalog/bindings/ui.lm2#L4505)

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

- [`ui\nk_font_atlas_add`](../../docs/core_catalog/bindings/ui.lm2#L6212)
- [`ui\nk_font_atlas_add_compressed`](../../docs/core_catalog/bindings/ui.lm2#L5574)
- [`ui\nk_font_atlas_add_compressed_base85`](../../docs/core_catalog/bindings/ui.lm2#L3956)
- [`ui\nk_font_atlas_add_default`](../../docs/core_catalog/bindings/ui.lm2#L1727)
- [`ui\nk_font_atlas_add_from_file`](../../docs/core_catalog/bindings/ui.lm2#L3969)
- [`ui\nk_font_atlas_add_from_memory`](../../docs/core_catalog/bindings/ui.lm2#L5588)
- [`ui\nk_font_atlas_bake`](../../docs/core_catalog/bindings/ui.lm2#L5501)
- [`ui\nk_font_atlas_begin`](../../docs/core_catalog/bindings/ui.lm2#L5896)
- [`ui\nk_font_atlas_cleanup`](../../docs/core_catalog/bindings/ui.lm2#L6408)
- [`ui\nk_font_atlas_clear`](../../docs/core_catalog/bindings/ui.lm2#L5901)
- [`ui\nk_font_atlas_end`](../../docs/core_catalog/bindings/ui.lm2#L3831)
- [`ui\nk_font_atlas_init`](../../docs/core_catalog/bindings/ui.lm2#L6217)
- [`ui\nk_font_atlas_init_custom`](../../docs/core_catalog/bindings/ui.lm2#L6387)
- [`ui\nk_font_atlas_init_default`](../../docs/core_catalog/bindings/ui.lm2#L5906)
- [`ui\nk_font_chinese_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L5657)
- [`ui\nk_font_config`](../../docs/core_catalog/bindings/ui.lm2#L1200)
- [`ui\nk_font_cyrillic_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L5662)
- [`ui\nk_font_default_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L5667) — some language glyph codepoint ranges
- [`ui\nk_font_find_glyph`](../../docs/core_catalog/bindings/ui.lm2#L3604)
- [`ui\nk_font_korean_glyph_ranges`](../../docs/core_catalog/bindings/ui.lm2#L5672)
- [`ui\nk_input_glyph`](../../docs/core_catalog/bindings/ui.lm2#L3531) — Converts an encoded unicode rune into UTF-8 and copies the result into an internal text buffer.
- [`ui\nk_style_pop_font`](../../docs/core_catalog/bindings/ui.lm2#L6071)
- [`ui\nk_style_push_font`](../../docs/core_catalog/bindings/ui.lm2#L6257)
- [`ui\nk_style_set_font`](../../docs/core_catalog/bindings/ui.lm2#L6262)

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

- [`ui\nk_str_append_str_char`](../../docs/core_catalog/bindings/ui.lm2#L6232)
- [`ui\nk_str_append_text_char`](../../docs/core_catalog/bindings/ui.lm2#L3982)
- [`ui\nk_str_at_char`](../../docs/core_catalog/bindings/ui.lm2#L1804)
- [`ui\nk_str_at_char_const`](../../docs/core_catalog/bindings/ui.lm2#L1809)
- [`ui\nk_str_at_const`](../../docs/core_catalog/bindings/ui.lm2#L2013)
- [`ui\nk_str_clear`](../../docs/core_catalog/bindings/ui.lm2#L6011)
- [`ui\nk_str_delete_chars`](../../docs/core_catalog/bindings/ui.lm2#L1838)
- [`ui\nk_str_free`](../../docs/core_catalog/bindings/ui.lm2#L6016)
- [`ui\nk_str_get`](../../docs/core_catalog/bindings/ui.lm2#L6021)
- [`ui\nk_str_get_const`](../../docs/core_catalog/bindings/ui.lm2#L6026)
- [`ui\nk_str_init`](../../docs/core_catalog/bindings/ui.lm2#L4838)
- [`ui\nk_str_init_default`](../../docs/core_catalog/bindings/ui.lm2#L6031)
- [`ui\nk_str_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L4860)
- [`ui\nk_str_insert_at_char`](../../docs/core_catalog/bindings/ui.lm2#L1947)
- [`ui\nk_str_insert_str_char`](../../docs/core_catalog/bindings/ui.lm2#L1923)
- [`ui\nk_str_insert_text_char`](../../docs/core_catalog/bindings/ui.lm2#L1957)
- [`ui\nk_str_len`](../../docs/core_catalog/bindings/ui.lm2#L6036)
- [`ui\nk_str_len_char`](../../docs/core_catalog/bindings/ui.lm2#L6041)
- [`ui\nk_str_remove_chars`](../../docs/core_catalog/bindings/ui.lm2#L1793)
- [`ui\nk_stricmp`](../../docs/core_catalog/bindings/ui.lm2#L6697)
- [`ui\nk_stricmpn`](../../docs/core_catalog/bindings/ui.lm2#L4067)
- [`ui\nk_strlen`](../../docs/core_catalog/bindings/ui.lm2#L6707)
- [`ui\nk_strmatch_fuzzy_string`](../../docs/core_catalog/bindings/ui.lm2#L6740)
- [`ui\nk_strmatch_fuzzy_text`](../../docs/core_catalog/bindings/ui.lm2#L2031)
- [`ui\nk_strtod`](../../docs/core_catalog/bindings/ui.lm2#L6718)
- [`ui\nk_strtof`](../../docs/core_catalog/bindings/ui.lm2#L6723)
- [`ui\nk_strtoi`](../../docs/core_catalog/bindings/ui.lm2#L6728)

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

- [`ui\nk_str_append_str_runes`](../../docs/core_catalog/bindings/ui.lm2#L6237)
- [`ui\nk_str_append_str_utf8`](../../docs/core_catalog/bindings/ui.lm2#L6242)
- [`ui\nk_str_append_text_runes`](../../docs/core_catalog/bindings/ui.lm2#L3987)
- [`ui\nk_str_append_text_utf8`](../../docs/core_catalog/bindings/ui.lm2#L3992)
- [`ui\nk_str_at_rune`](../../docs/core_catalog/bindings/ui.lm2#L2018)
- [`ui\nk_str_delete_runes`](../../docs/core_catalog/bindings/ui.lm2#L1843)
- [`ui\nk_str_insert_at_rune`](../../docs/core_catalog/bindings/ui.lm2#L1952)
- [`ui\nk_str_insert_str_runes`](../../docs/core_catalog/bindings/ui.lm2#L1928)
- [`ui\nk_str_insert_str_utf8`](../../docs/core_catalog/bindings/ui.lm2#L1933)
- [`ui\nk_str_insert_text_runes`](../../docs/core_catalog/bindings/ui.lm2#L1962)
- [`ui\nk_str_insert_text_utf8`](../../docs/core_catalog/bindings/ui.lm2#L1967)
- [`ui\nk_str_remove_runes`](../../docs/core_catalog/bindings/ui.lm2#L1825)
- [`ui\nk_str_rune_at`](../../docs/core_catalog/bindings/ui.lm2#L1814)
- [`ui\nk_utf_at`](../../docs/core_catalog/bindings/ui.lm2#L1897)
- [`ui\nk_utf_decode`](../../docs/core_catalog/bindings/ui.lm2#L4002)
- [`ui\nk_utf_encode`](../../docs/core_catalog/bindings/ui.lm2#L1443)
- [`ui\nk_utf_len`](../../docs/core_catalog/bindings/ui.lm2#L1771)

[All operator groups](../operators.en.md) · [User interfaces](ui.en.md)
