# Input devices

Input devices — the SDL 3 library.

[All operator groups](../operators.en.md)

Group: `io\input`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |

## Contents

- [Keyboard](#purpose-keyboard)
- [Mouse and cursor](#purpose-mouse)
- [Gamepads and joysticks](#purpose-gamepad)
- [Touch and pen input](#purpose-touch)
- [Haptic feedback](#purpose-haptic)
- [Events and input devices](#purpose-events)

<a id="purpose-keyboard"></a>
## Keyboard

- [`io\input\SDL_ClearComposition`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4741) — Dismiss the composition window/IME without disabling the subsystem.
- [`io\input\SDL_GetKeyFromName`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5213) — Get a key code from a human-readable name.
- [`io\input\SDL_GetKeyFromScancode`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5214) — Get the key code corresponding to the given scancode according to the current keyboard layout.
- [`io\input\SDL_GetKeyName`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5215) — Get a human-readable name for a key.
- [`io\input\SDL_GetKeyboardFocus`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5216) — Query the window which currently has keyboard focus.
- [`io\input\SDL_GetKeyboardNameForID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5217) — Get the name of a keyboard.
- [`io\input\SDL_GetKeyboardState`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5218) — Get a snapshot of the current state of the keyboard.
- [`io\input\SDL_GetKeyboards`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5219) — Get a list of currently connected keyboards.
- [`io\input\SDL_GetModState`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5227) — Get the current key modifier state for the keyboard.
- [`io\input\SDL_GetScancodeFromKey`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5308) — Get the scancode corresponding to the given key code according to the current keyboard layout.
- [`io\input\SDL_GetScancodeFromName`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5309) — Get a scancode from a human-readable name.
- [`io\input\SDL_GetScancodeName`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5310) — Get a human-readable name for a scancode.
- [`io\input\SDL_GetTextInputArea`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5341) — Get the area used to type Unicode text input.
- [`io\input\SDL_HasKeyboard`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5447)
- [`io\input\SDL_HasScreenKeyboardSupport`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5462) — Check whether the platform has screen keyboard support.
- [`io\input\SDL_ResetKeyboard`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5830) — Clear the state of the keyboard.
- [`io\input\SDL_ScreenKeyboardShown`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5859) — Check whether the screen keyboard is shown for given window.
- [`io\input\SDL_SetModState`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5946) — Set the current key modifier state for the keyboard.
- [`io\input\SDL_SetScancodeName`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5964) — Set a human-readable name for a scancode.
- [`io\input\SDL_SetTextInputArea`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5975) — Set the area used to type Unicode text input.
- [`io\input\SDL_StartTextInput`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6036) — Start accepting Unicode text input events in a window.
- [`io\input\SDL_StartTextInputWithProperties`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6037) — Start accepting Unicode text input events in a window, with properties describing the input.
- [`io\input\SDL_StopTextInput`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6043) — Stop receiving any text input events in a window.
- [`io\input\SDL_TextInputActive`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6077) — Check whether or not Unicode text input events are enabled for a window.

<a id="purpose-mouse"></a>
## Mouse and cursor

- [`io\input\SDL_CaptureMouse`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4735) — Capture the mouse and to track input outside an SDL window.
- [`io\input\SDL_CreateAnimatedCursor`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4781) — Create an animated color cursor.
- [`io\input\SDL_CreateColorCursor`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4784) — Create a color cursor.
- [`io\input\SDL_CreateCursor`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4787) — Create a cursor using the specified bitmap data and mask (in MSB format).
- [`io\input\SDL_CreateSystemCursor`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4817) — Create a system cursor.
- [`io\input\SDL_CursorVisible`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4833)
- [`io\input\SDL_DestroyCursor`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4861) — Free a previously-created cursor.
- [`io\input\SDL_GetCursor`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5082) — Get the active cursor.
- [`io\input\SDL_GetDefaultCursor`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5089) — Get the default cursor.
- [`io\input\SDL_GetGlobalMouseState`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5167) — Query the platform for the asynchronous mouse button state and the desktop-relative platform-cursor position.
- [`io\input\SDL_GetMice`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5226) — Get a list of currently connected mice.
- [`io\input\SDL_GetMouseFocus`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5228) — Get the window which currently has mouse focus.
- [`io\input\SDL_GetMouseNameForID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5229) — Get the name of a mouse.
- [`io\input\SDL_GetMouseState`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5230) — Query SDL's cache for the synchronous mouse button state and the window-relative SDL-cursor position.
- [`io\input\SDL_GetRelativeMouseState`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5281) — Query SDL's cache for the synchronous mouse button state and accumulated mouse delta since last call.
- [`io\input\SDL_GetWindowRelativeMouseMode`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5397) — Query whether relative mouse mode is enabled for a window.
- [`io\input\SDL_HasMouse`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5451)
- [`io\input\SDL_HideCursor`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5465)
- [`io\input\SDL_IsMouseHaptic`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5509) — Query whether or not the current mouse has haptic capabilities.
- [`io\input\SDL_OpenHapticFromMouse`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5652) — Try to open a haptic device from the current mouse.
- [`io\input\SDL_SetCursor`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5902) — Set the active cursor.
- [`io\input\SDL_SetRelativeMouseTransform`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5952) — Set a user-defined function by which to transform relative mouse inputs.
- [`io\input\SDL_SetWindowRelativeMouseMode`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6011) — Set relative mouse mode for a window.
- [`io\input\SDL_ShowCursor`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6024)
- [`io\input\SDL_WarpMouseGlobal`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6155) — Move the mouse to the given position in global screen space.
- [`io\input\SDL_WarpMouseInWindow`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6156) — Move the mouse cursor to the given position within the window.

<a id="purpose-gamepad"></a>
## Gamepads and joysticks

- [`io\input\SDL_AddGamepadMapping`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4638) — Add support for gamepads that SDL is unaware of or change the binding of an existing gamepad.
- [`io\input\SDL_AddGamepadMappingsFromFile`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4639) — Load a set of gamepad mappings from a file.
- [`io\input\SDL_AddGamepadMappingsFromIO`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4640) — Load a set of gamepad mappings from an SDL_IOStream.
- [`io\input\SDL_AttachVirtualJoystick`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4680) — Attach a new virtual joystick.
- [`io\input\SDL_CloseGamepad`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4751) — Close a gamepad previously opened with SDL_OpenGamepad().
- [`io\input\SDL_CloseJoystick`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4754) — Close a joystick previously opened with SDL_OpenJoystick().
- [`io\input\SDL_DetachVirtualJoystick`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4879) — Detach a virtual joystick.
- [`io\input\SDL_GamepadConnected`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5013) — Check if a gamepad has been opened and is currently connected.
- [`io\input\SDL_GamepadEventsEnabled`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5014) — Query the state of gamepad event processing.
- [`io\input\SDL_GamepadHasAxis`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5015) — Query whether a gamepad has a given axis.
- [`io\input\SDL_GamepadHasButton`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5016) — Query whether a gamepad has a given button.
- [`io\input\SDL_GamepadHasSensor`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5017)
- [`io\input\SDL_GamepadSensorEnabled`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5018) — Query whether sensor data reporting is enabled for a gamepad.
- [`io\input\SDL_GetGamepadAppleSFSymbolsNameForAxis`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5121)
- [`io\input\SDL_GetGamepadAppleSFSymbolsNameForButton`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5122)
- [`io\input\SDL_GetGamepadAxis`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5123) — Get the current state of an axis control on a gamepad.
- [`io\input\SDL_GetGamepadAxisFromString`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5124) — Convert a string into SDL_GamepadAxis enum.
- [`io\input\SDL_GetGamepadBindings`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5125) — Get the SDL joystick layer bindings for a gamepad.
- [`io\input\SDL_GetGamepadButton`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5126) — Get the current state of a button on a gamepad.
- [`io\input\SDL_GetGamepadButtonFromString`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5127) — Convert a string into an SDL_GamepadButton enum.
- [`io\input\SDL_GetGamepadButtonLabel`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5128) — Get the label of a button on a gamepad.
- [`io\input\SDL_GetGamepadButtonLabelForType`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5129) — Get the label of a button on a gamepad.
- [`io\input\SDL_GetGamepadConnectionState`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5130) — Get the connection state of a gamepad.
- [`io\input\SDL_GetGamepadFirmwareVersion`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5131) — Get the firmware version of an opened gamepad, if available.
- [`io\input\SDL_GetGamepadFromID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5132) — Get the SDL_Gamepad associated with a joystick instance ID, if it has been opened.
- [`io\input\SDL_GetGamepadFromPlayerIndex`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5133) — Get the SDL_Gamepad associated with a player index.
- [`io\input\SDL_GetGamepadGUIDForID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5134) — Get the implementation-dependent GUID of a gamepad.
- [`io\input\SDL_GetGamepadID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5135) — Get the instance ID of an opened gamepad.
- [`io\input\SDL_GetGamepadJoystick`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5136) — Get the underlying joystick from a gamepad.
- [`io\input\SDL_GetGamepadMapping`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5137) — Get the current mapping of a gamepad.
- [`io\input\SDL_GetGamepadMappingForGUID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5138) — Get the gamepad mapping string for a given GUID.
- [`io\input\SDL_GetGamepadMappingForID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5139) — Get the mapping of a gamepad.
- [`io\input\SDL_GetGamepadMappings`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5140) — Get the current gamepad mappings.
- [`io\input\SDL_GetGamepadName`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5141) — Get the implementation-dependent name for an opened gamepad.
- [`io\input\SDL_GetGamepadNameForID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5142) — Get the implementation dependent name of a gamepad.
- [`io\input\SDL_GetGamepadPath`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5143) — Get the implementation-dependent path for an opened gamepad.
- [`io\input\SDL_GetGamepadPathForID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5144) — Get the implementation dependent path of a gamepad.
- [`io\input\SDL_GetGamepadPlayerIndex`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5145) — Get the player index of an opened gamepad.
- [`io\input\SDL_GetGamepadPlayerIndexForID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5146) — Get the player index of a gamepad.
- [`io\input\SDL_GetGamepadPowerInfo`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5147) — Get the battery state of a gamepad.
- [`io\input\SDL_GetGamepadProduct`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5148) — Get the USB product ID of an opened gamepad, if available.
- [`io\input\SDL_GetGamepadProductForID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5149) — Get the USB product ID of a gamepad, if available.
- [`io\input\SDL_GetGamepadProductVersion`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5150) — Get the product version of an opened gamepad, if available.
- [`io\input\SDL_GetGamepadProductVersionForID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5151) — Get the product version of a gamepad, if available.
- [`io\input\SDL_GetGamepadProperties`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5152) — Get the properties associated with an opened gamepad.
- [`io\input\SDL_GetGamepadSensorData`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5153) — Get the current state of a gamepad sensor.
- [`io\input\SDL_GetGamepadSensorDataRate`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5154) — Get the data rate (number of events per second) of a gamepad sensor.
- [`io\input\SDL_GetGamepadSerial`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5155) — Get the serial number of an opened gamepad, if available.
- [`io\input\SDL_GetGamepadSteamHandle`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5156) — Get the Steam Input handle of an opened gamepad, if available.
- [`io\input\SDL_GetGamepadStringForAxis`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5157) — Convert from an SDL_GamepadAxis enum to a string.
- [`io\input\SDL_GetGamepadStringForButton`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5158) — Convert from an SDL_GamepadButton enum to a string.
- [`io\input\SDL_GetGamepadStringForType`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5159) — Convert from an SDL_GamepadType enum to a string.
- [`io\input\SDL_GetGamepadTouchpadFinger`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5160) — Get the current state of a finger on a touchpad on a gamepad.
- [`io\input\SDL_GetGamepadType`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5161) — Get the type of an opened gamepad.
- [`io\input\SDL_GetGamepadTypeForID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5162) — Get the type of a gamepad.
- [`io\input\SDL_GetGamepadTypeFromString`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5163) — Convert a string into SDL_GamepadType enum.
- [`io\input\SDL_GetGamepadVendor`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5164) — Get the USB vendor ID of an opened gamepad, if available.
- [`io\input\SDL_GetGamepadVendorForID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5165) — Get the USB vendor ID of a gamepad, if available.
- [`io\input\SDL_GetGamepads`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5166) — Get a list of currently connected gamepads.
- [`io\input\SDL_GetJoystickAxis`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5182) — Get the current state of an axis control on a joystick.
- [`io\input\SDL_GetJoystickAxisInitialState`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5183) — Get the initial state of an axis control on a joystick.
- [`io\input\SDL_GetJoystickBall`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5184) — Get the ball axis change since the last poll.
- [`io\input\SDL_GetJoystickButton`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5185) — Get the current state of a button on a joystick.
- [`io\input\SDL_GetJoystickConnectionState`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5186) — Get the connection state of a joystick.
- [`io\input\SDL_GetJoystickFirmwareVersion`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5187) — Get the firmware version of an opened joystick, if available.
- [`io\input\SDL_GetJoystickFromID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5188) — Get the SDL_Joystick associated with an instance ID, if it has been opened.
- [`io\input\SDL_GetJoystickFromPlayerIndex`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5189) — Get the SDL_Joystick associated with a player index.
- [`io\input\SDL_GetJoystickGUID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5190) — Get the implementation-dependent GUID for the joystick.
- [`io\input\SDL_GetJoystickGUIDForID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5191) — Get the implementation-dependent GUID of a joystick.
- [`io\input\SDL_GetJoystickGUIDInfo`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5192) — Get the device information encoded in a SDL_GUID structure.
- [`io\input\SDL_GetJoystickHat`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5193) — Get the current state of a POV hat on a joystick.
- [`io\input\SDL_GetJoystickID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5194) — Get the instance ID of an opened joystick.
- [`io\input\SDL_GetJoystickName`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5195) — Get the implementation dependent name of a joystick.
- [`io\input\SDL_GetJoystickNameForID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5196) — Get the implementation dependent name of a joystick.
- [`io\input\SDL_GetJoystickPath`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5197) — Get the implementation dependent path of a joystick.
- [`io\input\SDL_GetJoystickPathForID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5198) — Get the implementation dependent path of a joystick.
- [`io\input\SDL_GetJoystickPlayerIndex`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5199) — Get the player index of an opened joystick.
- [`io\input\SDL_GetJoystickPlayerIndexForID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5200) — Get the player index of a joystick.
- [`io\input\SDL_GetJoystickPowerInfo`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5201) — Get the battery state of a joystick.
- [`io\input\SDL_GetJoystickProduct`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5202) — Get the USB product ID of an opened joystick, if available.
- [`io\input\SDL_GetJoystickProductForID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5203) — Get the USB product ID of a joystick, if available.
- [`io\input\SDL_GetJoystickProductVersion`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5204) — Get the product version of an opened joystick, if available.
- [`io\input\SDL_GetJoystickProductVersionForID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5205) — Get the product version of a joystick, if available.
- [`io\input\SDL_GetJoystickProperties`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5206) — Get the properties associated with a joystick.
- [`io\input\SDL_GetJoystickSerial`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5207) — Get the serial number of an opened joystick, if available.
- [`io\input\SDL_GetJoystickType`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5208) — Get the type of an opened joystick.
- [`io\input\SDL_GetJoystickTypeForID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5209) — Get the type of a joystick, if available.
- [`io\input\SDL_GetJoystickVendor`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5210) — Get the USB vendor ID of an opened joystick, if available.
- [`io\input\SDL_GetJoystickVendorForID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5211) — Get the USB vendor ID of a joystick, if available.
- [`io\input\SDL_GetJoysticks`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5212) — Get a list of currently connected joysticks.
- [`io\input\SDL_GetNumGamepadTouchpadFingers`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5236) — Get the number of supported simultaneous fingers on a touchpad on a game gamepad.
- [`io\input\SDL_GetNumGamepadTouchpads`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5237) — Get the number of touchpads on a gamepad.
- [`io\input\SDL_GetNumJoystickAxes`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5239) — Get the number of general axis controls on a joystick.
- [`io\input\SDL_GetNumJoystickBalls`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5240) — Get the number of trackballs on a joystick.
- [`io\input\SDL_GetNumJoystickButtons`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5241) — Get the number of buttons on a joystick.
- [`io\input\SDL_GetNumJoystickHats`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5242) — Get the number of POV hats on a joystick.
- [`io\input\SDL_GetRealGamepadType`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5270) — Get the type of an opened gamepad, ignoring any mapping override.
- [`io\input\SDL_GetRealGamepadTypeForID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5271) — Get the type of a gamepad, ignoring any mapping override.
- [`io\input\SDL_HasGamepad`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5443)
- [`io\input\SDL_HasJoystick`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5446)
- [`io\input\SDL_IsGamepad`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5505) — Check if the given joystick is supported by the gamepad interface.
- [`io\input\SDL_IsJoystickHaptic`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5506) — Query if a joystick has haptic features.
- [`io\input\SDL_IsJoystickVirtual`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5507) — Query whether or not a joystick is virtual.
- [`io\input\SDL_JoystickConnected`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5517) — Get the status of a specified joystick.
- [`io\input\SDL_JoystickEventsEnabled`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5519) — Query the state of joystick event processing.
- [`io\input\SDL_LockJoysticks`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5576) — Locking for atomic access to the joystick API.
- [`io\input\SDL_OpenGamepad`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5649) — Open a gamepad for use.
- [`io\input\SDL_OpenHapticFromJoystick`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5651) — Open a haptic device for use from a joystick device.
- [`io\input\SDL_OpenJoystick`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5654) — Open a joystick for use.
- [`io\input\SDL_ReloadGamepadMappings`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5755) — Reinitialize the SDL mapping database to its initial state.
- [`io\input\SDL_RumbleGamepad`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5837) — Start a rumble effect on a gamepad.
- [`io\input\SDL_RumbleGamepadTriggers`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5838) — Start a rumble effect in the gamepad's triggers.
- [`io\input\SDL_RumbleJoystick`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5839) — Start a rumble effect.
- [`io\input\SDL_RumbleJoystickTriggers`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5840) — Start a rumble effect in the joystick's triggers.
- [`io\input\SDL_SendGamepadEffect`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5869) — Send a gamepad specific effect packet.
- [`io\input\SDL_SendJoystickEffect`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5870) — Send a joystick specific effect packet.
- [`io\input\SDL_SendJoystickVirtualSensorData`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5871) — Send a sensor update for an opened virtual joystick.
- [`io\input\SDL_SetGamepadEventsEnabled`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5920) — Set the state of gamepad event processing.
- [`io\input\SDL_SetGamepadLED`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5921) — Update a gamepad's LED color.
- [`io\input\SDL_SetGamepadMapping`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5922) — Set the current mapping of a joystick or gamepad.
- [`io\input\SDL_SetGamepadPlayerIndex`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5923) — Set the player index of an opened gamepad.
- [`io\input\SDL_SetGamepadSensorEnabled`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5924) — Set whether data reporting for a gamepad sensor is enabled.
- [`io\input\SDL_SetJoystickEventsEnabled`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5930) — Set the state of joystick event processing.
- [`io\input\SDL_SetJoystickLED`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5931) — Update a joystick's LED color.
- [`io\input\SDL_SetJoystickPlayerIndex`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5932) — Set the player index of an opened joystick.
- [`io\input\SDL_SetJoystickVirtualAxis`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5933) — Set the state of an axis on an opened virtual joystick.
- [`io\input\SDL_SetJoystickVirtualBall`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5934) — Generate ball motion on an opened virtual joystick.
- [`io\input\SDL_SetJoystickVirtualButton`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5935) — Set the state of a button on an opened virtual joystick.
- [`io\input\SDL_SetJoystickVirtualHat`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5936) — Set the state of a hat on an opened virtual joystick.
- [`io\input\SDL_SetJoystickVirtualTouchpad`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5937) — Set touchpad finger state on an opened virtual joystick.
- [`io\input\SDL_UnlockJoysticks`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6099) — Unlocking for atomic access to the joystick API.
- [`io\input\SDL_UpdateGamepads`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6110) — Manually pump gamepad updates if not using the loop.
- [`io\input\SDL_UpdateJoysticks`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6112) — Update the current state of the open joysticks.

<a id="purpose-touch"></a>
## Touch and pen input

- [`io\input\SDL_GetPenDeviceType`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5249) — Get the device type of the given pen.
- [`io\input\SDL_GetTouchDeviceName`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5357) — Get the touch device name as reported from the driver.
- [`io\input\SDL_GetTouchDeviceType`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5358) — Get the type of the given touch device.
- [`io\input\SDL_GetTouchDevices`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5359) — Get a list of registered touch devices.
- [`io\input\SDL_GetTouchFingers`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5360) — Get a list of active fingers for a given touch device.
- [`io\input\SDL_OpenHaptic`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5650) — Open a haptic device for use.

<a id="purpose-haptic"></a>
## Haptic feedback

- [`io\input\SDL_CloseHaptic`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4752) — Close a haptic device previously opened with SDL_OpenHaptic().
- [`io\input\SDL_CreateHapticEffect`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4801) — Create a new haptic effect on a specified device.
- [`io\input\SDL_DestroyHapticEffect`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4865) — Destroy a haptic effect on the device.
- [`io\input\SDL_GetHapticEffectStatus`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5170) — Get the status of the current effect on the specified haptic device.
- [`io\input\SDL_GetHapticFeatures`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5171) — Get the haptic device's supported features in bitwise manner.
- [`io\input\SDL_GetHapticFromID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5172) — Get the SDL_Haptic associated with an instance ID, if it has been opened.
- [`io\input\SDL_GetHapticID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5173) — Get the instance ID of an opened haptic device.
- [`io\input\SDL_GetHapticName`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5174) — Get the implementation dependent name of a haptic device.
- [`io\input\SDL_GetHapticNameForID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5175) — Get the implementation dependent name of a haptic device.
- [`io\input\SDL_GetHaptics`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5176) — Get a list of currently connected haptic devices.
- [`io\input\SDL_GetMaxHapticEffects`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5223) — Get the number of effects a haptic device can store.
- [`io\input\SDL_GetMaxHapticEffectsPlaying`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5224) — Get the number of effects a haptic device can play at the same time.
- [`io\input\SDL_GetNumHapticAxes`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5238) — Get the number of haptic axes the device has.
- [`io\input\SDL_HapticEffectSupported`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5410) — Check to see if an effect is supported by a haptic device.
- [`io\input\SDL_HapticRumbleSupported`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5424) — Check whether rumble is supported on a haptic device.
- [`io\input\SDL_InitHapticRumble`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5491) — Initialize a haptic device for simple rumble playback.
- [`io\input\SDL_PauseHaptic`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5671) — Pause a haptic device.
- [`io\input\SDL_PlayHapticRumble`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5674) — Run a simple rumble effect on a haptic device.
- [`io\input\SDL_ResumeHaptic`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5835) — Resume a haptic device.
- [`io\input\SDL_RunHapticEffect`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5842) — Run the haptic effect on its associated haptic device.
- [`io\input\SDL_SetHapticAutocenter`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5925) — Set the global autocenter of the device.
- [`io\input\SDL_SetHapticGain`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5926) — Set the global gain of the specified haptic device.
- [`io\input\SDL_StopHapticEffect`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6040) — Stop the haptic effect on its associated haptic device.
- [`io\input\SDL_StopHapticEffects`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6041) — Stop all the currently playing effects on a haptic device.
- [`io\input\SDL_StopHapticRumble`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6042) — Stop the simple rumble on a haptic device.
- [`io\input\SDL_UpdateHapticEffect`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6111) — Update the properties of an effect.

<a id="purpose-events"></a>
## Events and input devices

- [`io\input\SDL_AddEventWatch`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4637) — Add a callback to be triggered when an event is added to the event queue.
- [`io\input\SDL_EventEnabled`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4915) — Query the state of processing events by type.
- [`io\input\SDL_FilterEvents`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4925) — Run a specific filter function on the current event queue, removing any events for which the filter returns false.
- [`io\input\SDL_FlushEvent`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4929) — Clear events of a specific type from the event queue.
- [`io\input\SDL_FlushEvents`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4930) — Clear events of a range of types from the event queue.
- [`io\input\SDL_GetEventDescription`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5108) — Generate an English description of an event.
- [`io\input\SDL_GetEventFilter`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5109) — Query the current event filter.
- [`io\input\SDL_GetWindowFromEvent`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5379) — Get window associated with an event.
- [`io\input\SDL_HasEvent`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5440) — Check for the existence of a certain event type in the event queue.
- [`io\input\SDL_HasEvents`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5441) — Check for the existence of certain event types in the event queue.
- [`io\input\SDL_PeepEvents`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5672)
- [`io\input\SDL_PollEvent`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5678) — Poll for currently pending events.
- [`io\input\SDL_PumpEvents`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5682) — Pump the event loop, gathering events from the input devices.
- [`io\input\SDL_PushEvent`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5683) — Add an event to the event queue.
- [`io\input\SDL_RegisterEvents`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5744) — Allocate a set of user-defined events, and return the beginning event number for that set of events.
- [`io\input\SDL_RemoveEventWatch`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5756) — Remove an event watch callback added with SDL_AddEventWatch().
- [`io\input\SDL_SetEventEnabled`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5907) — Set the state of processing events by type.
- [`io\input\SDL_SetEventFilter`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5908) — Set up a filter to process all events before they are added to the internal event queue.
- [`io\input\SDL_WaitEvent`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6146) — Wait indefinitely for the next available event.
- [`io\input\SDL_WaitEventTimeout`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6147) — Wait until the specified timeout (in milliseconds) for the next available event.

[All operator groups](../operators.en.md)
