# Terminal

Terminal — the Isocline and libvterm libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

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

| Arguments | Purpose and use |
| --- | --- |
| `cenv` | The current completion environment. Completion_arg returns the data supplied when registering the completer. |
| `completion`, `display`, `help`, `prefix`, `completions` | Completion is inserted text; display/help supplies its label and explanation. Completions is a NULL-terminated string array; prefix filters candidates or supplies the text being completed. |
| `delete_before`, `delete_after` | Byte counts removed before and after the cursor before inserting completion. |
| `dir_separator`, `roots`, `extensions` | Filename completion takes semicolon-separated directory and extension lists. Dir_separator is appended after a completed directory; 0 disables appending. |
| `fun`, `is_word_char`, `escape_char`, `quote_chars` | Fun completes the selected word; is_word_char defines its boundaries. Qword_ex also supplies the escape character and quotes for user-entered text. |
| `cursor` | The output cursor byte position in the original text returned by completion_input. |
| `entry`, `prompt_text` | Entry is appended to history; prompt_text is the prompt before the line being read. |
| `completer`, `completer_arg`, `highlighter`, `highlighter_arg` | Completion and highlighting handlers for one readline_ex call, with their associated data. |
| `s`, `pos`, `is_token_char`, `tokens` | The input string and token byte position. Is_token_char defines permitted characters; tokens is a NULL-terminated list of strings to test. |

- [`ui\terminal\ic_add_completion`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L746)
- [`ui\terminal\ic_add_completion_ex`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L759)
- [`ui\terminal\ic_add_completion_prim`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L774)
- [`ui\terminal\ic_add_completions`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L791)
- [`ui\terminal\ic_complete_filename`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L933)
- [`ui\terminal\ic_complete_qword`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L949)
- [`ui\terminal\ic_complete_qword_ex`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L964)
- [`ui\terminal\ic_complete_word`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L981)
- [`ui\terminal\ic_completion_arg`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L996)
- [`ui\terminal\ic_completion_input`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1008)
- [`ui\terminal\ic_history_add`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1240)
- [`ui\terminal\ic_history_clear`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L703)
- [`ui\terminal\ic_history_remove_last`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L708)
- [`ui\terminal\ic_match_any_token`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1305)
- [`ui\terminal\ic_readline`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1398) — Read input from the user using rich editing abilities.
- [`ui\terminal\ic_readline_ex`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1410)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `enable` | Permits duplicate history entries. |
| `fname`, `max_entries` | The history file and entry limit; fname = NULL disables disk persistence, while max_entries = -1 selects the default limit. |
| `delay_ms` | The delay before showing a hint, in milliseconds. |

- [`ui\terminal\ic_enable_history_duplicates`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1117)
- [`ui\terminal\ic_set_hint_delay`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1452)
- [`ui\terminal\ic_set_history`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1464)

<a id="purpose-styles"></a>
## Colors and attributes

Attributes define color and appearance for output characters or screen cells.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `enable` | Enables or disables isocline color output. |
| `screen`, `default_fg`, `default_bg`, `state` | The VTerm screen/state and input default foreground/background colors. |
| `index`, `col` | The palette index and new VTermColor for that entry. |

- [`ui\terminal\ic_enable_color`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1069)
- [`ui\terminal\vterm_screen_set_default_colors`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1258) — Similar to vterm_state_set_default_colors(), but also resets colours in the screen buffer(s)
- [`ui\terminal\vterm_state_set_default_colors`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1513)
- [`ui\terminal\vterm_state_set_palette_color`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1527)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

No arguments. Closes the style region opened by ic_style_open and restores the preceding style.

- [`ui\terminal\ic_style_close`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L713)

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `style_name`, `fmt`, `style` | Style_def binds a name to a style description; style_open applies a description to an output region, and term_style to subsequent terminal output. |
| `foreground`, `color` | Foreground selects text or background; color is an ANSI index or 0xRRGGBB value in the matching function. |
| `col`, `idx`, `red`, `green`, `blue` | Color_indexed/rgb writes VTermColor to col from idx or input RGB components from 0 to 255. |
| `screen`, `state` | Convert_color_to_rgb uses this screen/state palette and replaces col with its RGB value. |

- [`ui\terminal\ic_style_def`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1564) — Define or redefine a style.
- [`ui\terminal\ic_style_open`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1577)
- [`ui\terminal\ic_term_color_ansi`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1601)
- [`ui\terminal\ic_term_color_rgb`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1614)
- [`ui\terminal\ic_term_style`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1651)
- [`ui\terminal\vterm_color_indexed`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L662) — Construct a new VTermColor instance representing an indexed color with the given index.
- [`ui\terminal\vterm_color_rgb`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L688) — Constructs a new VTermColor instance representing the given RGB values.
- [`ui\terminal\vterm_screen_convert_color_to_rgb`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1071) — Same as vterm_state_convert_color_to_rgb(), but takes a `screen` instead of a `state` instance.
- [`ui\terminal\vterm_state_convert_color_to_rgb`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1330) — Makes sure that the given color `col` is indeed an RGB colour.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `a`, `b`, `attr` | Two input colors to compare, or an attribute ID whose type/value is queried. |
| `screen`, `extent`, `pos`, `attrs` | Get_attrs_extent finds a region around cell pos with matching attrs and writes its rectangle to extent. |
| `state`, `default_fg`, `default_bg`, `index`, `col`, `val` | State selects terminal state; outputs receive default colors, the palette color at index, or attribute value val. |

Ic_term_get_color_bits takes no arguments and returns the terminal’s supported color depth.

- [`ui\terminal\ic_term_get_color_bits`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L728)
- [`ui\terminal\vterm_color_is_equal`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L675)
- [`ui\terminal\vterm_get_attr_type`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L730)
- [`ui\terminal\vterm_screen_get_attrs_extent`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1122)
- [`ui\terminal\vterm_state_get_default_colors`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1392)
- [`ui\terminal\vterm_state_get_palette_color`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1419)
- [`ui\terminal\vterm_state_get_penattr`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1433)

<a id="purpose-text"></a>
## Text and characters

Character operations distinguish bytes, code points and character properties.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `s`, `len` | Char_is_* tests the class of one UTF-8 character supplied as s and byte length len. |
| `s`, `pos`, `is_token_char` | Is_token identifies a token at byte position pos in s, using is_token_char to define its boundaries. |
| `vt` | The terminal whose UTF-8 mode is queried. |
| `screen`, `chars`, `len`, `rect`, `str` | Code points or UTF-8 are extracted from the screen rectangle into chars or str. Len is capacity in uint32_t elements for chars and bytes for str; the result reports required length. No terminating NUL is appended. |

- [`ui\terminal\ic_char_is_digit`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L816)
- [`ui\terminal\ic_char_is_filename_letter`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L829)
- [`ui\terminal\ic_char_is_hexdigit`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L842)
- [`ui\terminal\ic_char_is_idletter`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L855)
- [`ui\terminal\ic_char_is_letter`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L868)
- [`ui\terminal\ic_char_is_nonseparator`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L881)
- [`ui\terminal\ic_char_is_nonwhite`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L894)
- [`ui\terminal\ic_char_is_separator`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L907)
- [`ui\terminal\ic_char_is_white`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L920)
- [`ui\terminal\ic_is_token`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1266)
- [`ui\terminal\vterm_get_utf8`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L768)
- [`ui\terminal\vterm_screen_get_chars`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1163)
- [`ui\terminal\vterm_screen_get_text`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1178)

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

| Arguments | Purpose and use |
| --- | --- |
| `s`, `pos` | Input UTF-8 text and a byte position. Next/prev_char returns the next/previous code point’s byte position. |
| `is_token_char`, `token` | Match_token checks token equality using boundaries defined by is_token_char. |
| `vt`, `c`, `mod` | Keyboard_unichar sends entered code point c to the terminal with modifier mask mod. |

- [`ui\terminal\ic_match_token`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1320)
- [`ui\terminal\ic_next_char`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1335)
- [`ui\terminal\ic_prev_char`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1348)
- [`ui\terminal\vterm_keyboard_unichar`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L832)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

Vt selects the terminal; is_utf8 enables or disables UTF-8 parsing of incoming text.

- [`ui\terminal\vterm_set_utf8`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1317)

<a id="purpose-screen"></a>
## Screen and output

Screen state retains cells and damaged regions for application rendering.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `s`, `fmt`, `varargs`, `args` | Input text, or a format and matching values, to output. |
| `vt`, `bytes`, `len`, `buffer` | Input_write reads len incoming terminal-stream bytes. Output_read writes up to len buffered terminal-response bytes into buffer. |
| `dest`, `src`, `copycell`, `user` | Input destination/source rectangles; copycell copies individual cells and receives user. |
| `screen` | Flush_damage reports accumulated screen changes to the registered handler. |

- [`ui\terminal\ic_print`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1361)
- [`ui\terminal\ic_printf`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1373)
- [`ui\terminal\ic_println`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1386)
- [`ui\terminal\ic_term_flush`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L723)
- [`ui\terminal\ic_term_vwritef`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1675)
- [`ui\terminal\ic_term_write`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1688)
- [`ui\terminal\ic_term_writef`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1700)
- [`ui\terminal\ic_term_writeln`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1713)
- [`ui\terminal\ic_vprintf`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1725)
- [`ui\terminal\vterm_copy_cells`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L703)
- [`ui\terminal\vterm_input_write`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L780)
- [`ui\terminal\vterm_output_read`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L964)
- [`ui\terminal\vterm_screen_flush_damage`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1110)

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

| Arguments | Purpose and use |
| --- | --- |
| `vt` | The terminal whose output-buffer used, free or total byte capacity is queried. |
| `screen`, `pos`, `cell` | Get_cell reads screen cell pos and writes its description to cell. |

- [`ui\terminal\vterm_output_get_buffer_current`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L928)
- [`ui\terminal\vterm_output_get_buffer_remaining`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L940)
- [`ui\terminal\vterm_output_get_buffer_size`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L952)
- [`ui\terminal\vterm_screen_get_cell`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1149)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `vt` | The terminal whose output bytes are delivered to the handler. |
| `func`, `user` | The callback receives output bytes, their length and user instead of buffering those bytes for output_read. |

- [`ui\terminal\vterm_output_set_callback`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L978)

<a id="purpose-input"></a>
## Input and events

The input stream is parsed into keys, events and control sequences.

| Arguments | Purpose and use |
| --- | --- |
| `vt` | The terminal receiving keys, mouse motion or paste boundaries. |
| `key`, `mod` | The VTermKey and modifier mask. |
| `button`, `pressed` | The mouse-button number and new state: true is pressed; false is released. |
| `row`, `col` | The input mouse position in terminal-cell rows and columns. |

- [`ui\terminal\vterm_keyboard_end_paste`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L794)
- [`ui\terminal\vterm_keyboard_key`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L806)
- [`ui\terminal\vterm_keyboard_start_paste`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L820)
- [`ui\terminal\vterm_mouse_button`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L846)
- [`ui\terminal\vterm_mouse_move`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L861)

<a id="purpose-cursor"></a>
## Cursor and movement

The cursor defines the current position; movement operations respect line or screen dimensions.

| Arguments | Purpose and use |
| --- | --- |
| `rect`, `row_delta`, `col_delta` | Rect_move updates the rectangle by adding row and column offsets. |
| `downward`, `rightward`, `moverect`, `eraserect`, `user` | Scroll_rect moves rect contents by the given rows/columns. Moverect moves retained content; eraserect clears the exposed area; both receive user. |
| `state`, `cursorpos` | Get_cursorpos writes state’s current cursor position to cursorpos. |

- [`ui\terminal\vterm_rect_move`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1057)
- [`ui\terminal\vterm_scroll_rect`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1286)
- [`ui\terminal\vterm_state_get_cursorpos`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1379)

<a id="purpose-session"></a>
## Terminal session and sizes

A session connects streams, screen dimensions and handling callbacks.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `henv`, `pos`, `count`, `style` | The highlighting environment and input span starting at byte position pos. A nonnegative count supplies its byte length; style describes the span’s formatting. |
| `input`, `formatted` | Formatted contains the same input text with style markup added. Removing markup must recover the original text. |
| `s`, `prefix` | The input string and prefix to test; strdup creates a copy of s. |
| `cenv` | Stop_completing checks whether enough candidates have been found and the search should finish. |
| `enable` | Enables or disables terminal bold, italic, reverse or underline styling. |
| `builder`, `vt` | Builder describes a new VTerm; obtain_screen/state retrieves the screen or state of an existing vt. |
| `a`, `b`, `r`, `p` | Input positions to compare, or rectangle r and position p for a containment test. |
| `state`, `mask`, `frag` | State receives focus notifications or sends a selection. Mask selects the selection kind; frag holds bytes and first/last-fragment flags. |

- [`ui\terminal\ic_async_stop`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L805)
- [`ui\terminal\ic_highlight`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1211)
- [`ui\terminal\ic_highlight_formatted`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1226)
- [`ui\terminal\ic_istarts_with`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1280)
- [`ui\terminal\ic_starts_with`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1527)
- [`ui\terminal\ic_stop_completing`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1540)
- [`ui\terminal\ic_strdup`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1552)
- [`ui\terminal\ic_term_bold`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1589)
- [`ui\terminal\ic_term_done`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L718)
- [`ui\terminal\ic_term_italic`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1627)
- [`ui\terminal\ic_term_reverse`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1639)
- [`ui\terminal\ic_term_underline`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1663)
- [`ui\terminal\vterm_build`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L650)
- [`ui\terminal\vterm_obtain_screen`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L904)
- [`ui\terminal\vterm_obtain_state`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L916)
- [`ui\terminal\vterm_pos_cmp`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1031)
- [`ui\terminal\vterm_rect_contains`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1044)
- [`ui\terminal\vterm_state_focus_in`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1343)
- [`ui\terminal\vterm_state_focus_out`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1355)
- [`ui\terminal\vterm_state_send_selection`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1472)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `enable` | Enables the named isocline setting: completion, hints, multiline input, highlighting or bracket behavior. |
| `completer`, `arg`, `highlighter` | The default completion/highlighting handler and its call data. |
| `brace_pairs`, `prompt_marker`, `continuation_prompt_marker` | A string of bracket pairs, or markers for initial and continuation prompt lines. |
| `initial_delay_ms`, `followup_delay_ms` | Escape-sequence read delays in milliseconds: waiting after ESC and between subsequent bytes. |
| `vt`, `callbacks`, `user`, `screen`, `fallbacks`, `state` | The VTerm object and its callback table; fallbacks handles unrecognized sequences. User is passed to the selected handlers. |
| `emit`, `altscreen`, `reflow`, `bold_is_highbright` | Emit passes NUL to the parser handler; altscreen enables the alternate screen, reflow rewraps lines on resizing, and bold_is_highbright uses bright colors for bold text. |
| `size` | VTermDamageSize selects how screen-change reports are merged: cells, rows or larger regions. |
| `buffer`, `buflen` | The selection-transfer work buffer and its byte capacity. |
| `prop`, `val` | Set_termprop takes a property ID and an input value of the matching type. |

- [`ui\terminal\ic_enable_auto_tab`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1021)
- [`ui\terminal\ic_enable_beep`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1033)
- [`ui\terminal\ic_enable_brace_insertion`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1045)
- [`ui\terminal\ic_enable_brace_matching`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1057)
- [`ui\terminal\ic_enable_completion_preview`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1081)
- [`ui\terminal\ic_enable_highlight`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1093)
- [`ui\terminal\ic_enable_hint`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1105)
- [`ui\terminal\ic_enable_inline_help`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1129)
- [`ui\terminal\ic_enable_multiline`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1141)
- [`ui\terminal\ic_enable_multiline_indent`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1153)
- [`ui\terminal\ic_set_default_completer`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1426) — Set the default completion handler.
- [`ui\terminal\ic_set_default_highlighter`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1439)
- [`ui\terminal\ic_set_insertion_braces`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1477)
- [`ui\terminal\ic_set_matching_braces`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1489)
- [`ui\terminal\ic_set_prompt_marker`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1501)
- [`ui\terminal\ic_set_tty_esc_delay`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1514)
- [`ui\terminal\vterm_parser_set_callbacks`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1004)
- [`ui\terminal\vterm_parser_set_emit_nul`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1018)
- [`ui\terminal\vterm_screen_enable_altscreen`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1084)
- [`ui\terminal\vterm_screen_enable_reflow`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1097)
- [`ui\terminal\vterm_screen_set_callbacks`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1231)
- [`ui\terminal\vterm_screen_set_damage_merge`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1245)
- [`ui\terminal\vterm_screen_set_unrecognised_fallbacks`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1272)
- [`ui\terminal\vterm_state_set_bold_highbright`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1486)
- [`ui\terminal\vterm_state_set_callbacks`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1499)
- [`ui\terminal\vterm_state_set_selection_callbacks`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1541)
- [`ui\terminal\vterm_state_set_termprop`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1557)
- [`ui\terminal\vterm_state_set_unrecognised_fallbacks`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1571)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

P is isocline-allocated memory for ic_free. Vt is the terminal to release with vterm_free.

- [`ui\terminal\ic_free`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1165)
- [`ui\terminal\vterm_free`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L718)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `cenv` | The completion environment; Has_completions reports whether candidates were added. |
| `major`, `minor` | The libvterm header version to check against the linked library. |
| `prop` | The VTerm property ID whose value type is queried. |
| `vt`, `screen`, `state` | The object whose size, callback data or line information is queried. |
| `rowsp`, `colsp`, `rows`, `cols` | Get_size writes row/column counts through rowsp/colsp; set_size takes new rows/cols values. |
| `pos`, `row` | The cell position for is_eol or row index for get_lineinfo. |

- [`ui\terminal\ic_get_continuation_prompt_marker`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1177)
- [`ui\terminal\ic_get_prompt_marker`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1188)
- [`ui\terminal\ic_has_completions`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1199)
- [`ui\terminal\vterm_check_version`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L640)
- [`ui\terminal\vterm_get_prop_type`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L742)
- [`ui\terminal\vterm_get_size`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L754)
- [`ui\terminal\vterm_parser_get_cbdata`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L992)
- [`ui\terminal\vterm_screen_get_cbdata`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1137)
- [`ui\terminal\vterm_screen_get_unrecognised_fbdata`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1193)
- [`ui\terminal\vterm_screen_is_eol`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1205)
- [`ui\terminal\vterm_set_size`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1303)
- [`ui\terminal\vterm_state_get_cbdata`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1367)
- [`ui\terminal\vterm_state_get_lineinfo`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1406)
- [`ui\terminal\vterm_state_get_unrecognised_fbdata`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1447)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

| Arguments | Purpose and use |
| --- | --- |
| `_malloc`, `_realloc`, `_free` | The custom isocline allocator functions. |
| `sz` | The requested allocation size in bytes. |
| `rows`, `cols`, `funcs`, `allocdata` | The new terminal’s row/column dimensions; funcs and allocdata supply its custom allocator. |
| `screen`, `hard`, `state` | The object to reset; nonzero hard selects a full reset, while zero selects a soft reset. |

Ic_term_init/reset take no arguments and initialize/reset terminal presentation.

- [`ui\terminal\ic_init_custom_alloc`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1252)
- [`ui\terminal\ic_malloc`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L1293)
- [`ui\terminal\ic_term_init`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L734)
- [`ui\terminal\ic_term_reset`](../../docs/core_catalog/bindings/text_hash_extra_isocline.lm3#L739)
- [`ui\terminal\vterm_new`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L876)
- [`ui\terminal\vterm_new_with_allocator`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L889)
- [`ui\terminal\vterm_screen_reset`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1218)
- [`ui\terminal\vterm_state_reset`](../../docs/core_catalog/bindings/systems_libvterm.lm3#L1459)

[All operator groups](../operators.en.md)
