# User interfaces

User interfaces — the microui, Nuklear, SDL 3 and tinyfiledialogs libraries.

[All operator groups](../operators.en.md)

Group: `ui`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| tinyfiledialogs | [Help](../../docs/core_catalog/bindings/extras_tinyfiledialogs.help.lmx) | [Adapters](../../docs/core_catalog/bindings/extras_tinyfiledialogs.lm3) | [Catalog](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx) |
| microui | [Help](../../docs/core_catalog/bindings/graphics_microui.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_microui.lm3) | [Catalog](../../docs/core_catalog/catalog/graphics_microui.lmx) |
| Nuklear | [Help](../../docs/core_catalog/bindings/graphics_nuklear.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_nuklear.lm3) | [Catalog](../../docs/core_catalog/catalog/graphics_nuklear.lmx) |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |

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

- [`ui\SDL_GetAssertionHandler`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5028) — Get the current assertion handler.
- [`ui\SDL_GetAssertionReport`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5029) — Get a list of all assertion failures.
- [`ui\SDL_GetDefaultAssertionHandler`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5088)
- [`ui\SDL_GetPlatform`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5256) — Get the name of the platform.
- [`ui\SDL_OpenURL`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5658) — Open a URL/URI in the browser or other appropriate external application.
- [`ui\SDL_ReportAssertion`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5824)
- [`ui\SDL_ResetAssertionReport`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5827) — Clear the list of all assertion failures.
- [`ui\SDL_SetAssertionHandler`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5883) — Set an application-defined assertion handler.
- [`ui\mu_get_id`](../../docs/core_catalog/catalog/graphics_microui.lmx#L74)
- [`ui\mu_init`](../../docs/core_catalog/catalog/graphics_microui.lmx#L77)
- [`ui\mu_next_command`](../../docs/core_catalog/catalog/graphics_microui.lmx#L96)
- [`ui\mu_pool_get`](../../docs/core_catalog/catalog/graphics_microui.lmx#L100)
- [`ui\mu_pool_init`](../../docs/core_catalog/catalog/graphics_microui.lmx#L101)
- [`ui\mu_pool_update`](../../docs/core_catalog/catalog/graphics_microui.lmx#L102)
- [`ui\mu_pop_id`](../../docs/core_catalog/catalog/graphics_microui.lmx#L104)
- [`ui\mu_push_command`](../../docs/core_catalog/catalog/graphics_microui.lmx#L106)
- [`ui\mu_push_id`](../../docs/core_catalog/catalog/graphics_microui.lmx#L107)
- [`ui\mu_vec2`](../../docs/core_catalog/catalog/graphics_microui.lmx#L119)
- [`ui\nk__next`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L265) — Returns draw command pointer pointing to the next command inside the draw command list
- [`ui\nk_buffer_clear`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L274)
- [`ui\nk_buffer_free`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L275)
- [`ui\nk_buffer_info`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L276)
- [`ui\nk_buffer_init`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L277)
- [`ui\nk_buffer_init_default`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L278)
- [`ui\nk_buffer_init_fixed`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L279)
- [`ui\nk_buffer_mark`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L280)
- [`ui\nk_buffer_memory`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L281)
- [`ui\nk_buffer_memory_const`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L282)
- [`ui\nk_buffer_push`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L283)
- [`ui\nk_buffer_reset`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L285)
- [`ui\nk_buffer_total`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L286)
- [`ui\nk_clear`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L329) — Resets the context state at the end of the frame.
- [`ui\nk_convert`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L395) — Converts all internal draw commands into vertex draw commands and fills three buffers with vertices, vertex draw commands and vertex indices.
- [`ui\nk_free`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L545) — Frees all memory allocated by nuklear; Not needed if context was initialized with `nk_init_fixed`.
- [`ui\nk_handle_id`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L559)
- [`ui\nk_handle_ptr`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L560)
- [`ui\nk_init`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L582)
- [`ui\nk_init_custom`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L583) — Initializes a `nk_context` struct from two different either fixed or growing buffers.
- [`ui\nk_init_default`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L584)
- [`ui\nk_init_fixed`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L585)
- [`ui\nk_murmur_hash`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L704)
- [`ui\nk_set_user_data`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L813) — Sets the currently passed userdata passed down into each draw command.
- [`ui\nk_vec2`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1003)
- [`ui\nk_vec2i`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1008)
- [`ui\nk_vec2iv`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1009)
- [`ui\nk_vec2v`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1010)

<a id="purpose-windows"></a>
## Windows, popups and focus

- [`ui\mu_begin`](../../docs/core_catalog/catalog/graphics_microui.lmx#L45)
- [`ui\mu_begin_popup`](../../docs/core_catalog/catalog/graphics_microui.lmx#L48)
- [`ui\mu_begin_window_ex`](../../docs/core_catalog/catalog/graphics_microui.lmx#L52)
- [`ui\mu_bring_to_front`](../../docs/core_catalog/catalog/graphics_microui.lmx#L53)
- [`ui\mu_end`](../../docs/core_catalog/catalog/graphics_microui.lmx#L66)
- [`ui\mu_end_popup`](../../docs/core_catalog/catalog/graphics_microui.lmx#L68)
- [`ui\mu_end_window`](../../docs/core_catalog/catalog/graphics_microui.lmx#L70)
- [`ui\mu_get_container`](../../docs/core_catalog/catalog/graphics_microui.lmx#L72)
- [`ui\mu_get_current_container`](../../docs/core_catalog/catalog/graphics_microui.lmx#L73)
- [`ui\mu_open_popup`](../../docs/core_catalog/catalog/graphics_microui.lmx#L99)
- [`ui\mu_set_focus`](../../docs/core_catalog/catalog/graphics_microui.lmx#L110)
- [`ui\nk__begin`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L253) — Returns a draw command list iterator to iterate all draw commands accumulated over one frame.
- [`ui\nk_begin`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L270)
- [`ui\nk_begin_titled`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L271)
- [`ui\nk_end`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L495)
- [`ui\nk_group_begin`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L551) — Starts a new widget group.
- [`ui\nk_group_begin_titled`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L552) — Starts a new widget group.
- [`ui\nk_group_end`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L553)
- [`ui\nk_input_begin`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L587) — Begins the input mirroring process by resetting text, scroll mouse, previous mouse position and movement as well as key state transitions.
- [`ui\nk_input_end`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L590) — End the input mirroring process by resetting mouse grabbing state to ensure the mouse cursor is not grabbed indefinitely.
- [`ui\nk_item_is_any_active`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L621)
- [`ui\nk_list_view_begin`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L678)
- [`ui\nk_list_view_end`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L679)
- [`ui\nk_popup_begin`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L738)
- [`ui\nk_popup_close`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L739)
- [`ui\nk_popup_end`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L740)
- [`ui\nk_style_hide_cursor`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L886)
- [`ui\nk_style_item_hide`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L888)
- [`ui\nk_style_show_cursor`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L907)
- [`ui\nk_window_close`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1027)
- [`ui\nk_window_collapse`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1028)
- [`ui\nk_window_collapse_if`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1029)
- [`ui\nk_window_find`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1030)
- [`ui\nk_window_get_content_region`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1033)
- [`ui\nk_window_get_content_region_max`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1034)
- [`ui\nk_window_get_content_region_min`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1035)
- [`ui\nk_window_get_height`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1037)
- [`ui\nk_window_get_width`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1042)
- [`ui\nk_window_has_focus`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1043)
- [`ui\nk_window_is_active`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1044)
- [`ui\nk_window_is_any_hovered`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1045)
- [`ui\nk_window_is_closed`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1046)
- [`ui\nk_window_is_collapsed`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1047)
- [`ui\nk_window_is_hidden`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1048)
- [`ui\nk_window_is_hovered`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1049)
- [`ui\nk_window_set_focus`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1051)
- [`ui\nk_window_show`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1055)
- [`ui\nk_window_show_if`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L1056)

<a id="purpose-input"></a>
## Mouse, keyboard and input

- [`ui\mu_input_keydown`](../../docs/core_catalog/catalog/graphics_microui.lmx#L78)
- [`ui\mu_input_keyup`](../../docs/core_catalog/catalog/graphics_microui.lmx#L79)
- [`ui\mu_input_mousedown`](../../docs/core_catalog/catalog/graphics_microui.lmx#L80)
- [`ui\mu_input_mousemove`](../../docs/core_catalog/catalog/graphics_microui.lmx#L81)
- [`ui\mu_input_mouseup`](../../docs/core_catalog/catalog/graphics_microui.lmx#L82)
- [`ui\mu_mouse_over`](../../docs/core_catalog/catalog/graphics_microui.lmx#L95)
- [`ui\nk_input_char`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L589) — Copies a single ASCII character into an internal text buffer
- [`ui\nk_input_has_mouse_click`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L592)
- [`ui\nk_input_is_key_down`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L596)
- [`ui\nk_input_is_key_pressed`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L597)
- [`ui\nk_input_is_key_released`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L598)
- [`ui\nk_input_is_mouse_down`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L601)
- [`ui\nk_input_is_mouse_moved`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L607)
- [`ui\nk_input_is_mouse_pressed`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L608)
- [`ui\nk_input_is_mouse_released`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L610)
- [`ui\nk_input_key`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L611) — Mirrors the state of a specific key to nuklear
- [`ui\nk_input_motion`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L612) — Mirrors current mouse position to nuklear
- [`ui\nk_input_mouse_clicked`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L613)
- [`ui\nk_input_unicode`](../../docs/core_catalog/catalog/graphics_nuklear.lmx#L615) — Converts a unicode rune into UTF-8 and copies the result into an internal text buffer.

<a id="purpose-dialogs"></a>
## Dialogs

- [`ui\SDL_ShowFileDialogWithProperties`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6025) — Create and launch a file dialog with the specified properties.
- [`ui\SDL_ShowMessageBox`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6026) — Create a modal message box.
- [`ui\SDL_ShowOpenFileDialog`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6027)
- [`ui\SDL_ShowOpenFolderDialog`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6028)
- [`ui\SDL_ShowSaveFileDialog`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6029)
- [`ui\SDL_ShowSimpleMessageBox`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6030) — Display a simple modal message box.
- [`ui\tinyfd_beep`](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx#L41)
- [`ui\tinyfd_colorChooser`](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx#L42)
- [`ui\tinyfd_colorChooserW`](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx#L43)
- [`ui\tinyfd_getGlobalChar`](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx#L44)
- [`ui\tinyfd_getGlobalInt`](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx#L45)
- [`ui\tinyfd_inputBox`](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx#L46)
- [`ui\tinyfd_inputBoxW`](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx#L47)
- [`ui\tinyfd_mbcsTo16`](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx#L48)
- [`ui\tinyfd_mbcsTo8`](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx#L49)
- [`ui\tinyfd_messageBox`](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx#L50)
- [`ui\tinyfd_messageBoxW`](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx#L51)
- [`ui\tinyfd_notifyPopup`](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx#L52)
- [`ui\tinyfd_notifyPopupW`](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx#L53)
- [`ui\tinyfd_openFileDialog`](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx#L54)
- [`ui\tinyfd_openFileDialogW`](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx#L55)
- [`ui\tinyfd_saveFileDialog`](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx#L56)
- [`ui\tinyfd_saveFileDialogW`](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx#L57)
- [`ui\tinyfd_selectFolderDialog`](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx#L58)
- [`ui\tinyfd_selectFolderDialogW`](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx#L59)
- [`ui\tinyfd_setGlobalInt`](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx#L60)
- [`ui\tinyfd_utf16to8`](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx#L61)
- [`ui\tinyfd_utf16toMbcs`](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx#L62)
- [`ui\tinyfd_utf8to16`](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx#L63)
- [`ui\tinyfd_utf8toMbcs`](../../docs/core_catalog/catalog/extras_tinyfiledialogs.lmx#L64)

<a id="example-capi_5ac89950768b6cae"></a>
### Example: `ui\tinyfd_getGlobalInt`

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

[Example and result check](../../docs/core_catalog/bindings/extras_tinyfiledialogs.help.lmx)

<a id="purpose-clipboard"></a>
## Clipboard

- [`ui\SDL_ClearClipboardData`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4740) — Clear the clipboard data.
- [`ui\SDL_GetClipboardData`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5067) — Get the data from the clipboard for a given mime type.
- [`ui\SDL_GetClipboardMimeTypes`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5068) — Retrieve the list of mime types available in the clipboard.
- [`ui\SDL_GetClipboardText`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5069) — Get UTF-8 text from the clipboard.
- [`ui\SDL_GetPrimarySelectionText`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5263) — Get UTF-8 text from the primary selection.
- [`ui\SDL_HasClipboardData`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5437) — Query whether there is data in the clipboard for the provided mime type.
- [`ui\SDL_HasClipboardText`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5438) — Query whether the clipboard exists and contains a non-empty text string.
- [`ui\SDL_HasPrimarySelectionText`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5453) — Query whether the primary selection exists and contains a non-empty text string.
- [`ui\SDL_SetClipboardData`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5898) — Offer clipboard data to the OS.
- [`ui\SDL_SetClipboardText`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5899) — Put UTF-8 text into the clipboard.
- [`ui\SDL_SetPrimarySelectionText`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5951) — Put UTF-8 text into the primary selection.

<a id="purpose-tray"></a>
## Notification area

- [`ui\SDL_ClickTrayEntry`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4745) — Simulate a click on a tray entry.
- [`ui\SDL_CreateTray`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4827) — Create an icon to be placed in the operating system's tray, or equivalent.
- [`ui\SDL_CreateTrayMenu`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4828) — Create a menu for a system tray.
- [`ui\SDL_CreateTraySubmenu`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4829) — Create a submenu for a system tray entry.
- [`ui\SDL_DestroyTray`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4875) — Destroys a tray object.
- [`ui\SDL_GetTrayEntries`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5361)
- [`ui\SDL_GetTrayEntryChecked`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5362) — Gets whether or not an entry is checked.
- [`ui\SDL_GetTrayEntryEnabled`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5363) — Gets whether or not an entry is enabled.
- [`ui\SDL_GetTrayEntryLabel`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5364) — Gets the label of an entry.
- [`ui\SDL_GetTrayEntryParent`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5365) — Gets the menu containing a certain tray entry.
- [`ui\SDL_GetTrayMenu`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5366) — Gets a previously created tray menu.
- [`ui\SDL_GetTrayMenuParentEntry`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5367) — Gets the entry for which the menu is a submenu, if the current menu is a submenu.
- [`ui\SDL_GetTrayMenuParentTray`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5368) — Gets the tray for which this menu is the first-level menu, if the current menu isn't a submenu.
- [`ui\SDL_GetTraySubmenu`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5369) — Gets a previously created tray entry submenu.
- [`ui\SDL_InsertTrayEntryAt`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5494) — Insert a tray entry at a given position.
- [`ui\SDL_RemoveTrayEntry`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5762) — Removes a tray entry.
- [`ui\SDL_SetTrayEntryCallback`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5984) — Sets a callback to be invoked when the entry is selected.
- [`ui\SDL_SetTrayEntryChecked`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5985) — Sets whether or not an entry is checked.
- [`ui\SDL_SetTrayEntryEnabled`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5986) — Sets whether or not an entry is enabled.
- [`ui\SDL_SetTrayEntryLabel`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5987) — Sets the label of an entry.
- [`ui\SDL_SetTrayIcon`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5988) — Updates the system tray icon's icon.
- [`ui\SDL_SetTrayTooltip`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5989) — Updates the system tray icon's tooltip.
- [`ui\SDL_UpdateTrays`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6116)

[All operator groups](../operators.en.md)
