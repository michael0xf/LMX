# User interfaces

User interfaces — the microui, Nuklear, SDL 3 and tinyfiledialogs libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `ui`.

An interface combines windows, layout and widgets. Each frame receives input, builds the needed widgets and produces drawing commands; dialogs and clipboard operations connect it to the user’s environment.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| tinyfiledialogs | [Help](../../docs/core_catalog/bindings/extras_tinyfiledialogs.help.lmx) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L15358) | System dialogs for messages and file, folder and color selection. |
| microui | [Help](../../docs/core_catalog/bindings/graphics_microui.help.lmx) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L9) | Build immediate-mode UI command lists with explicit context and rectangle state. |
| Nuklear | [Help](../../docs/core_catalog/bindings/graphics_nuklear.help.lmx) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L1164) | Build immediate-mode interfaces with explicit contexts, input state and drawing commands; text helpers are also available. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/ui.lm2#L11650) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

## Related groups

- [Terminal](ui-terminal.en.md) — `ui\terminal`.
- [Windows](ui-window.en.md) — `ui\window`.

## Operations by purpose

| Section | Operations |
| --- | ---: |
| [Layout and sizing](ui--layout.en.md) | 57 |
| [Styles and colors](ui--styles.en.md) | 68 |
| [Text, fonts and editing](ui--text.en.md) | 162 |
| [Controls and widgets](ui--widgets.en.md) | 84 |
| [Drawing and draw lists](ui--drawing.en.md) | 154 |

## Contents

- [Contexts, buffers and diagnostics](#purpose-resources)
- [Windows, popups and focus](#purpose-windows)
- [Mouse, keyboard and input](#purpose-input)
- [Dialogs](#purpose-dialogs)
- [Clipboard](#purpose-clipboard)
- [Notification area](#purpose-tray)

<a id="purpose-resources"></a>
## Contexts, buffers and diagnostics

A context retains interface-frame state and working buffers.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `puserdata` | GetAssertionHandler writes the installed assertion handler’s data through this output pointer. |
| `ctx`, `data`, `size` | Mu_get_id reads size bytes from data and computes an ID using the current ID stack in ctx. |
| `items`, `len`, `id` | Mu_pool_get finds id in the len-element items array and returns its index or -1. |

Assertion-report, default-handler and platform-name queries take no arguments.

- [`ui\GetAssertionHandler`](../../docs/core_catalog/bindings/ui.lm2#L12003) — Get the current assertion handler.
- [`ui\GetAssertionReport`](../../docs/core_catalog/bindings/ui.lm2#L11827) — Get a list of all assertion failures.
- [`ui\GetDefaultAssertionHandler`](../../docs/core_catalog/bindings/ui.lm2#L11837)
- [`ui\GetPlatform`](../../docs/core_catalog/bindings/ui.lm2#L11842) — Get the name of the platform.
- [`ui\mu_get_id`](../../docs/core_catalog/bindings/ui.lm2#L251)
- [`ui\mu_pool_get`](../../docs/core_catalog/bindings/ui.lm2#L354)

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `url` | The address SDL_OpenURL passes to the system URL handler. |
| `data`, `func`, `file`, `line` | ReportAssertion takes the assertion record and its location: function, file and line number. |
| `ctx`, `arg1` (`ctx`) | The UI context for commands, the ID stack and frame completion. |
| `cmd`, `type`, `size`, `arg2` (`cmd`) | Mu_next_command updates cmd to the next command; mu_push_command reserves a command of the given type and byte size. Nk__next reads the current cmd and returns the next one. |
| `items`, `idx` | Mu_pool_update marks items[idx] as used in the current frame. |
| `data`, `size` | Mu_push_id reads size data bytes and pushes the computed ID onto the stack. |
| `arg1` (`b`), `arg2` (`b`), `arg1` (`buffer`) | The Nuklear buffer to clear, mark, append to, or query for memory and size. |
| `arg1` (`s`) | The output memory-status record filled by nk_buffer_info. |
| `type`, `memory`, `size`, `align` | Nk_buffer_push copies size input bytes from memory to the buffer side selected by type, using alignment align. Nk_buffer_mark records that side’s position. |
| `cmds`, `vertices`, `elements`, `arg5` (`config`) | Nk_convert fills initialized command, vertex and index buffers; config sets the vertex format and conversion parameters. |
| `arg1` (`id`), `arg1` (`ptr`) | Nk_handle_id/ptr constructs a handle from an input integer ID or pointer. |
| `key`, `len`, `seed` | Murmur hash reads len key bytes; seed is the initial hash value. |
| `x`, `y`, `xy` | Vec2 constructors take two coordinates or read them from a two-element xy array. |

- [`ui\OpenURL`](../../docs/core_catalog/bindings/ui.lm2#L12070) — Open a URL/URI in the browser or other appropriate external application.
- [`ui\ReportAssertion`](../../docs/core_catalog/bindings/ui.lm2#L11812)
- [`ui\mu_next_command`](../../docs/core_catalog/bindings/ui.lm2#L548)
- [`ui\mu_pool_update`](../../docs/core_catalog/bindings/ui.lm2#L268)
- [`ui\mu_pop_id`](../../docs/core_catalog/bindings/ui.lm2#L537)
- [`ui\mu_push_command`](../../docs/core_catalog/bindings/ui.lm2#L94)
- [`ui\mu_push_id`](../../docs/core_catalog/bindings/ui.lm2#L256)
- [`ui\mu_vec2`](../../docs/core_catalog/bindings/ui.lm2#L29)
- [`ui\nk__next`](../../docs/core_catalog/bindings/ui.lm2#L6202) — Returns draw command pointer pointing to the next command inside the draw command list
- [`ui\nk_buffer_clear`](../../docs/core_catalog/bindings/ui.lm2#L5816)
- [`ui\nk_buffer_info`](../../docs/core_catalog/bindings/ui.lm2#L6207)
- [`ui\nk_buffer_mark`](../../docs/core_catalog/bindings/ui.lm2#L2143)
- [`ui\nk_buffer_memory`](../../docs/core_catalog/bindings/ui.lm2#L5831)
- [`ui\nk_buffer_memory_const`](../../docs/core_catalog/bindings/ui.lm2#L5836)
- [`ui\nk_buffer_push`](../../docs/core_catalog/bindings/ui.lm2#L2419)
- [`ui\nk_buffer_total`](../../docs/core_catalog/bindings/ui.lm2#L5841)
- [`ui\nk_clear`](../../docs/core_catalog/bindings/ui.lm2#L5856) — Resets the context state at the end of the frame.
- [`ui\nk_convert`](../../docs/core_catalog/bindings/ui.lm2#L6350) — Converts all internal draw commands into vertex draw commands and fills three buffers with vertices, vertex draw commands and vertex indices.
- [`ui\nk_handle_id`](../../docs/core_catalog/bindings/ui.lm2#L1260)
- [`ui\nk_handle_ptr`](../../docs/core_catalog/bindings/ui.lm2#L5926)
- [`ui\nk_murmur_hash`](../../docs/core_catalog/bindings/ui.lm2#L1910)
- [`ui\nk_vec2`](../../docs/core_catalog/bindings/ui.lm2#L1236)
- [`ui\nk_vec2i`](../../docs/core_catalog/bindings/ui.lm2#L1326)
- [`ui\nk_vec2iv`](../../docs/core_catalog/bindings/ui.lm2#L6761)
- [`ui\nk_vec2v`](../../docs/core_catalog/bindings/ui.lm2#L6766)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `arg1` (`ctx`) | Storage for the UI context prepared by init. |
| `items`, `len`, `id` | Mu_pool_init selects an entry in the len-element items pool and assigns id to it. |
| `arg1` (`b`), `arg1` (`buffer`), `type` | The Nuklear buffer to initialize or reset; reset’s type selects the buffer side restored to its saved mark. |
| `arg2` (`a`), `size` (`initial_size`), `arg2` (`alloc`) | The allocator and initial buffer capacity in bytes; init_default uses the default allocator. |
| `memory` (`m`), `size`, `memory` | Fixed forms use the supplied size-byte memory; it must remain available while the buffer/context is used. |
| `arg3` (`font`), `arg4` (`font`), `arg2` (`font`) | The font description used to measure and display UI text. |
| `cmds`, `pool` | Init_custom takes existing command and UI-element storage buffers. |

ResetAssertionReport takes no arguments and clears the accumulated assertion report.

- [`ui\ResetAssertionReport`](../../docs/core_catalog/bindings/ui.lm2#L12078) — Clear the list of all assertion failures.
- [`ui\mu_init`](../../docs/core_catalog/bindings/ui.lm2#L512)
- [`ui\mu_pool_init`](../../docs/core_catalog/bindings/ui.lm2#L359)
- [`ui\nk_buffer_init`](../../docs/core_catalog/bindings/ui.lm2#L4833)
- [`ui\nk_buffer_init_default`](../../docs/core_catalog/bindings/ui.lm2#L5826)
- [`ui\nk_buffer_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L4855)
- [`ui\nk_buffer_reset`](../../docs/core_catalog/bindings/ui.lm2#L2148)
- [`ui\nk_init`](../../docs/core_catalog/bindings/ui.lm2#L6311)
- [`ui\nk_init_custom`](../../docs/core_catalog/bindings/ui.lm2#L6336) — Initializes a `nk_context` struct from two different either fixed or growing buffers.
- [`ui\nk_init_default`](../../docs/core_catalog/bindings/ui.lm2#L6222)
- [`ui\nk_init_fixed`](../../docs/core_catalog/bindings/ui.lm2#L5543)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `handler`, `userdata` | SDL takes a new assertion handler and data to pass to it. |
| `arg1` (`ctx`), `handle` | Nk_set_user_data stores handle in the Nuklear context for subsequent drawing commands. |

- [`ui\SetAssertionHandler`](../../docs/core_catalog/bindings/ui.lm2#L11672) — Set an application-defined assertion handler.
- [`ui\nk_set_user_data`](../../docs/core_catalog/bindings/ui.lm2#L3558) — Sets the currently passed userdata passed down into each draw command.

### Completion and release

Completion operations close an exchange or release resources owned by an object.

Arg1 is buffer b for nk_buffer_free or context ctx for nk_free. The corresponding function releases memory owned by that object.

- [`ui\nk_buffer_free`](../../docs/core_catalog/bindings/ui.lm2#L5821)
- [`ui\nk_free`](../../docs/core_catalog/bindings/ui.lm2#L5911) — Frees all memory allocated by nuklear; Not needed if context was initialized with `nk_init_fixed`.

<a id="purpose-windows"></a>
## Windows, popups and focus

A window or popup creates an interface region; focus selects the input recipient.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `arg1` (`ctx`) | The context in which a frame, window, group or popup is begun/ended. |
| `name`, `title`, `name` (`id`), `id` (`title`), `arg3` (`title`) | Name/id identifies a window or group; title supplies the displayed heading. In list_view_begin, adapter field id holds the list title. |
| `rect`, `opt`, `bounds`, `flags`, `arg3` (`flags`), `arg4` (`flags`), `arg2` (`type`), `bounds` (`rect`) | The rectangle supplies position and size; flags/opt select window/group properties. Popup_begin’s type selects the popup kind. |
| `cnt` | Mu_bring_to_front takes the container to raise above others. |
| `out` (`view`), `row_height`, `row_count`, `arg1` (`view`) | List_view_begin fills the visible-list description: row_height is row height and row_count the total number of rows. List_view_end finishes that view. |
| `state`, `cond` | State selects collapsed/expanded or shown/hidden. The *_if form applies it when cond is nonzero. |

- [`ui\mu_begin`](../../docs/core_catalog/bindings/ui.lm2#L472)
- [`ui\mu_begin_popup`](../../docs/core_catalog/bindings/ui.lm2#L582)
- [`ui\mu_begin_window_ex`](../../docs/core_catalog/bindings/ui.lm2#L373)
- [`ui\mu_bring_to_front`](../../docs/core_catalog/bindings/ui.lm2#L559)
- [`ui\mu_end`](../../docs/core_catalog/bindings/ui.lm2#L477)
- [`ui\mu_end_popup`](../../docs/core_catalog/bindings/ui.lm2#L487)
- [`ui\mu_end_window`](../../docs/core_catalog/bindings/ui.lm2#L497)
- [`ui\mu_open_popup`](../../docs/core_catalog/bindings/ui.lm2#L592)
- [`ui\nk__begin`](../../docs/core_catalog/bindings/ui.lm2#L5811) — Returns a draw command list iterator to iterate all draw commands accumulated over one frame.
- [`ui\nk_begin`](../../docs/core_catalog/bindings/ui.lm2#L5065)
- [`ui\nk_begin_titled`](../../docs/core_catalog/bindings/ui.lm2#L5051)
- [`ui\nk_end`](../../docs/core_catalog/bindings/ui.lm2#L6428)
- [`ui\nk_group_begin`](../../docs/core_catalog/bindings/ui.lm2#L4899) — Starts a new widget group.
- [`ui\nk_group_begin_titled`](../../docs/core_catalog/bindings/ui.lm2#L5107) — Starts a new widget group.
- [`ui\nk_group_end`](../../docs/core_catalog/bindings/ui.lm2#L5916)
- [`ui\nk_input_begin`](../../docs/core_catalog/bindings/ui.lm2#L5936) — Begins the input mirroring process by resetting text, scroll mouse, previous mouse position and movement as well as key state transitions.
- [`ui\nk_input_end`](../../docs/core_catalog/bindings/ui.lm2#L5941) — End the input mirroring process by resetting mouse grabbing state to ensure the mouse cursor is not grabbed indefinitely.
- [`ui\nk_list_view_begin`](../../docs/core_catalog/bindings/ui.lm2#L5559)
- [`ui\nk_list_view_end`](../../docs/core_catalog/bindings/ui.lm2#L5976)
- [`ui\nk_popup_begin`](../../docs/core_catalog/bindings/ui.lm2#L2619)
- [`ui\nk_popup_end`](../../docs/core_catalog/bindings/ui.lm2#L6006)
- [`ui\nk_style_hide_cursor`](../../docs/core_catalog/bindings/ui.lm2#L6051)
- [`ui\nk_style_item_hide`](../../docs/core_catalog/bindings/ui.lm2#L5682)
- [`ui\nk_style_show_cursor`](../../docs/core_catalog/bindings/ui.lm2#L6086)
- [`ui\nk_window_collapse`](../../docs/core_catalog/bindings/ui.lm2#L4618)
- [`ui\nk_window_collapse_if`](../../docs/core_catalog/bindings/ui.lm2#L4637)
- [`ui\nk_window_find`](../../docs/core_catalog/bindings/ui.lm2#L6544)
- [`ui\nk_window_show`](../../docs/core_catalog/bindings/ui.lm2#L4623)
- [`ui\nk_window_show_if`](../../docs/core_catalog/bindings/ui.lm2#L4642)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `ctx` | The current-window context for size, content-region, focus and activity queries. |
| `name` | The specific container or window name to query. |

- [`ui\mu_get_container`](../../docs/core_catalog/bindings/ui.lm2#L587)
- [`ui\mu_get_current_container`](../../docs/core_catalog/bindings/ui.lm2#L507)
- [`ui\nk_item_is_any_active`](../../docs/core_catalog/bindings/ui.lm2#L6433)
- [`ui\nk_window_get_content_region`](../../docs/core_catalog/bindings/ui.lm2#L6473)
- [`ui\nk_window_get_content_region_max`](../../docs/core_catalog/bindings/ui.lm2#L6478)
- [`ui\nk_window_get_content_region_min`](../../docs/core_catalog/bindings/ui.lm2#L6483)
- [`ui\nk_window_get_height`](../../docs/core_catalog/bindings/ui.lm2#L6493)
- [`ui\nk_window_get_width`](../../docs/core_catalog/bindings/ui.lm2#L6513)
- [`ui\nk_window_has_focus`](../../docs/core_catalog/bindings/ui.lm2#L6518)
- [`ui\nk_window_is_active`](../../docs/core_catalog/bindings/ui.lm2#L6549)
- [`ui\nk_window_is_any_hovered`](../../docs/core_catalog/bindings/ui.lm2#L6523)
- [`ui\nk_window_is_collapsed`](../../docs/core_catalog/bindings/ui.lm2#L6559)
- [`ui\nk_window_is_hidden`](../../docs/core_catalog/bindings/ui.lm2#L6564)
- [`ui\nk_window_is_hovered`](../../docs/core_catalog/bindings/ui.lm2#L6528)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `ctx` | The context whose focus is changed. |
| `id`, `name` | Mu_set_focus selects an item by id; nk_window_set_focus selects a window by name. |

- [`ui\mu_set_focus`](../../docs/core_catalog/bindings/ui.lm2#L432)
- [`ui\nk_window_set_focus`](../../docs/core_catalog/bindings/ui.lm2#L6569)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

| Arguments | Purpose and use |
| --- | --- |
| `arg1` (`ctx`), `ctx` | The context of the current popup or containing named windows. |
| `name` | The window name to close or query with is_closed. |

- [`ui\nk_popup_close`](../../docs/core_catalog/bindings/ui.lm2#L6001)
- [`ui\nk_window_close`](../../docs/core_catalog/bindings/ui.lm2#L6539)
- [`ui\nk_window_is_closed`](../../docs/core_catalog/bindings/ui.lm2#L6554)

<a id="purpose-input"></a>
## Mouse, keyboard and input

Feed input changes into the interface context before building widgets that depend on them.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `arg1` (`ctx`) | The context receiving keyboard and mouse events. |
| `key`, `btn`, `arg2` (`key`), `down` | Key/btn selects a key or button; nk_input_key’s down specifies press or release. Microui selects it through keydown/keyup/mousedown/mouseup. |
| `x`, `y` | Input coordinates of the new mouse position in UI space. |
| `arg2` (`c`), `arg2` (`unicode`) | One character of input: c is a char; unicode is an nk_rune code point. |
| `rect`, `arg1` (`i`), `arg2` (`id`), `arg3` (`rect`) | Queries take recorded input i, button id and rectangle rect. Mu_mouse_over checks its rect using ctx. |

- [`ui\mu_input_keydown`](../../docs/core_catalog/bindings/ui.lm2#L65)
- [`ui\mu_input_keyup`](../../docs/core_catalog/bindings/ui.lm2#L70)
- [`ui\mu_input_mousedown`](../../docs/core_catalog/bindings/ui.lm2#L125)
- [`ui\mu_input_mousemove`](../../docs/core_catalog/bindings/ui.lm2#L106)
- [`ui\mu_input_mouseup`](../../docs/core_catalog/bindings/ui.lm2#L130)
- [`ui\mu_mouse_over`](../../docs/core_catalog/bindings/ui.lm2#L181)
- [`ui\nk_input_char`](../../docs/core_catalog/bindings/ui.lm2#L1455) — Copies a single ASCII character into an internal text buffer
- [`ui\nk_input_key`](../../docs/core_catalog/bindings/ui.lm2#L2521) — Mirrors the state of a specific key to nuklear
- [`ui\nk_input_motion`](../../docs/core_catalog/bindings/ui.lm2#L1867) — Mirrors current mouse position to nuklear
- [`ui\nk_input_mouse_clicked`](../../docs/core_catalog/bindings/ui.lm2#L2496)
- [`ui\nk_input_unicode`](../../docs/core_catalog/bindings/ui.lm2#L3536) — Converts a unicode rune into UTF-8 and copies the result into an internal text buffer.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `arg1` (`i`) | The recorded Nuklear input state read by the queries. |
| `arg2` (`id`), `arg2` (`key`) | Id selects a mouse button; key selects a key. Pressed/released checks a state transition, while down checks the current press. |

- [`ui\nk_input_has_mouse_click`](../../docs/core_catalog/bindings/ui.lm2#L2092)
- [`ui\nk_input_is_key_down`](../../docs/core_catalog/bindings/ui.lm2#L2097)
- [`ui\nk_input_is_key_pressed`](../../docs/core_catalog/bindings/ui.lm2#L2102)
- [`ui\nk_input_is_key_released`](../../docs/core_catalog/bindings/ui.lm2#L2107)
- [`ui\nk_input_is_mouse_down`](../../docs/core_catalog/bindings/ui.lm2#L2112)
- [`ui\nk_input_is_mouse_moved`](../../docs/core_catalog/bindings/ui.lm2#L5946)
- [`ui\nk_input_is_mouse_pressed`](../../docs/core_catalog/bindings/ui.lm2#L2117)
- [`ui\nk_input_is_mouse_released`](../../docs/core_catalog/bindings/ui.lm2#L2122)

<a id="purpose-dialogs"></a>
## Dialogs

A dialog receives labels, selection options and an initial value; its result reflects the user’s choice.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `type`, `callback`, `userdata`, `props` | An SDL file dialog takes type/properties and a callback receiving selected paths and userdata. |
| `window`, `filters`, `nfilters`, `default_location`, `allow_many` | Window is the parent window; filters/nfilters supplies a filter list; default_location is the initial path; allow_many permits multiple files/folders. |
| `messageboxdata`, `buttonid`, `flags`, `title`, `message` | An SDL message box takes a complete description or flags/title/message. Buttonid is the output ID of the chosen button. |
| `aTitle`, `aMessage`, `aDefaultInput`, `aDialogType`, `aIconType`, `aDefaultButton` | Tinyfiledialogs takes a title, message, dialog/icon kind and default button or input text. |
| `aDefaultPathAndOrFile`, `aNumOfFilterPatterns`, `aFilterPatterns`, `aSingleFilterDescription`, `aAllowMultipleSelects`, `aDefaultPath` | The initial path, file-pattern array with its element count and description; aAllowMultipleSelects enables multiple selection. |
| `aDefaultHexRGB`, `aDefaultRGB`, `aoResultRGB` | The initial color is a #RRGGBB string or three RGB bytes; aoResultRGB receives the three selected RGB bytes. |
| `aMbcsString`, `aUtf16string`, `aUtf8string` | The input string in the encoding named by the conversion function. The function returns the converted string. |

- [`ui\ShowFileDialogWithProperties`](../../docs/core_catalog/bindings/ui.lm2#L11734) — Create and launch a file dialog with the specified properties.
- [`ui\ShowMessageBox`](../../docs/core_catalog/bindings/ui.lm2#L11962) — Create a modal message box.
- [`ui\ShowOpenFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L11720)
- [`ui\ShowOpenFolderDialog`](../../docs/core_catalog/bindings/ui.lm2#L11687)
- [`ui\ShowSaveFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L11703)
- [`ui\ShowSimpleMessageBox`](../../docs/core_catalog/bindings/ui.lm2#L11748) — Display a simple modal message box.
- [`ui\tinyfd_beep`](../../docs/core_catalog/bindings/ui.lm2#L15569)
- [`ui\tinyfd_colorChooser`](../../docs/core_catalog/bindings/ui.lm2#L15440)
- [`ui\tinyfd_colorChooserW`](../../docs/core_catalog/bindings/ui.lm2#L15445)
- [`ui\tinyfd_inputBox`](../../docs/core_catalog/bindings/ui.lm2#L15509)
- [`ui\tinyfd_inputBoxW`](../../docs/core_catalog/bindings/ui.lm2#L15514)
- [`ui\tinyfd_mbcsTo16`](../../docs/core_catalog/bindings/ui.lm2#L15476)
- [`ui\tinyfd_mbcsTo8`](../../docs/core_catalog/bindings/ui.lm2#L15481)
- [`ui\tinyfd_messageBox`](../../docs/core_catalog/bindings/ui.lm2#L15421)
- [`ui\tinyfd_messageBoxW`](../../docs/core_catalog/bindings/ui.lm2#L15426)
- [`ui\tinyfd_notifyPopup`](../../docs/core_catalog/bindings/ui.lm2#L15526)
- [`ui\tinyfd_notifyPopupW`](../../docs/core_catalog/bindings/ui.lm2#L15531)
- [`ui\tinyfd_openFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L15401)
- [`ui\tinyfd_openFileDialogW`](../../docs/core_catalog/bindings/ui.lm2#L15406)
- [`ui\tinyfd_saveFileDialog`](../../docs/core_catalog/bindings/ui.lm2#L15380)
- [`ui\tinyfd_saveFileDialogW`](../../docs/core_catalog/bindings/ui.lm2#L15385)
- [`ui\tinyfd_selectFolderDialog`](../../docs/core_catalog/bindings/ui.lm2#L15492)
- [`ui\tinyfd_selectFolderDialogW`](../../docs/core_catalog/bindings/ui.lm2#L15497)
- [`ui\tinyfd_utf16to8`](../../docs/core_catalog/bindings/ui.lm2#L15541)
- [`ui\tinyfd_utf16toMbcs`](../../docs/core_catalog/bindings/ui.lm2#L15546)
- [`ui\tinyfd_utf8to16`](../../docs/core_catalog/bindings/ui.lm2#L15556)
- [`ui\tinyfd_utf8toMbcs`](../../docs/core_catalog/bindings/ui.lm2#L15561)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

ACharVariableName or aIntVariableName names the tinyfiledialogs string or integer global to query.

- [`ui\tinyfd_getGlobalChar`](../../docs/core_catalog/bindings/ui.lm2#L15456)
- [`ui\tinyfd_getGlobalInt`](../../docs/core_catalog/bindings/ui.lm2#L15466)

<a id="example-capi_5ac89950768b6cae"></a>
#### Example: `ui\tinyfd_getGlobalInt`

Reject an unknown integer configuration key.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: ui\tinyfiledialogs\prepared\tinyfd_getGlobalInt(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `aIntVariableName` | NUL-terminated string "lmx_unknown_option"; it is not one of the recognized global names. |

The example check expects: `-1`.

[LMX example](../../docs/core_catalog/bindings/extras_tinyfiledialogs.help.lmx#L45) · [LMX test](../../docs/core_catalog/bindings/extras_tinyfiledialogs.help.lmx#L61)


### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

AIntVariableName names a tinyfiledialogs integer global; aValue is the new value.

- [`ui\tinyfd_setGlobalInt`](../../docs/core_catalog/bindings/ui.lm2#L15365)

<a id="purpose-clipboard"></a>
## Clipboard

Operations transfer data between the application and the system clipboard.

| Arguments | Purpose and use |
| --- | --- |
| `mime_type`, `size` | Mime_type selects the data format; GetClipboardData returns a buffer and writes its byte length through size. |
| `callback`, `cleanup`, `userdata` | Callback supplies data on request; cleanup releases application-owned resources; both receive userdata. |
| `num_mime_types`, `mime_types` | For SetClipboardData these are the input format list and element count. For GetClipboardMimeTypes, num_mime_types is the returned list’s output length. |
| `text` | The input text placed in the clipboard or primary selection. |

- [`ui\ClearClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L11822) — Clear the clipboard data.
- [`ui\GetClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L11983) — Get the data from the clipboard for a given mime type.
- [`ui\GetClipboardMimeTypes`](../../docs/core_catalog/bindings/ui.lm2#L11993) — Retrieve the list of mime types available in the clipboard.
- [`ui\GetClipboardText`](../../docs/core_catalog/bindings/ui.lm2#L11832) — Get UTF-8 text from the clipboard.
- [`ui\GetPrimarySelectionText`](../../docs/core_catalog/bindings/ui.lm2#L11847) — Get UTF-8 text from the primary selection.
- [`ui\HasClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L11972) — Query whether there is data in the clipboard for the provided mime type.
- [`ui\HasClipboardText`](../../docs/core_catalog/bindings/ui.lm2#L11852) — Query whether the clipboard exists and contains a non-empty text string.
- [`ui\HasPrimarySelectionText`](../../docs/core_catalog/bindings/ui.lm2#L11857) — Query whether the primary selection exists and contains a non-empty text string.
- [`ui\SetClipboardData`](../../docs/core_catalog/bindings/ui.lm2#L11660) — Offer clipboard data to the OS.
- [`ui\SetClipboardText`](../../docs/core_catalog/bindings/ui.lm2#L12013) — Put UTF-8 text into the clipboard.
- [`ui\SetPrimarySelectionText`](../../docs/core_catalog/bindings/ui.lm2#L12018) — Put UTF-8 text into the primary selection.

<a id="purpose-tray"></a>
## Notification area

An icon and menu connect the application with the desktop notification area.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `entry` | The system tray-menu entry to activate or remove. |
| `menu`, `pos`, `label`, `flags` | Menu is the new entry’s destination; pos is its insertion index, with -1 appending. Label is UTF-8 text or NULL for a separator; flags selects entry kind and state. |

- [`ui\ClickTrayEntry`](../../docs/core_catalog/bindings/ui.lm2#L11868) — Simulate a click on a tray entry.
- [`ui\InsertTrayEntryAt`](../../docs/core_catalog/bindings/ui.lm2#L11785) — Insert a tray entry at a given position.
- [`ui\RemoveTrayEntry`](../../docs/core_catalog/bindings/ui.lm2#L11903) — Removes a tray entry.
- [`ui\UpdateTrays`](../../docs/core_catalog/bindings/ui.lm2#L12080)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

| Arguments | Purpose and use |
| --- | --- |
| `icon`, `tooltip` | The image and tooltip for a new system-tray icon. |
| `tray`, `entry` | Tray owns the root menu; entry owns the new submenu. |

- [`ui\CreateTray`](../../docs/core_catalog/bindings/ui.lm2#L11925) — Create an icon to be placed in the operating system's tray, or equivalent.
- [`ui\CreateTrayMenu`](../../docs/core_catalog/bindings/ui.lm2#L12028) — Create a menu for a system tray.
- [`ui\CreateTraySubmenu`](../../docs/core_catalog/bindings/ui.lm2#L11873) — Create a submenu for a system tray entry.

### Completion and release

Completion operations close an exchange or release resources owned by an object.

Tray is the system-tray icon; DestroyTray releases it together with its menus and entries.

- [`ui\DestroyTray`](../../docs/core_catalog/bindings/ui.lm2#L12033) — Destroys a tray object.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `menu`, `entry`, `tray` | The object whose label, state, parent or nested menu is queried. |
| `count` | The output entry count of the array returned by GetTrayEntries. |

- [`ui\GetTrayEntries`](../../docs/core_catalog/bindings/ui.lm2#L11951)
- [`ui\GetTrayEntryChecked`](../../docs/core_catalog/bindings/ui.lm2#L11878) — Gets whether or not an entry is checked.
- [`ui\GetTrayEntryEnabled`](../../docs/core_catalog/bindings/ui.lm2#L11883) — Gets whether or not an entry is enabled.
- [`ui\GetTrayEntryLabel`](../../docs/core_catalog/bindings/ui.lm2#L11888) — Gets the label of an entry.
- [`ui\GetTrayEntryParent`](../../docs/core_catalog/bindings/ui.lm2#L11893) — Gets the menu containing a certain tray entry.
- [`ui\GetTrayMenu`](../../docs/core_catalog/bindings/ui.lm2#L12038) — Gets a previously created tray menu.
- [`ui\GetTrayMenuParentEntry`](../../docs/core_catalog/bindings/ui.lm2#L11935) — Gets the entry for which the menu is a submenu, if the current menu is a submenu.
- [`ui\GetTrayMenuParentTray`](../../docs/core_catalog/bindings/ui.lm2#L11940) — Gets the tray for which this menu is the first-level menu, if the current menu isn't a submenu.
- [`ui\GetTraySubmenu`](../../docs/core_catalog/bindings/ui.lm2#L11898) — Gets a previously created tray entry submenu.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `entry`, `checked`, `enabled`, `label` | Entry is a tray-menu entry; setters assign its checked state, enabled state or label. |
| `callback`, `userdata` | The entry-activation handler and data passed to it. |
| `tray`, `icon`, `tooltip` | Tray is the icon to modify; icon replaces its image and tooltip its hint text. |

- [`ui\SetTrayEntryCallback`](../../docs/core_catalog/bindings/ui.lm2#L11798) — Sets a callback to be invoked when the entry is selected.
- [`ui\SetTrayEntryChecked`](../../docs/core_catalog/bindings/ui.lm2#L11760) — Sets whether or not an entry is checked.
- [`ui\SetTrayEntryEnabled`](../../docs/core_catalog/bindings/ui.lm2#L11771) — Sets whether or not an entry is enabled.
- [`ui\SetTrayEntryLabel`](../../docs/core_catalog/bindings/ui.lm2#L11914) — Sets the label of an entry.
- [`ui\SetTrayIcon`](../../docs/core_catalog/bindings/ui.lm2#L12049) — Updates the system tray icon's icon.
- [`ui\SetTrayTooltip`](../../docs/core_catalog/bindings/ui.lm2#L12060) — Updates the system tray icon's tooltip.

[All operator groups](../operators.en.md)
