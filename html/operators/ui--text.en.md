# Text, fonts and editing

Text, fonts and editing — the microui and Nuklear libraries.

[All operator groups](../operators.en.md) · [User interfaces](ui.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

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

- [`ui\mu_input_text`](../../docs/core_catalog/bindings/graphics_microui.lm3#L1027)
- [`ui\mu_textbox_ex`](../../docs/core_catalog/bindings/graphics_microui.lm3#L1380)
- [`ui\mu_textbox_raw`](../../docs/core_catalog/bindings/graphics_microui.lm3#L1395)
- [`ui\nk_edit_buffer`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L7320)
- [`ui\nk_edit_focus`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L7335)
- [`ui\nk_edit_string`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L7348)
- [`ui\nk_edit_string_zero_terminated`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L7365)
- [`ui\nk_edit_unfocus`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L7381)
- [`ui\nk_filter_ascii`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L7503)
- [`ui\nk_filter_binary`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L7516)
- [`ui\nk_filter_decimal`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L7529)
- [`ui\nk_filter_default`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L7542)
- [`ui\nk_filter_float`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L7555)
- [`ui\nk_filter_hex`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L7568)
- [`ui\nk_filter_oct`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L7581)
- [`ui\nk_strfilter`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11216)
- [`ui\nk_textedit_cut`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11956)
- [`ui\nk_textedit_delete`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11968)
- [`ui\nk_textedit_delete_selection`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11982)
- [`ui\nk_textedit_free`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11994)
- [`ui\nk_textedit_init`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12006)
- [`ui\nk_textedit_init_default`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12020)
- [`ui\nk_textedit_init_fixed`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12032)
- [`ui\nk_textedit_paste`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12046)
- [`ui\nk_textedit_redo`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12060)
- [`ui\nk_textedit_select_all`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12072)
- [`ui\nk_textedit_text`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12084)
- [`ui\nk_textedit_undo`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12098)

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

- [`ui\mu_label`](../../docs/core_catalog/bindings/graphics_microui.lm3#L1040)
- [`ui\mu_text`](../../docs/core_catalog/bindings/graphics_microui.lm3#L1367)
- [`ui\nk_label`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8761)
- [`ui\nk_label_colored`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8775)
- [`ui\nk_label_colored_wrap`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8790)
- [`ui\nk_label_wrap`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8804)
- [`ui\nk_labelf`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8817)
- [`ui\nk_labelf_colored`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8832)
- [`ui\nk_labelf_colored_wrap`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8848)
- [`ui\nk_labelf_wrap`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8863)
- [`ui\nk_labelfv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8877)
- [`ui\nk_labelfv_colored`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8892)
- [`ui\nk_labelfv_colored_wrap`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8908)
- [`ui\nk_labelfv_wrap`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8923)
- [`ui\nk_link_label`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L9239)
- [`ui\nk_link_label_colored`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L9253)
- [`ui\nk_link_label_styled`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L9296)
- [`ui\nk_link_text`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L9326)
- [`ui\nk_link_text_colored`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L9341)
- [`ui\nk_link_text_styled`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L9387)
- [`ui\nk_text`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11896)
- [`ui\nk_text_colored`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11911)
- [`ui\nk_text_wrap`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11927)
- [`ui\nk_text_wrap_colored`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11941)

### Buttons and toggles

A button reports activation, while a toggle edits selection state.

| Arguments | Purpose and use |
| --- | --- |
| `arg1` (`ctx`), `ctx` | The current UI context. |
| `title`, `len`, `arg2` (`label`), `arg2` (`text`), `arg3` (`len`), `label`, `text`, `arg2` (`str`) | Button/toggle text; text forms take len bytes, while label forms take a NUL-terminated string. |
| `arg2` (`style`), `widget_alignment`, `text_alignment`, `align` | The style description and separate alignment of the widget and its text. |
| `flags`, `value`, `active`, `active` (`is_active`), `is_active` | Check/option/select takes the current state by value and returns the result. Checkbox/radio/selectable takes a pointer and updates state in place. For *_flags, flags is the flag set and value is the affected bitmask. |

- [`ui\nk_button_label`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L5507)
- [`ui\nk_button_label_styled`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L5520)
- [`ui\nk_button_text`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L5663)
- [`ui\nk_button_text_styled`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L5677)
- [`ui\nk_check_flags_label`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L5799)
- [`ui\nk_check_flags_text`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L5814)
- [`ui\nk_check_label`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L5830)
- [`ui\nk_check_text`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L5844)
- [`ui\nk_check_text_align`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L5859)
- [`ui\nk_checkbox_flags_label`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L5876)
- [`ui\nk_checkbox_flags_text`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L5891)
- [`ui\nk_checkbox_label`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L5907)
- [`ui\nk_checkbox_label_align`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L5921)
- [`ui\nk_checkbox_text`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L5937)
- [`ui\nk_checkbox_text_align`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L5952)
- [`ui\nk_option_label`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L9788)
- [`ui\nk_option_label_align`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L9802)
- [`ui\nk_option_text`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L9818)
- [`ui\nk_option_text_align`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L9833)
- [`ui\nk_radio_label`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10117)
- [`ui\nk_radio_label_align`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10131)
- [`ui\nk_radio_text`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10147)
- [`ui\nk_radio_text_align`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10162)
- [`ui\nk_select_label`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10520)
- [`ui\nk_select_text`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10568)
- [`ui\nk_selectable_label`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10617)
- [`ui\nk_selectable_text`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10665)

### Menus, popups and lists

A container opens a selection region and associates it with the current interface item.

| Arguments | Purpose and use |
| --- | --- |
| `arg1` (`ctx`) | The context for the menu, list or popup. |
| `selected`, `arg3` (`len`), `arg2` (`label`), `arg2` (`text`), `title`, `title_len` (`len`), `arg2` (`title`) | The selected-value or item label. Text forms take its byte length. |
| `items_separated_by_zeros`, `selected`, `count` | Input strings are NUL-separated; count specifies the item count. Combo_string takes the selected index by value and returns its replacement; combobox_string updates selected through a pointer. |
| `size`, `item_height`, `arg3` (`size`) | The row height and expanded list/menu size. |
| `alignment` (`align`), `arg2` (`flags`), `trigger_bounds`, `align`, `align` (`alignment`) | Align controls text alignment. Contextual_begin takes flags and trigger_bounds, the rectangle that activates its context menu. |

- [`ui\nk_combo_begin_label`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6393)
- [`ui\nk_combo_begin_text`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6452)
- [`ui\nk_combo_item_label`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6540)
- [`ui\nk_combo_item_text`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6585)
- [`ui\nk_combo_string`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6618)
- [`ui\nk_combobox_string`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6688)
- [`ui\nk_contextual_begin`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6705)
- [`ui\nk_contextual_close`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6720)
- [`ui\nk_contextual_end`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6732)
- [`ui\nk_contextual_item_label`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6775)
- [`ui\nk_contextual_item_text`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6820)
- [`ui\nk_menu_begin_label`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L9496)
- [`ui\nk_menu_begin_text`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L9559)
- [`ui\nk_menu_item_label`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L9630)
- [`ui\nk_menu_item_text`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L9675)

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

- [`ui\nk_font_atlas_add`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L7594)
- [`ui\nk_font_atlas_add_compressed`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L7607)
- [`ui\nk_font_atlas_add_compressed_base85`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L7623)
- [`ui\nk_font_atlas_add_default`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L7638)
- [`ui\nk_font_atlas_add_from_file`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L7652)
- [`ui\nk_font_atlas_add_from_memory`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L7667)
- [`ui\nk_font_atlas_bake`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L7683)
- [`ui\nk_font_atlas_begin`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L7698)
- [`ui\nk_font_atlas_cleanup`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L7710)
- [`ui\nk_font_atlas_clear`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L7722)
- [`ui\nk_font_atlas_end`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L7734)
- [`ui\nk_font_atlas_init`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L7748)
- [`ui\nk_font_atlas_init_custom`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L7761)
- [`ui\nk_font_atlas_init_default`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L7775)
- [`ui\nk_font_chinese_glyph_ranges`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L7787)
- [`ui\nk_font_config`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L7798)
- [`ui\nk_font_cyrillic_glyph_ranges`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L7810)
- [`ui\nk_font_default_glyph_ranges`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L7821) — some language glyph codepoint ranges
- [`ui\nk_font_find_glyph`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L7832)
- [`ui\nk_font_korean_glyph_ranges`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L7845)
- [`ui\nk_input_glyph`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8372) — Converts an encoded unicode rune into UTF-8 and copies the result into an internal text buffer.
- [`ui\nk_style_pop_font`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11637)
- [`ui\nk_style_push_font`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11715)
- [`ui\nk_style_set_font`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11769)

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

- [`ui\nk_str_append_str_char`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10783)
- [`ui\nk_str_append_text_char`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10822)
- [`ui\nk_str_at_char`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10864)
- [`ui\nk_str_at_char_const`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10877)
- [`ui\nk_str_at_const`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10890)
- [`ui\nk_str_clear`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10920)
- [`ui\nk_str_delete_chars`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10932)
- [`ui\nk_str_free`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10960)
- [`ui\nk_str_get`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10972)
- [`ui\nk_str_get_const`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10984)
- [`ui\nk_str_init`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10996)
- [`ui\nk_str_init_default`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11010)
- [`ui\nk_str_init_fixed`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11022)
- [`ui\nk_str_insert_at_char`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11036)
- [`ui\nk_str_insert_str_char`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11066)
- [`ui\nk_str_insert_text_char`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11108)
- [`ui\nk_str_len`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11153)
- [`ui\nk_str_len_char`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11165)
- [`ui\nk_str_remove_chars`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11177)
- [`ui\nk_stricmp`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11229)
- [`ui\nk_stricmpn`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11242)
- [`ui\nk_strlen`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11256)
- [`ui\nk_strmatch_fuzzy_string`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11268)
- [`ui\nk_strmatch_fuzzy_text`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11282)
- [`ui\nk_strtod`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11439)
- [`ui\nk_strtof`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11452)
- [`ui\nk_strtoi`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11465)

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

| Arguments | Purpose and use |
| --- | --- |
| `arg1` (`str`), `arg1` (`s`), `str` | The persistent nk_str object containing UTF-8 text. |
| `arg2` (`runes`), `arg2` (`text`), `arg3` (`cstr`), `arg3` (`runes`), `arg3` (`text`) | Input UTF-8 text or an nk_rune code-point array. Str forms are zero-terminated. |
| `arg3` (`len`), `pos`, `len`, `arg4` (`len`) | Positions and lengths in *_runes and *_text_utf8 count code points. For insert_at_rune, pos counts code points, but inserted cstr length len counts bytes. |
| `pos`, `unicode`, `len` | At_rune selects a code point by pos, writes unicode and its byte length through len. |
| `buffer`, `length`, `index`, `unicode`, `len` | Utf_at reads a length-byte buffer; index selects a code point, while output unicode/len receives its value and byte width. |
| `arg1` (`c`), `arg2` (`u`), `arg3` (`clen`), `arg1` (`u`), `arg2` (`c`) | Utf_decode reads up to clen c bytes and writes code point u; utf_encode takes u by value and writes UTF-8 to c of clen-byte capacity. |
| `arg1` (`str`), `byte_len` (`len`) | Utf_len reads byte_len input UTF-8 bytes and returns the code-point count. |

- [`ui\nk_str_append_str_runes`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10796)
- [`ui\nk_str_append_str_utf8`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10809)
- [`ui\nk_str_append_text_runes`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10836)
- [`ui\nk_str_append_text_utf8`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10850)
- [`ui\nk_str_at_rune`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10905)
- [`ui\nk_str_delete_runes`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10946)
- [`ui\nk_str_insert_at_rune`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11051)
- [`ui\nk_str_insert_str_runes`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11080)
- [`ui\nk_str_insert_str_utf8`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11094)
- [`ui\nk_str_insert_text_runes`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11123)
- [`ui\nk_str_insert_text_utf8`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11138)
- [`ui\nk_str_remove_runes`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11190)
- [`ui\nk_str_rune_at`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11203)
- [`ui\nk_utf_at`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12397)
- [`ui\nk_utf_decode`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12413)
- [`ui\nk_utf_encode`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12427)
- [`ui\nk_utf_len`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12441)

[All operator groups](../operators.en.md) · [User interfaces](ui.en.md)
