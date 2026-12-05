# Terminal

Terminal — the Isocline and libvterm libraries.

[All operator groups](../operators.en.md)

Group: `ui\terminal`.

A terminal combines a byte stream, screen cells and keyboard events. A line editor adds history and completion; a terminal emulator parses input and reports screen changes through callbacks.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libvterm | [Help](../../docs/core_catalog/bindings/systems_libvterm.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_libvterm.lm3) | A virtual-terminal parser consumes byte sequences without requiring a real terminal window. |
| Isocline | [Help](../../docs/core_catalog/bindings/text_hash_extra_isocline.help.lmx) | [Adapters](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3) | Interactive line editing exposes small character predicates for completion and syntax classification. |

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

The editor retains the current line and history; completion proposes continuations.

### Operations on working state

The following methods operate on the selected family’s state and data.

- `ui\terminal\ic_add_completion`
- `ui\terminal\ic_add_completion_ex`
- `ui\terminal\ic_add_completion_prim`
- `ui\terminal\ic_add_completions`
- `ui\terminal\ic_complete_filename`
- `ui\terminal\ic_complete_qword`
- `ui\terminal\ic_complete_qword_ex`
- `ui\terminal\ic_complete_word`
- `ui\terminal\ic_completion_arg`
- `ui\terminal\ic_completion_input`
- `ui\terminal\ic_history_add`
- `ui\terminal\ic_history_clear`
- `ui\terminal\ic_history_remove_last`
- `ui\terminal\ic_match_any_token`
- `ui\terminal\ic_readline` — Read input from the user using rich editing abilities.
- `ui\terminal\ic_readline_ex`

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

- `ui\terminal\ic_enable_history_duplicates`
- `ui\terminal\ic_set_hint_delay`
- `ui\terminal\ic_set_history`

<a id="purpose-styles"></a>
## Colors and attributes

Attributes define color and appearance for output characters or screen cells.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

- `ui\terminal\ic_enable_color`
- `ui\terminal\vterm_screen_set_default_colors` — Similar to vterm_state_set_default_colors(), but also resets colours in the screen buffer(s)
- `ui\terminal\vterm_state_set_default_colors`
- `ui\terminal\vterm_state_set_palette_color`

### Completion and release

Completion operations close an exchange or release resources owned by an object.

- `ui\terminal\ic_style_close`

### Operations on working state

The following methods operate on the selected family’s state and data.

- `ui\terminal\ic_style_def` — Define or redefine a style.
- `ui\terminal\ic_style_open`
- `ui\terminal\ic_term_color_ansi`
- `ui\terminal\ic_term_color_rgb`
- `ui\terminal\ic_term_style`
- `ui\terminal\vterm_color_indexed` — Construct a new VTermColor instance representing an indexed color with the given index.
- `ui\terminal\vterm_color_rgb` — Constructs a new VTermColor instance representing the given RGB values.
- `ui\terminal\vterm_screen_convert_color_to_rgb` — Same as vterm_state_convert_color_to_rgb(), but takes a `screen` instead of a `state` instance.
- `ui\terminal\vterm_state_convert_color_to_rgb` — Makes sure that the given color `col` is indeed an RGB colour.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

- `ui\terminal\ic_term_get_color_bits`
- `ui\terminal\vterm_color_is_equal`
- `ui\terminal\vterm_get_attr_type`
- `ui\terminal\vterm_screen_get_attrs_extent`
- `ui\terminal\vterm_state_get_default_colors`
- `ui\terminal\vterm_state_get_palette_color`
- `ui\terminal\vterm_state_get_penattr`

<a id="purpose-text"></a>
## Text and characters

Character operations distinguish bytes, code points and character properties.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

- `ui\terminal\ic_char_is_digit`
- `ui\terminal\ic_char_is_filename_letter`
- `ui\terminal\ic_char_is_hexdigit`
- `ui\terminal\ic_char_is_idletter`
- `ui\terminal\ic_char_is_letter`
- `ui\terminal\ic_char_is_nonseparator`
- `ui\terminal\ic_char_is_nonwhite`
- `ui\terminal\ic_char_is_separator`
- `ui\terminal\ic_char_is_white`
- `ui\terminal\ic_is_token`
- `ui\terminal\vterm_get_utf8`
- `ui\terminal\vterm_screen_get_chars`
- `ui\terminal\vterm_screen_get_text`

<a id="example-capi_431c8368cb0a34c1"></a>
#### Example: `ui\terminal\ic_char_is_digit`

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

[LMX example](../../docs/core_catalog/bindings/text_hash_extra_isocline.help.lmx#L49) · [LMX test](../../docs/core_catalog/bindings/text_hash_extra_isocline.help.lmx#L66)


### Operations on working state

The following methods operate on the selected family’s state and data.

- `ui\terminal\ic_match_token`
- `ui\terminal\ic_next_char`
- `ui\terminal\ic_prev_char`
- `ui\terminal\vterm_keyboard_unichar`

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

- `ui\terminal\vterm_set_utf8`

<a id="purpose-screen"></a>
## Screen and output

Screen state retains cells and damaged regions for application rendering.

### Operations on working state

The following methods operate on the selected family’s state and data.

- `ui\terminal\ic_print`
- `ui\terminal\ic_printf`
- `ui\terminal\ic_println`
- `ui\terminal\ic_term_flush`
- `ui\terminal\ic_term_vwritef`
- `ui\terminal\ic_term_write`
- `ui\terminal\ic_term_writef`
- `ui\terminal\ic_term_writeln`
- `ui\terminal\ic_vprintf`
- `ui\terminal\vterm_copy_cells`
- `ui\terminal\vterm_input_write`
- `ui\terminal\vterm_output_read`
- `ui\terminal\vterm_screen_flush_damage`

<a id="example-capi_1c04d5e5b12cc7e6"></a>
#### Example: `ui\terminal\vterm_input_write`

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

[LMX example](../../docs/core_catalog/bindings/systems_libvterm.help.lmx#L58) · [LMX test](../../docs/core_catalog/bindings/systems_libvterm.help.lmx#L85)


### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

- `ui\terminal\vterm_output_get_buffer_current`
- `ui\terminal\vterm_output_get_buffer_remaining`
- `ui\terminal\vterm_output_get_buffer_size`
- `ui\terminal\vterm_screen_get_cell`

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

- `ui\terminal\vterm_output_set_callback`

<a id="purpose-input"></a>
## Input and events

The input stream is parsed into keys, events and control sequences.

- `ui\terminal\vterm_keyboard_end_paste`
- `ui\terminal\vterm_keyboard_key`
- `ui\terminal\vterm_keyboard_start_paste`
- `ui\terminal\vterm_mouse_button`
- `ui\terminal\vterm_mouse_move`

<a id="purpose-cursor"></a>
## Cursor and movement

The cursor defines the current position; movement operations respect line or screen dimensions.

- `ui\terminal\vterm_rect_move`
- `ui\terminal\vterm_scroll_rect`
- `ui\terminal\vterm_state_get_cursorpos`

<a id="purpose-session"></a>
## Terminal session and sizes

A session connects streams, screen dimensions and handling callbacks.

### Operations on working state

The following methods operate on the selected family’s state and data.

- `ui\terminal\ic_async_stop`
- `ui\terminal\ic_highlight`
- `ui\terminal\ic_highlight_formatted`
- `ui\terminal\ic_istarts_with`
- `ui\terminal\ic_starts_with`
- `ui\terminal\ic_stop_completing`
- `ui\terminal\ic_strdup`
- `ui\terminal\ic_term_bold`
- `ui\terminal\ic_term_done`
- `ui\terminal\ic_term_italic`
- `ui\terminal\ic_term_reverse`
- `ui\terminal\ic_term_underline`
- `ui\terminal\vterm_build`
- `ui\terminal\vterm_obtain_screen`
- `ui\terminal\vterm_obtain_state`
- `ui\terminal\vterm_pos_cmp`
- `ui\terminal\vterm_rect_contains`
- `ui\terminal\vterm_state_focus_in`
- `ui\terminal\vterm_state_focus_out`
- `ui\terminal\vterm_state_send_selection`

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

- `ui\terminal\ic_enable_auto_tab`
- `ui\terminal\ic_enable_beep`
- `ui\terminal\ic_enable_brace_insertion`
- `ui\terminal\ic_enable_brace_matching`
- `ui\terminal\ic_enable_completion_preview`
- `ui\terminal\ic_enable_highlight`
- `ui\terminal\ic_enable_hint`
- `ui\terminal\ic_enable_inline_help`
- `ui\terminal\ic_enable_multiline`
- `ui\terminal\ic_enable_multiline_indent`
- `ui\terminal\ic_set_default_completer` — Set the default completion handler.
- `ui\terminal\ic_set_default_highlighter`
- `ui\terminal\ic_set_insertion_braces`
- `ui\terminal\ic_set_matching_braces`
- `ui\terminal\ic_set_prompt_marker`
- `ui\terminal\ic_set_tty_esc_delay`
- `ui\terminal\vterm_parser_set_callbacks`
- `ui\terminal\vterm_parser_set_emit_nul`
- `ui\terminal\vterm_screen_enable_altscreen`
- `ui\terminal\vterm_screen_enable_reflow`
- `ui\terminal\vterm_screen_set_callbacks`
- `ui\terminal\vterm_screen_set_damage_merge`
- `ui\terminal\vterm_screen_set_unrecognised_fallbacks`
- `ui\terminal\vterm_state_set_bold_highbright`
- `ui\terminal\vterm_state_set_callbacks`
- `ui\terminal\vterm_state_set_selection_callbacks`
- `ui\terminal\vterm_state_set_termprop`
- `ui\terminal\vterm_state_set_unrecognised_fallbacks`

### Completion and release

Completion operations close an exchange or release resources owned by an object.

- `ui\terminal\ic_free`
- `ui\terminal\vterm_free`

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

- `ui\terminal\ic_get_continuation_prompt_marker`
- `ui\terminal\ic_get_prompt_marker`
- `ui\terminal\ic_has_completions`
- `ui\terminal\vterm_check_version`
- `ui\terminal\vterm_get_prop_type`
- `ui\terminal\vterm_get_size`
- `ui\terminal\vterm_parser_get_cbdata`
- `ui\terminal\vterm_screen_get_cbdata`
- `ui\terminal\vterm_screen_get_unrecognised_fbdata`
- `ui\terminal\vterm_screen_is_eol`
- `ui\terminal\vterm_set_size`
- `ui\terminal\vterm_state_get_cbdata`
- `ui\terminal\vterm_state_get_lineinfo`
- `ui\terminal\vterm_state_get_unrecognised_fbdata`

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

- `ui\terminal\ic_init_custom_alloc`
- `ui\terminal\ic_malloc`
- `ui\terminal\ic_term_init`
- `ui\terminal\ic_term_reset`
- `ui\terminal\vterm_new`
- `ui\terminal\vterm_new_with_allocator`
- `ui\terminal\vterm_screen_reset`
- `ui\terminal\vterm_state_reset`

[All operator groups](../operators.en.md)
