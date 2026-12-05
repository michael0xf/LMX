# Input devices

Input devices — the SDL 3 library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `io\input`.

Events report input changes, while state queries return the current position, button or axis. Select a device, process events and use its scales and identifiers; a gamepad exposes a standard layout over a particular joystick.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

## Contents

- [Keyboard](#purpose-keyboard)
- [Mouse and cursor](#purpose-mouse)
- [Gamepads and joysticks](#purpose-gamepad)
- [Touch and pen input](#purpose-touch)
- [Haptic feedback](#purpose-haptic)
- [Events and input devices](#purpose-events)

<a id="purpose-keyboard"></a>
## Keyboard

Key events, current key states and text input answer different questions; text editing uses text-input events.

### Operations on working state

The following methods operate on the selected family’s state and data.

Window selects the window whose unfinished IME composition is cleared.

- [`io\input\SDL_ClearComposition`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44110) — Dismiss the composition window/IME without disabling the subsystem.

### Device identity and properties

Names, identifiers and properties help select a device and inspect its characteristics.

Name is the textual key name for GetKeyFromName; key is an SDL_Keycode for the reverse GetKeyName conversion.

- [`io\input\SDL_GetKeyFromName`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48532) — Get a key code from a human-readable name.
- [`io\input\SDL_GetKeyName`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48558) — Get a human-readable name for a key.

### Keys and text input

Key codes and text input have separate representations; use the form matching the event kind.

| Arguments | Purpose and use |
| --- | --- |
| `scancode`, `key`, `name` | Scancode identifies a physical key; key is an SDL_Keycode. Name is used for lookup by name or naming a scancode. |
| `modstate`, `key_event` | GetKeyFromScancode takes a modifier mask and key_event: true for a keycode used in keyboard events. Conversely, GetScancodeFromKey writes required modifiers through modstate. |
| `instance_id`, `numkeys`, `count` | Instance_id selects a keyboard; count receives the keyboard-list length, and numkeys the returned key-state array length. |
| `window`, `props` | Window selects the text-input window; props configures StartTextInputWithProperties. Start/Stop enables or disables input; Active/ScreenKeyboardShown queries state. |
| `rect`, `cursor` | SetTextInputArea takes a rectangle in window coordinates and a cursor offset relative to rect.x. GetTextInputArea writes those values through output rect/cursor pointers. |

- [`io\input\SDL_GetKeyFromScancode`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48544) — Get the key code corresponding to the given scancode according to the current keyboard layout.
- [`io\input\SDL_GetKeyboardFocus`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48570) — Query the window which currently has keyboard focus.
- [`io\input\SDL_GetKeyboardNameForID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48581) — Get the name of a keyboard.
- [`io\input\SDL_GetKeyboardState`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48593) — Get a snapshot of the current state of the keyboard.
- [`io\input\SDL_GetKeyboards`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48605) — Get a list of currently connected keyboards.
- [`io\input\SDL_GetScancodeFromKey`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49616) — Get the scancode corresponding to the given key code according to the current keyboard layout.
- [`io\input\SDL_GetScancodeFromName`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49629) — Get a scancode from a human-readable name.
- [`io\input\SDL_GetScancodeName`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49641) — Get a human-readable name for a scancode.
- [`io\input\SDL_GetTextInputArea`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50004) — Get the area used to type Unicode text input.
- [`io\input\SDL_HasKeyboard`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50950)
- [`io\input\SDL_HasScreenKeyboardSupport`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51121) — Check whether the platform has screen keyboard support.
- [`io\input\SDL_ResetKeyboard`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41831) — Clear the state of the keyboard.
- [`io\input\SDL_ScreenKeyboardShown`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53875) — Check whether the screen keyboard is shown for given window.
- [`io\input\SDL_SetScancodeName`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55057) — Set a human-readable name for a scancode.
- [`io\input\SDL_SetTextInputArea`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55205) — Set the area used to type Unicode text input.
- [`io\input\SDL_StartTextInput`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55997) — Start accepting Unicode text input events in a window.
- [`io\input\SDL_StartTextInputWithProperties`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56009) — Start accepting Unicode text input events in a window, with properties describing the input.
- [`io\input\SDL_StopTextInput`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56085) — Stop receiving any text input events in a window.
- [`io\input\SDL_TextInputActive`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56257) — Check whether or not Unicode text input events are enabled for a window.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

No arguments. Returns the current SDL_Keymod keyboard-modifier mask.

- [`io\input\SDL_GetModState`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48710) — Get the current key modifier state for the keyboard.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

Modstate is the new SDL_Keymod mask to store as current modifier state.

- [`io\input\SDL_SetModState`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54808) — Set the current key modifier state for the keyboard.

<a id="purpose-mouse"></a>
## Mouse and cursor

Queries return position and buttons; settings control capture, relative motion and cursor display.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `enabled` | CaptureMouse takes true to capture the mouse and false to release capture. |
| `x`, `y`, `window` | WarpMouseGlobal takes screen coordinates x/y; WarpMouseInWindow takes coordinates inside window. These are the input coordinates of the new mouse position. |

ShowCursor/HideCursor change visibility without arguments; CursorVisible and HasMouse query visibility and mouse presence.

- [`io\input\SDL_CaptureMouse`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44062) — Capture the mouse and to track input outside an SDL window.
- [`io\input\SDL_CursorVisible`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45162)
- [`io\input\SDL_HasMouse`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50994)
- [`io\input\SDL_HideCursor`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51132)
- [`io\input\SDL_ShowCursor`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55830)
- [`io\input\SDL_WarpMouseGlobal`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56903) — Move the mouse to the given position in global screen space.
- [`io\input\SDL_WarpMouseInWindow`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56916) — Move the mouse cursor to the given position within the window.

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

| Arguments | Purpose and use |
| --- | --- |
| `data`, `mask`, `w`, `h` | CreateCursor reads two bit arrays for w × h pixels: data colors and mask. Width w is a multiple of 8; bits are packed by row. |
| `frames`, `frame_count`, `surface` | CreateColorCursor takes a surface image. CreateAnimatedCursor reads frame_count entries in frames, each describing an image and its duration. |
| `hot_x`, `hot_y` | The hotspot inside the image, in pixels: 0 ≤ hot_x < width and 0 ≤ hot_y < height. |
| `id` | An SDL_SystemCursor selects a standard system cursor. |

- [`io\input\SDL_CreateAnimatedCursor`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44519) — Create an animated color cursor.
- [`io\input\SDL_CreateColorCursor`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44558) — Create a color cursor.
- [`io\input\SDL_CreateCursor`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44583) — Create a cursor using the specified bitmap data and mask (in MSB format).
- [`io\input\SDL_CreateSystemCursor`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44971) — Create a system cursor.

### Completion and release

Completion operations close an exchange or release resources owned by an object.

Cursor is the created SDL cursor to release.

- [`io\input\SDL_DestroyCursor`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45258) — Free a previously-created cursor.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `x`, `y` | Output pointers. GetGlobalMouseState reports screen position; GetMouseState reports position in the focused window; GetRelativeMouseState reports accumulated motion since the preceding call. |
| `window` | The window whose relative mouse mode is queried. |
| `count` | The output length of the mouse-ID array returned by GetMice. |

GetCursor/GetDefaultCursor/GetMouseFocus take no arguments and return the current cursor, default cursor or mouse-focused window.

- [`io\input\SDL_GetCursor`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46968) — Get the active cursor.
- [`io\input\SDL_GetDefaultCursor`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47017) — Get the default cursor.
- [`io\input\SDL_GetGlobalMouseState`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47966) — Query the platform for the asynchronous mouse button state and the desktop-relative platform-cursor position.
- [`io\input\SDL_GetMice`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48698) — Get a list of currently connected mice.
- [`io\input\SDL_GetMouseFocus`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48721) — Get the window which currently has mouse focus.
- [`io\input\SDL_GetMouseState`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48744) — Query SDL's cache for the synchronous mouse button state and the window-relative SDL-cursor position.
- [`io\input\SDL_GetRelativeMouseState`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49293) — Query SDL's cache for the synchronous mouse button state and accumulated mouse delta since last call.
- [`io\input\SDL_GetWindowRelativeMouseMode`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50655) — Query whether relative mouse mode is enabled for a window.

### Device identity and properties

Names, identifiers and properties help select a device and inspect its characteristics.

Instance_id is the SDL_MouseID of the mouse whose name is requested.

- [`io\input\SDL_GetMouseNameForID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48732) — Get the name of a mouse.

### Effects and indicators

The device receives vibration, haptic-effect or light-indicator settings.

No arguments. IsMouseHaptic checks haptic support; OpenHapticFromMouse opens the device for controlling mouse effects.

- [`io\input\SDL_IsMouseHaptic`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51390) — Query whether or not the current mouse has haptic capabilities.
- [`io\input\SDL_OpenHapticFromMouse`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52140) — Try to open a haptic device from the current mouse.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `cursor` | The cursor made current by SetCursor. |
| `window`, `enabled` | Window selects a window; enabled switches relative mouse mode on or off. |
| `callback`, `userdata` | Callback transforms relative mouse motion and receives userdata; NULL restores the default transform. |

- [`io\input\SDL_SetCursor`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54225) — Set the active cursor.
- [`io\input\SDL_SetRelativeMouseTransform`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54891) — Set a user-defined function by which to transform relative mouse inputs.
- [`io\input\SDL_SetWindowRelativeMouseMode`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55658) — Set relative mouse mode for a window.

<a id="purpose-gamepad"></a>
## Gamepads and joysticks

A joystick exposes device axes and buttons; a gamepad maps them to standard controls.

### Control layout and mapping

Mappings associate controls on a particular device with standard gamepad controls.

| Arguments | Purpose and use |
| --- | --- |
| `mapping`, `file`, `src`, `closeio` | Mapping is a gamepad-binding string; file/src is a file or stream of such strings. Closeio closes the stream after reading. |
| `gamepad`, `guid`, `instance_id` | An open gamepad, model GUID or device ID selects bindings to query or replace. |
| `count` | The output length of the binding or mapping-string list returned by the query. |

- [`io\input\SDL_AddGamepadMapping`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43427) — Add support for gamepads that SDL is unaware of or change the binding of an existing gamepad.
- [`io\input\SDL_AddGamepadMappingsFromFile`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43439) — Load a set of gamepad mappings from a file.
- [`io\input\SDL_AddGamepadMappingsFromIO`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43451) — Load a set of gamepad mappings from an SDL_IOStream.
- [`io\input\SDL_GetGamepadBindings`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47447) — Get the SDL joystick layer bindings for a gamepad.
- [`io\input\SDL_GetGamepadMapping`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47595) — Get the current mapping of a gamepad.
- [`io\input\SDL_GetGamepadMappingForGUID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47607) — Get the gamepad mapping string for a given GUID.
- [`io\input\SDL_GetGamepadMappingForID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47619) — Get the mapping of a gamepad.
- [`io\input\SDL_GetGamepadMappings`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47631) — Get the current gamepad mappings.
- [`io\input\SDL_ReloadGamepadMappings`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53063) — Reinitialize the SDL mapping database to its initial state.
- [`io\input\SDL_SetGamepadMapping`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54494) — Set the current mapping of a joystick or gamepad.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `desc` | The virtual-joystick description: controls and device handlers for AttachVirtualJoystick. |
| `instance_id` | A device ID for detaching a virtual joystick or checking its kind. |
| `gamepad`, `joystick` | The open device whose connection is checked by Connected. |

Has*/EventsEnabled query device presence and event enablement; Update* refreshes state. LockJoysticks/UnlockJoysticks form a paired joystick-access lock. These operations take no arguments.

- [`io\input\SDL_AttachVirtualJoystick`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43599) — Attach a new virtual joystick.
- [`io\input\SDL_DetachVirtualJoystick`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45475) — Detach a virtual joystick.
- [`io\input\SDL_GamepadConnected`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46200) — Check if a gamepad has been opened and is currently connected.
- [`io\input\SDL_GamepadEventsEnabled`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46212) — Query the state of gamepad event processing.
- [`io\input\SDL_HasGamepad`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50928)
- [`io\input\SDL_HasJoystick`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50939)
- [`io\input\SDL_IsGamepad`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51343) — Check if the given joystick is supported by the gamepad interface.
- [`io\input\SDL_IsJoystickVirtual`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51367) — Query whether or not a joystick is virtual.
- [`io\input\SDL_JoystickConnected`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51423) — Get the status of a specified joystick.
- [`io\input\SDL_JoystickEventsEnabled`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51435) — Query the state of joystick event processing.
- [`io\input\SDL_LockJoysticks`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41761) — Locking for atomic access to the joystick API.
- [`io\input\SDL_UnlockJoysticks`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41859) — Unlocking for atomic access to the joystick API.
- [`io\input\SDL_UpdateGamepads`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41869) — Manually pump gamepad updates if not using the loop.
- [`io\input\SDL_UpdateJoysticks`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41874) — Update the current state of the open joysticks.

### Completion and release

Completion operations close an exchange or release resources owned by an object.

Gamepad or joystick is the open device closed by the corresponding function.

- [`io\input\SDL_CloseGamepad`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44213) — Close a gamepad previously opened with SDL_OpenGamepad().
- [`io\input\SDL_CloseJoystick`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44249) — Close a joystick previously opened with SDL_OpenJoystick().

### Axes and directional controls

An axis, ball or hat value describes the current position of that input control.

| Arguments | Purpose and use |
| --- | --- |
| `gamepad`, `joystick` | The open device to read; SetJoystickVirtual* takes a virtual joystick. |
| `axis`, `str`, `ball`, `hat` | Gamepad axis is an SDL_GamepadAxis; joystick axis is a zero-based index. Ball and hat also use indices. Str is an axis name for string conversion. |
| `state`, `dx`, `dy` | Outputs: the initial axis value in state or relative trackball motion in dx/dy. |
| `value`, `xrel`, `yrel` | Virtual-device inputs: value sets a Sint16 axis value or an SDL_HAT_* mask; xrel/yrel supplies relative trackball motion. |

- [`io\input\SDL_GamepadHasAxis`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46223) — Query whether a gamepad has a given axis.
- [`io\input\SDL_GetGamepadAppleSFSymbolsNameForAxis`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47396)
- [`io\input\SDL_GetGamepadAxis`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47422) — Get the current state of an axis control on a gamepad.
- [`io\input\SDL_GetGamepadAxisFromString`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47435) — Convert a string into SDL_GamepadAxis enum.
- [`io\input\SDL_GetGamepadStringForAxis`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47840) — Convert from an SDL_GamepadAxis enum to a string.
- [`io\input\SDL_GetJoystickAxis`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48147) — Get the current state of an axis control on a joystick.
- [`io\input\SDL_GetJoystickAxisInitialState`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48160) — Get the initial state of an axis control on a joystick.
- [`io\input\SDL_GetJoystickBall`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48174) — Get the ball axis change since the last poll.
- [`io\input\SDL_GetJoystickHat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48290) — Get the current state of a POV hat on a joystick.
- [`io\input\SDL_GetNumJoystickBalls`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48818) — Get the number of trackballs on a joystick.
- [`io\input\SDL_GetNumJoystickHats`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48842) — Get the number of POV hats on a joystick.
- [`io\input\SDL_SetJoystickVirtualAxis`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54640) — Set the state of an axis on an opened virtual joystick.
- [`io\input\SDL_SetJoystickVirtualBall`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54654) — Generate ball motion on an opened virtual joystick.
- [`io\input\SDL_SetJoystickVirtualHat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54683) — Set the state of a hat on an opened virtual joystick.

### Buttons and their labels

Functions read button states and associate identifiers with labels.

| Arguments | Purpose and use |
| --- | --- |
| `gamepad`, `button`, `joystick` | The open device and selected button. A gamepad uses SDL_GamepadButton; a joystick uses a zero-based index. |
| `str`, `type` | Str is a button name to convert; type is an SDL_GamepadType used to choose the button label for that controller kind. |
| `down` | New virtual-joystick button state: true is pressed; false is released. |

- [`io\input\SDL_GamepadHasButton`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46236) — Query whether a gamepad has a given button.
- [`io\input\SDL_GetGamepadAppleSFSymbolsNameForButton`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47409)
- [`io\input\SDL_GetGamepadButton`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47460) — Get the current state of a button on a gamepad.
- [`io\input\SDL_GetGamepadButtonFromString`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47473) — Convert a string into an SDL_GamepadButton enum.
- [`io\input\SDL_GetGamepadButtonLabel`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47485) — Get the label of a button on a gamepad.
- [`io\input\SDL_GetGamepadButtonLabelForType`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47498) — Get the label of a button on a gamepad.
- [`io\input\SDL_GetGamepadStringForButton`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47852) — Convert from an SDL_GamepadButton enum to a string.
- [`io\input\SDL_GetJoystickButton`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48189) — Get the current state of a button on a joystick.
- [`io\input\SDL_GetNumJoystickButtons`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48830) — Get the number of buttons on a joystick.
- [`io\input\SDL_SetJoystickVirtualButton`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54669) — Set the state of a button on an opened virtual joystick.

### Sensors and touchpads

Dedicated functions obtain sensor data and touchpad contacts for the selected device.

| Arguments | Purpose and use |
| --- | --- |
| `gamepad`, `type`, `joystick`, `enabled` | The device and SDL_SensorType select a sensor; enabled enables its data reporting. |
| `data`, `num_values`, `sensor_timestamp` | GetGamepadSensorData writes num_values float values to data. SendJoystickVirtualSensorData reads the array; sensor_timestamp is the reading time in nanoseconds. |
| `touchpad`, `finger` | Touchpad and finger indices select the contact. |
| `down`, `x`, `y`, `pressure` | GetGamepadTouchpadFinger writes contact state; SetJoystickVirtualTouchpad takes new values. X/y are normalized from 0 to 1 from the upper-left corner; pressure supplies pressure and down indicates contact. |

GetGamepadSensorDataRate returns the sensor update frequency in hertz.

- [`io\input\SDL_GamepadHasSensor`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46249)
- [`io\input\SDL_GamepadSensorEnabled`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46262) — Query whether sensor data reporting is enabled for a gamepad.
- [`io\input\SDL_GetGamepadSensorData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47788) — Get the current state of a gamepad sensor.
- [`io\input\SDL_GetGamepadSensorDataRate`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47803) — Get the data rate (number of events per second) of a gamepad sensor.
- [`io\input\SDL_GetGamepadTouchpadFinger`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47876) — Get the current state of a finger on a touchpad on a gamepad.
- [`io\input\SDL_GetNumGamepadTouchpadFingers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48769) — Get the number of supported simultaneous fingers on a touchpad on a game gamepad.
- [`io\input\SDL_GetNumGamepadTouchpads`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48782) — Get the number of touchpads on a gamepad.
- [`io\input\SDL_SendJoystickVirtualSensorData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53953) — Send a sensor update for an opened virtual joystick.
- [`io\input\SDL_SetGamepadSensorEnabled`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54520) — Set whether data reporting for a gamepad sensor is enabled.
- [`io\input\SDL_SetJoystickVirtualTouchpad`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54697) — Set touchpad finger state on an opened virtual joystick.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `gamepad`, `joystick` | The open device for querying connection, power, or an associated joystick/Steam handle. |
| `percent` | The output charge percentage; -1 means unknown. |
| `count` | The output number of IDs in the returned device list. |

- [`io\input\SDL_GetGamepadConnectionState`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47511) — Get the connection state of a gamepad.
- [`io\input\SDL_GetGamepadJoystick`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47583) — Get the underlying joystick from a gamepad.
- [`io\input\SDL_GetGamepadPowerInfo`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47715) — Get the battery state of a gamepad.
- [`io\input\SDL_GetGamepadSteamHandle`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47828) — Get the Steam Input handle of an opened gamepad, if available.
- [`io\input\SDL_GetGamepads`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47954) — Get a list of currently connected gamepads.
- [`io\input\SDL_GetJoystickConnectionState`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48202) — Get the connection state of a joystick.
- [`io\input\SDL_GetJoystickPowerInfo`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48387) — Get the battery state of a joystick.
- [`io\input\SDL_GetJoysticks`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48520) — Get a list of currently connected joysticks.

### Device identity and properties

Names, identifiers and properties help select a device and inspect its characteristics.

| Arguments | Purpose and use |
| --- | --- |
| `gamepad`, `instance_id`, `joystick` | The open device or its ID for querying its name, properties and identifiers. |
| `player_index` | The player index: an input when finding a device or assigning its index with Set*PlayerIndex. |
| `guid`, `vendor`, `product`, `version`, `crc16` | GetJoystickGUIDInfo decodes the input GUID and writes vendor/product/version/crc16 through output pointers. |
| `type`, `str` | An SDL_GamepadType and its string name for conversion in either direction. |

- [`io\input\SDL_GetGamepadFirmwareVersion`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47523) — Get the firmware version of an opened gamepad, if available.
- [`io\input\SDL_GetGamepadFromID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47535) — Get the SDL_Gamepad associated with a joystick instance ID, if it has been opened.
- [`io\input\SDL_GetGamepadFromPlayerIndex`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47547) — Get the SDL_Gamepad associated with a player index.
- [`io\input\SDL_GetGamepadGUIDForID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47559) — Get the implementation-dependent GUID of a gamepad.
- [`io\input\SDL_GetGamepadID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47571) — Get the instance ID of an opened gamepad.
- [`io\input\SDL_GetGamepadName`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47643) — Get the implementation-dependent name for an opened gamepad.
- [`io\input\SDL_GetGamepadNameForID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47655) — Get the implementation dependent name of a gamepad.
- [`io\input\SDL_GetGamepadPath`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47667) — Get the implementation-dependent path for an opened gamepad.
- [`io\input\SDL_GetGamepadPathForID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47679) — Get the implementation dependent path of a gamepad.
- [`io\input\SDL_GetGamepadPlayerIndex`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47691) — Get the player index of an opened gamepad.
- [`io\input\SDL_GetGamepadPlayerIndexForID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47703) — Get the player index of a gamepad.
- [`io\input\SDL_GetGamepadProduct`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47728) — Get the USB product ID of an opened gamepad, if available.
- [`io\input\SDL_GetGamepadProductForID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47740) — Get the USB product ID of a gamepad, if available.
- [`io\input\SDL_GetGamepadProductVersion`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47752) — Get the product version of an opened gamepad, if available.
- [`io\input\SDL_GetGamepadProductVersionForID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47764) — Get the product version of a gamepad, if available.
- [`io\input\SDL_GetGamepadProperties`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47776) — Get the properties associated with an opened gamepad.
- [`io\input\SDL_GetGamepadSerial`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47816) — Get the serial number of an opened gamepad, if available.
- [`io\input\SDL_GetGamepadStringForType`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47864) — Convert from an SDL_GamepadType enum to a string.
- [`io\input\SDL_GetGamepadType`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47894) — Get the type of an opened gamepad.
- [`io\input\SDL_GetGamepadTypeForID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47906) — Get the type of a gamepad.
- [`io\input\SDL_GetGamepadTypeFromString`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47918) — Convert a string into SDL_GamepadType enum.
- [`io\input\SDL_GetGamepadVendor`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47930) — Get the USB vendor ID of an opened gamepad, if available.
- [`io\input\SDL_GetGamepadVendorForID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47942) — Get the USB vendor ID of a gamepad, if available.
- [`io\input\SDL_GetJoystickFirmwareVersion`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48214) — Get the firmware version of an opened joystick, if available.
- [`io\input\SDL_GetJoystickFromID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48226) — Get the SDL_Joystick associated with an instance ID, if it has been opened.
- [`io\input\SDL_GetJoystickFromPlayerIndex`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48238) — Get the SDL_Joystick associated with a player index.
- [`io\input\SDL_GetJoystickGUID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48250) — Get the implementation-dependent GUID for the joystick.
- [`io\input\SDL_GetJoystickGUIDForID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48262) — Get the implementation-dependent GUID of a joystick.
- [`io\input\SDL_GetJoystickGUIDInfo`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48274) — Get the device information encoded in a SDL_GUID structure.
- [`io\input\SDL_GetJoystickID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48303) — Get the instance ID of an opened joystick.
- [`io\input\SDL_GetJoystickName`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48315) — Get the implementation dependent name of a joystick.
- [`io\input\SDL_GetJoystickNameForID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48327) — Get the implementation dependent name of a joystick.
- [`io\input\SDL_GetJoystickPath`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48339) — Get the implementation dependent path of a joystick.
- [`io\input\SDL_GetJoystickPathForID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48351) — Get the implementation dependent path of a joystick.
- [`io\input\SDL_GetJoystickPlayerIndex`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48363) — Get the player index of an opened joystick.
- [`io\input\SDL_GetJoystickPlayerIndexForID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48375) — Get the player index of a joystick.
- [`io\input\SDL_GetJoystickProduct`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48400) — Get the USB product ID of an opened joystick, if available.
- [`io\input\SDL_GetJoystickProductForID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48412) — Get the USB product ID of a joystick, if available.
- [`io\input\SDL_GetJoystickProductVersion`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48424) — Get the product version of an opened joystick, if available.
- [`io\input\SDL_GetJoystickProductVersionForID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48436) — Get the product version of a joystick, if available.
- [`io\input\SDL_GetJoystickProperties`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48448) — Get the properties associated with a joystick.
- [`io\input\SDL_GetJoystickSerial`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48460) — Get the serial number of an opened joystick, if available.
- [`io\input\SDL_GetJoystickType`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48472) — Get the type of an opened joystick.
- [`io\input\SDL_GetJoystickTypeForID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48484) — Get the type of a joystick, if available.
- [`io\input\SDL_GetJoystickVendor`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48496) — Get the USB vendor ID of an opened joystick, if available.
- [`io\input\SDL_GetJoystickVendorForID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48508) — Get the USB vendor ID of a joystick, if available.
- [`io\input\SDL_GetNumJoystickAxes`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48806) — Get the number of general axis controls on a joystick.
- [`io\input\SDL_GetRealGamepadType`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49151) — Get the type of an opened gamepad, ignoring any mapping override.
- [`io\input\SDL_GetRealGamepadTypeForID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49163) — Get the type of a gamepad, ignoring any mapping override.
- [`io\input\SDL_SetGamepadPlayerIndex`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54507) — Set the player index of an opened gamepad.
- [`io\input\SDL_SetJoystickPlayerIndex`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54627) — Set the player index of an opened joystick.

### Effects and indicators

The device receives vibration, haptic-effect or light-indicator settings.

| Arguments | Purpose and use |
| --- | --- |
| `joystick`, `gamepad` | The open device receiving effects or an LED color. |
| `low_frequency_rumble`, `high_frequency_rumble`, `duration_ms`, `left_rumble`, `right_rumble` | The respective motor strengths use Uint16 values from 0 to 65535; duration is milliseconds. Zero strengths stop rumble. |
| `data`, `size` | Send*Effect reads an effect description from the size-byte input buffer; its format is device-specific. |
| `red`, `green`, `blue` | Input LED components from 0 to 255. |

- [`io\input\SDL_IsJoystickHaptic`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51355) — Query if a joystick has haptic features.
- [`io\input\SDL_OpenHapticFromJoystick`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52128) — Open a haptic device for use from a joystick device.
- [`io\input\SDL_RumbleGamepad`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53674) — Start a rumble effect on a gamepad.
- [`io\input\SDL_RumbleGamepadTriggers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53689) — Start a rumble effect in the gamepad's triggers.
- [`io\input\SDL_RumbleJoystick`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53704) — Start a rumble effect.
- [`io\input\SDL_RumbleJoystickTriggers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53719) — Start a rumble effect in the joystick's triggers.
- [`io\input\SDL_SendGamepadEffect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53925) — Send a gamepad specific effect packet.
- [`io\input\SDL_SendJoystickEffect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53939) — Send a joystick specific effect packet.
- [`io\input\SDL_SetGamepadLED`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54479) — Update a gamepad's LED color.
- [`io\input\SDL_SetJoystickLED`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54612) — Update a joystick's LED color.

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

Instance_id is the device SDL_JoystickID; Open returns an open gamepad or joystick for subsequent operations.

- [`io\input\SDL_OpenGamepad`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52104) — Open a gamepad for use.
- [`io\input\SDL_OpenJoystick`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52164) — Open a joystick for use.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

Enabled switches gamepad or joystick events on or off.

- [`io\input\SDL_SetGamepadEventsEnabled`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54467) — Set the state of gamepad event processing.
- [`io\input\SDL_SetJoystickEventsEnabled`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54600) — Set the state of joystick event processing.

<a id="purpose-touch"></a>
## Touch and pen input

A touch contact or pen has an identifier and coordinates; additional properties depend on the device.

| Arguments | Purpose and use |
| --- | --- |
| `instance_id` | An SDL_PenID for a pen-kind query or an SDL_HapticID for opening a haptic device. |
| `touchID` | The touch device whose name, type or current contacts are queried. |
| `count` | The output number of devices or fingers in the returned array. |

- [`io\input\SDL_GetPenDeviceType`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48896) — Get the device type of the given pen.
- [`io\input\SDL_GetTouchDeviceName`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50196) — Get the touch device name as reported from the driver.
- [`io\input\SDL_GetTouchDeviceType`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50208) — Get the type of the given touch device.
- [`io\input\SDL_GetTouchDevices`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50220) — Get a list of registered touch devices.
- [`io\input\SDL_GetTouchFingers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50232) — Get a list of active fingers for a given touch device.
- [`io\input\SDL_OpenHaptic`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52116) — Open a haptic device for use.

<a id="purpose-haptic"></a>
## Haptic feedback

Create an effect with parameters, run it on the selected device, then stop or release it after use.

The device receives vibration, haptic-effect or light-indicator settings.

| Arguments | Purpose and use |
| --- | --- |
| `haptic`, `instance_id` | The open haptic device or its ID for querying properties and controlling effects. |
| `effect`, `data` | Create/Supported reads an SDL_HapticEffect description from effect. For Run/Stop/Destroy/Status, effect is a created effect ID; Update reads a new description from data. |
| `strength`, `length`, `iterations` | Strength is simple-rumble intensity from 0 to 1; length is milliseconds. Iterations counts effect repetitions; SDL_HAPTIC_INFINITY selects indefinite repetition. |
| `autocenter`, `gain` | Autocenter level and overall gain as percentages from 0 to 100. |
| `count` | The output length of the ID list returned by GetHaptics. |

- [`io\input\SDL_CloseHaptic`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44225) — Close a haptic device previously opened with SDL_OpenHaptic().
- [`io\input\SDL_CreateHapticEffect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44767) — Create a new haptic effect on a specified device.
- [`io\input\SDL_DestroyHapticEffect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45306) — Destroy a haptic effect on the device.
- [`io\input\SDL_GetHapticEffectStatus`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48001) — Get the status of the current effect on the specified haptic device.
- [`io\input\SDL_GetHapticFeatures`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48014) — Get the haptic device's supported features in bitwise manner.
- [`io\input\SDL_GetHapticFromID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48026) — Get the SDL_Haptic associated with an instance ID, if it has been opened.
- [`io\input\SDL_GetHapticID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48038) — Get the instance ID of an opened haptic device.
- [`io\input\SDL_GetHapticName`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48050) — Get the implementation dependent name of a haptic device.
- [`io\input\SDL_GetHapticNameForID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48062) — Get the implementation dependent name of a haptic device.
- [`io\input\SDL_GetHaptics`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48074) — Get a list of currently connected haptic devices.
- [`io\input\SDL_GetMaxHapticEffects`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48659) — Get the number of effects a haptic device can store.
- [`io\input\SDL_GetMaxHapticEffectsPlaying`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48671) — Get the number of effects a haptic device can play at the same time.
- [`io\input\SDL_GetNumHapticAxes`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48794) — Get the number of haptic axes the device has.
- [`io\input\SDL_HapticEffectSupported`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50788) — Check to see if an effect is supported by a haptic device.
- [`io\input\SDL_HapticRumbleSupported`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50801) — Check whether rumble is supported on a haptic device.
- [`io\input\SDL_InitHapticRumble`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51245) — Initialize a haptic device for simple rumble playback.
- [`io\input\SDL_PauseHaptic`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52275) — Pause a haptic device.
- [`io\input\SDL_PlayHapticRumble`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52303) — Run a simple rumble effect on a haptic device.
- [`io\input\SDL_ResumeHaptic`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53649) — Resume a haptic device.
- [`io\input\SDL_RunHapticEffect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53749) — Run the haptic effect on its associated haptic device.
- [`io\input\SDL_SetHapticAutocenter`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54534) — Set the global autocenter of the device.
- [`io\input\SDL_SetHapticGain`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54547) — Set the global gain of the specified haptic device.
- [`io\input\SDL_StopHapticEffect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56048) — Stop the haptic effect on its associated haptic device.
- [`io\input\SDL_StopHapticEffects`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56061) — Stop all the currently playing effects on a haptic device.
- [`io\input\SDL_StopHapticRumble`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56073) — Stop the simple rumble on a haptic device.
- [`io\input\SDL_UpdateHapticEffect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56530) — Update the properties of an effect.

<a id="purpose-events"></a>
## Events and input devices

Enumeration selects a device; events report its connection and state changes.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `filter`, `userdata` | An SDL_EventFilter handler and data passed to it. Add/RemoveEventWatch registers/removes a watcher; FilterEvents filters events already queued. |
| `type`, `minType`, `maxType` | An event type or inclusive type range to query or remove from the queue. |
| `event` | Poll/Wait writes a received event through event; PushEvent instead reads the supplied event and adds it to the queue. |
| `events`, `numevents`, `action` | PeepEvents takes an array and its element count; ADD reads events, while PEEK/GET fills it. RegisterEvents uses numevents as the number of new types to reserve. |
| `timeoutMS` | The maximum event-wait time in milliseconds. |

- [`io\input\SDL_AddEventWatch`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43414) — Add a callback to be triggered when an event is added to the event queue.
- [`io\input\SDL_EventEnabled`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45798) — Query the state of processing events by type.
- [`io\input\SDL_FilterEvents`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45839) — Run a specific filter function on the current event queue, removing any events for which the filter returns false.
- [`io\input\SDL_FlushEvent`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45890) — Clear events of a specific type from the event queue.
- [`io\input\SDL_FlushEvents`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45902) — Clear events of a range of types from the event queue.
- [`io\input\SDL_HasEvent`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50891) — Check for the existence of a certain event type in the event queue.
- [`io\input\SDL_HasEvents`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50903) — Check for the existence of certain event types in the event queue.
- [`io\input\SDL_PeepEvents`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52287)
- [`io\input\SDL_PollEvent`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52343) — Poll for currently pending events.
- [`io\input\SDL_PumpEvents`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41811) — Pump the event loop, gathering events from the input devices.
- [`io\input\SDL_PushEvent`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52400) — Add an event to the event queue.
- [`io\input\SDL_RegisterEvents`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52921) — Allocate a set of user-defined events, and return the beginning event number for that set of events.
- [`io\input\SDL_RemoveEventWatch`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53074) — Remove an event watch callback added with SDL_AddEventWatch().
- [`io\input\SDL_WaitEvent`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56786) — Wait indefinitely for the next available event.
- [`io\input\SDL_WaitEventTimeout`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56798) — Wait until the specified timeout (in milliseconds) for the next available event.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `event`, `buf`, `buflen` | Event is the input event. GetEventDescription writes its description to buf of buflen bytes; GetWindowFromEvent returns its associated window. |
| `filter`, `userdata` | Output pointers for the installed event filter and its associated data. |

- [`io\input\SDL_GetEventDescription`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47233) — Generate an English description of an event.
- [`io\input\SDL_GetEventFilter`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L47247) — Query the current event filter.
- [`io\input\SDL_GetWindowFromEvent`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50432) — Get window associated with an event.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `type`, `enabled` | Type selects an SDL event type; enabled enables or disables its delivery. |
| `filter`, `userdata` | The new event filter and data for its calls; the filter decides whether to admit an event to the queue. |

- [`io\input\SDL_SetEventEnabled`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54291) — Set the state of processing events by type.
- [`io\input\SDL_SetEventFilter`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54304) — Set up a filter to process all events before they are added to the internal event queue.

[All operator groups](../operators.en.md)
