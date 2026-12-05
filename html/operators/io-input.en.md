# Input devices

Input devices — the SDL 3 library.

[All operator groups](../operators.en.md)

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

- `io\input\SDL_ClearComposition` — Dismiss the composition window/IME without disabling the subsystem.

### Device identity and properties

Names, identifiers and properties help select a device and inspect its characteristics.

- `io\input\SDL_GetKeyFromName` — Get a key code from a human-readable name.
- `io\input\SDL_GetKeyName` — Get a human-readable name for a key.

### Keys and text input

Key codes and text input have separate representations; use the form matching the event kind.

- `io\input\SDL_GetKeyFromScancode` — Get the key code corresponding to the given scancode according to the current keyboard layout.
- `io\input\SDL_GetKeyboardFocus` — Query the window which currently has keyboard focus.
- `io\input\SDL_GetKeyboardNameForID` — Get the name of a keyboard.
- `io\input\SDL_GetKeyboardState` — Get a snapshot of the current state of the keyboard.
- `io\input\SDL_GetKeyboards` — Get a list of currently connected keyboards.
- `io\input\SDL_GetScancodeFromKey` — Get the scancode corresponding to the given key code according to the current keyboard layout.
- `io\input\SDL_GetScancodeFromName` — Get a scancode from a human-readable name.
- `io\input\SDL_GetScancodeName` — Get a human-readable name for a scancode.
- `io\input\SDL_GetTextInputArea` — Get the area used to type Unicode text input.
- `io\input\SDL_HasKeyboard`
- `io\input\SDL_HasScreenKeyboardSupport` — Check whether the platform has screen keyboard support.
- `io\input\SDL_ResetKeyboard` — Clear the state of the keyboard.
- `io\input\SDL_ScreenKeyboardShown` — Check whether the screen keyboard is shown for given window.
- `io\input\SDL_SetScancodeName` — Set a human-readable name for a scancode.
- `io\input\SDL_SetTextInputArea` — Set the area used to type Unicode text input.
- `io\input\SDL_StartTextInput` — Start accepting Unicode text input events in a window.
- `io\input\SDL_StartTextInputWithProperties` — Start accepting Unicode text input events in a window, with properties describing the input.
- `io\input\SDL_StopTextInput` — Stop receiving any text input events in a window.
- `io\input\SDL_TextInputActive` — Check whether or not Unicode text input events are enabled for a window.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

- `io\input\SDL_GetModState` — Get the current key modifier state for the keyboard.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

- `io\input\SDL_SetModState` — Set the current key modifier state for the keyboard.

<a id="purpose-mouse"></a>
## Mouse and cursor

Queries return position and buttons; settings control capture, relative motion and cursor display.

### Operations on working state

The following methods operate on the selected family’s state and data.

- `io\input\SDL_CaptureMouse` — Capture the mouse and to track input outside an SDL window.
- `io\input\SDL_CursorVisible`
- `io\input\SDL_HasMouse`
- `io\input\SDL_HideCursor`
- `io\input\SDL_ShowCursor`
- `io\input\SDL_WarpMouseGlobal` — Move the mouse to the given position in global screen space.
- `io\input\SDL_WarpMouseInWindow` — Move the mouse cursor to the given position within the window.

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

- `io\input\SDL_CreateAnimatedCursor` — Create an animated color cursor.
- `io\input\SDL_CreateColorCursor` — Create a color cursor.
- `io\input\SDL_CreateCursor` — Create a cursor using the specified bitmap data and mask (in MSB format).
- `io\input\SDL_CreateSystemCursor` — Create a system cursor.

### Completion and release

Completion operations close an exchange or release resources owned by an object.

- `io\input\SDL_DestroyCursor` — Free a previously-created cursor.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

- `io\input\SDL_GetCursor` — Get the active cursor.
- `io\input\SDL_GetDefaultCursor` — Get the default cursor.
- `io\input\SDL_GetGlobalMouseState` — Query the platform for the asynchronous mouse button state and the desktop-relative platform-cursor position.
- `io\input\SDL_GetMice` — Get a list of currently connected mice.
- `io\input\SDL_GetMouseFocus` — Get the window which currently has mouse focus.
- `io\input\SDL_GetMouseState` — Query SDL's cache for the synchronous mouse button state and the window-relative SDL-cursor position.
- `io\input\SDL_GetRelativeMouseState` — Query SDL's cache for the synchronous mouse button state and accumulated mouse delta since last call.
- `io\input\SDL_GetWindowRelativeMouseMode` — Query whether relative mouse mode is enabled for a window.

### Device identity and properties

Names, identifiers and properties help select a device and inspect its characteristics.

- `io\input\SDL_GetMouseNameForID` — Get the name of a mouse.

### Effects and indicators

The device receives vibration, haptic-effect or light-indicator settings.

- `io\input\SDL_IsMouseHaptic` — Query whether or not the current mouse has haptic capabilities.
- `io\input\SDL_OpenHapticFromMouse` — Try to open a haptic device from the current mouse.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

- `io\input\SDL_SetCursor` — Set the active cursor.
- `io\input\SDL_SetRelativeMouseTransform` — Set a user-defined function by which to transform relative mouse inputs.
- `io\input\SDL_SetWindowRelativeMouseMode` — Set relative mouse mode for a window.

<a id="purpose-gamepad"></a>
## Gamepads and joysticks

A joystick exposes device axes and buttons; a gamepad maps them to standard controls.

### Control layout and mapping

Mappings associate controls on a particular device with standard gamepad controls.

- `io\input\SDL_AddGamepadMapping` — Add support for gamepads that SDL is unaware of or change the binding of an existing gamepad.
- `io\input\SDL_AddGamepadMappingsFromFile` — Load a set of gamepad mappings from a file.
- `io\input\SDL_AddGamepadMappingsFromIO` — Load a set of gamepad mappings from an SDL_IOStream.
- `io\input\SDL_GetGamepadBindings` — Get the SDL joystick layer bindings for a gamepad.
- `io\input\SDL_GetGamepadMapping` — Get the current mapping of a gamepad.
- `io\input\SDL_GetGamepadMappingForGUID` — Get the gamepad mapping string for a given GUID.
- `io\input\SDL_GetGamepadMappingForID` — Get the mapping of a gamepad.
- `io\input\SDL_GetGamepadMappings` — Get the current gamepad mappings.
- `io\input\SDL_ReloadGamepadMappings` — Reinitialize the SDL mapping database to its initial state.
- `io\input\SDL_SetGamepadMapping` — Set the current mapping of a joystick or gamepad.

### Operations on working state

The following methods operate on the selected family’s state and data.

- `io\input\SDL_AttachVirtualJoystick` — Attach a new virtual joystick.
- `io\input\SDL_DetachVirtualJoystick` — Detach a virtual joystick.
- `io\input\SDL_GamepadConnected` — Check if a gamepad has been opened and is currently connected.
- `io\input\SDL_GamepadEventsEnabled` — Query the state of gamepad event processing.
- `io\input\SDL_HasGamepad`
- `io\input\SDL_HasJoystick`
- `io\input\SDL_IsGamepad` — Check if the given joystick is supported by the gamepad interface.
- `io\input\SDL_IsJoystickVirtual` — Query whether or not a joystick is virtual.
- `io\input\SDL_JoystickConnected` — Get the status of a specified joystick.
- `io\input\SDL_JoystickEventsEnabled` — Query the state of joystick event processing.
- `io\input\SDL_LockJoysticks` — Locking for atomic access to the joystick API.
- `io\input\SDL_UnlockJoysticks` — Unlocking for atomic access to the joystick API.
- `io\input\SDL_UpdateGamepads` — Manually pump gamepad updates if not using the loop.
- `io\input\SDL_UpdateJoysticks` — Update the current state of the open joysticks.

### Completion and release

Completion operations close an exchange or release resources owned by an object.

- `io\input\SDL_CloseGamepad` — Close a gamepad previously opened with SDL_OpenGamepad().
- `io\input\SDL_CloseJoystick` — Close a joystick previously opened with SDL_OpenJoystick().

### Axes and directional controls

An axis, ball or hat value describes the current position of that input control.

- `io\input\SDL_GamepadHasAxis` — Query whether a gamepad has a given axis.
- `io\input\SDL_GetGamepadAppleSFSymbolsNameForAxis`
- `io\input\SDL_GetGamepadAxis` — Get the current state of an axis control on a gamepad.
- `io\input\SDL_GetGamepadAxisFromString` — Convert a string into SDL_GamepadAxis enum.
- `io\input\SDL_GetGamepadStringForAxis` — Convert from an SDL_GamepadAxis enum to a string.
- `io\input\SDL_GetJoystickAxis` — Get the current state of an axis control on a joystick.
- `io\input\SDL_GetJoystickAxisInitialState` — Get the initial state of an axis control on a joystick.
- `io\input\SDL_GetJoystickBall` — Get the ball axis change since the last poll.
- `io\input\SDL_GetJoystickHat` — Get the current state of a POV hat on a joystick.
- `io\input\SDL_GetNumJoystickBalls` — Get the number of trackballs on a joystick.
- `io\input\SDL_GetNumJoystickHats` — Get the number of POV hats on a joystick.
- `io\input\SDL_SetJoystickVirtualAxis` — Set the state of an axis on an opened virtual joystick.
- `io\input\SDL_SetJoystickVirtualBall` — Generate ball motion on an opened virtual joystick.
- `io\input\SDL_SetJoystickVirtualHat` — Set the state of a hat on an opened virtual joystick.

### Buttons and their labels

Functions read button states and associate identifiers with labels.

- `io\input\SDL_GamepadHasButton` — Query whether a gamepad has a given button.
- `io\input\SDL_GetGamepadAppleSFSymbolsNameForButton`
- `io\input\SDL_GetGamepadButton` — Get the current state of a button on a gamepad.
- `io\input\SDL_GetGamepadButtonFromString` — Convert a string into an SDL_GamepadButton enum.
- `io\input\SDL_GetGamepadButtonLabel` — Get the label of a button on a gamepad.
- `io\input\SDL_GetGamepadButtonLabelForType` — Get the label of a button on a gamepad.
- `io\input\SDL_GetGamepadStringForButton` — Convert from an SDL_GamepadButton enum to a string.
- `io\input\SDL_GetJoystickButton` — Get the current state of a button on a joystick.
- `io\input\SDL_GetNumJoystickButtons` — Get the number of buttons on a joystick.
- `io\input\SDL_SetJoystickVirtualButton` — Set the state of a button on an opened virtual joystick.

### Sensors and touchpads

Dedicated functions obtain sensor data and touchpad contacts for the selected device.

- `io\input\SDL_GamepadHasSensor`
- `io\input\SDL_GamepadSensorEnabled` — Query whether sensor data reporting is enabled for a gamepad.
- `io\input\SDL_GetGamepadSensorData` — Get the current state of a gamepad sensor.
- `io\input\SDL_GetGamepadSensorDataRate` — Get the data rate (number of events per second) of a gamepad sensor.
- `io\input\SDL_GetGamepadTouchpadFinger` — Get the current state of a finger on a touchpad on a gamepad.
- `io\input\SDL_GetNumGamepadTouchpadFingers` — Get the number of supported simultaneous fingers on a touchpad on a game gamepad.
- `io\input\SDL_GetNumGamepadTouchpads` — Get the number of touchpads on a gamepad.
- `io\input\SDL_SendJoystickVirtualSensorData` — Send a sensor update for an opened virtual joystick.
- `io\input\SDL_SetGamepadSensorEnabled` — Set whether data reporting for a gamepad sensor is enabled.
- `io\input\SDL_SetJoystickVirtualTouchpad` — Set touchpad finger state on an opened virtual joystick.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

- `io\input\SDL_GetGamepadConnectionState` — Get the connection state of a gamepad.
- `io\input\SDL_GetGamepadJoystick` — Get the underlying joystick from a gamepad.
- `io\input\SDL_GetGamepadPowerInfo` — Get the battery state of a gamepad.
- `io\input\SDL_GetGamepadSteamHandle` — Get the Steam Input handle of an opened gamepad, if available.
- `io\input\SDL_GetGamepads` — Get a list of currently connected gamepads.
- `io\input\SDL_GetJoystickConnectionState` — Get the connection state of a joystick.
- `io\input\SDL_GetJoystickPowerInfo` — Get the battery state of a joystick.
- `io\input\SDL_GetJoysticks` — Get a list of currently connected joysticks.

### Device identity and properties

Names, identifiers and properties help select a device and inspect its characteristics.

- `io\input\SDL_GetGamepadFirmwareVersion` — Get the firmware version of an opened gamepad, if available.
- `io\input\SDL_GetGamepadFromID` — Get the SDL_Gamepad associated with a joystick instance ID, if it has been opened.
- `io\input\SDL_GetGamepadFromPlayerIndex` — Get the SDL_Gamepad associated with a player index.
- `io\input\SDL_GetGamepadGUIDForID` — Get the implementation-dependent GUID of a gamepad.
- `io\input\SDL_GetGamepadID` — Get the instance ID of an opened gamepad.
- `io\input\SDL_GetGamepadName` — Get the implementation-dependent name for an opened gamepad.
- `io\input\SDL_GetGamepadNameForID` — Get the implementation dependent name of a gamepad.
- `io\input\SDL_GetGamepadPath` — Get the implementation-dependent path for an opened gamepad.
- `io\input\SDL_GetGamepadPathForID` — Get the implementation dependent path of a gamepad.
- `io\input\SDL_GetGamepadPlayerIndex` — Get the player index of an opened gamepad.
- `io\input\SDL_GetGamepadPlayerIndexForID` — Get the player index of a gamepad.
- `io\input\SDL_GetGamepadProduct` — Get the USB product ID of an opened gamepad, if available.
- `io\input\SDL_GetGamepadProductForID` — Get the USB product ID of a gamepad, if available.
- `io\input\SDL_GetGamepadProductVersion` — Get the product version of an opened gamepad, if available.
- `io\input\SDL_GetGamepadProductVersionForID` — Get the product version of a gamepad, if available.
- `io\input\SDL_GetGamepadProperties` — Get the properties associated with an opened gamepad.
- `io\input\SDL_GetGamepadSerial` — Get the serial number of an opened gamepad, if available.
- `io\input\SDL_GetGamepadStringForType` — Convert from an SDL_GamepadType enum to a string.
- `io\input\SDL_GetGamepadType` — Get the type of an opened gamepad.
- `io\input\SDL_GetGamepadTypeForID` — Get the type of a gamepad.
- `io\input\SDL_GetGamepadTypeFromString` — Convert a string into SDL_GamepadType enum.
- `io\input\SDL_GetGamepadVendor` — Get the USB vendor ID of an opened gamepad, if available.
- `io\input\SDL_GetGamepadVendorForID` — Get the USB vendor ID of a gamepad, if available.
- `io\input\SDL_GetJoystickFirmwareVersion` — Get the firmware version of an opened joystick, if available.
- `io\input\SDL_GetJoystickFromID` — Get the SDL_Joystick associated with an instance ID, if it has been opened.
- `io\input\SDL_GetJoystickFromPlayerIndex` — Get the SDL_Joystick associated with a player index.
- `io\input\SDL_GetJoystickGUID` — Get the implementation-dependent GUID for the joystick.
- `io\input\SDL_GetJoystickGUIDForID` — Get the implementation-dependent GUID of a joystick.
- `io\input\SDL_GetJoystickGUIDInfo` — Get the device information encoded in a SDL_GUID structure.
- `io\input\SDL_GetJoystickID` — Get the instance ID of an opened joystick.
- `io\input\SDL_GetJoystickName` — Get the implementation dependent name of a joystick.
- `io\input\SDL_GetJoystickNameForID` — Get the implementation dependent name of a joystick.
- `io\input\SDL_GetJoystickPath` — Get the implementation dependent path of a joystick.
- `io\input\SDL_GetJoystickPathForID` — Get the implementation dependent path of a joystick.
- `io\input\SDL_GetJoystickPlayerIndex` — Get the player index of an opened joystick.
- `io\input\SDL_GetJoystickPlayerIndexForID` — Get the player index of a joystick.
- `io\input\SDL_GetJoystickProduct` — Get the USB product ID of an opened joystick, if available.
- `io\input\SDL_GetJoystickProductForID` — Get the USB product ID of a joystick, if available.
- `io\input\SDL_GetJoystickProductVersion` — Get the product version of an opened joystick, if available.
- `io\input\SDL_GetJoystickProductVersionForID` — Get the product version of a joystick, if available.
- `io\input\SDL_GetJoystickProperties` — Get the properties associated with a joystick.
- `io\input\SDL_GetJoystickSerial` — Get the serial number of an opened joystick, if available.
- `io\input\SDL_GetJoystickType` — Get the type of an opened joystick.
- `io\input\SDL_GetJoystickTypeForID` — Get the type of a joystick, if available.
- `io\input\SDL_GetJoystickVendor` — Get the USB vendor ID of an opened joystick, if available.
- `io\input\SDL_GetJoystickVendorForID` — Get the USB vendor ID of a joystick, if available.
- `io\input\SDL_GetNumJoystickAxes` — Get the number of general axis controls on a joystick.
- `io\input\SDL_GetRealGamepadType` — Get the type of an opened gamepad, ignoring any mapping override.
- `io\input\SDL_GetRealGamepadTypeForID` — Get the type of a gamepad, ignoring any mapping override.
- `io\input\SDL_SetGamepadPlayerIndex` — Set the player index of an opened gamepad.
- `io\input\SDL_SetJoystickPlayerIndex` — Set the player index of an opened joystick.

### Effects and indicators

The device receives vibration, haptic-effect or light-indicator settings.

- `io\input\SDL_IsJoystickHaptic` — Query if a joystick has haptic features.
- `io\input\SDL_OpenHapticFromJoystick` — Open a haptic device for use from a joystick device.
- `io\input\SDL_RumbleGamepad` — Start a rumble effect on a gamepad.
- `io\input\SDL_RumbleGamepadTriggers` — Start a rumble effect in the gamepad's triggers.
- `io\input\SDL_RumbleJoystick` — Start a rumble effect.
- `io\input\SDL_RumbleJoystickTriggers` — Start a rumble effect in the joystick's triggers.
- `io\input\SDL_SendGamepadEffect` — Send a gamepad specific effect packet.
- `io\input\SDL_SendJoystickEffect` — Send a joystick specific effect packet.
- `io\input\SDL_SetGamepadLED` — Update a gamepad's LED color.
- `io\input\SDL_SetJoystickLED` — Update a joystick's LED color.

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

- `io\input\SDL_OpenGamepad` — Open a gamepad for use.
- `io\input\SDL_OpenJoystick` — Open a joystick for use.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

- `io\input\SDL_SetGamepadEventsEnabled` — Set the state of gamepad event processing.
- `io\input\SDL_SetJoystickEventsEnabled` — Set the state of joystick event processing.

<a id="purpose-touch"></a>
## Touch and pen input

A touch contact or pen has an identifier and coordinates; additional properties depend on the device.

- `io\input\SDL_GetPenDeviceType` — Get the device type of the given pen.
- `io\input\SDL_GetTouchDeviceName` — Get the touch device name as reported from the driver.
- `io\input\SDL_GetTouchDeviceType` — Get the type of the given touch device.
- `io\input\SDL_GetTouchDevices` — Get a list of registered touch devices.
- `io\input\SDL_GetTouchFingers` — Get a list of active fingers for a given touch device.
- `io\input\SDL_OpenHaptic` — Open a haptic device for use.

<a id="purpose-haptic"></a>
## Haptic feedback

Create an effect with parameters, run it on the selected device, then stop or release it after use.

The device receives vibration, haptic-effect or light-indicator settings.

- `io\input\SDL_CloseHaptic` — Close a haptic device previously opened with SDL_OpenHaptic().
- `io\input\SDL_CreateHapticEffect` — Create a new haptic effect on a specified device.
- `io\input\SDL_DestroyHapticEffect` — Destroy a haptic effect on the device.
- `io\input\SDL_GetHapticEffectStatus` — Get the status of the current effect on the specified haptic device.
- `io\input\SDL_GetHapticFeatures` — Get the haptic device's supported features in bitwise manner.
- `io\input\SDL_GetHapticFromID` — Get the SDL_Haptic associated with an instance ID, if it has been opened.
- `io\input\SDL_GetHapticID` — Get the instance ID of an opened haptic device.
- `io\input\SDL_GetHapticName` — Get the implementation dependent name of a haptic device.
- `io\input\SDL_GetHapticNameForID` — Get the implementation dependent name of a haptic device.
- `io\input\SDL_GetHaptics` — Get a list of currently connected haptic devices.
- `io\input\SDL_GetMaxHapticEffects` — Get the number of effects a haptic device can store.
- `io\input\SDL_GetMaxHapticEffectsPlaying` — Get the number of effects a haptic device can play at the same time.
- `io\input\SDL_GetNumHapticAxes` — Get the number of haptic axes the device has.
- `io\input\SDL_HapticEffectSupported` — Check to see if an effect is supported by a haptic device.
- `io\input\SDL_HapticRumbleSupported` — Check whether rumble is supported on a haptic device.
- `io\input\SDL_InitHapticRumble` — Initialize a haptic device for simple rumble playback.
- `io\input\SDL_PauseHaptic` — Pause a haptic device.
- `io\input\SDL_PlayHapticRumble` — Run a simple rumble effect on a haptic device.
- `io\input\SDL_ResumeHaptic` — Resume a haptic device.
- `io\input\SDL_RunHapticEffect` — Run the haptic effect on its associated haptic device.
- `io\input\SDL_SetHapticAutocenter` — Set the global autocenter of the device.
- `io\input\SDL_SetHapticGain` — Set the global gain of the specified haptic device.
- `io\input\SDL_StopHapticEffect` — Stop the haptic effect on its associated haptic device.
- `io\input\SDL_StopHapticEffects` — Stop all the currently playing effects on a haptic device.
- `io\input\SDL_StopHapticRumble` — Stop the simple rumble on a haptic device.
- `io\input\SDL_UpdateHapticEffect` — Update the properties of an effect.

<a id="purpose-events"></a>
## Events and input devices

Enumeration selects a device; events report its connection and state changes.

### Operations on working state

The following methods operate on the selected family’s state and data.

- `io\input\SDL_AddEventWatch` — Add a callback to be triggered when an event is added to the event queue.
- `io\input\SDL_EventEnabled` — Query the state of processing events by type.
- `io\input\SDL_FilterEvents` — Run a specific filter function on the current event queue, removing any events for which the filter returns false.
- `io\input\SDL_FlushEvent` — Clear events of a specific type from the event queue.
- `io\input\SDL_FlushEvents` — Clear events of a range of types from the event queue.
- `io\input\SDL_HasEvent` — Check for the existence of a certain event type in the event queue.
- `io\input\SDL_HasEvents` — Check for the existence of certain event types in the event queue.
- `io\input\SDL_PeepEvents`
- `io\input\SDL_PollEvent` — Poll for currently pending events.
- `io\input\SDL_PumpEvents` — Pump the event loop, gathering events from the input devices.
- `io\input\SDL_PushEvent` — Add an event to the event queue.
- `io\input\SDL_RegisterEvents` — Allocate a set of user-defined events, and return the beginning event number for that set of events.
- `io\input\SDL_RemoveEventWatch` — Remove an event watch callback added with SDL_AddEventWatch().
- `io\input\SDL_WaitEvent` — Wait indefinitely for the next available event.
- `io\input\SDL_WaitEventTimeout` — Wait until the specified timeout (in milliseconds) for the next available event.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

- `io\input\SDL_GetEventDescription` — Generate an English description of an event.
- `io\input\SDL_GetEventFilter` — Query the current event filter.
- `io\input\SDL_GetWindowFromEvent` — Get window associated with an event.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

- `io\input\SDL_SetEventEnabled` — Set the state of processing events by type.
- `io\input\SDL_SetEventFilter` — Set up a filter to process all events before they are added to the internal event queue.

[All operator groups](../operators.en.md)
