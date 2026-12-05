# Input devices

Input devices — the SDL 3 library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `io\input`.

Events report input changes, while state queries return the current position, button or axis. Select a device, process events and use its scales and identifiers; a gamepad exposes a standard layout over a particular joystick.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/io.lm2#L471) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`io\input\ClearComposition`](../../docs/core_catalog/bindings/io.lm2#L4645) — Dismiss the composition window/IME without disabling the subsystem.

### Device identity and properties

Names, identifiers and properties help select a device and inspect its characteristics.

Name is the textual key name for GetKeyFromName; key is an SDL_Keycode for the reverse GetKeyName conversion.

- [`io\input\GetKeyFromName`](../../docs/core_catalog/bindings/io.lm2#L4757) — Get a key code from a human-readable name.
- [`io\input\GetKeyName`](../../docs/core_catalog/bindings/io.lm2#L4759) — Get a human-readable name for a key.

### Keys and text input

Key codes and text input have separate representations; use the form matching the event kind.

| Arguments | Purpose and use |
| --- | --- |
| `scancode`, `key`, `name` | Scancode identifies a physical key; key is an SDL_Keycode. Name is used for lookup by name or naming a scancode. |
| `modstate`, `key_event` | GetKeyFromScancode takes a modifier mask and key_event: true for a keycode used in keyboard events. Conversely, GetScancodeFromKey writes required modifiers through modstate. |
| `instance_id`, `numkeys`, `count` | Instance_id selects a keyboard; count receives the keyboard-list length, and numkeys the returned key-state array length. |
| `window`, `props` | Window selects the text-input window; props configures StartTextInputWithProperties. Start/Stop enables or disables input; Active/ScreenKeyboardShown queries state. |
| `rect`, `cursor` | SetTextInputArea takes a rectangle in window coordinates and a cursor offset relative to rect.x. GetTextInputArea writes those values through output rect/cursor pointers. |

- [`io\input\GetKeyFromScancode`](../../docs/core_catalog/bindings/io.lm2#L4758) — Get the key code corresponding to the given scancode according to the current keyboard layout.
- [`io\input\GetKeyboardFocus`](../../docs/core_catalog/bindings/io.lm2#L4760) — Query the window which currently has keyboard focus.
- [`io\input\GetKeyboardNameForID`](../../docs/core_catalog/bindings/io.lm2#L4761) — Get the name of a keyboard.
- [`io\input\GetKeyboardState`](../../docs/core_catalog/bindings/io.lm2#L4762) — Get a snapshot of the current state of the keyboard.
- [`io\input\GetKeyboards`](../../docs/core_catalog/bindings/io.lm2#L4763) — Get a list of currently connected keyboards.
- [`io\input\GetScancodeFromKey`](../../docs/core_catalog/bindings/io.lm2#L4782) — Get the scancode corresponding to the given key code according to the current keyboard layout.
- [`io\input\GetScancodeFromName`](../../docs/core_catalog/bindings/io.lm2#L4783) — Get a scancode from a human-readable name.
- [`io\input\GetScancodeName`](../../docs/core_catalog/bindings/io.lm2#L4784) — Get a human-readable name for a scancode.
- [`io\input\GetTextInputArea`](../../docs/core_catalog/bindings/io.lm2#L4785) — Get the area used to type Unicode text input.
- [`io\input\HasKeyboard`](../../docs/core_catalog/bindings/io.lm2#L4798)
- [`io\input\HasScreenKeyboardSupport`](../../docs/core_catalog/bindings/io.lm2#L4800) — Check whether the platform has screen keyboard support.
- [`io\input\ResetKeyboard`](../../docs/core_catalog/bindings/io.lm2#L4824) — Clear the state of the keyboard.
- [`io\input\ScreenKeyboardShown`](../../docs/core_catalog/bindings/io.lm2#L4831) — Check whether the screen keyboard is shown for given window.
- [`io\input\SetScancodeName`](../../docs/core_catalog/bindings/io.lm2#L4855) — Set a human-readable name for a scancode.
- [`io\input\SetTextInputArea`](../../docs/core_catalog/bindings/io.lm2#L4856) — Set the area used to type Unicode text input.
- [`io\input\StartTextInput`](../../docs/core_catalog/bindings/io.lm2#L4859) — Start accepting Unicode text input events in a window.
- [`io\input\StartTextInputWithProperties`](../../docs/core_catalog/bindings/io.lm2#L4860) — Start accepting Unicode text input events in a window, with properties describing the input.
- [`io\input\StopTextInput`](../../docs/core_catalog/bindings/io.lm2#L4864) — Stop receiving any text input events in a window.
- [`io\input\TextInputActive`](../../docs/core_catalog/bindings/io.lm2#L4865) — Check whether or not Unicode text input events are enabled for a window.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

No arguments. Returns the current SDL_Keymod keyboard-modifier mask.

- [`io\input\GetModState`](../../docs/core_catalog/bindings/io.lm2#L4767) — Get the current key modifier state for the keyboard.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

Modstate is the new SDL_Keymod mask to store as current modifier state.

- [`io\input\SetModState`](../../docs/core_catalog/bindings/io.lm2#L4853) — Set the current key modifier state for the keyboard.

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

- [`io\input\CaptureMouse`](../../docs/core_catalog/bindings/io.lm2#L4644) — Capture the mouse and to track input outside an SDL window.
- [`io\input\CursorVisible`](../../docs/core_catalog/bindings/io.lm2#L4654)
- [`io\input\HasMouse`](../../docs/core_catalog/bindings/io.lm2#L4799)
- [`io\input\HideCursor`](../../docs/core_catalog/bindings/io.lm2#L4801)
- [`io\input\ShowCursor`](../../docs/core_catalog/bindings/io.lm2#L4858)
- [`io\input\WarpMouseGlobal`](../../docs/core_catalog/bindings/io.lm2#L4872) — Move the mouse to the given position in global screen space.
- [`io\input\WarpMouseInWindow`](../../docs/core_catalog/bindings/io.lm2#L4873) — Move the mouse cursor to the given position within the window.

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

| Arguments | Purpose and use |
| --- | --- |
| `data`, `mask`, `w`, `h` | CreateCursor reads two bit arrays for w × h pixels: data colors and mask. Width w is a multiple of 8; bits are packed by row. |
| `frames`, `frame_count`, `surface` | CreateColorCursor takes a surface image. CreateAnimatedCursor reads frame_count entries in frames, each describing an image and its duration. |
| `hot_x`, `hot_y` | The hotspot inside the image, in pixels: 0 ≤ hot_x < width and 0 ≤ hot_y < height. |
| `id` | An SDL_SystemCursor selects a standard system cursor. |

- [`io\input\CreateAnimatedCursor`](../../docs/core_catalog/bindings/io.lm2#L4649) — Create an animated color cursor.
- [`io\input\CreateColorCursor`](../../docs/core_catalog/bindings/io.lm2#L4650) — Create a color cursor.
- [`io\input\CreateCursor`](../../docs/core_catalog/bindings/io.lm2#L4651) — Create a cursor using the specified bitmap data and mask (in MSB format).
- [`io\input\CreateSystemCursor`](../../docs/core_catalog/bindings/io.lm2#L4653) — Create a system cursor.

### Completion and release

Completion operations close an exchange or release resources owned by an object.

Cursor is the created SDL cursor to release.

- [`io\input\DestroyCursor`](../../docs/core_catalog/bindings/io.lm2#L4655) — Free a previously-created cursor.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `x`, `y` | Output pointers. GetGlobalMouseState reports screen position; GetMouseState reports position in the focused window; GetRelativeMouseState reports accumulated motion since the preceding call. |
| `window` | The window whose relative mouse mode is queried. |
| `count` | The output length of the mouse-ID array returned by GetMice. |

GetCursor/GetDefaultCursor/GetMouseFocus take no arguments and return the current cursor, default cursor or mouse-focused window.

- [`io\input\GetCursor`](../../docs/core_catalog/bindings/io.lm2#L4668) — Get the active cursor.
- [`io\input\GetDefaultCursor`](../../docs/core_catalog/bindings/io.lm2#L4669) — Get the default cursor.
- [`io\input\GetGlobalMouseState`](../../docs/core_catalog/bindings/io.lm2#L4718) — Query the platform for the asynchronous mouse button state and the desktop-relative platform-cursor position.
- [`io\input\GetMice`](../../docs/core_catalog/bindings/io.lm2#L4766) — Get a list of currently connected mice.
- [`io\input\GetMouseFocus`](../../docs/core_catalog/bindings/io.lm2#L4768) — Get the window which currently has mouse focus.
- [`io\input\GetMouseState`](../../docs/core_catalog/bindings/io.lm2#L4770) — Query SDL's cache for the synchronous mouse button state and the window-relative SDL-cursor position.
- [`io\input\GetRelativeMouseState`](../../docs/core_catalog/bindings/io.lm2#L4781) — Query SDL's cache for the synchronous mouse button state and accumulated mouse delta since last call.
- [`io\input\GetWindowRelativeMouseMode`](../../docs/core_catalog/bindings/io.lm2#L4791) — Query whether relative mouse mode is enabled for a window.

### Device identity and properties

Names, identifiers and properties help select a device and inspect its characteristics.

Instance_id is the SDL_MouseID of the mouse whose name is requested.

- [`io\input\GetMouseNameForID`](../../docs/core_catalog/bindings/io.lm2#L4769) — Get the name of a mouse.

### Effects and indicators

The device receives vibration, haptic-effect or light-indicator settings.

No arguments. IsMouseHaptic checks haptic support; OpenHapticFromMouse opens the device for controlling mouse effects.

- [`io\input\IsMouseHaptic`](../../docs/core_catalog/bindings/io.lm2#L4806) — Query whether or not the current mouse has haptic capabilities.
- [`io\input\OpenHapticFromMouse`](../../docs/core_catalog/bindings/io.lm2#L4813) — Try to open a haptic device from the current mouse.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `cursor` | The cursor made current by SetCursor. |
| `window`, `enabled` | Window selects a window; enabled switches relative mouse mode on or off. |
| `callback`, `userdata` | Callback transforms relative mouse motion and receives userdata; NULL restores the default transform. |

- [`io\input\SetCursor`](../../docs/core_catalog/bindings/io.lm2#L4835) — Set the active cursor.
- [`io\input\SetRelativeMouseTransform`](../../docs/core_catalog/bindings/io.lm2#L4854) — Set a user-defined function by which to transform relative mouse inputs.
- [`io\input\SetWindowRelativeMouseMode`](../../docs/core_catalog/bindings/io.lm2#L4857) — Set relative mouse mode for a window.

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

- [`io\input\AddGamepadMapping`](../../docs/core_catalog/bindings/io.lm2#L4640) — Add support for gamepads that SDL is unaware of or change the binding of an existing gamepad.
- [`io\input\AddGamepadMappingsFromFile`](../../docs/core_catalog/bindings/io.lm2#L4641) — Load a set of gamepad mappings from a file.
- [`io\input\AddGamepadMappingsFromIO`](../../docs/core_catalog/bindings/io.lm2#L4642) — Load a set of gamepad mappings from an SDL_IOStream.
- [`io\input\GetGamepadBindings`](../../docs/core_catalog/bindings/io.lm2#L4676) — Get the SDL joystick layer bindings for a gamepad.
- [`io\input\GetGamepadMapping`](../../docs/core_catalog/bindings/io.lm2#L4688) — Get the current mapping of a gamepad.
- [`io\input\GetGamepadMappingForGUID`](../../docs/core_catalog/bindings/io.lm2#L4689) — Get the gamepad mapping string for a given GUID.
- [`io\input\GetGamepadMappingForID`](../../docs/core_catalog/bindings/io.lm2#L4690) — Get the mapping of a gamepad.
- [`io\input\GetGamepadMappings`](../../docs/core_catalog/bindings/io.lm2#L4691) — Get the current gamepad mappings.
- [`io\input\ReloadGamepadMappings`](../../docs/core_catalog/bindings/io.lm2#L4822) — Reinitialize the SDL mapping database to its initial state.
- [`io\input\SetGamepadMapping`](../../docs/core_catalog/bindings/io.lm2#L4840) — Set the current mapping of a joystick or gamepad.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `desc` | The virtual-joystick description: controls and device handlers for AttachVirtualJoystick. |
| `instance_id` | A device ID for detaching a virtual joystick or checking its kind. |
| `gamepad`, `joystick` | The open device whose connection is checked by Connected. |

Has*/EventsEnabled query device presence and event enablement; Update* refreshes state. LockJoysticks/UnlockJoysticks form a paired joystick-access lock. These operations take no arguments.

- [`io\input\AttachVirtualJoystick`](../../docs/core_catalog/bindings/io.lm2#L4643) — Attach a new virtual joystick.
- [`io\input\DetachVirtualJoystick`](../../docs/core_catalog/bindings/io.lm2#L4657) — Detach a virtual joystick.
- [`io\input\GamepadConnected`](../../docs/core_catalog/bindings/io.lm2#L4662) — Check if a gamepad has been opened and is currently connected.
- [`io\input\GamepadEventsEnabled`](../../docs/core_catalog/bindings/io.lm2#L4663) — Query the state of gamepad event processing.
- [`io\input\HasGamepad`](../../docs/core_catalog/bindings/io.lm2#L4796)
- [`io\input\HasJoystick`](../../docs/core_catalog/bindings/io.lm2#L4797)
- [`io\input\IsGamepad`](../../docs/core_catalog/bindings/io.lm2#L4803) — Check if the given joystick is supported by the gamepad interface.
- [`io\input\IsJoystickVirtual`](../../docs/core_catalog/bindings/io.lm2#L4805) — Query whether or not a joystick is virtual.
- [`io\input\JoystickConnected`](../../docs/core_catalog/bindings/io.lm2#L4807) — Get the status of a specified joystick.
- [`io\input\JoystickEventsEnabled`](../../docs/core_catalog/bindings/io.lm2#L4808) — Query the state of joystick event processing.
- [`io\input\LockJoysticks`](../../docs/core_catalog/bindings/io.lm2#L4809) — Locking for atomic access to the joystick API.
- [`io\input\UnlockJoysticks`](../../docs/core_catalog/bindings/io.lm2#L4866) — Unlocking for atomic access to the joystick API.
- [`io\input\UpdateGamepads`](../../docs/core_catalog/bindings/io.lm2#L4867) — Manually pump gamepad updates if not using the loop.
- [`io\input\UpdateJoysticks`](../../docs/core_catalog/bindings/io.lm2#L4869) — Update the current state of the open joysticks.

### Completion and release

Completion operations close an exchange or release resources owned by an object.

Gamepad or joystick is the open device closed by the corresponding function.

- [`io\input\CloseGamepad`](../../docs/core_catalog/bindings/io.lm2#L4646) — Close a gamepad previously opened with SDL_OpenGamepad().
- [`io\input\CloseJoystick`](../../docs/core_catalog/bindings/io.lm2#L4648) — Close a joystick previously opened with SDL_OpenJoystick().

### Axes and directional controls

An axis, ball or hat value describes the current position of that input control.

| Arguments | Purpose and use |
| --- | --- |
| `gamepad`, `joystick` | The open device to read; SetJoystickVirtual* takes a virtual joystick. |
| `axis`, `str`, `ball`, `hat` | Gamepad axis is an SDL_GamepadAxis; joystick axis is a zero-based index. Ball and hat also use indices. Str is an axis name for string conversion. |
| `state`, `dx`, `dy` | Outputs: the initial axis value in state or relative trackball motion in dx/dy. |
| `value`, `xrel`, `yrel` | Virtual-device inputs: value sets a Sint16 axis value or an SDL_HAT_* mask; xrel/yrel supplies relative trackball motion. |

- [`io\input\GamepadHasAxis`](../../docs/core_catalog/bindings/io.lm2#L4664) — Query whether a gamepad has a given axis.
- [`io\input\GetGamepadAppleSFSymbolsNameForAxis`](../../docs/core_catalog/bindings/io.lm2#L4672)
- [`io\input\GetGamepadAxis`](../../docs/core_catalog/bindings/io.lm2#L4674) — Get the current state of an axis control on a gamepad.
- [`io\input\GetGamepadAxisFromString`](../../docs/core_catalog/bindings/io.lm2#L4675) — Convert a string into SDL_GamepadAxis enum.
- [`io\input\GetGamepadStringForAxis`](../../docs/core_catalog/bindings/io.lm2#L4708) — Convert from an SDL_GamepadAxis enum to a string.
- [`io\input\GetJoystickAxis`](../../docs/core_catalog/bindings/io.lm2#L4726) — Get the current state of an axis control on a joystick.
- [`io\input\GetJoystickAxisInitialState`](../../docs/core_catalog/bindings/io.lm2#L4727) — Get the initial state of an axis control on a joystick.
- [`io\input\GetJoystickBall`](../../docs/core_catalog/bindings/io.lm2#L4728) — Get the ball axis change since the last poll.
- [`io\input\GetJoystickHat`](../../docs/core_catalog/bindings/io.lm2#L4737) — Get the current state of a POV hat on a joystick.
- [`io\input\GetNumJoystickBalls`](../../docs/core_catalog/bindings/io.lm2#L4775) — Get the number of trackballs on a joystick.
- [`io\input\GetNumJoystickHats`](../../docs/core_catalog/bindings/io.lm2#L4777) — Get the number of POV hats on a joystick.
- [`io\input\SetJoystickVirtualAxis`](../../docs/core_catalog/bindings/io.lm2#L4848) — Set the state of an axis on an opened virtual joystick.
- [`io\input\SetJoystickVirtualBall`](../../docs/core_catalog/bindings/io.lm2#L4849) — Generate ball motion on an opened virtual joystick.
- [`io\input\SetJoystickVirtualHat`](../../docs/core_catalog/bindings/io.lm2#L4851) — Set the state of a hat on an opened virtual joystick.

### Buttons and their labels

Functions read button states and associate identifiers with labels.

| Arguments | Purpose and use |
| --- | --- |
| `gamepad`, `button`, `joystick` | The open device and selected button. A gamepad uses SDL_GamepadButton; a joystick uses a zero-based index. |
| `str`, `type` | Str is a button name to convert; type is an SDL_GamepadType used to choose the button label for that controller kind. |
| `down` | New virtual-joystick button state: true is pressed; false is released. |

- [`io\input\GamepadHasButton`](../../docs/core_catalog/bindings/io.lm2#L4665) — Query whether a gamepad has a given button.
- [`io\input\GetGamepadAppleSFSymbolsNameForButton`](../../docs/core_catalog/bindings/io.lm2#L4673)
- [`io\input\GetGamepadButton`](../../docs/core_catalog/bindings/io.lm2#L4677) — Get the current state of a button on a gamepad.
- [`io\input\GetGamepadButtonFromString`](../../docs/core_catalog/bindings/io.lm2#L4678) — Convert a string into an SDL_GamepadButton enum.
- [`io\input\GetGamepadButtonLabel`](../../docs/core_catalog/bindings/io.lm2#L4679) — Get the label of a button on a gamepad.
- [`io\input\GetGamepadButtonLabelForType`](../../docs/core_catalog/bindings/io.lm2#L4680) — Get the label of a button on a gamepad.
- [`io\input\GetGamepadStringForButton`](../../docs/core_catalog/bindings/io.lm2#L4709) — Convert from an SDL_GamepadButton enum to a string.
- [`io\input\GetJoystickButton`](../../docs/core_catalog/bindings/io.lm2#L4729) — Get the current state of a button on a joystick.
- [`io\input\GetNumJoystickButtons`](../../docs/core_catalog/bindings/io.lm2#L4776) — Get the number of buttons on a joystick.
- [`io\input\SetJoystickVirtualButton`](../../docs/core_catalog/bindings/io.lm2#L4850) — Set the state of a button on an opened virtual joystick.

### Sensors and touchpads

Dedicated functions obtain sensor data and touchpad contacts for the selected device.

| Arguments | Purpose and use |
| --- | --- |
| `gamepad`, `type`, `joystick`, `enabled` | The device and SDL_SensorType select a sensor; enabled enables its data reporting. |
| `data`, `num_values`, `sensor_timestamp` | GetGamepadSensorData writes num_values float values to data. SendJoystickVirtualSensorData reads the array; sensor_timestamp is the reading time in nanoseconds. |
| `touchpad`, `finger` | Touchpad and finger indices select the contact. |
| `down`, `x`, `y`, `pressure` | GetGamepadTouchpadFinger writes contact state; SetJoystickVirtualTouchpad takes new values. X/y are normalized from 0 to 1 from the upper-left corner; pressure supplies pressure and down indicates contact. |

GetGamepadSensorDataRate returns the sensor update frequency in hertz.

- [`io\input\GamepadHasSensor`](../../docs/core_catalog/bindings/io.lm2#L4666)
- [`io\input\GamepadSensorEnabled`](../../docs/core_catalog/bindings/io.lm2#L4667) — Query whether sensor data reporting is enabled for a gamepad.
- [`io\input\GetGamepadSensorData`](../../docs/core_catalog/bindings/io.lm2#L4704) — Get the current state of a gamepad sensor.
- [`io\input\GetGamepadSensorDataRate`](../../docs/core_catalog/bindings/io.lm2#L4705) — Get the data rate (number of events per second) of a gamepad sensor.
- [`io\input\GetGamepadTouchpadFinger`](../../docs/core_catalog/bindings/io.lm2#L4711) — Get the current state of a finger on a touchpad on a gamepad.
- [`io\input\GetNumGamepadTouchpadFingers`](../../docs/core_catalog/bindings/io.lm2#L4771) — Get the number of supported simultaneous fingers on a touchpad on a game gamepad.
- [`io\input\GetNumGamepadTouchpads`](../../docs/core_catalog/bindings/io.lm2#L4772) — Get the number of touchpads on a gamepad.
- [`io\input\SendJoystickVirtualSensorData`](../../docs/core_catalog/bindings/io.lm2#L4834) — Send a sensor update for an opened virtual joystick.
- [`io\input\SetGamepadSensorEnabled`](../../docs/core_catalog/bindings/io.lm2#L4842) — Set whether data reporting for a gamepad sensor is enabled.
- [`io\input\SetJoystickVirtualTouchpad`](../../docs/core_catalog/bindings/io.lm2#L4852) — Set touchpad finger state on an opened virtual joystick.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `gamepad`, `joystick` | The open device for querying connection, power, or an associated joystick/Steam handle. |
| `percent` | The output charge percentage; -1 means unknown. |
| `count` | The output number of IDs in the returned device list. |

- [`io\input\GetGamepadConnectionState`](../../docs/core_catalog/bindings/io.lm2#L4681) — Get the connection state of a gamepad.
- [`io\input\GetGamepadJoystick`](../../docs/core_catalog/bindings/io.lm2#L4687) — Get the underlying joystick from a gamepad.
- [`io\input\GetGamepadPowerInfo`](../../docs/core_catalog/bindings/io.lm2#L4698) — Get the battery state of a gamepad.
- [`io\input\GetGamepadSteamHandle`](../../docs/core_catalog/bindings/io.lm2#L4707) — Get the Steam Input handle of an opened gamepad, if available.
- [`io\input\GetGamepads`](../../docs/core_catalog/bindings/io.lm2#L4717) — Get a list of currently connected gamepads.
- [`io\input\GetJoystickConnectionState`](../../docs/core_catalog/bindings/io.lm2#L4730) — Get the connection state of a joystick.
- [`io\input\GetJoystickPowerInfo`](../../docs/core_catalog/bindings/io.lm2#L4745) — Get the battery state of a joystick.
- [`io\input\GetJoysticks`](../../docs/core_catalog/bindings/io.lm2#L4756) — Get a list of currently connected joysticks.

### Device identity and properties

Names, identifiers and properties help select a device and inspect its characteristics.

| Arguments | Purpose and use |
| --- | --- |
| `gamepad`, `instance_id`, `joystick` | The open device or its ID for querying its name, properties and identifiers. |
| `player_index` | The player index: an input when finding a device or assigning its index with Set*PlayerIndex. |
| `guid`, `vendor`, `product`, `version`, `crc16` | GetJoystickGUIDInfo decodes the input GUID and writes vendor/product/version/crc16 through output pointers. |
| `type`, `str` | An SDL_GamepadType and its string name for conversion in either direction. |

- [`io\input\GetGamepadFirmwareVersion`](../../docs/core_catalog/bindings/io.lm2#L4682) — Get the firmware version of an opened gamepad, if available.
- [`io\input\GetGamepadFromID`](../../docs/core_catalog/bindings/io.lm2#L4683) — Get the SDL_Gamepad associated with a joystick instance ID, if it has been opened.
- [`io\input\GetGamepadFromPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L4684) — Get the SDL_Gamepad associated with a player index.
- [`io\input\GetGamepadGUIDForID`](../../docs/core_catalog/bindings/io.lm2#L4685) — Get the implementation-dependent GUID of a gamepad.
- [`io\input\GetGamepadID`](../../docs/core_catalog/bindings/io.lm2#L4686) — Get the instance ID of an opened gamepad.
- [`io\input\GetGamepadName`](../../docs/core_catalog/bindings/io.lm2#L4692) — Get the implementation-dependent name for an opened gamepad.
- [`io\input\GetGamepadNameForID`](../../docs/core_catalog/bindings/io.lm2#L4693) — Get the implementation dependent name of a gamepad.
- [`io\input\GetGamepadPath`](../../docs/core_catalog/bindings/io.lm2#L4694) — Get the implementation-dependent path for an opened gamepad.
- [`io\input\GetGamepadPathForID`](../../docs/core_catalog/bindings/io.lm2#L4695) — Get the implementation dependent path of a gamepad.
- [`io\input\GetGamepadPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L4696) — Get the player index of an opened gamepad.
- [`io\input\GetGamepadPlayerIndexForID`](../../docs/core_catalog/bindings/io.lm2#L4697) — Get the player index of a gamepad.
- [`io\input\GetGamepadProduct`](../../docs/core_catalog/bindings/io.lm2#L4699) — Get the USB product ID of an opened gamepad, if available.
- [`io\input\GetGamepadProductForID`](../../docs/core_catalog/bindings/io.lm2#L4700) — Get the USB product ID of a gamepad, if available.
- [`io\input\GetGamepadProductVersion`](../../docs/core_catalog/bindings/io.lm2#L4701) — Get the product version of an opened gamepad, if available.
- [`io\input\GetGamepadProductVersionForID`](../../docs/core_catalog/bindings/io.lm2#L4702) — Get the product version of a gamepad, if available.
- [`io\input\GetGamepadProperties`](../../docs/core_catalog/bindings/io.lm2#L4703) — Get the properties associated with an opened gamepad.
- [`io\input\GetGamepadSerial`](../../docs/core_catalog/bindings/io.lm2#L4706) — Get the serial number of an opened gamepad, if available.
- [`io\input\GetGamepadStringForType`](../../docs/core_catalog/bindings/io.lm2#L4710) — Convert from an SDL_GamepadType enum to a string.
- [`io\input\GetGamepadType`](../../docs/core_catalog/bindings/io.lm2#L4712) — Get the type of an opened gamepad.
- [`io\input\GetGamepadTypeForID`](../../docs/core_catalog/bindings/io.lm2#L4713) — Get the type of a gamepad.
- [`io\input\GetGamepadTypeFromString`](../../docs/core_catalog/bindings/io.lm2#L4714) — Convert a string into SDL_GamepadType enum.
- [`io\input\GetGamepadVendor`](../../docs/core_catalog/bindings/io.lm2#L4715) — Get the USB vendor ID of an opened gamepad, if available.
- [`io\input\GetGamepadVendorForID`](../../docs/core_catalog/bindings/io.lm2#L4716) — Get the USB vendor ID of a gamepad, if available.
- [`io\input\GetJoystickFirmwareVersion`](../../docs/core_catalog/bindings/io.lm2#L4731) — Get the firmware version of an opened joystick, if available.
- [`io\input\GetJoystickFromID`](../../docs/core_catalog/bindings/io.lm2#L4732) — Get the SDL_Joystick associated with an instance ID, if it has been opened.
- [`io\input\GetJoystickFromPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L4733) — Get the SDL_Joystick associated with a player index.
- [`io\input\GetJoystickGUID`](../../docs/core_catalog/bindings/io.lm2#L4734) — Get the implementation-dependent GUID for the joystick.
- [`io\input\GetJoystickGUIDForID`](../../docs/core_catalog/bindings/io.lm2#L4735) — Get the implementation-dependent GUID of a joystick.
- [`io\input\GetJoystickGUIDInfo`](../../docs/core_catalog/bindings/io.lm2#L4736) — Get the device information encoded in a SDL_GUID structure.
- [`io\input\GetJoystickID`](../../docs/core_catalog/bindings/io.lm2#L4738) — Get the instance ID of an opened joystick.
- [`io\input\GetJoystickName`](../../docs/core_catalog/bindings/io.lm2#L4739) — Get the implementation dependent name of a joystick.
- [`io\input\GetJoystickNameForID`](../../docs/core_catalog/bindings/io.lm2#L4740) — Get the implementation dependent name of a joystick.
- [`io\input\GetJoystickPath`](../../docs/core_catalog/bindings/io.lm2#L4741) — Get the implementation dependent path of a joystick.
- [`io\input\GetJoystickPathForID`](../../docs/core_catalog/bindings/io.lm2#L4742) — Get the implementation dependent path of a joystick.
- [`io\input\GetJoystickPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L4743) — Get the player index of an opened joystick.
- [`io\input\GetJoystickPlayerIndexForID`](../../docs/core_catalog/bindings/io.lm2#L4744) — Get the player index of a joystick.
- [`io\input\GetJoystickProduct`](../../docs/core_catalog/bindings/io.lm2#L4746) — Get the USB product ID of an opened joystick, if available.
- [`io\input\GetJoystickProductForID`](../../docs/core_catalog/bindings/io.lm2#L4747) — Get the USB product ID of a joystick, if available.
- [`io\input\GetJoystickProductVersion`](../../docs/core_catalog/bindings/io.lm2#L4748) — Get the product version of an opened joystick, if available.
- [`io\input\GetJoystickProductVersionForID`](../../docs/core_catalog/bindings/io.lm2#L4749) — Get the product version of a joystick, if available.
- [`io\input\GetJoystickProperties`](../../docs/core_catalog/bindings/io.lm2#L4750) — Get the properties associated with a joystick.
- [`io\input\GetJoystickSerial`](../../docs/core_catalog/bindings/io.lm2#L4751) — Get the serial number of an opened joystick, if available.
- [`io\input\GetJoystickType`](../../docs/core_catalog/bindings/io.lm2#L4752) — Get the type of an opened joystick.
- [`io\input\GetJoystickTypeForID`](../../docs/core_catalog/bindings/io.lm2#L4753) — Get the type of a joystick, if available.
- [`io\input\GetJoystickVendor`](../../docs/core_catalog/bindings/io.lm2#L4754) — Get the USB vendor ID of an opened joystick, if available.
- [`io\input\GetJoystickVendorForID`](../../docs/core_catalog/bindings/io.lm2#L4755) — Get the USB vendor ID of a joystick, if available.
- [`io\input\GetNumJoystickAxes`](../../docs/core_catalog/bindings/io.lm2#L4774) — Get the number of general axis controls on a joystick.
- [`io\input\GetRealGamepadType`](../../docs/core_catalog/bindings/io.lm2#L4779) — Get the type of an opened gamepad, ignoring any mapping override.
- [`io\input\GetRealGamepadTypeForID`](../../docs/core_catalog/bindings/io.lm2#L4780) — Get the type of a gamepad, ignoring any mapping override.
- [`io\input\SetGamepadPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L4841) — Set the player index of an opened gamepad.
- [`io\input\SetJoystickPlayerIndex`](../../docs/core_catalog/bindings/io.lm2#L4847) — Set the player index of an opened joystick.

### Effects and indicators

The device receives vibration, haptic-effect or light-indicator settings.

| Arguments | Purpose and use |
| --- | --- |
| `joystick`, `gamepad` | The open device receiving effects or an LED color. |
| `low_frequency_rumble`, `high_frequency_rumble`, `duration_ms`, `left_rumble`, `right_rumble` | The respective motor strengths use Uint16 values from 0 to 65535; duration is milliseconds. Zero strengths stop rumble. |
| `data`, `size` | Send*Effect reads an effect description from the size-byte input buffer; its format is device-specific. |
| `red`, `green`, `blue` | Input LED components from 0 to 255. |

- [`io\input\IsJoystickHaptic`](../../docs/core_catalog/bindings/io.lm2#L4804) — Query if a joystick has haptic features.
- [`io\input\OpenHapticFromJoystick`](../../docs/core_catalog/bindings/io.lm2#L4812) — Open a haptic device for use from a joystick device.
- [`io\input\RumbleGamepad`](../../docs/core_catalog/bindings/io.lm2#L4826) — Start a rumble effect on a gamepad.
- [`io\input\RumbleGamepadTriggers`](../../docs/core_catalog/bindings/io.lm2#L4827) — Start a rumble effect in the gamepad's triggers.
- [`io\input\RumbleJoystick`](../../docs/core_catalog/bindings/io.lm2#L4828) — Start a rumble effect.
- [`io\input\RumbleJoystickTriggers`](../../docs/core_catalog/bindings/io.lm2#L4829) — Start a rumble effect in the joystick's triggers.
- [`io\input\SendGamepadEffect`](../../docs/core_catalog/bindings/io.lm2#L4832) — Send a gamepad specific effect packet.
- [`io\input\SendJoystickEffect`](../../docs/core_catalog/bindings/io.lm2#L4833) — Send a joystick specific effect packet.
- [`io\input\SetGamepadLED`](../../docs/core_catalog/bindings/io.lm2#L4839) — Update a gamepad's LED color.
- [`io\input\SetJoystickLED`](../../docs/core_catalog/bindings/io.lm2#L4846) — Update a joystick's LED color.

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

Instance_id is the device SDL_JoystickID; Open returns an open gamepad or joystick for subsequent operations.

- [`io\input\OpenGamepad`](../../docs/core_catalog/bindings/io.lm2#L4810) — Open a gamepad for use.
- [`io\input\OpenJoystick`](../../docs/core_catalog/bindings/io.lm2#L4814) — Open a joystick for use.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

Enabled switches gamepad or joystick events on or off.

- [`io\input\SetGamepadEventsEnabled`](../../docs/core_catalog/bindings/io.lm2#L4838) — Set the state of gamepad event processing.
- [`io\input\SetJoystickEventsEnabled`](../../docs/core_catalog/bindings/io.lm2#L4845) — Set the state of joystick event processing.

<a id="purpose-touch"></a>
## Touch and pen input

A touch contact or pen has an identifier and coordinates; additional properties depend on the device.

| Arguments | Purpose and use |
| --- | --- |
| `instance_id` | An SDL_PenID for a pen-kind query or an SDL_HapticID for opening a haptic device. |
| `touchID` | The touch device whose name, type or current contacts are queried. |
| `count` | The output number of devices or fingers in the returned array. |

- [`io\input\GetPenDeviceType`](../../docs/core_catalog/bindings/io.lm2#L4778) — Get the device type of the given pen.
- [`io\input\GetTouchDeviceName`](../../docs/core_catalog/bindings/io.lm2#L4786) — Get the touch device name as reported from the driver.
- [`io\input\GetTouchDeviceType`](../../docs/core_catalog/bindings/io.lm2#L4787) — Get the type of the given touch device.
- [`io\input\GetTouchDevices`](../../docs/core_catalog/bindings/io.lm2#L4788) — Get a list of registered touch devices.
- [`io\input\GetTouchFingers`](../../docs/core_catalog/bindings/io.lm2#L4789) — Get a list of active fingers for a given touch device.
- [`io\input\OpenHaptic`](../../docs/core_catalog/bindings/io.lm2#L4811) — Open a haptic device for use.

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

- [`io\input\CloseHaptic`](../../docs/core_catalog/bindings/io.lm2#L4647) — Close a haptic device previously opened with SDL_OpenHaptic().
- [`io\input\CreateHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L4652) — Create a new haptic effect on a specified device.
- [`io\input\DestroyHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L4656) — Destroy a haptic effect on the device.
- [`io\input\GetHapticEffectStatus`](../../docs/core_catalog/bindings/io.lm2#L4719) — Get the status of the current effect on the specified haptic device.
- [`io\input\GetHapticFeatures`](../../docs/core_catalog/bindings/io.lm2#L4720) — Get the haptic device's supported features in bitwise manner.
- [`io\input\GetHapticFromID`](../../docs/core_catalog/bindings/io.lm2#L4721) — Get the SDL_Haptic associated with an instance ID, if it has been opened.
- [`io\input\GetHapticID`](../../docs/core_catalog/bindings/io.lm2#L4722) — Get the instance ID of an opened haptic device.
- [`io\input\GetHapticName`](../../docs/core_catalog/bindings/io.lm2#L4723) — Get the implementation dependent name of a haptic device.
- [`io\input\GetHapticNameForID`](../../docs/core_catalog/bindings/io.lm2#L4724) — Get the implementation dependent name of a haptic device.
- [`io\input\GetHaptics`](../../docs/core_catalog/bindings/io.lm2#L4725) — Get a list of currently connected haptic devices.
- [`io\input\GetMaxHapticEffects`](../../docs/core_catalog/bindings/io.lm2#L4764) — Get the number of effects a haptic device can store.
- [`io\input\GetMaxHapticEffectsPlaying`](../../docs/core_catalog/bindings/io.lm2#L4765) — Get the number of effects a haptic device can play at the same time.
- [`io\input\GetNumHapticAxes`](../../docs/core_catalog/bindings/io.lm2#L4773) — Get the number of haptic axes the device has.
- [`io\input\HapticEffectSupported`](../../docs/core_catalog/bindings/io.lm2#L4792) — Check to see if an effect is supported by a haptic device.
- [`io\input\HapticRumbleSupported`](../../docs/core_catalog/bindings/io.lm2#L4793) — Check whether rumble is supported on a haptic device.
- [`io\input\InitHapticRumble`](../../docs/core_catalog/bindings/io.lm2#L4802) — Initialize a haptic device for simple rumble playback.
- [`io\input\PauseHaptic`](../../docs/core_catalog/bindings/io.lm2#L4815) — Pause a haptic device.
- [`io\input\PlayHapticRumble`](../../docs/core_catalog/bindings/io.lm2#L4817) — Run a simple rumble effect on a haptic device.
- [`io\input\ResumeHaptic`](../../docs/core_catalog/bindings/io.lm2#L4825) — Resume a haptic device.
- [`io\input\RunHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L4830) — Run the haptic effect on its associated haptic device.
- [`io\input\SetHapticAutocenter`](../../docs/core_catalog/bindings/io.lm2#L4843) — Set the global autocenter of the device.
- [`io\input\SetHapticGain`](../../docs/core_catalog/bindings/io.lm2#L4844) — Set the global gain of the specified haptic device.
- [`io\input\StopHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L4861) — Stop the haptic effect on its associated haptic device.
- [`io\input\StopHapticEffects`](../../docs/core_catalog/bindings/io.lm2#L4862) — Stop all the currently playing effects on a haptic device.
- [`io\input\StopHapticRumble`](../../docs/core_catalog/bindings/io.lm2#L4863) — Stop the simple rumble on a haptic device.
- [`io\input\UpdateHapticEffect`](../../docs/core_catalog/bindings/io.lm2#L4868) — Update the properties of an effect.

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

- [`io\input\AddEventWatch`](../../docs/core_catalog/bindings/io.lm2#L4639) — Add a callback to be triggered when an event is added to the event queue.
- [`io\input\EventEnabled`](../../docs/core_catalog/bindings/io.lm2#L4658) — Query the state of processing events by type.
- [`io\input\FilterEvents`](../../docs/core_catalog/bindings/io.lm2#L4659) — Run a specific filter function on the current event queue, removing any events for which the filter returns false.
- [`io\input\FlushEvent`](../../docs/core_catalog/bindings/io.lm2#L4660) — Clear events of a specific type from the event queue.
- [`io\input\FlushEvents`](../../docs/core_catalog/bindings/io.lm2#L4661) — Clear events of a range of types from the event queue.
- [`io\input\HasEvent`](../../docs/core_catalog/bindings/io.lm2#L4794) — Check for the existence of a certain event type in the event queue.
- [`io\input\HasEvents`](../../docs/core_catalog/bindings/io.lm2#L4795) — Check for the existence of certain event types in the event queue.
- [`io\input\PeepEvents`](../../docs/core_catalog/bindings/io.lm2#L4816)
- [`io\input\PollEvent`](../../docs/core_catalog/bindings/io.lm2#L4818) — Poll for currently pending events.
- [`io\input\PumpEvents`](../../docs/core_catalog/bindings/io.lm2#L4819) — Pump the event loop, gathering events from the input devices.
- [`io\input\PushEvent`](../../docs/core_catalog/bindings/io.lm2#L4820) — Add an event to the event queue.
- [`io\input\RegisterEvents`](../../docs/core_catalog/bindings/io.lm2#L4821) — Allocate a set of user-defined events, and return the beginning event number for that set of events.
- [`io\input\RemoveEventWatch`](../../docs/core_catalog/bindings/io.lm2#L4823) — Remove an event watch callback added with SDL_AddEventWatch().
- [`io\input\WaitEvent`](../../docs/core_catalog/bindings/io.lm2#L4870) — Wait indefinitely for the next available event.
- [`io\input\WaitEventTimeout`](../../docs/core_catalog/bindings/io.lm2#L4871) — Wait until the specified timeout (in milliseconds) for the next available event.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `event`, `buf`, `buflen` | Event is the input event. GetEventDescription writes its description to buf of buflen bytes; GetWindowFromEvent returns its associated window. |
| `filter`, `userdata` | Output pointers for the installed event filter and its associated data. |

- [`io\input\GetEventDescription`](../../docs/core_catalog/bindings/io.lm2#L4670) — Generate an English description of an event.
- [`io\input\GetEventFilter`](../../docs/core_catalog/bindings/io.lm2#L4671) — Query the current event filter.
- [`io\input\GetWindowFromEvent`](../../docs/core_catalog/bindings/io.lm2#L4790) — Get window associated with an event.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `type`, `enabled` | Type selects an SDL event type; enabled enables or disables its delivery. |
| `filter`, `userdata` | The new event filter and data for its calls; the filter decides whether to admit an event to the queue. |

- [`io\input\SetEventEnabled`](../../docs/core_catalog/bindings/io.lm2#L4836) — Set the state of processing events by type.
- [`io\input\SetEventFilter`](../../docs/core_catalog/bindings/io.lm2#L4837) — Set up a filter to process all events before they are added to the internal event queue.

[All operator groups](../operators.en.md)
