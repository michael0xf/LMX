# User interfaces

User interfaces — the microui, Nuklear, SDL 3 and tinyfiledialogs libraries.

[All operator groups](../operators.en.md)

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

- `ui\SDL_GetAssertionHandler` — Get the current assertion handler.
- `ui\SDL_GetAssertionReport` — Get a list of all assertion failures.
- `ui\SDL_GetDefaultAssertionHandler`
- `ui\SDL_GetPlatform` — Get the name of the platform.
- `ui\mu_get_id`
- `ui\mu_pool_get`

### Operations on working state

The following methods operate on the selected family’s state and data.

- `ui\SDL_OpenURL` — Open a URL/URI in the browser or other appropriate external application.
- `ui\SDL_ReportAssertion`
- `ui\mu_next_command`
- `ui\mu_pool_update`
- `ui\mu_pop_id`
- `ui\mu_push_command`
- `ui\mu_push_id`
- `ui\mu_vec2`
- `ui\nk__next` — Returns draw command pointer pointing to the next command inside the draw command list
- `ui\nk_buffer_clear`
- `ui\nk_buffer_info`
- `ui\nk_buffer_mark`
- `ui\nk_buffer_memory`
- `ui\nk_buffer_memory_const`
- `ui\nk_buffer_push`
- `ui\nk_buffer_total`
- `ui\nk_clear` — Resets the context state at the end of the frame.
- `ui\nk_convert` — Converts all internal draw commands into vertex draw commands and fills three buffers with vertices, vertex draw commands and vertex indices.
- `ui\nk_handle_id`
- `ui\nk_handle_ptr`
- `ui\nk_murmur_hash`
- `ui\nk_vec2`
- `ui\nk_vec2i`
- `ui\nk_vec2iv`
- `ui\nk_vec2v`

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

- `ui\SDL_ResetAssertionReport` — Clear the list of all assertion failures.
- `ui\mu_init`
- `ui\mu_pool_init`
- `ui\nk_buffer_init`
- `ui\nk_buffer_init_default`
- `ui\nk_buffer_init_fixed`
- `ui\nk_buffer_reset`
- `ui\nk_init`
- `ui\nk_init_custom` — Initializes a `nk_context` struct from two different either fixed or growing buffers.
- `ui\nk_init_default`
- `ui\nk_init_fixed`

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

- `ui\SDL_SetAssertionHandler` — Set an application-defined assertion handler.
- `ui\nk_set_user_data` — Sets the currently passed userdata passed down into each draw command.

### Completion and release

Completion operations close an exchange or release resources owned by an object.

- `ui\nk_buffer_free`
- `ui\nk_free` — Frees all memory allocated by nuklear; Not needed if context was initialized with `nk_init_fixed`.

<a id="purpose-windows"></a>
## Windows, popups and focus

A window or popup creates an interface region; focus selects the input recipient.

### Operations on working state

The following methods operate on the selected family’s state and data.

- `ui\mu_begin`
- `ui\mu_begin_popup`
- `ui\mu_begin_window_ex`
- `ui\mu_bring_to_front`
- `ui\mu_end`
- `ui\mu_end_popup`
- `ui\mu_end_window`
- `ui\mu_open_popup`
- `ui\nk__begin` — Returns a draw command list iterator to iterate all draw commands accumulated over one frame.
- `ui\nk_begin`
- `ui\nk_begin_titled`
- `ui\nk_end`
- `ui\nk_group_begin` — Starts a new widget group.
- `ui\nk_group_begin_titled` — Starts a new widget group.
- `ui\nk_group_end`
- `ui\nk_input_begin` — Begins the input mirroring process by resetting text, scroll mouse, previous mouse position and movement as well as key state transitions.
- `ui\nk_input_end` — End the input mirroring process by resetting mouse grabbing state to ensure the mouse cursor is not grabbed indefinitely.
- `ui\nk_list_view_begin`
- `ui\nk_list_view_end`
- `ui\nk_popup_begin`
- `ui\nk_popup_end`
- `ui\nk_style_hide_cursor`
- `ui\nk_style_item_hide`
- `ui\nk_style_show_cursor`
- `ui\nk_window_collapse`
- `ui\nk_window_collapse_if`
- `ui\nk_window_find`
- `ui\nk_window_show`
- `ui\nk_window_show_if`

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

- `ui\mu_get_container`
- `ui\mu_get_current_container`
- `ui\nk_item_is_any_active`
- `ui\nk_window_get_content_region`
- `ui\nk_window_get_content_region_max`
- `ui\nk_window_get_content_region_min`
- `ui\nk_window_get_height`
- `ui\nk_window_get_width`
- `ui\nk_window_has_focus`
- `ui\nk_window_is_active`
- `ui\nk_window_is_any_hovered`
- `ui\nk_window_is_collapsed`
- `ui\nk_window_is_hidden`
- `ui\nk_window_is_hovered`

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

- `ui\mu_set_focus`
- `ui\nk_window_set_focus`

### Completion and release

Completion operations close an exchange or release resources owned by an object.

- `ui\nk_popup_close`
- `ui\nk_window_close`
- `ui\nk_window_is_closed`

<a id="purpose-input"></a>
## Mouse, keyboard and input

Feed input changes into the interface context before building widgets that depend on them.

### Operations on working state

The following methods operate on the selected family’s state and data.

- `ui\mu_input_keydown`
- `ui\mu_input_keyup`
- `ui\mu_input_mousedown`
- `ui\mu_input_mousemove`
- `ui\mu_input_mouseup`
- `ui\mu_mouse_over`
- `ui\nk_input_char` — Copies a single ASCII character into an internal text buffer
- `ui\nk_input_key` — Mirrors the state of a specific key to nuklear
- `ui\nk_input_motion` — Mirrors current mouse position to nuklear
- `ui\nk_input_mouse_clicked`
- `ui\nk_input_unicode` — Converts a unicode rune into UTF-8 and copies the result into an internal text buffer.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

- `ui\nk_input_has_mouse_click`
- `ui\nk_input_is_key_down`
- `ui\nk_input_is_key_pressed`
- `ui\nk_input_is_key_released`
- `ui\nk_input_is_mouse_down`
- `ui\nk_input_is_mouse_moved`
- `ui\nk_input_is_mouse_pressed`
- `ui\nk_input_is_mouse_released`

<a id="purpose-dialogs"></a>
## Dialogs

A dialog receives labels, selection options and an initial value; its result reflects the user’s choice.

### Operations on working state

The following methods operate on the selected family’s state and data.

- `ui\SDL_ShowFileDialogWithProperties` — Create and launch a file dialog with the specified properties.
- `ui\SDL_ShowMessageBox` — Create a modal message box.
- `ui\SDL_ShowOpenFileDialog`
- `ui\SDL_ShowOpenFolderDialog`
- `ui\SDL_ShowSaveFileDialog`
- `ui\SDL_ShowSimpleMessageBox` — Display a simple modal message box.
- `ui\tinyfd_beep`
- `ui\tinyfd_colorChooser`
- `ui\tinyfd_colorChooserW`
- `ui\tinyfd_inputBox`
- `ui\tinyfd_inputBoxW`
- `ui\tinyfd_mbcsTo16`
- `ui\tinyfd_mbcsTo8`
- `ui\tinyfd_messageBox`
- `ui\tinyfd_messageBoxW`
- `ui\tinyfd_notifyPopup`
- `ui\tinyfd_notifyPopupW`
- `ui\tinyfd_openFileDialog`
- `ui\tinyfd_openFileDialogW`
- `ui\tinyfd_saveFileDialog`
- `ui\tinyfd_saveFileDialogW`
- `ui\tinyfd_selectFolderDialog`
- `ui\tinyfd_selectFolderDialogW`
- `ui\tinyfd_utf16to8`
- `ui\tinyfd_utf16toMbcs`
- `ui\tinyfd_utf8to16`
- `ui\tinyfd_utf8toMbcs`

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

- `ui\tinyfd_getGlobalChar`
- `ui\tinyfd_getGlobalInt`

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

- `ui\tinyfd_setGlobalInt`

<a id="purpose-clipboard"></a>
## Clipboard

Operations transfer data between the application and the system clipboard.

- `ui\SDL_ClearClipboardData` — Clear the clipboard data.
- `ui\SDL_GetClipboardData` — Get the data from the clipboard for a given mime type.
- `ui\SDL_GetClipboardMimeTypes` — Retrieve the list of mime types available in the clipboard.
- `ui\SDL_GetClipboardText` — Get UTF-8 text from the clipboard.
- `ui\SDL_GetPrimarySelectionText` — Get UTF-8 text from the primary selection.
- `ui\SDL_HasClipboardData` — Query whether there is data in the clipboard for the provided mime type.
- `ui\SDL_HasClipboardText` — Query whether the clipboard exists and contains a non-empty text string.
- `ui\SDL_HasPrimarySelectionText` — Query whether the primary selection exists and contains a non-empty text string.
- `ui\SDL_SetClipboardData` — Offer clipboard data to the OS.
- `ui\SDL_SetClipboardText` — Put UTF-8 text into the clipboard.
- `ui\SDL_SetPrimarySelectionText` — Put UTF-8 text into the primary selection.

<a id="purpose-tray"></a>
## Notification area

An icon and menu connect the application with the desktop notification area.

### Operations on working state

The following methods operate on the selected family’s state and data.

- `ui\SDL_ClickTrayEntry` — Simulate a click on a tray entry.
- `ui\SDL_InsertTrayEntryAt` — Insert a tray entry at a given position.
- `ui\SDL_RemoveTrayEntry` — Removes a tray entry.
- `ui\SDL_UpdateTrays`

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

- `ui\SDL_CreateTray` — Create an icon to be placed in the operating system's tray, or equivalent.
- `ui\SDL_CreateTrayMenu` — Create a menu for a system tray.
- `ui\SDL_CreateTraySubmenu` — Create a submenu for a system tray entry.

### Completion and release

Completion operations close an exchange or release resources owned by an object.

- `ui\SDL_DestroyTray` — Destroys a tray object.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

- `ui\SDL_GetTrayEntries`
- `ui\SDL_GetTrayEntryChecked` — Gets whether or not an entry is checked.
- `ui\SDL_GetTrayEntryEnabled` — Gets whether or not an entry is enabled.
- `ui\SDL_GetTrayEntryLabel` — Gets the label of an entry.
- `ui\SDL_GetTrayEntryParent` — Gets the menu containing a certain tray entry.
- `ui\SDL_GetTrayMenu` — Gets a previously created tray menu.
- `ui\SDL_GetTrayMenuParentEntry` — Gets the entry for which the menu is a submenu, if the current menu is a submenu.
- `ui\SDL_GetTrayMenuParentTray` — Gets the tray for which this menu is the first-level menu, if the current menu isn't a submenu.
- `ui\SDL_GetTraySubmenu` — Gets a previously created tray entry submenu.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

- `ui\SDL_SetTrayEntryCallback` — Sets a callback to be invoked when the entry is selected.
- `ui\SDL_SetTrayEntryChecked` — Sets whether or not an entry is checked.
- `ui\SDL_SetTrayEntryEnabled` — Sets whether or not an entry is enabled.
- `ui\SDL_SetTrayEntryLabel` — Sets the label of an entry.
- `ui\SDL_SetTrayIcon` — Updates the system tray icon's icon.
- `ui\SDL_SetTrayTooltip` — Updates the system tray icon's tooltip.

[All operator groups](../operators.en.md)
