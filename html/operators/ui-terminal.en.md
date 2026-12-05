# Terminal

Terminal — the Isocline and libvterm libraries.

[All operator groups](../operators.en.md)

Group: `ui\terminal`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| libvterm | [Help](../../docs/core_catalog/bindings/systems_libvterm.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_libvterm.lm3) | [Catalog](../../docs/core_catalog/catalog/systems_libvterm.lmx) |
| Isocline | [Help](../../docs/core_catalog/bindings/text_hash_extra_isocline.help.lmx) | [Adapters](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3) | [Catalog](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx) |

## Contents

- [Line editing, completion and history](#purpose-completion)
- [Colors and attributes](#purpose-styles)
- [Text and characters](#purpose-text)
- [Screen and output](#purpose-screen)
- [Input and events](#purpose-input)
- [Cursor and movement](#purpose-cursor)
- [Terminal session and sizes](#purpose-session)

<a id="purpose-completion"></a>
## Line editing, completion and history

- [`ui\terminal\ic_add_completion`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L45)
- [`ui\terminal\ic_add_completion_ex`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L46)
- [`ui\terminal\ic_add_completion_prim`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L47)
- [`ui\terminal\ic_add_completions`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L48)
- [`ui\terminal\ic_complete_filename`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L59)
- [`ui\terminal\ic_complete_qword`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L60)
- [`ui\terminal\ic_complete_qword_ex`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L61)
- [`ui\terminal\ic_complete_word`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L62)
- [`ui\terminal\ic_completion_arg`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L64)
- [`ui\terminal\ic_completion_input`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L65)
- [`ui\terminal\ic_enable_history_duplicates`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L74)
- [`ui\terminal\ic_history_add`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L87)
- [`ui\terminal\ic_history_clear`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L88)
- [`ui\terminal\ic_history_remove_last`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L89)
- [`ui\terminal\ic_match_any_token`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L96)
- [`ui\terminal\ic_readline`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L103) — Read input from the user using rich editing abilities.
- [`ui\terminal\ic_readline_ex`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L104)
- [`ui\terminal\ic_set_hint_delay`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L108)
- [`ui\terminal\ic_set_history`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L109)

<a id="purpose-styles"></a>
## Colors and attributes

- [`ui\terminal\ic_enable_color`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L70)
- [`ui\terminal\ic_style_close`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L117)
- [`ui\terminal\ic_style_def`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L118) — Define or redefine a style.
- [`ui\terminal\ic_style_open`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L119)
- [`ui\terminal\ic_term_color_ansi`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L121)
- [`ui\terminal\ic_term_color_rgb`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L122)
- [`ui\terminal\ic_term_get_color_bits`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L125)
- [`ui\terminal\ic_term_style`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L130)
- [`ui\terminal\vterm_color_indexed`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L90) — Construct a new VTermColor instance representing an indexed color with the given index.
- [`ui\terminal\vterm_color_is_equal`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L91)
- [`ui\terminal\vterm_color_rgb`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L92) — Constructs a new VTermColor instance representing the given RGB values.
- [`ui\terminal\vterm_get_attr_type`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L95)
- [`ui\terminal\vterm_screen_convert_color_to_rgb`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L121) — Same as vterm_state_convert_color_to_rgb(), but takes a `screen` instead of a `state` instance.
- [`ui\terminal\vterm_screen_get_attrs_extent`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L125)
- [`ui\terminal\vterm_screen_set_default_colors`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L135) — Similar to vterm_state_set_default_colors(), but also resets colours in the screen buffer(s)
- [`ui\terminal\vterm_state_convert_color_to_rgb`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L141) — Makes sure that the given color `col` is indeed an RGB colour.
- [`ui\terminal\vterm_state_get_default_colors`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L146)
- [`ui\terminal\vterm_state_get_palette_color`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L148)
- [`ui\terminal\vterm_state_get_penattr`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L149)
- [`ui\terminal\vterm_state_set_default_colors`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L155)
- [`ui\terminal\vterm_state_set_palette_color`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L156)

<a id="purpose-text"></a>
## Text and characters

- [`ui\terminal\ic_char_is_digit`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L50)
- [`ui\terminal\ic_char_is_filename_letter`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L51)
- [`ui\terminal\ic_char_is_hexdigit`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L52)
- [`ui\terminal\ic_char_is_idletter`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L53)
- [`ui\terminal\ic_char_is_letter`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L54)
- [`ui\terminal\ic_char_is_nonseparator`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L55)
- [`ui\terminal\ic_char_is_nonwhite`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L56)
- [`ui\terminal\ic_char_is_separator`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L57)
- [`ui\terminal\ic_char_is_white`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L58)
- [`ui\terminal\ic_is_token`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L92)
- [`ui\terminal\ic_match_token`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L97)
- [`ui\terminal\ic_next_char`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L98)
- [`ui\terminal\ic_prev_char`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L99)
- [`ui\terminal\vterm_get_utf8`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L98)
- [`ui\terminal\vterm_keyboard_unichar`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L103)
- [`ui\terminal\vterm_screen_get_chars`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L128)
- [`ui\terminal\vterm_screen_get_text`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L129)
- [`ui\terminal\vterm_set_utf8`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L140)

<a id="example-capi_431c8368cb0a34c1"></a>
### Example: `ui\terminal\ic_char_is_digit`

Classify the one-byte character 7 as an ASCII digit.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_text_hash_extra_isocline\capi_431c8368cb0a34c1(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_s` | A readable one-byte character span beginning with ASCII 7. |
| `arg_len` | `1` — Byte length of the character span. |

Conditions of this example:

- The predicate expects exactly one byte for its ASCII digit class; it is not a general Unicode numeric-category query.
- The input is borrowed only for this call. No terminal initialization or line-read operation is needed.

The example check expects: `1`.

[Example and result check](../../docs/core_catalog/bindings/text_hash_extra_isocline.help.lmx)

<a id="purpose-screen"></a>
## Screen and output

- [`ui\terminal\ic_print`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L100)
- [`ui\terminal\ic_printf`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L101)
- [`ui\terminal\ic_println`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L102)
- [`ui\terminal\ic_term_flush`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L124)
- [`ui\terminal\ic_term_vwritef`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L132)
- [`ui\terminal\ic_term_write`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L133)
- [`ui\terminal\ic_term_writef`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L134)
- [`ui\terminal\ic_term_writeln`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L135)
- [`ui\terminal\ic_vprintf`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L136)
- [`ui\terminal\vterm_copy_cells`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L93)
- [`ui\terminal\vterm_input_write`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L99)
- [`ui\terminal\vterm_output_get_buffer_current`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L110)
- [`ui\terminal\vterm_output_get_buffer_remaining`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L111)
- [`ui\terminal\vterm_output_get_buffer_size`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L112)
- [`ui\terminal\vterm_output_read`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L113)
- [`ui\terminal\vterm_output_set_callback`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L114)
- [`ui\terminal\vterm_screen_flush_damage`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L124)
- [`ui\terminal\vterm_screen_get_cell`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L127)

<a id="example-capi_1c04d5e5b12cc7e6"></a>
### Example: `ui\terminal\vterm_input_write`

Feed the three ASCII bytes ABC to a new 2-by-4 virtual terminal and check that all three bytes were consumed.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_systems_libvterm\capi_1c04d5e5b12cc7e6(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_vt` | A valid VTerm created with two rows and four columns, with its state obtained and hard-reset so the cursor begins at row zero, column zero. |
| `arg_bytes` | A readable buffer containing the bytes A, B, C. |
| `arg_len` | `3` — Input byte count. |

Conditions of this example:

- Any installed parser/state callbacks complete synchronously and consume their supplied text; this fixture can use the library's normal state layer.
- The fixture owns the VTerm and frees it with vterm_free. The input buffer is borrowed only during the call.

The example check expects: `3`.

[Example and result check](../../docs/core_catalog/bindings/systems_libvterm.help.lmx)

<a id="purpose-input"></a>
## Input and events

- [`ui\terminal\vterm_keyboard_end_paste`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L100)
- [`ui\terminal\vterm_keyboard_key`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L101)
- [`ui\terminal\vterm_keyboard_start_paste`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L102)
- [`ui\terminal\vterm_mouse_button`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L104)
- [`ui\terminal\vterm_mouse_move`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L105)

<a id="purpose-cursor"></a>
## Cursor and movement

- [`ui\terminal\vterm_rect_move`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L120)
- [`ui\terminal\vterm_scroll_rect`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L138)
- [`ui\terminal\vterm_state_get_cursorpos`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L145)

<a id="purpose-session"></a>
## Terminal session and sizes

- [`ui\terminal\ic_async_stop`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L49)
- [`ui\terminal\ic_enable_auto_tab`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L66)
- [`ui\terminal\ic_enable_beep`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L67)
- [`ui\terminal\ic_enable_brace_insertion`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L68)
- [`ui\terminal\ic_enable_brace_matching`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L69)
- [`ui\terminal\ic_enable_completion_preview`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L71)
- [`ui\terminal\ic_enable_highlight`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L72)
- [`ui\terminal\ic_enable_hint`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L73)
- [`ui\terminal\ic_enable_inline_help`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L75)
- [`ui\terminal\ic_enable_multiline`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L76)
- [`ui\terminal\ic_enable_multiline_indent`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L77)
- [`ui\terminal\ic_free`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L78)
- [`ui\terminal\ic_get_continuation_prompt_marker`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L80)
- [`ui\terminal\ic_get_prompt_marker`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L81)
- [`ui\terminal\ic_has_completions`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L82)
- [`ui\terminal\ic_highlight`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L83)
- [`ui\terminal\ic_highlight_formatted`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L85)
- [`ui\terminal\ic_init_custom_alloc`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L90)
- [`ui\terminal\ic_istarts_with`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L93)
- [`ui\terminal\ic_malloc`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L94)
- [`ui\terminal\ic_set_default_completer`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L106) — Set the default completion handler.
- [`ui\terminal\ic_set_default_highlighter`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L107)
- [`ui\terminal\ic_set_insertion_braces`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L110)
- [`ui\terminal\ic_set_matching_braces`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L111)
- [`ui\terminal\ic_set_prompt_marker`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L112)
- [`ui\terminal\ic_set_tty_esc_delay`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L113)
- [`ui\terminal\ic_starts_with`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L114)
- [`ui\terminal\ic_stop_completing`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L115)
- [`ui\terminal\ic_strdup`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L116)
- [`ui\terminal\ic_term_bold`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L120)
- [`ui\terminal\ic_term_done`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L123)
- [`ui\terminal\ic_term_init`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L126)
- [`ui\terminal\ic_term_italic`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L127)
- [`ui\terminal\ic_term_reset`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L128)
- [`ui\terminal\ic_term_reverse`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L129)
- [`ui\terminal\ic_term_underline`](../../docs/core_catalog/catalog/text_hash_extra_isocline.lmx#L131)
- [`ui\terminal\vterm_build`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L88)
- [`ui\terminal\vterm_check_version`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L89)
- [`ui\terminal\vterm_free`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L94)
- [`ui\terminal\vterm_get_prop_type`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L96)
- [`ui\terminal\vterm_get_size`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L97)
- [`ui\terminal\vterm_new`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L106)
- [`ui\terminal\vterm_new_with_allocator`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L107)
- [`ui\terminal\vterm_obtain_screen`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L108)
- [`ui\terminal\vterm_obtain_state`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L109)
- [`ui\terminal\vterm_parser_get_cbdata`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L115)
- [`ui\terminal\vterm_parser_set_callbacks`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L116)
- [`ui\terminal\vterm_parser_set_emit_nul`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L117)
- [`ui\terminal\vterm_pos_cmp`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L118)
- [`ui\terminal\vterm_rect_contains`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L119)
- [`ui\terminal\vterm_screen_enable_altscreen`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L122)
- [`ui\terminal\vterm_screen_enable_reflow`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L123)
- [`ui\terminal\vterm_screen_get_cbdata`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L126)
- [`ui\terminal\vterm_screen_get_unrecognised_fbdata`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L130)
- [`ui\terminal\vterm_screen_is_eol`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L131)
- [`ui\terminal\vterm_screen_reset`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L132)
- [`ui\terminal\vterm_screen_set_callbacks`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L133)
- [`ui\terminal\vterm_screen_set_damage_merge`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L134)
- [`ui\terminal\vterm_screen_set_unrecognised_fallbacks`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L137)
- [`ui\terminal\vterm_set_size`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L139)
- [`ui\terminal\vterm_state_focus_in`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L142)
- [`ui\terminal\vterm_state_focus_out`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L143)
- [`ui\terminal\vterm_state_get_cbdata`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L144)
- [`ui\terminal\vterm_state_get_lineinfo`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L147)
- [`ui\terminal\vterm_state_get_unrecognised_fbdata`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L150)
- [`ui\terminal\vterm_state_reset`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L151)
- [`ui\terminal\vterm_state_send_selection`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L152)
- [`ui\terminal\vterm_state_set_bold_highbright`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L153)
- [`ui\terminal\vterm_state_set_callbacks`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L154)
- [`ui\terminal\vterm_state_set_selection_callbacks`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L157)
- [`ui\terminal\vterm_state_set_termprop`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L158)
- [`ui\terminal\vterm_state_set_unrecognised_fallbacks`](../../docs/core_catalog/catalog/systems_libvterm.lmx#L159)

[All operator groups](../operators.en.md)
