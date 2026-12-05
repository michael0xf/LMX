# Input devices

Input devices — the SDL 3 library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `io\input`.

Events report input changes, while state queries return the current position, button or axis. Select a device, process events and use its scales and identifiers; a gamepad exposes a standard layout over a particular joystick.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/io.lm2#L424) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`io\input\ClearComposition`](../../docs/core_catalog/bindings/io.lm2#L2115) — Dismiss the composition window/IME without disabling the subsystem.

### Device identity and properties

Names, identifiers and properties help select a device and inspect its characteristics.

Name is the textual key name for GetKeyFromName; key is an SDL_Keycode for the reverse GetKeyName conversion.

- [`io\input\GetKeyFromName`](../../docs/core_catalog/bindings/io.lm2#L2070) — Get a key code from a human-readable name.
- [`io\input\GetKeyName`](../../docs/core_catalog/bindings/io.lm2#L1522) — Get a human-readable name for a key.

### Keys and text input

Key codes and text input have separate representations; use the form matching the event kind.

| Arguments | Purpose and use |
| --- | --- |
| `scancode`, `key`, `name` | Scancode identifies a physical key; key is an SDL_Keycode. Name is used for lookup by name or naming a scancode. |
| `modstate`, `key_event` | GetKeyFromScancode takes a modifier mask and key_event: true for a keycode used in keyboard events. Conversely, GetScancodeFromKey writes required modifiers through modstate. |
| `instance_id`, `numkeys`, `count` | Instance_id selects a keyboard; count receives the keyboard-list length, and numkeys the returned key-state array length. |
| `window`, `props` | Window selects the text-input window; props configures StartTextInputWithProperties. Start/Stop enables or disables input; Active/ScreenKeyboardShown queries state. |
| `rect`, `cursor` | SetTextInputArea takes a rectangle in window coordinates and a cursor offset relative to rect.x. GetTextInputArea writes those values through output rect/cursor pointers. |

- [`io\input\GetKeyFromScancode`](../../docs/core_catalog/bindings/io.lm2#L541) — Get the key code corresponding to the given scancode according to the current keyboard layout.
- [`io\input\GetKeyboardFocus`](../../docs/core_catalog/bindings/io.lm2#L1246) — Query the window which currently has keyboard focus.
- [`io\input\GetKeyboardNameForID`](../../docs/core_catalog/bindings/io.lm2#L1472) — Get the name of a keyboard.
- [`io\input\GetKeyboardState`](../../docs/core_catalog/bindings/io.lm2#L2085) — Get a snapshot of the current state of the keyboard.
- [`io\input\GetKeyboards`](../../docs/core_catalog/bindings/io.lm2#L1640) — Get a list of currently connected keyboards.
- [`io\input\GetScancodeFromKey`](../../docs/core_catalog/bindings/io.lm2#L564) — Get the scancode corresponding to the given key code according to the current keyboard layout.
- [`io\input\GetScancodeFromName`](../../docs/core_catalog/bindings/io.lm2#L2075) — Get a scancode from a human-readable name.
- [`io\input\GetScancodeName`](../../docs/core_catalog/bindings/io.lm2#L1558) — Get a human-readable name for a scancode.
- [`io\input\GetTextInputArea`](../../docs/core_catalog/bindings/io.lm2#L2152) — Get the area used to type Unicode text input.
- [`io\input\HasKeyboard`](../../docs/core_catalog/bindings/io.lm2#L1271)
- [`io\input\HasScreenKeyboardSupport`](../../docs/core_catalog/bindings/io.lm2#L1281) — Check whether the platform has screen keyboard support.
- [`io\input\ResetKeyboard`](../../docs/core_catalog/bindings/io.lm2#L2185) — Clear the state of the keyboard.
- [`io\input\ScreenKeyboardShown`](../../docs/core_catalog/bindings/io.lm2#L2125) — Check whether the screen keyboard is shown for given window.
- [`io\input\SetScancodeName`](../../docs/core_catalog/bindings/io.lm2#L575) — Set a human-readable name for a scancode.
- [`io\input\SetTextInputArea`](../../docs/core_catalog/bindings/io.lm2#L1200) — Set the area used to type Unicode text input.
- [`io\input\StartTextInput`](../../docs/core_catalog/bindings/io.lm2#L2130) — Start accepting Unicode text input events in a window.
- [`io\input\StartTextInputWithProperties`](../../docs/core_catalog/bindings/io.lm2#L1030) — Start accepting Unicode text input events in a window, with properties describing the input.
- [`io\input\StopTextInput`](../../docs/core_catalog/bindings/io.lm2#L2135) — Stop receiving any text input events in a window.
- [`io\input\TextInputActive`](../../docs/core_catalog/bindings/io.lm2#L2140) — Check whether or not Unicode text input events are enabled for a window.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

No arguments. Returns the current SDL_Keymod keyboard-modifier mask.

- [`io\input\GetModState`](../../docs/core_catalog/bindings/io.lm2#L1251) — Get the current key modifier state for the keyboard.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

Modstate is the new SDL_Keymod mask to store as current modifier state.

- [`io\input\SetModState`](../../docs/core_catalog/bindings/io.lm2#L1548) — Set the current key modifier state for the keyboard.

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

- [`io\input\CaptureMouse`](../../docs/core_catalog/bindings/io.lm2#L430) — Capture the mouse and to track input outside an SDL window.
- [`io\input\CursorVisible`](../../docs/core_catalog/bindings/io.lm2#L1226)
- [`io\input\HasMouse`](../../docs/core_catalog/bindings/io.lm2#L1276)
- [`io\input\HideCursor`](../../docs/core_catalog/bindings/io.lm2#L1286)
- [`io\input\ShowCursor`](../../docs/core_catalog/bindings/io.lm2#L1311)
- [`io\input\WarpMouseGlobal`](../../docs/core_catalog/bindings/io.lm2#L452) — Move the mouse to the given position in global screen space.
- [`io\input\WarpMouseInWindow`](../../docs/core_catalog/bindings/io.lm2#L637) — Move the mouse cursor to the given position within the window.

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

| Arguments | Purpose and use |
| --- | --- |
| `data`, `mask`, `w`, `h` | CreateCursor reads two bit arrays for w × h pixels: data colors and mask. Width w is a multiple of 8; bits are packed by row. |
| `frames`, `frame_count`, `surface` | CreateColorCursor takes a surface image. CreateAnimatedCursor reads frame_count entries in frames, each describing an image and its duration. |
| `hot_x`, `hot_y` | The hotspot inside the image, in pixels: 0 ≤ hot_x < width and 0 ≤ hot_y < height. |
| `id` | An SDL_SystemCursor selects a standard system cursor. |

- [`io\input\CreateAnimatedCursor`](../../docs/core_catalog/bindings/io.lm2#L817) — Create an animated color cursor.
- [`io\input\CreateColorCursor`](../../docs/core_catalog/bindings/io.lm2#L786) — Create a color cursor.
- [`io\input\CreateCursor`](../../docs/core_catalog/bindings/io.lm2#L1216) — Create a cursor using the specified bitmap data and mask (in MSB format).
- [`io\input\CreateSystemCursor`](../../docs/core_catalog/bindings/io.lm2#L1352) — Create a system cursor.

### Completion and release

Completion operations close an exchange or release resources owned by an object.

Cursor is the created SDL cursor to release.

- [`io\input\DestroyCursor`](../../docs/core_catalog/bindings/io.lm2#L1660) — Free a previously-created cursor.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `x`, `y` | Output pointers. GetGlobalMouseState reports screen position; GetMouseState reports position in the focused window; GetRelativeMouseState reports accumulated motion since the preceding call. |
| `window` | The window whose relative mouse mode is queried. |
| `count` | The output length of the mouse-ID array returned by GetMice. |

GetCursor/GetDefaultCursor/GetMouseFocus take no arguments and return the current cursor, default cursor or mouse-focused window.

- [`io\input\GetCursor`](../../docs/core_catalog/bindings/io.lm2#L1236) — Get the active cursor.
- [`io\input\GetDefaultCursor`](../../docs/core_catalog/bindings/io.lm2#L1241) — Get the default cursor.
- [`io\input\GetGlobalMouseState`](../../docs/core_catalog/bindings/io.lm2#L2163) — Query the platform for the asynchronous mouse button state and the desktop-relative platform-cursor position.
- [`io\input\GetMice`](../../docs/core_catalog/bindings/io.lm2#L1645) — Get a list of currently connected mice.
- [`io\input\GetMouseFocus`](../../docs/core_catalog/bindings/io.lm2#L1256) — Get the window which currently has mouse focus.
- [`io\input\GetMouseState`](../../docs/core_catalog/bindings/io.lm2#L2168) — Query SDL's cache for the synchronous mouse button state and the window-relative SDL-cursor position.
- [`io\input\GetRelativeMouseState`](../../docs/core_catalog/bindings/io.lm2#L2173) — Query SDL's cache for the synchronous mouse button state and accumulated mouse delta since last call.
- [`io\input\GetWindowRelativeMouseMode`](../../docs/core_catalog/bindings/io.lm2#L2120) — Query whether relative mouse mode is enabled for a window.

### Device identity and properties

Names, identifiers and properties help select a device and inspect its characteristics.

Instance_id is the SDL_MouseID of the mouse whose name is requested.

- [`io\input\GetMouseNameForID`](../../docs/core_catalog/bindings/io.lm2#L1477) — Get the name of a mouse.

### Effects and indicators

The device receives vibration, haptic-effect or light-indicator settings.

No arguments. IsMouseHaptic checks haptic support; OpenHapticFromMouse opens the device for controlling mouse effects.

- [`io\input\IsMouseHaptic`](../../docs/core_catalog/bindings/io.lm2#L1291) — Query whether or not the current mouse has haptic capabilities.
- [`io\input\OpenHapticFromMouse`](../../docs/core_catalog/bindings/io.lm2#L1301) — Try to open a haptic device from the current mouse.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `cursor` | The cursor made current by SetCursor. |
| `window`, `enabled` | Window selects a window; enabled switches relative mouse mode on or off. |
| `callback`, `userdata` | Callback transforms relative mouse motion and receives userdata; NULL restores the default transform. |

- [`io\input\SetCursor`](../../docs/core_catalog/bindings/io.lm2#L1665) — Set the active cursor.
- [`io\input\SetRelativeMouseTransform`](../../docs/core_catalog/bindings/io.lm2#L490) — Set a user-defined function by which to transform relative mouse inputs.
- [`io\input\SetWindowRelativeMouseMode`](../../docs/core_catalog/bindings/io.lm2#L624) — Set relative mouse mode for a window.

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

- [`io\input\AddGamepadMapping`](../../docs/core_catalog/bindings/io.lm2#L2060) — Add support for gamepads that SDL is unaware of or change the binding of an existing gamepad.
- [`io\input\AddGamepadMappingsFromFile`](../../docs/core_catalog/bindings/io.lm2#L1710) — Load a set of gamepad mappings from a file.
- [`io\input\AddGamepadMappingsFromIO`](../../docs/core_catalog/bindings/io.lm2#L613) — Load a set of gamepad mappings from an SDL_IOStream.
- [`io\input\GetGamepadBindings`](../../docs/core_catalog/bindings/io.lm2#L1832) — Get the SDL joystick layer bindings for a gamepad.
- [`io\input\GetGamepadMapping`](../../docs/core_catalog/bindings/io.lm2#L1761) — Get the current mapping of a gamepad.
- [`io\input\GetGamepadMappingForGUID`](../../docs/core_catalog/bindings/io.lm2#L1342) — Get the gamepad mapping string for a given GUID.
- [`io\input\GetGamepadMappingForID`](../../docs/core_catalog/bindings/io.lm2#L1377) — Get the mapping of a gamepad.
- [`io\input\GetGamepadMappings`](../../docs/core_catalog/bindings/io.lm2#L1620) — Get the current gamepad mappings.
- [`io\input\ReloadGamepadMappings`](../../docs/core_catalog/bindings/io.lm2#L1306) — Reinitialize the SDL mapping database to its initial state.
- [`io\input\SetGamepadMapping`](../../docs/core_catalog/bindings/io.lm2#L553) — Set the current mapping of a joystick or gamepad.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `desc` | The virtual-joystick description: controls and device handlers for AttachVirtualJoystick. |
| `instance_id` | A device ID for detaching a virtual joystick or checking its kind. |
| `gamepad`, `joystick` | The open device whose connection is checked by Connected. |

Has*/EventsEnabled query device presence and event enablement; Update* refreshes state. LockJoysticks/UnlockJoysticks form a paired joystick-access lock. These operations take no arguments.

- [`io\input\AttachVirtualJoystick`](../../docs/core_catalog/bindings/io.lm2#L1675) — Attach a new virtual joystick.
- [`io\input\DetachVirtualJoystick`](../../docs/core_catalog/bindings/io.lm2#L1362) — Detach a virtual joystick.
- [`io\input\GamepadConnected`](../../docs/core_catalog/bindings/io.lm2#L1736) — Check if a gamepad has been opened and is currently connected.
- [`io\input\GamepadEventsEnabled`](../../docs/core_catalog/bindings/io.lm2#L1231) — Query the state of gamepad event processing.
- [`io\input\HasGamepad`](../../docs/core_catalog/bindings/io.lm2#L1261)
- [`io\input\HasJoystick`](../../docs/core_catalog/bindings/io.lm2#L1266)
- [`io\input\IsGamepad`](../../docs/core_catalog/bindings/io.lm2#L1492) — Check if the given joystick is supported by the gamepad interface.
- [`io\input\IsJoystickVirtual`](../../docs/core_catalog/bindings/io.lm2#L1497) — Query whether or not a joystick is virtual.
- [`io\input\JoystickConnected`](../../docs/core_catalog/bindings/io.lm2#L2034) — Get the status of a specified joystick.
- [`io\input\JoystickEventsEnabled`](../../docs/core_catalog/bindings/io.lm2#L1296) — Query the state of joystick event processing.
- [`io\input\LockJoysticks`](../../docs/core_catalog/bindings/io.lm2#L2181) — Locking for atomic access to the joystick API.
- [`io\input\UnlockJoysticks`](../../docs/core_catalog/bindings/io.lm2#L2187) — Unlocking for atomic access to the joystick API.
- [`io\input\UpdateGamepads`](../../docs/core_catalog/bindings/io.lm2#L2189) — Manually pump gamepad updates if not using the loop.
- [`io\input\UpdateJoysticks`](../../docs/core_catalog/bindings/io.lm2#L2191) — Update the current state of the open joysticks.

### Completion and release

Completion operations close an exchange or release resources owned by an object.

Gamepad or joystick is the open device closed by the corresponding function.

- [`io\input\CloseGamepad`](../../docs/core_catalog/bindings/io.lm2#L1731) — Close a gamepad previously opened with SDL_OpenGamepad().
- [`io\input\CloseJoystick`](../../docs/core_catalog/bindings/io.lm2#L1939) — Close a joystick previously opened with SDL_OpenJoystick().

### Axes and directional controls

An axis, ball or hat value describes the current position of that input control.

| Arguments | Purpose and use |
| --- | --- |
| `gamepad`, `joystick` | The open device to read; SetJoystickVirtual* takes a virtual joystick. |
| `axis`, `str`, `ball`, `hat` | Gamepad axis is an SDL_GamepadAxis; joystick axis is a zero-based index. Ball and hat also use indices. Str is an axis name for string conversion. |
| `state`, `dx`, `dy` | Outputs: the initial axis value in state or relative trackball motion in dx/dy. |
| `value`, `xrel`, `yrel` | Virtual-device inputs: value sets a Sint16 axis value or an SDL_HAT_* mask; xrel/yrel supplies relative trackball motion. |

- [`io\input\GamepadHasAxis`](../../docs/core_catalog/bindings/io.lm2#L962) — Query whether a gamepad has a given axis.
- [`io\input\GetGamepadAppleSFSymbolsNameForAxis`](../../docs/core_catalog/bindings/io.lm2#L967)
- [`io\input\GetGamepadAxis`](../../docs/core_catalog/bindings/io.lm2#L972) — Get the current state of an axis control on a gamepad.
- [`io\input\GetGamepadAxisFromString`](../../docs/core_catalog/bindings/io.lm2#L2095) — Convert a string into SDL_GamepadAxis enum.
- [`io\input\GetGamepadStringForAxis`](../../docs/core_catalog/bindings/io.lm2#L1322) — Convert from an SDL_GamepadAxis enum to a string.
- [`io\input\GetJoystickAxis`](../../docs/core_catalog/bindings/io.lm2#L727) — Get the current state of an axis control on a joystick.
- [`io\input\GetJoystickAxisInitialState`](../../docs/core_catalog/bindings/io.lm2#L925) — Get the initial state of an axis control on a joystick.
- [`io\input\GetJoystickBall`](../../docs/core_catalog/bindings/io.lm2#L939) — Get the ball axis change since the last poll.
- [`io\input\GetJoystickHat`](../../docs/core_catalog/bindings/io.lm2#L749) — Get the current state of a POV hat on a joystick.
- [`io\input\GetNumJoystickBalls`](../../docs/core_catalog/bindings/io.lm2#L2014) — Get the number of trackballs on a joystick.
- [`io\input\GetNumJoystickHats`](../../docs/core_catalog/bindings/io.lm2#L2024) — Get the number of POV hats on a joystick.
- [`io\input\SetJoystickVirtualAxis`](../../docs/core_catalog/bindings/io.lm2#L859) — Set the state of an axis on an opened virtual joystick.
- [`io\input\SetJoystickVirtualBall`](../../docs/core_catalog/bindings/io.lm2#L900) — Generate ball motion on an opened virtual joystick.
- [`io\input\SetJoystickVirtualHat`](../../docs/core_catalog/bindings/io.lm2#L871) — Set the state of a hat on an opened virtual joystick.

### Buttons and their labels

Functions read button states and associate identifiers with labels.

| Arguments | Purpose and use |
| --- | --- |
| `gamepad`, `button`, `joystick` | The open device and selected button. A gamepad uses SDL_GamepadButton; a joystick uses a zero-based index. |
| `str`, `type` | Str is a button name to convert; type is an SDL_GamepadType used to choose the button label for that controller kind. |
| `down` | New virtual-joystick button state: true is pressed; false is released. |

- [`io\input\GamepadHasButton`](../../docs/core_catalog/bindings/io.lm2#L983) — Query whether a gamepad has a given button.
- [`io\input\GetGamepadAppleSFSymbolsNameForButton`](../../docs/core_catalog/bindings/io.lm2#L988)
- [`io\input\GetGamepadButton`](../../docs/core_catalog/bindings/io.lm2#L993) — Get the current state of a button on a gamepad.
- [`io\input\GetGamepadButtonFromString`](../../docs/core_catalog/bindings/io.lm2#L2100) — Convert a string into an SDL_GamepadButton enum.
- [`io\input\GetGamepadButtonLabel`](../../docs/core_catalog/bindings/io.lm2#L998) — Get the label of a button on a gamepad.
- [`io\input\GetGamepadButtonLabelForType`](../../docs/core_catalog/bindings/io.lm2#L1609) — Get the label of a button on a gamepad.
- [`io\input\GetGamepadStringForButton`](../../docs/core_catalog/bindings/io.lm2#L1332) — Convert from an SDL_GamepadButton enum to a string.
- [`io\input\GetJoystickButton`](../../docs/core_catalog/bindings/io.lm2#L738) — Get the current state of a button on a joystick.
- [`io\input\GetNumJoystickButtons`](../../docs/core_catalog/bindings/io.lm2#L2019) — Get the number of buttons on a joystick.
- [`io\input\SetJoystickVirtualButton`](../../docs/core_catalog/bindings/io.lm2#L773) — Set the state of a button on an opened virtual joystick.

### Sensors and touchpads

Dedicated functions obtain sensor data and touchpad contacts for the selected device.

| Arguments | Purpose and use |
| --- | --- |
| `gamepad`, `type`, `joystick`, `enabled` | The device and SDL_SensorType select a sensor; enabled enables its data reporting. |
| `data`, `num_values`, `sensor_timestamp` | GetGamepadSensorData writes num_values float values to data. SendJoystickVirtualSensorData reads the array; sensor_timestamp is the reading time in nanoseconds. |
| `touchpad`, `finger` | Touchpad and finger indices select the contact. |
| `down`, `x`, `y`, `pressure` | GetGamepadTouchpadFinger writes contact state; SetJoystickVirtualTouchpad takes new values. X/y are normalized from 0 to 1 from the upper-left corner; pressure supplies pressure and down indicates contact. |

GetGamepadSensorDataRate returns the sensor update frequency in hertz.

- [`io\input\GamepadHasSensor`](../../docs/core_catalog/bindings/io.lm2#L1009)
- [`io\input\GamepadSensorEnabled`](../../docs/core_catalog/bindings/io.lm2#L1014) — Query whether sensor data reporting is enabled for a gamepad.
- [`io\input\GetGamepadSensorData`](../../docs/core_catalog/bindings/io.lm2#L1151) — Get the current state of a gamepad sensor.
- [`io\input\GetGamepadSensorDataRate`](../../docs/core_catalog/bindings/io.lm2#L1019) — Get the data rate (number of events per second) of a gamepad sensor.
- [`io\input\GetGamepadTouchpadFinger`](../../docs/core_catalog/bindings/io.lm2#L834) — Get the current state of a finger on a touchpad on a gamepad.
- [`io\input\GetNumGamepadTouchpadFingers`](../../docs/core_catalog/bindings/io.lm2#L673) — Get the number of supported simultaneous fingers on a touchpad on a game gamepad.
- [`io\input\GetNumGamepadTouchpads`](../../docs/core_catalog/bindings/io.lm2#L1816) — Get the number of touchpads on a gamepad.
- [`io\input\SendJoystickVirtualSensorData`](../../docs/core_catalog/bindings/io.lm2#L1058) — Send a sensor update for an opened virtual joystick.
- [`io\input\SetGamepadSensorEnabled`](../../docs/core_catalog/bindings/io.lm2#L1043) — Set whether data reporting for a gamepad sensor is enabled.
- [`io\input\SetJoystickVirtualTouchpad`](../../docs/core_catalog/bindings/io.lm2#L803) — Set touchpad finger state on an opened virtual joystick.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `gamepad`, `joystick` | The open device for querying connection, power, or an associated joystick/Steam handle. |
| `percent` | The output charge percentage; -1 means unknown. |
| `count` | The output number of IDs in the returned device list. |

- [`io\input\GetGamepadConnectionState`](../../docs/core_catalog/bindings/io.lm2#L1741) — Get the connection state of a gamepad.
- [`io\input\GetGamepadJoystick`](../../docs/core_catalog/bindings/io.lm2#L1756) — Get the underlying joystick from a gamepad.
- [`io\input\GetGamepadPowerInfo`](../../docs/core_catalog/bindings/io.lm2#L1843) — Get the battery state of a gamepad.
- [`io\input\GetGamepadSteamHandle`](../../docs/core_catalog/bindings/io.lm2#L1801) — Get the Steam Input handle of an opened gamepad, if available.
- [`io\input\GetGamepads`](../../docs/core_catalog/bindings/io.lm2#L1625) — Get a list of currently connected gamepads.
- [`io\input\GetJoystickConnectionState`](../../docs/core_catalog/bindings/io.lm2#L1944) — Get the connection state of a joystick.
- [`io\input\GetJoystickPowerInfo`](../../docs/core_catalog/bindings/io.lm2#L2050) — Get the battery state of a joystick.
- [`io\input\GetJoysticks`](../../docs/core_catalog/bindings/io.lm2#L1635) — Get a list of currently connected joysticks.

### Device identity and properties

Names, identifiers and properties help select a device and inspect its characteristics.

| Arguments | Purpose and use |
| --- | --- |
| `gamepad`, `instance_id`, `joystick` | The open device or its ID for querying its name, properties and identifiers. |
| `player_index` | The player index: an input when finding a device or assigning its index with Set*PlayerIndex. |
| `guid`, `vendor`, `product`, `version`, `crc16` | GetJoystickGUIDInfo decodes the input GUID and writes vendor/product/version/crc16 through output pointers. |
| `type`, `str` | An SDL_GamepadType and its string name for conversion in either direction. |

- [`io\input\GetGamepadFirmwareVersion`](../../docs/core_catalog/bindings/io.lm2#L1746) — Get the firmware version of an opened gamepad, if available.
- [`io\input\GetGamepadFromID`](../../docs/core_catalog/bindings/io.lm2#L1367) — Get the SDL_Gamepad associated with a joystick instance ID, if it has been opened.
- [`io\input\GetGamepadFromPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L473) — Get the SDL_Gamepad associated with a player index.
- [`io\input\GetGamepadGUIDForID`](../../docs/core_catalog/bindings/io.lm2#L1372) — Get the implementation-dependent GUID of a gamepad.
- [`io\input\GetGamepadID`](../../docs/core_catalog/bindings/io.lm2#L1751) — Get the instance ID of an opened gamepad.
- [`io\input\GetGamepadName`](../../docs/core_catalog/bindings/io.lm2#L1766) — Get the implementation-dependent name for an opened gamepad.
- [`io\input\GetGamepadNameForID`](../../docs/core_catalog/bindings/io.lm2#L1382) — Get the implementation dependent name of a gamepad.
- [`io\input\GetGamepadPath`](../../docs/core_catalog/bindings/io.lm2#L1771) — Get the implementation-dependent path for an opened gamepad.
- [`io\input\GetGamepadPathForID`](../../docs/core_catalog/bindings/io.lm2#L1387) — Get the implementation dependent path of a gamepad.
- [`io\input\GetGamepadPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L1776) — Get the player index of an opened gamepad.
- [`io\input\GetGamepadPlayerIndexForID`](../../docs/core_catalog/bindings/io.lm2#L1392) — Get the player index of a gamepad.
- [`io\input\GetGamepadProduct`](../../docs/core_catalog/bindings/io.lm2#L1781) — Get the USB product ID of an opened gamepad, if available.
- [`io\input\GetGamepadProductForID`](../../docs/core_catalog/bindings/io.lm2#L1397) — Get the USB product ID of a gamepad, if available.
- [`io\input\GetGamepadProductVersion`](../../docs/core_catalog/bindings/io.lm2#L1786) — Get the product version of an opened gamepad, if available.
- [`io\input\GetGamepadProductVersionForID`](../../docs/core_catalog/bindings/io.lm2#L1402) — Get the product version of a gamepad, if available.
- [`io\input\GetGamepadProperties`](../../docs/core_catalog/bindings/io.lm2#L1791) — Get the properties associated with an opened gamepad.
- [`io\input\GetGamepadSerial`](../../docs/core_catalog/bindings/io.lm2#L1796) — Get the serial number of an opened gamepad, if available.
- [`io\input\GetGamepadStringForType`](../../docs/core_catalog/bindings/io.lm2#L1593) — Convert from an SDL_GamepadType enum to a string.
- [`io\input\GetGamepadType`](../../docs/core_catalog/bindings/io.lm2#L1806) — Get the type of an opened gamepad.
- [`io\input\GetGamepadTypeForID`](../../docs/core_catalog/bindings/io.lm2#L1407) — Get the type of a gamepad.
- [`io\input\GetGamepadTypeFromString`](../../docs/core_catalog/bindings/io.lm2#L2105) — Convert a string into SDL_GamepadType enum.
- [`io\input\GetGamepadVendor`](../../docs/core_catalog/bindings/io.lm2#L1811) — Get the USB vendor ID of an opened gamepad, if available.
- [`io\input\GetGamepadVendorForID`](../../docs/core_catalog/bindings/io.lm2#L1412) — Get the USB vendor ID of a gamepad, if available.
- [`io\input\GetJoystickFirmwareVersion`](../../docs/core_catalog/bindings/io.lm2#L1949) — Get the firmware version of an opened joystick, if available.
- [`io\input\GetJoystickFromID`](../../docs/core_catalog/bindings/io.lm2#L1427) — Get the SDL_Joystick associated with an instance ID, if it has been opened.
- [`io\input\GetJoystickFromPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L478) — Get the SDL_Joystick associated with a player index.
- [`io\input\GetJoystickGUID`](../../docs/core_catalog/bindings/io.lm2#L1954) — Get the implementation-dependent GUID for the joystick.
- [`io\input\GetJoystickGUIDForID`](../../docs/core_catalog/bindings/io.lm2#L1432) — Get the implementation-dependent GUID of a joystick.
- [`io\input\GetJoystickGUIDInfo`](../../docs/core_catalog/bindings/io.lm2#L601) — Get the device information encoded in a SDL_GUID structure.
- [`io\input\GetJoystickID`](../../docs/core_catalog/bindings/io.lm2#L1959) — Get the instance ID of an opened joystick.
- [`io\input\GetJoystickName`](../../docs/core_catalog/bindings/io.lm2#L1964) — Get the implementation dependent name of a joystick.
- [`io\input\GetJoystickNameForID`](../../docs/core_catalog/bindings/io.lm2#L1437) — Get the implementation dependent name of a joystick.
- [`io\input\GetJoystickPath`](../../docs/core_catalog/bindings/io.lm2#L1969) — Get the implementation dependent path of a joystick.
- [`io\input\GetJoystickPathForID`](../../docs/core_catalog/bindings/io.lm2#L1442) — Get the implementation dependent path of a joystick.
- [`io\input\GetJoystickPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L1974) — Get the player index of an opened joystick.
- [`io\input\GetJoystickPlayerIndexForID`](../../docs/core_catalog/bindings/io.lm2#L1447) — Get the player index of a joystick.
- [`io\input\GetJoystickProduct`](../../docs/core_catalog/bindings/io.lm2#L1979) — Get the USB product ID of an opened joystick, if available.
- [`io\input\GetJoystickProductForID`](../../docs/core_catalog/bindings/io.lm2#L1452) — Get the USB product ID of a joystick, if available.
- [`io\input\GetJoystickProductVersion`](../../docs/core_catalog/bindings/io.lm2#L1984) — Get the product version of an opened joystick, if available.
- [`io\input\GetJoystickProductVersionForID`](../../docs/core_catalog/bindings/io.lm2#L1457) — Get the product version of a joystick, if available.
- [`io\input\GetJoystickProperties`](../../docs/core_catalog/bindings/io.lm2#L1989) — Get the properties associated with a joystick.
- [`io\input\GetJoystickSerial`](../../docs/core_catalog/bindings/io.lm2#L1994) — Get the serial number of an opened joystick, if available.
- [`io\input\GetJoystickType`](../../docs/core_catalog/bindings/io.lm2#L1999) — Get the type of an opened joystick.
- [`io\input\GetJoystickTypeForID`](../../docs/core_catalog/bindings/io.lm2#L1462) — Get the type of a joystick, if available.
- [`io\input\GetJoystickVendor`](../../docs/core_catalog/bindings/io.lm2#L2004) — Get the USB vendor ID of an opened joystick, if available.
- [`io\input\GetJoystickVendorForID`](../../docs/core_catalog/bindings/io.lm2#L1467) — Get the USB vendor ID of a joystick, if available.
- [`io\input\GetNumJoystickAxes`](../../docs/core_catalog/bindings/io.lm2#L2009) — Get the number of general axis controls on a joystick.
- [`io\input\GetRealGamepadType`](../../docs/core_catalog/bindings/io.lm2#L1821) — Get the type of an opened gamepad, ignoring any mapping override.
- [`io\input\GetRealGamepadTypeForID`](../../docs/core_catalog/bindings/io.lm2#L1487) — Get the type of a gamepad, ignoring any mapping override.
- [`io\input\SetGamepadPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L662) — Set the player index of an opened gamepad.
- [`io\input\SetJoystickPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L760) — Set the player index of an opened joystick.

### Effects and indicators

The device receives vibration, haptic-effect or light-indicator settings.

| Arguments | Purpose and use |
| --- | --- |
| `joystick`, `gamepad` | The open device receiving effects or an LED color. |
| `low_frequency_rumble`, `high_frequency_rumble`, `duration_ms`, `left_rumble`, `right_rumble` | The respective motor strengths use Uint16 values from 0 to 65535; duration is milliseconds. Zero strengths stop rumble. |
| `data`, `size` | Send*Effect reads an effect description from the size-byte input buffer; its format is device-specific. |
| `red`, `green`, `blue` | Input LED components from 0 to 255. |

- [`io\input\IsJoystickHaptic`](../../docs/core_catalog/bindings/io.lm2#L2029) — Query if a joystick has haptic features.
- [`io\input\OpenHapticFromJoystick`](../../docs/core_catalog/bindings/io.lm2#L2039) — Open a haptic device for use from a joystick device.
- [`io\input\RumbleGamepad`](../../docs/core_catalog/bindings/io.lm2#L1085) — Start a rumble effect on a gamepad.
- [`io\input\RumbleGamepadTriggers`](../../docs/core_catalog/bindings/io.lm2#L1072) — Start a rumble effect in the gamepad's triggers.
- [`io\input\RumbleJoystick`](../../docs/core_catalog/bindings/io.lm2#L1124) — Start a rumble effect.
- [`io\input\RumbleJoystickTriggers`](../../docs/core_catalog/bindings/io.lm2#L1111) — Start a rumble effect in the joystick's triggers.
- [`io\input\SendGamepadEffect`](../../docs/core_catalog/bindings/io.lm2#L1176) — Send a gamepad specific effect packet.
- [`io\input\SendJoystickEffect`](../../docs/core_catalog/bindings/io.lm2#L1188) — Send a joystick specific effect packet.
- [`io\input\SetGamepadLED`](../../docs/core_catalog/bindings/io.lm2#L1098) — Update a gamepad's LED color.
- [`io\input\SetJoystickLED`](../../docs/core_catalog/bindings/io.lm2#L1137) — Update a joystick's LED color.

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

Instance_id is the device SDL_JoystickID; Open returns an open gamepad or joystick for subsequent operations.

- [`io\input\OpenGamepad`](../../docs/core_catalog/bindings/io.lm2#L1502) — Open a gamepad for use.
- [`io\input\OpenJoystick`](../../docs/core_catalog/bindings/io.lm2#L1512) — Open a joystick for use.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

Enabled switches gamepad or joystick events on or off.

- [`io\input\SetGamepadEventsEnabled`](../../docs/core_catalog/bindings/io.lm2#L435) — Set the state of gamepad event processing.
- [`io\input\SetJoystickEventsEnabled`](../../docs/core_catalog/bindings/io.lm2#L440) — Set the state of joystick event processing.

<a id="purpose-touch"></a>
## Touch and pen input

A touch contact or pen has an identifier and coordinates; additional properties depend on the device.

| Arguments | Purpose and use |
| --- | --- |
| `instance_id` | An SDL_PenID for a pen-kind query or an SDL_HapticID for opening a haptic device. |
| `touchID` | The touch device whose name, type or current contacts are queried. |
| `count` | The output number of devices or fingers in the returned array. |

- [`io\input\GetPenDeviceType`](../../docs/core_catalog/bindings/io.lm2#L1482) — Get the device type of the given pen.
- [`io\input\GetTouchDeviceName`](../../docs/core_catalog/bindings/io.lm2#L1568) — Get the touch device name as reported from the driver.
- [`io\input\GetTouchDeviceType`](../../docs/core_catalog/bindings/io.lm2#L1573) — Get the type of the given touch device.
- [`io\input\GetTouchDevices`](../../docs/core_catalog/bindings/io.lm2#L1650) — Get a list of registered touch devices.
- [`io\input\GetTouchFingers`](../../docs/core_catalog/bindings/io.lm2#L586) — Get a list of active fingers for a given touch device.
- [`io\input\OpenHaptic`](../../docs/core_catalog/bindings/io.lm2#L1507) — Open a haptic device for use.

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

- [`io\input\CloseHaptic`](../../docs/core_catalog/bindings/io.lm2#L1853) — Close a haptic device previously opened with SDL_OpenHaptic().
- [`io\input\CreateHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L1924) — Create a new haptic effect on a specified device.
- [`io\input\DestroyHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L695) — Destroy a haptic effect on the device.
- [`io\input\GetHapticEffectStatus`](../../docs/core_catalog/bindings/io.lm2#L700) — Get the status of the current effect on the specified haptic device.
- [`io\input\GetHapticFeatures`](../../docs/core_catalog/bindings/io.lm2#L1858) — Get the haptic device's supported features in bitwise manner.
- [`io\input\GetHapticFromID`](../../docs/core_catalog/bindings/io.lm2#L1417) — Get the SDL_Haptic associated with an instance ID, if it has been opened.
- [`io\input\GetHapticID`](../../docs/core_catalog/bindings/io.lm2#L1863) — Get the instance ID of an opened haptic device.
- [`io\input\GetHapticName`](../../docs/core_catalog/bindings/io.lm2#L1868) — Get the implementation dependent name of a haptic device.
- [`io\input\GetHapticNameForID`](../../docs/core_catalog/bindings/io.lm2#L1422) — Get the implementation dependent name of a haptic device.
- [`io\input\GetHaptics`](../../docs/core_catalog/bindings/io.lm2#L1630) — Get a list of currently connected haptic devices.
- [`io\input\GetMaxHapticEffects`](../../docs/core_catalog/bindings/io.lm2#L1873) — Get the number of effects a haptic device can store.
- [`io\input\GetMaxHapticEffectsPlaying`](../../docs/core_catalog/bindings/io.lm2#L1878) — Get the number of effects a haptic device can play at the same time.
- [`io\input\GetNumHapticAxes`](../../docs/core_catalog/bindings/io.lm2#L1883) — Get the number of haptic axes the device has.
- [`io\input\HapticEffectSupported`](../../docs/core_catalog/bindings/io.lm2#L1929) — Check to see if an effect is supported by a haptic device.
- [`io\input\HapticRumbleSupported`](../../docs/core_catalog/bindings/io.lm2#L1888) — Check whether rumble is supported on a haptic device.
- [`io\input\InitHapticRumble`](../../docs/core_catalog/bindings/io.lm2#L1893) — Initialize a haptic device for simple rumble playback.
- [`io\input\PauseHaptic`](../../docs/core_catalog/bindings/io.lm2#L1898) — Pause a haptic device.
- [`io\input\PlayHapticRumble`](../../docs/core_catalog/bindings/io.lm2#L650) — Run a simple rumble effect on a haptic device.
- [`io\input\ResumeHaptic`](../../docs/core_catalog/bindings/io.lm2#L1903) — Resume a haptic device.
- [`io\input\RunHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L847) — Run the haptic effect on its associated haptic device.
- [`io\input\SetHapticAutocenter`](../../docs/core_catalog/bindings/io.lm2#L684) — Set the global autocenter of the device.
- [`io\input\SetHapticGain`](../../docs/core_catalog/bindings/io.lm2#L716) — Set the global gain of the specified haptic device.
- [`io\input\StopHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L705) — Stop the haptic effect on its associated haptic device.
- [`io\input\StopHapticEffects`](../../docs/core_catalog/bindings/io.lm2#L1908) — Stop all the currently playing effects on a haptic device.
- [`io\input\StopHapticRumble`](../../docs/core_catalog/bindings/io.lm2#L1913) — Stop the simple rumble on a haptic device.
- [`io\input\UpdateHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L913) — Update the properties of an effect.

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

- [`io\input\AddEventWatch`](../../docs/core_catalog/bindings/io.lm2#L501) — Add a callback to be triggered when an event is added to the event queue.
- [`io\input\EventEnabled`](../../docs/core_catalog/bindings/io.lm2#L1583) — Query the state of processing events by type.
- [`io\input\FilterEvents`](../../docs/core_catalog/bindings/io.lm2#L506) — Run a specific filter function on the current event queue, removing any events for which the filter returns false.
- [`io\input\FlushEvent`](../../docs/core_catalog/bindings/io.lm2#L1588) — Clear events of a specific type from the event queue.
- [`io\input\FlushEvents`](../../docs/core_catalog/bindings/io.lm2#L1533) — Clear events of a range of types from the event queue.
- [`io\input\HasEvent`](../../docs/core_catalog/bindings/io.lm2#L1598) — Check for the existence of a certain event type in the event queue.
- [`io\input\HasEvents`](../../docs/core_catalog/bindings/io.lm2#L1538) — Check for the existence of certain event types in the event queue.
- [`io\input\PeepEvents`](../../docs/core_catalog/bindings/io.lm2#L886)
- [`io\input\PollEvent`](../../docs/core_catalog/bindings/io.lm2#L1690) — Poll for currently pending events.
- [`io\input\PumpEvents`](../../docs/core_catalog/bindings/io.lm2#L2183) — Pump the event loop, gathering events from the input devices.
- [`io\input\PushEvent`](../../docs/core_catalog/bindings/io.lm2#L1695) — Add an event to the event queue.
- [`io\input\RegisterEvents`](../../docs/core_catalog/bindings/io.lm2#L463) — Allocate a set of user-defined events, and return the beginning event number for that set of events.
- [`io\input\RemoveEventWatch`](../../docs/core_catalog/bindings/io.lm2#L511) — Remove an event watch callback added with SDL_AddEventWatch().
- [`io\input\WaitEvent`](../../docs/core_catalog/bindings/io.lm2#L1700) — Wait indefinitely for the next available event.
- [`io\input\WaitEventTimeout`](../../docs/core_catalog/bindings/io.lm2#L951) — Wait until the specified timeout (in milliseconds) for the next available event.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `event`, `buf`, `buflen` | Event is the input event. GetEventDescription writes its description to buf of buflen bytes; GetWindowFromEvent returns its associated window. |
| `filter`, `userdata` | Output pointers for the installed event filter and its associated data. |

- [`io\input\GetEventDescription`](../../docs/core_catalog/bindings/io.lm2#L1164) — Generate an English description of an event.
- [`io\input\GetEventFilter`](../../docs/core_catalog/bindings/io.lm2#L1721) — Query the current event filter.
- [`io\input\GetWindowFromEvent`](../../docs/core_catalog/bindings/io.lm2#L1685) — Get window associated with an event.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `type`, `enabled` | Type selects an SDL event type; enabled enables or disables its delivery. |
| `filter`, `userdata` | The new event filter and data for its calls; the filter decides whether to admit an event to the queue. |

- [`io\input\SetEventEnabled`](../../docs/core_catalog/bindings/io.lm2#L528) — Set the state of processing events by type.
- [`io\input\SetEventFilter`](../../docs/core_catalog/bindings/io.lm2#L516) — Set up a filter to process all events before they are added to the internal event queue.

[All operator groups](../operators.en.md)
