# User interfaces

User interfaces — the microui, Nuklear, SDL 3 and tinyfiledialogs libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `ui`.

An interface combines windows, layout and widgets. Each frame receives input, builds the needed widgets and produces drawing commands; dialogs and clipboard operations connect it to the user’s environment.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| tinyfiledialogs | [Help](../../docs/core_catalog/bindings/extras_tinyfiledialogs.help.lmx) | [Adapters](../../docs/core_catalog/bindings/extras_tinyfiledialogs.lm3) | System dialogs for messages and file, folder and color selection. |
| microui | [Help](../../docs/core_catalog/bindings/graphics_microui.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_microui.lm3) | Build immediate-mode UI command lists with explicit context and rectangle state. |
| Nuklear | [Help](../../docs/core_catalog/bindings/graphics_nuklear.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_nuklear.lm3) | Build immediate-mode interfaces with explicit contexts, input state and drawing commands; text helpers are also available. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`ui\SDL_GetAssertionHandler`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46366) — Get the current assertion handler.
- [`ui\SDL_GetAssertionReport`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46378) — Get a list of all assertion failures.
- [`ui\SDL_GetDefaultAssertionHandler`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47006)
- [`ui\SDL_GetPlatform`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48982) — Get the name of the platform.
- [`ui\mu_get_id`](../../docs/core_catalog/bindings/graphics_microui.lm3#L903)
- [`ui\mu_pool_get`](../../docs/core_catalog/bindings/graphics_microui.lm3#L1199)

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

- [`ui\SDL_OpenURL`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52214) — Open a URL/URI in the browser or other appropriate external application.
- [`ui\SDL_ReportAssertion`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53572)
- [`ui\mu_next_command`](../../docs/core_catalog/bindings/graphics_microui.lm3#L1157)
- [`ui\mu_pool_update`](../../docs/core_catalog/bindings/graphics_microui.lm3#L1229)
- [`ui\mu_pop_id`](../../docs/core_catalog/bindings/graphics_microui.lm3#L1255)
- [`ui\mu_push_command`](../../docs/core_catalog/bindings/graphics_microui.lm3#L1280)
- [`ui\mu_push_id`](../../docs/core_catalog/bindings/graphics_microui.lm3#L1294)
- [`ui\mu_vec2`](../../docs/core_catalog/bindings/graphics_microui.lm3#L1427)
- [`ui\nk__next`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L5204) — Returns draw command pointer pointing to the next command inside the draw command list
- [`ui\nk_buffer_clear`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L5248)
- [`ui\nk_buffer_info`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L5272)
- [`ui\nk_buffer_mark`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L5325)
- [`ui\nk_buffer_memory`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L5338)
- [`ui\nk_buffer_memory_const`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L5350)
- [`ui\nk_buffer_push`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L5362)
- [`ui\nk_buffer_total`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L5391)
- [`ui\nk_clear`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L5969) — Resets the context state at the end of the frame.
- [`ui\nk_convert`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L6835) — Converts all internal draw commands into vertex draw commands and fills three buffers with vertices, vertex draw commands and vertex indices.
- [`ui\nk_handle_id`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L7993)
- [`ui\nk_handle_ptr`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8005)
- [`ui\nk_murmur_hash`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L9714)
- [`ui\nk_vec2`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12552)
- [`ui\nk_vec2i`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12565)
- [`ui\nk_vec2iv`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12578)
- [`ui\nk_vec2v`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12590)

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

- [`ui\SDL_ResetAssertionReport`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41821) — Clear the list of all assertion failures.
- [`ui\mu_init`](../../docs/core_catalog/bindings/graphics_microui.lm3#L931)
- [`ui\mu_pool_init`](../../docs/core_catalog/bindings/graphics_microui.lm3#L1214)
- [`ui\nk_buffer_init`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L5285)
- [`ui\nk_buffer_init_default`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L5299)
- [`ui\nk_buffer_init_fixed`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L5311)
- [`ui\nk_buffer_reset`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L5378)
- [`ui\nk_init`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8249)
- [`ui\nk_init_custom`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8263) — Initializes a `nk_context` struct from two different either fixed or growing buffers.
- [`ui\nk_init_default`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8278)
- [`ui\nk_init_fixed`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8291)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `handler`, `userdata` | SDL takes a new assertion handler and data to pass to it. |
| `arg1` (`ctx`), `handle` | Nk_set_user_data stores handle in the Nuklear context for subsequent drawing commands. |

- [`ui\SDL_SetAssertionHandler`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53996) — Set an application-defined assertion handler.
- [`ui\nk_set_user_data`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L10681) — Sets the currently passed userdata passed down into each draw command.

### Completion and release

Completion operations close an exchange or release resources owned by an object.

Arg1 is buffer b for nk_buffer_free or context ctx for nk_free. The corresponding function releases memory owned by that object.

- [`ui\nk_buffer_free`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L5260)
- [`ui\nk_free`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L7856) — Frees all memory allocated by nuklear; Not needed if context was initialized with `nk_init_fixed`.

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

- [`ui\mu_begin`](../../docs/core_catalog/bindings/graphics_microui.lm3#L576)
- [`ui\mu_begin_popup`](../../docs/core_catalog/bindings/graphics_microui.lm3#L602)
- [`ui\mu_begin_window_ex`](../../docs/core_catalog/bindings/graphics_microui.lm3#L629)
- [`ui\mu_bring_to_front`](../../docs/core_catalog/bindings/graphics_microui.lm3#L644)
- [`ui\mu_end`](../../docs/core_catalog/bindings/graphics_microui.lm3#L806)
- [`ui\mu_end_popup`](../../docs/core_catalog/bindings/graphics_microui.lm3#L830)
- [`ui\mu_end_window`](../../docs/core_catalog/bindings/graphics_microui.lm3#L854)
- [`ui\mu_open_popup`](../../docs/core_catalog/bindings/graphics_microui.lm3#L1186)
- [`ui\nk__begin`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L5112) — Returns a draw command list iterator to iterate all draw commands accumulated over one frame.
- [`ui\nk_begin`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L5217)
- [`ui\nk_begin_titled`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L5232)
- [`ui\nk_end`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L7393)
- [`ui\nk_group_begin`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L7879) — Starts a new widget group.
- [`ui\nk_group_begin_titled`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L7893) — Starts a new widget group.
- [`ui\nk_group_end`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L7908)
- [`ui\nk_input_begin`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8319) — Begins the input mirroring process by resetting text, scroll mouse, previous mouse position and movement as well as key state transitions.
- [`ui\nk_input_end`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8360) — End the input mirroring process by resetting mouse grabbing state to ensure the mouse cursor is not grabbed indefinitely.
- [`ui\nk_list_view_begin`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L9419)
- [`ui\nk_list_view_end`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L9436)
- [`ui\nk_popup_begin`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L9883)
- [`ui\nk_popup_end`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L9911)
- [`ui\nk_style_hide_cursor`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11515)
- [`ui\nk_style_item_hide`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11539)
- [`ui\nk_style_show_cursor`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L11782)
- [`ui\nk_window_collapse`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12751)
- [`ui\nk_window_collapse_if`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12765)
- [`ui\nk_window_find`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12780)
- [`ui\nk_window_show`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L13096)
- [`ui\nk_window_show_if`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L13110)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `ctx` | The current-window context for size, content-region, focus and activity queries. |
| `name` | The specific container or window name to query. |

- [`ui\mu_get_container`](../../docs/core_catalog/bindings/graphics_microui.lm3#L878)
- [`ui\mu_get_current_container`](../../docs/core_catalog/bindings/graphics_microui.lm3#L891)
- [`ui\nk_item_is_any_active`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8713)
- [`ui\nk_window_get_content_region`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12817)
- [`ui\nk_window_get_content_region_max`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12829)
- [`ui\nk_window_get_content_region_min`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12841)
- [`ui\nk_window_get_height`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12865)
- [`ui\nk_window_get_width`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12927)
- [`ui\nk_window_has_focus`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12939)
- [`ui\nk_window_is_active`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12951)
- [`ui\nk_window_is_any_hovered`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12964)
- [`ui\nk_window_is_collapsed`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12989)
- [`ui\nk_window_is_hidden`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L13002)
- [`ui\nk_window_is_hovered`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L13015)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `ctx` | The context whose focus is changed. |
| `id`, `name` | Mu_set_focus selects an item by id; nk_window_set_focus selects a window by name. |

- [`ui\mu_set_focus`](../../docs/core_catalog/bindings/graphics_microui.lm3#L1336)
- [`ui\nk_window_set_focus`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L13041)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

| Arguments | Purpose and use |
| --- | --- |
| `arg1` (`ctx`), `ctx` | The context of the current popup or containing named windows. |
| `name` | The window name to close or query with is_closed. |

- [`ui\nk_popup_close`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L9899)
- [`ui\nk_window_close`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12738)
- [`ui\nk_window_is_closed`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L12976)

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

- [`ui\mu_input_keydown`](../../docs/core_catalog/bindings/graphics_microui.lm3#L943)
- [`ui\mu_input_keyup`](../../docs/core_catalog/bindings/graphics_microui.lm3#L956)
- [`ui\mu_input_mousedown`](../../docs/core_catalog/bindings/graphics_microui.lm3#L969)
- [`ui\mu_input_mousemove`](../../docs/core_catalog/bindings/graphics_microui.lm3#L984)
- [`ui\mu_input_mouseup`](../../docs/core_catalog/bindings/graphics_microui.lm3#L998)
- [`ui\mu_mouse_over`](../../docs/core_catalog/bindings/graphics_microui.lm3#L1144)
- [`ui\nk_input_char`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8347) — Copies a single ASCII character into an internal text buffer
- [`ui\nk_input_key`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8645) — Mirrors the state of a specific key to nuklear
- [`ui\nk_input_motion`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8659) — Mirrors current mouse position to nuklear
- [`ui\nk_input_mouse_clicked`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8673)
- [`ui\nk_input_unicode`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8700) — Converts a unicode rune into UTF-8 and copies the result into an internal text buffer.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `arg1` (`i`) | The recorded Nuklear input state read by the queries. |
| `arg2` (`id`), `arg2` (`key`) | Id selects a mouse button; key selects a key. Pressed/released checks a state transition, while down checks the current press. |

- [`ui\nk_input_has_mouse_click`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8385)
- [`ui\nk_input_is_key_down`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8441)
- [`ui\nk_input_is_key_pressed`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8454)
- [`ui\nk_input_is_key_released`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8467)
- [`ui\nk_input_is_mouse_down`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8509)
- [`ui\nk_input_is_mouse_moved`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8594)
- [`ui\nk_input_is_mouse_pressed`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8606)
- [`ui\nk_input_is_mouse_released`](../../docs/core_catalog/bindings/graphics_nuklear.lm3#L8632)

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

- [`ui\SDL_ShowFileDialogWithProperties`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55841) — Create and launch a file dialog with the specified properties.
- [`ui\SDL_ShowMessageBox`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55856) — Create a modal message box.
- [`ui\SDL_ShowOpenFileDialog`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55869)
- [`ui\SDL_ShowOpenFolderDialog`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55887)
- [`ui\SDL_ShowSaveFileDialog`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55903)
- [`ui\SDL_ShowSimpleMessageBox`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55920) — Display a simple modal message box.
- [`ui\tinyfd_beep`](../../docs/core_catalog/bindings/extras_tinyfiledialogs.lm3#L217)
- [`ui\tinyfd_colorChooser`](../../docs/core_catalog/bindings/extras_tinyfiledialogs.lm3#L224)
- [`ui\tinyfd_colorChooserW`](../../docs/core_catalog/bindings/extras_tinyfiledialogs.lm3#L239)
- [`ui\tinyfd_inputBox`](../../docs/core_catalog/bindings/extras_tinyfiledialogs.lm3#L278)
- [`ui\tinyfd_inputBoxW`](../../docs/core_catalog/bindings/extras_tinyfiledialogs.lm3#L292)
- [`ui\tinyfd_mbcsTo16`](../../docs/core_catalog/bindings/extras_tinyfiledialogs.lm3#L306)
- [`ui\tinyfd_mbcsTo8`](../../docs/core_catalog/bindings/extras_tinyfiledialogs.lm3#L318)
- [`ui\tinyfd_messageBox`](../../docs/core_catalog/bindings/extras_tinyfiledialogs.lm3#L330)
- [`ui\tinyfd_messageBoxW`](../../docs/core_catalog/bindings/extras_tinyfiledialogs.lm3#L346)
- [`ui\tinyfd_notifyPopup`](../../docs/core_catalog/bindings/extras_tinyfiledialogs.lm3#L362)
- [`ui\tinyfd_notifyPopupW`](../../docs/core_catalog/bindings/extras_tinyfiledialogs.lm3#L376)
- [`ui\tinyfd_openFileDialog`](../../docs/core_catalog/bindings/extras_tinyfiledialogs.lm3#L390)
- [`ui\tinyfd_openFileDialogW`](../../docs/core_catalog/bindings/extras_tinyfiledialogs.lm3#L407)
- [`ui\tinyfd_saveFileDialog`](../../docs/core_catalog/bindings/extras_tinyfiledialogs.lm3#L424)
- [`ui\tinyfd_saveFileDialogW`](../../docs/core_catalog/bindings/extras_tinyfiledialogs.lm3#L440)
- [`ui\tinyfd_selectFolderDialog`](../../docs/core_catalog/bindings/extras_tinyfiledialogs.lm3#L456)
- [`ui\tinyfd_selectFolderDialogW`](../../docs/core_catalog/bindings/extras_tinyfiledialogs.lm3#L469)
- [`ui\tinyfd_utf16to8`](../../docs/core_catalog/bindings/extras_tinyfiledialogs.lm3#L495)
- [`ui\tinyfd_utf16toMbcs`](../../docs/core_catalog/bindings/extras_tinyfiledialogs.lm3#L507)
- [`ui\tinyfd_utf8to16`](../../docs/core_catalog/bindings/extras_tinyfiledialogs.lm3#L519)
- [`ui\tinyfd_utf8toMbcs`](../../docs/core_catalog/bindings/extras_tinyfiledialogs.lm3#L531)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

ACharVariableName or aIntVariableName names the tinyfiledialogs string or integer global to query.

- [`ui\tinyfd_getGlobalChar`](../../docs/core_catalog/bindings/extras_tinyfiledialogs.lm3#L254)
- [`ui\tinyfd_getGlobalInt`](../../docs/core_catalog/bindings/extras_tinyfiledialogs.lm3#L266)

<a id="example-capi_5ac89950768b6cae"></a>
#### Example: `ui\tinyfd_getGlobalInt`

Reject an unknown integer configuration key.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_extras_tinyfiledialogs\capi_5ac89950768b6cae(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `aIntVariableName` | NUL-terminated string "lmx_unknown_option"; it is not one of the recognized global names. |

The example check expects: `-1`.

[LMX example](../../docs/core_catalog/bindings/extras_tinyfiledialogs.help.lmx#L43) · [LMX test](../../docs/core_catalog/bindings/extras_tinyfiledialogs.help.lmx#L60)


### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

AIntVariableName names a tinyfiledialogs integer global; aValue is the new value.

- [`ui\tinyfd_setGlobalInt`](../../docs/core_catalog/bindings/extras_tinyfiledialogs.lm3#L482)

<a id="purpose-clipboard"></a>
## Clipboard

Operations transfer data between the application and the system clipboard.

| Arguments | Purpose and use |
| --- | --- |
| `mime_type`, `size` | Mime_type selects the data format; GetClipboardData returns a buffer and writes its byte length through size. |
| `callback`, `cleanup`, `userdata` | Callback supplies data on request; cleanup releases application-owned resources; both receive userdata. |
| `num_mime_types`, `mime_types` | For SetClipboardData these are the input format list and element count. For GetClipboardMimeTypes, num_mime_types is the returned list’s output length. |
| `text` | The input text placed in the clipboard or primary selection. |

- [`ui\SDL_ClearClipboardData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44099) — Clear the clipboard data.
- [`ui\SDL_GetClipboardData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46810) — Get the data from the clipboard for a given mime type.
- [`ui\SDL_GetClipboardMimeTypes`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46823) — Retrieve the list of mime types available in the clipboard.
- [`ui\SDL_GetClipboardText`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46835) — Get UTF-8 text from the clipboard.
- [`ui\SDL_GetPrimarySelectionText`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49056) — Get UTF-8 text from the primary selection.
- [`ui\SDL_HasClipboardData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50868) — Query whether there is data in the clipboard for the provided mime type.
- [`ui\SDL_HasClipboardText`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50880) — Query whether the clipboard exists and contains a non-empty text string.
- [`ui\SDL_HasPrimarySelectionText`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51016) — Query whether the primary selection exists and contains a non-empty text string.
- [`ui\SDL_SetClipboardData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54185) — Offer clipboard data to the OS.
- [`ui\SDL_SetClipboardText`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54201) — Put UTF-8 text into the clipboard.
- [`ui\SDL_SetPrimarySelectionText`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54879) — Put UTF-8 text into the primary selection.

<a id="purpose-tray"></a>
## Notification area

An icon and menu connect the application with the desktop notification area.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `entry` | The system tray-menu entry to activate or remove. |
| `menu`, `pos`, `label`, `flags` | Menu is the new entry’s destination; pos is its insertion index, with -1 appending. Label is UTF-8 text or NULL for a separator; flags selects entry kind and state. |

- [`ui\SDL_ClickTrayEntry`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44162) — Simulate a click on a tray entry.
- [`ui\SDL_InsertTrayEntryAt`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51282) — Insert a tray entry at a given position.
- [`ui\SDL_RemoveTrayEntry`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53150) — Removes a tray entry.
- [`ui\SDL_UpdateTrays`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41884)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

| Arguments | Purpose and use |
| --- | --- |
| `icon`, `tooltip` | The image and tooltip for a new system-tray icon. |
| `tray`, `entry` | Tray owns the root menu; entry owns the new submenu. |

- [`ui\SDL_CreateTray`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45081) — Create an icon to be placed in the operating system's tray, or equivalent.
- [`ui\SDL_CreateTrayMenu`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45094) — Create a menu for a system tray.
- [`ui\SDL_CreateTraySubmenu`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45106) — Create a submenu for a system tray entry.

### Completion and release

Completion operations close an exchange or release resources owned by an object.

Tray is the system-tray icon; DestroyTray releases it together with its menus and entries.

- [`ui\SDL_DestroyTray`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45427) — Destroys a tray object.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `menu`, `entry`, `tray` | The object whose label, state, parent or nested menu is queried. |
| `count` | The output entry count of the array returned by GetTrayEntries. |

- [`ui\SDL_GetTrayEntries`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50245)
- [`ui\SDL_GetTrayEntryChecked`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50258) — Gets whether or not an entry is checked.
- [`ui\SDL_GetTrayEntryEnabled`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50270) — Gets whether or not an entry is enabled.
- [`ui\SDL_GetTrayEntryLabel`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50282) — Gets the label of an entry.
- [`ui\SDL_GetTrayEntryParent`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50294) — Gets the menu containing a certain tray entry.
- [`ui\SDL_GetTrayMenu`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50306) — Gets a previously created tray menu.
- [`ui\SDL_GetTrayMenuParentEntry`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50318) — Gets the entry for which the menu is a submenu, if the current menu is a submenu.
- [`ui\SDL_GetTrayMenuParentTray`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50330) — Gets the tray for which this menu is the first-level menu, if the current menu isn't a submenu.
- [`ui\SDL_GetTraySubmenu`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50342) — Gets a previously created tray entry submenu.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `entry`, `checked`, `enabled`, `label` | Entry is a tray-menu entry; setters assign its checked state, enabled state or label. |
| `callback`, `userdata` | The entry-activation handler and data passed to it. |
| `tray`, `icon`, `tooltip` | Tray is the icon to modify; icon replaces its image and tooltip its hint text. |

- [`ui\SDL_SetTrayEntryCallback`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55314) — Sets a callback to be invoked when the entry is selected.
- [`ui\SDL_SetTrayEntryChecked`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55328) — Sets whether or not an entry is checked.
- [`ui\SDL_SetTrayEntryEnabled`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55341) — Sets whether or not an entry is enabled.
- [`ui\SDL_SetTrayEntryLabel`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55354) — Sets the label of an entry.
- [`ui\SDL_SetTrayIcon`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55367) — Updates the system tray icon's icon.
- [`ui\SDL_SetTrayTooltip`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55380) — Updates the system tray icon's tooltip.

[All operator groups](../operators.en.md)
